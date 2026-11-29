
import pandas as pd

PATH = (
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)

def main():
    df = pd.read_csv(PATH)

    df["normalized"] = (
        df["message"]
        .astype(str)
        .str.lower()
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

    conflicts = []

    for message, group in df.groupby("normalized"):
        if len(group) <= 1:
            continue

        if group["smishing label"].nunique() > 1:
            conflicts.append(group)

    if not conflicts:
        print("No conflicts found.")
        return

    result = pd.concat(conflicts, ignore_index=True)

    print("Total conflicting records:", len(result))
    print(
        "Unique conflicting messages:",
        result["normalized"].nunique()
    )

    print("\n===== CONFLICTING RECORDS =====")

    for message, group in result.groupby("normalized"):
        print("\nMessage:", message)
        print("Occurrences:", len(group))
        print(
            group[
                ["spam label", "smishing label"]
            ].to_string(index=False)
        )

if __name__ == "__main__":
    main()
