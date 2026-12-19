import pandas as pd

PATH = (
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)


def main():
    df = pd.read_csv(PATH)

    print("=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)

    print("Total records:", len(df))
    print("Columns:", df.columns.tolist())

    for column in ["spam label", "smishing label"]:

        print("\n" + "=" * 60)
        print("COLUMN:", column)
        print("=" * 60)

        print("Data types:")
        print(df[column].map(
            lambda x: type(x).__name__
        ).value_counts())

        print("\nValue distribution:")
        print(df[column].value_counts(dropna=False))

        print("\nMissing values:", df[column].isna().sum())

    print("\n" + "=" * 60)
    print("LABEL COMBINATIONS")
    print("=" * 60)

    print(
        pd.crosstab(
            df["spam label"],
            df["smishing label"],
            dropna=False
        )
    )

    print("\n" + "=" * 60)
    print("POTENTIAL LABEL ANOMALIES")
    print("=" * 60)

    anomalies = df[
        df["spam label"].isna()
        | ~df["spam label"].astype(str).isin(["0", "1", "0.0", "1.0"])
    ]

    print("Anomalous records:", len(anomalies))

    print("\nExamples:")
    print(
        anomalies[
            ["message", "spam label", "smishing label"]
        ].head(20).to_string(index=False)
    )


if __name__ == "__main__":
    main()