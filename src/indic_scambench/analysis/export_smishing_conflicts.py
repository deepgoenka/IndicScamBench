import unicodedata
from pathlib import Path

import pandas as pd

INPUT_PATH = Path(
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)

OUTPUT_PATH = Path(
    "data/interim/smishing_conflict_review.csv"
)


def normalize_message(message) -> str:
    if pd.isna(message):
        return ""

    text = unicodedata.normalize("NFKC", str(message))
    text = text.casefold()
    return " ".join(text.split())


def main():
    df = pd.read_csv(INPUT_PATH)

    required_columns = {"message", "spam label", "smishing label"}
    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    # Keep a traceable reference to the original CSV row (1-based, excluding header).
    df.insert(0, "source_row_number", range(1, len(df) + 1))

    # Preserve original message and labels.
    df["normalized"] = df["message"].map(normalize_message)

    # Ignore empty messages during conflict detection.
    df = df[df["normalized"].str.len() > 0].copy()

    conflict_groups = []

    for _, group in df.groupby("normalized", sort=False):
        labels = group["smishing label"].dropna().unique()

        if len(labels) > 1:
            conflict_groups.append(group)

    if not conflict_groups:
        print("No conflicting smishing labels found.")
        return

    result = pd.concat(conflict_groups).copy()

    # Group-level audit metadata, repeated for each original occurrence.
    metadata = (
        result.groupby("normalized")
        .agg(
            occurrence_count=("source_row_number", "size"),
            spam_labels=(
                "spam label",
                lambda values: " | ".join(
                    sorted(set(values.dropna().astype(str)))
                ),
            ),
            smishing_labels=(
                "smishing label",
                lambda values: " | ".join(
                    sorted(set(values.dropna().astype(str)))
                ),
            ),
        )
        .reset_index()
    )

    result = result.merge(metadata, on="normalized", how="left")

    result["conflict_type"] = "smishing_label_conflict"
    result["review_label"] = ""
    result["review_notes"] = ""

    columns = [
        "source_row_number",
        "message",
        "normalized",
        "spam label",
        "smishing label",
        "occurrence_count",
        "spam_labels",
        "smishing_labels",
        "conflict_type",
        "review_label",
        "review_notes",
    ]

    result = result[columns].sort_values(
        ["normalized", "source_row_number"]
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT_PATH, index=False)

    print(f"Original records: {len(df):,}")
    print(f"Conflicting message groups: {result['normalized'].nunique():,}")
    print(f"Conflicting records exported: {len(result):,}")
    print(f"Output: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
