"""Build the local Hugging Face release staging files (plan step 12).

Converts data/processed/canonical/indic_scambench_core_splits.csv into the
public-facing release format agreed with the project owner on 2026-12-19:

  - Three separate Parquet files (train/validation/test), per Hugging Face
    convention - the split is encoded by which file a row is in, not by a
    column inside it.
  - Public per-row schema (6 columns): id, text, label, language,
    is_synthetic, annotation_tier. All provenance/debug columns
    (normalized_text, origin_sources, scamshield_source_tags, scamshield_ids,
    smishing_source_row_numbers, scamshield_splits, occurrence_count_total,
    annotation_status, redistribution_status, quarantine_reason) are
    deliberately excluded from the public files - they remain available in
    the internal data/processed/canonical/ files for provenance/audit.

This is a LOCAL staging step only. It does not upload anything to the
Hugging Face Hub - that is a separate, later action requiring the project
owner's explicit go-ahead and HF credentials.
"""

from pathlib import Path

import pandas as pd

INPUT_PATH = Path("data/processed/canonical/indic_scambench_core_splits.csv")
OUTPUT_DIR = Path("data/processed/huggingface_release")

PUBLIC_COLUMNS = [
    "id",
    "text",
    "label",
    "language",
    "is_synthetic",
    "annotation_tier",
]

EXPECTED_SPLIT_COUNTS = {
    "train": 67388,
    "validation": 8424,
    "test": 8424,
}


def main():
    df = pd.read_csv(INPUT_PATH, low_memory=False)

    assert len(df) == sum(EXPECTED_SPLIT_COUNTS.values()), (
        f"Expected {sum(EXPECTED_SPLIT_COUNTS.values())} total rows, got {len(df)}"
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for split_name, expected_count in EXPECTED_SPLIT_COUNTS.items():
        subset = df.loc[df["split"] == split_name, PUBLIC_COLUMNS].reset_index(drop=True)

        assert len(subset) == expected_count, (
            f"{split_name}: expected {expected_count} rows, got {len(subset)}"
        )
        assert subset["label"].isin([0, 1]).all(), (
            f"{split_name}: label must be 0/1 only"
        )
        assert not subset["text"].isna().any(), f"{split_name}: text must not be null"
        assert subset["id"].is_unique, f"{split_name}: id must be unique"

        output_path = OUTPUT_DIR / f"{split_name}.parquet"
        subset.to_parquet(output_path, index=False)
        print(f"Wrote {output_path} ({len(subset)} rows)")

    print()
    print("Public schema:", PUBLIC_COLUMNS)


if __name__ == "__main__":
    main()
