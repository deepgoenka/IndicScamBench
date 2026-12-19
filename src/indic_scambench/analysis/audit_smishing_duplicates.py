
import pandas as pd

PATH = (
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)


def normalize_text(series):
    return (
        series.astype("string")
        .str.lower()
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )


def audit_label(df, label_column):
    grouped = df.groupby("normalized", dropna=False)

    duplicate_groups = grouped.filter(
        lambda group: len(group) > 1
    )

    conflicts = []

    for message, group in grouped:
        if len(group) <= 1:
            continue

        labels = group[label_column].dropna().unique()

        if len(labels) > 1:
            conflicts.append({
                "message": message,
                "labels": labels.tolist(),
                "count": len(group),
            })

    return duplicate_groups, conflicts


def main():
    df = pd.read_csv(PATH)

    df["normalized"] = normalize_text(df["message"])

    grouped = df.groupby("normalized", dropna=False)

    duplicate_groups = grouped.filter(
        lambda group: len(group) > 1
    )

    print("===== DUPLICATE AUDIT =====")
    print("Total records:", len(df))
    print("Unique normalized messages:", df["normalized"].nunique())
    print("Duplicate groups:", duplicate_groups["normalized"].nunique())
    print("Duplicate rows:", len(duplicate_groups))

    for column in ["smishing label", "spam label"]:

        _, conflicts = audit_label(df, column)

        print(f"\n===== {column.upper()} CONFLICTS =====")
        print("Conflicting duplicate groups:", len(conflicts))

        for item in conflicts[:10]:
            print(item)

    print("\n===== MISSING LABELS =====")

    for column in ["smishing label", "spam label"]:
        print(column, ":", df[column].isna().sum())

    print("\n===== AUDIT COMPLETE =====")


if __name__ == "__main__":
    main()
