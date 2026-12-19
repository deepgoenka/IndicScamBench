"""Build the first canonical IndicScamBench dataset (plan step 10).

Source of truth: data/processed/cross_source/cross_source_canonical_labels.csv
(85,651 unique normalized messages across UCI + Smishing Dataset + ScamShield,
each with one resolved canonical_scam_label).

This script does not decide new scam/benign labels. It only:
  - splits records into a "core" canonical set (label in {0, 1}) and a
    "quarantine" set (ambiguous label, or invalid/empty text),
  - attaches language, synthetic-flag, annotation-tier, and a per-record
    redistribution_status derived from the sources it appears in, per the
    project owner's 2026-12-19 licensing decision
    (reports/licensing_verification.md), and
  - assigns stable IDs.
"""

from pathlib import Path

import pandas as pd

INPUT_PATH = Path("data/processed/cross_source/cross_source_canonical_labels.csv")

OUTPUT_DIR = Path("data/processed/canonical")
CANONICAL_OUTPUT_PATH = OUTPUT_DIR / "indic_scambench_canonical.csv"
QUARANTINE_OUTPUT_PATH = OUTPUT_DIR / "indic_scambench_quarantine.csv"

EXPECTED_TOTAL_ROWS = 85651

OUTPUT_COLUMNS = [
    "id",
    "text",
    "normalized_text",
    "label",
    "language",
    "is_synthetic",
    "annotation_tier",
    "annotation_status",
    "origin_sources",
    "scamshield_source_tags",
    "occurrence_count_total",
    "smishing_source_row_numbers",
    "scamshield_ids",
    "scamshield_splits",
    "redistribution_status",
    "quarantine_reason",
]


def compute_redistribution_status(origins: str, scamshield_tags) -> str:
    origin_set = set(str(origins).split("|")) if pd.notna(origins) else set()
    tag_set = set(str(scamshield_tags).split("|")) if pd.notna(scamshield_tags) else set()

    if "uci" in origin_set or "UCI_SMS_Spam" in tag_set:
        return "cleared_cc_by_4_0"

    if tag_set and tag_set.issubset({"Synthetic_Tier_C"}):
        return "assumed_lower_risk_synthetic"

    return "assumed_unverified"


def compute_annotation_tier(label_source: str) -> str:
    return "A" if label_source == "manually_reviewed" else "B"


def main():
    df = pd.read_csv(INPUT_PATH, low_memory=False)

    assert len(df) == EXPECTED_TOTAL_ROWS, (
        f"Expected {EXPECTED_TOTAL_ROWS} rows in {INPUT_PATH}, got {len(df)}"
    )

    df["language"] = df["scamshield_languages"].fillna("Unknown")
    df["is_synthetic"] = df["scamshield_source_tags"].fillna("").apply(
        lambda tags: "Synthetic_Tier_C" in tags.split("|")
    )
    df["annotation_tier"] = df["canonical_label_source"].map(compute_annotation_tier)
    df["redistribution_status"] = df.apply(
        lambda row: compute_redistribution_status(
            row["origins"], row["scamshield_source_tags"]
        ),
        axis=1,
    )

    # A record with no actual text (after normalization) is not a usable
    # scam-detection example regardless of its label. Found 2026-12-19:
    # one ScamShield Indian_Telecom_SMS record (id real_006530) has an
    # empty message string. Neither the 2026-12-16 sub-source audit nor the
    # cross-source pipeline caught this, since both only checked for
    # NaN/None text, not empty-after-strip text. Route it to quarantine
    # with an explicit reason rather than silently dropping it.
    text_is_empty = df["message"].fillna("").astype(str).str.strip() == ""

    df["quarantine_reason"] = None
    df.loc[df["canonical_scam_label"] == -1, "quarantine_reason"] = (
        "manually_reviewed_ambiguous"
    )
    df.loc[text_is_empty, "quarantine_reason"] = "empty_text"

    is_quarantined = (df["canonical_scam_label"] == -1) | text_is_empty

    df = df.rename(columns={
        "message": "text",
        "normalized": "normalized_text",
        "canonical_scam_label": "label",
        "canonical_label_source": "annotation_status",
        "origins": "origin_sources",
    })

    quarantine_df = df[is_quarantined].copy()
    canonical_df = df[~is_quarantined].copy()

    assert canonical_df["label"].isin([0, 1]).all(), (
        "Non-quarantined rows must have a resolved 0/1 label"
    )
    assert not (
        canonical_df["text"].fillna("").astype(str).str.strip() == ""
    ).any(), "Canonical set must not contain empty-text records"

    canonical_df = canonical_df.reset_index(drop=True)
    quarantine_df = quarantine_df.reset_index(drop=True)

    canonical_df["id"] = [f"ISC_{i:06d}" for i in range(1, len(canonical_df) + 1)]
    quarantine_df["id"] = [
        f"ISC_Q_{i:06d}" for i in range(1, len(quarantine_df) + 1)
    ]

    canonical_df["label"] = canonical_df["label"].astype(int)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    canonical_df[OUTPUT_COLUMNS].to_csv(CANONICAL_OUTPUT_PATH, index=False)
    quarantine_df[OUTPUT_COLUMNS].to_csv(QUARANTINE_OUTPUT_PATH, index=False)

    assert len(canonical_df) + len(quarantine_df) == EXPECTED_TOTAL_ROWS, (
        "Canonical + quarantine row counts must equal the input total"
    )

    print(f"Input rows: {len(df)}")
    print(f"Canonical rows (label 0/1): {len(canonical_df)}")
    print(f"  label distribution: {canonical_df['label'].value_counts().to_dict()}")
    print(f"  redistribution_status: {canonical_df['redistribution_status'].value_counts().to_dict()}")
    print(f"  is_synthetic: {canonical_df['is_synthetic'].value_counts().to_dict()}")
    print(f"  language: {canonical_df['language'].value_counts().to_dict()}")
    print(f"  annotation_tier: {canonical_df['annotation_tier'].value_counts().to_dict()}")
    print(f"Quarantine rows: {len(quarantine_df)}")
    print(f"  quarantine_reason: {quarantine_df['quarantine_reason'].value_counts().to_dict()}")
    print(f"Wrote {CANONICAL_OUTPUT_PATH}")
    print(f"Wrote {QUARANTINE_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
