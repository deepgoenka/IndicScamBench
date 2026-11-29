
import pandas as pd

PATH = (
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)


def main():
    df = pd.read_csv(PATH)

    # Normalize message text for comparison.
    df["normalized"] = (
        df["message"]
        .astype(str)
        .str.lower()
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

    # Group identical messages.
    grouped = df.groupby("normalized")

    duplicate_groups = grouped.filter(
        lambda x: len(x) > 1
    )

    print("===== DUPLICATE AUDIT =====")
    print("Total records:", len(df))
    print("Unique normalized messages:", df["normalized"].nunique())
    print("Duplicate groups:", duplicate_groups["normalized"].nunique())

    # Check whether duplicate messages have conflicting smishing labels.
    conflicts = []

    for message, group in grouped:
        if len(group) <= 1:
            continue

        labels = group["smishing label"].unique()

        if len(labels) > 1:
            conflicts.append({
                "message": message,
                "labels": labels.tolist(),
                "count": len(group),
            })

    print("\n===== SMISHING LABEL CONFLICTS =====")
    print("Conflicting duplicate groups:", len(conflicts))

    for item in conflicts[:15]:
        print(item)

    # Check spam label conflicts separately.
    spam_conflicts = []

    for message, group in grouped:
        if len(group) <= 1:
            continue

        labels = group["spam label"].astype(str).unique()

        if len(labels) > 1:
            spam_conflicts.append({
                "message": message,
                "labels": labels.tolist(),
                "count": len(group),
            })

    print("\n===== SPAM LABEL CONFLICTS =====")
    print("Conflicting duplicate groups:", len(spam_conflicts))

    for item in spam_conflicts[:15]:
        print(item)


if __name__ == "__main__":
    main()
