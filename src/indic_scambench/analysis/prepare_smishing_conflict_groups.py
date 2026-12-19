from pathlib import Path

import pandas as pd


INPUT_PATH = Path("data/interim/smishing_conflict_review.csv")
OUTPUT_PATH = Path("data/interim/smishing_conflict_groups_for_review.csv")


def main():
    df = pd.read_csv(INPUT_PATH)

    required_columns = {
        "source_row_number",
        "message",
        "normalized",
        "occurrence_count",
        "spam_labels",
        "smishing_labels",
    }

    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    review_rows = []

    grouped = df.groupby("normalized", sort=True, dropna=False)

    for index, (normalized, group) in enumerate(grouped, start=1):
        source_rows = (
            group["source_row_number"]
            .dropna()
            .astype(str)
            .tolist()
        )

        review_rows.append(
            {
                "conflict_id": f"SMC{index:04d}",
                "message": group["message"].iloc[0],
                "normalized": normalized,
                "occurrence_count": int(group["occurrence_count"].max()),
                "source_row_numbers": "|".join(source_rows),
                "spam_labels": group["spam_labels"].iloc[0],
                "smishing_labels": group["smishing_labels"].iloc[0],
                "review_label": "",
                "review_notes": "",
            }
        )

    result = pd.DataFrame(review_rows)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT_PATH, index=False)

    print(f"Unique conflict groups: {len(result)}")
    print(f"Output: {OUTPUT_PATH}")
    print("\nFirst 10 groups:")
    print(result.head(10).to_string(index=False))


if __name__ == "__main__":
    main()