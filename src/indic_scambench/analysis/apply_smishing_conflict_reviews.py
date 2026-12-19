from pathlib import Path

import pandas as pd

SOURCE_PATH = Path(
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)

REVIEW_PATH = Path(
    "data/interim/smishing_conflict_groups_reviewed.csv"
)

OUTPUT_DIR = Path("data/processed/smishing")

NORMALIZED_COLUMN = "normalized"


def normalize_text(series):
    return (
        series.astype("string")
        .str.normalize("NFKC")
        .str.casefold()
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )


def main():
    df = pd.read_csv(SOURCE_PATH)
    review = pd.read_csv(REVIEW_PATH)

    # Keep a traceable reference to the original CSV row (1-based,
    # excluding header), matching the convention used in
    # export_smishing_conflicts.py.
    df.insert(0, "source_row_number", range(1, len(df) + 1))

    df[NORMALIZED_COLUMN] = normalize_text(df["message"])
    review[NORMALIZED_COLUMN] = normalize_text(review["normalized"])

    # Validate review file.
    assert review["normalized"].is_unique
    assert review["conflict_id"].is_unique
    assert review["review_label"].notna().all()
    assert set(review["review_label"].unique()).issubset({-1, 0, 1})

    # Ensure reviewed messages match the original dataset.
    original_messages = set(df[NORMALIZED_COLUMN].dropna())
    reviewed_messages = set(review[NORMALIZED_COLUMN].dropna())

    missing = reviewed_messages - original_messages
    assert not missing, f"Unmatched reviewed messages: {len(missing)}"

    # Map adjudicated labels onto every occurrence.
    label_map = review.set_index("normalized")["review_label"]
    notes_map = review.set_index("normalized")["review_notes"]

    df["original_smishing_label"] = df["smishing label"]

    df["review_label"] = df[NORMALIZED_COLUMN].map(label_map)
    df["review_notes"] = df[NORMALIZED_COLUMN].map(notes_map)

    reviewed = df[df["review_label"].notna()].copy()

    # Unresolved groups must be quarantined.
    quarantine = reviewed[reviewed["review_label"] == -1].copy()

    resolved = reviewed[reviewed["review_label"].isin([0, 1])].copy()

    resolved["smishing_label_reviewed"] = (
        resolved["review_label"].astype("int64")
    )

    # Preserve all original records and labels.
    unresolved = df[df["review_label"].isna()].copy()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    resolved.to_csv(
        OUTPUT_DIR / "smishing_conflicts_resolved.csv",
        index=False,
    )

    quarantine.to_csv(
        OUTPUT_DIR / "smishing_conflicts_quarantined.csv",
        index=False,
    )

    unresolved.to_csv(
        OUTPUT_DIR / "smishing_non_conflicting.csv",
        index=False,
    )

    print("===== CONFLICT RESOLUTION SUMMARY =====")
    print("Original records:", len(df))
    print("Reviewed conflict groups:", len(review))
    print("Resolved groups:", review["review_label"].isin([0, 1]).sum())
    print("Unresolved groups:", (review["review_label"] == -1).sum())
    print("Resolved records:", len(resolved))
    print("Quarantined records:", len(quarantine))
    print("Non-conflicting records:", len(unresolved))

    print("\nOriginal smishing labels:")
    print(df["smishing label"].value_counts(dropna=False))

    print("\nReviewed labels:")
    print(resolved["smishing_label_reviewed"].value_counts())

    print("\nOutputs saved to:", OUTPUT_DIR)


if __name__ == "__main__":
    main()
