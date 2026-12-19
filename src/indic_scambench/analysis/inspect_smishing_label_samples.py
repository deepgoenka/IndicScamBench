import pandas as pd

PATH = (
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)

OUTPUT = (
    "data/interim/"
    "smishing_label_review_samples.csv"
)


def main():
    df = pd.read_csv(PATH)

    samples = []

    for label in [0, 1]:
        subset = df[df["smishing label"] == label]

        sample = subset.sample(
            n=min(30, len(subset)),
            random_state=42,
        ).copy()

        sample["review_label"] = label
        samples.append(sample)

    result = pd.concat(samples, ignore_index=True)

    result = result[
        ["message", "spam label", "smishing label", "review_label"]
    ]

    result.to_csv(OUTPUT, index=False)

    print("Total sampled messages:", len(result))
    print("Samples per class:")
    print(result["review_label"].value_counts().sort_index())

    print("\n===== SAMPLED MESSAGES =====")

    for label in [0, 1]:
        print(f"\n===== SMISHING LABEL: {label} =====")

        for i, message in enumerate(
            result[result["review_label"] == label]["message"],
            start=1,
        ):
            print(f"\n{i}. {message}")

    print("\nSaved review sample to:", OUTPUT)


if __name__ == "__main__":
    main()
