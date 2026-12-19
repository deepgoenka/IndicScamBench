"""Audit the ScamShield-internal sub-sources that have not yet had their
own duplicate/label/quality check: Indian Telecom SMS, Kaggle Hindi
Merged, Indian Cyber Scam Hinglish, Synthetic Tier C, Benchmark Ground
Truth. These are source_dataset tags inside the ScamShield HF dataset,
not separate downloadable files.

Checks performed, per tag:
  1. Within-tag duplicate messages and is_scam label consistency.
  2. Label (is_scam) and language distribution.
  3. Missing text / invalid label values.

Across all tags:
  4. Cross-tag duplicates (same message tagged under 2+ source_dataset
     values) -- a sign of ScamShield's own internal tagging confusion.
  5. Cross-split duplicate records (from the existing
     reports/scamshield_cross_split_duplicates.csv), broken down by
     source_dataset tag.

Nothing here resolves a conflict automatically -- any label conflicts
found are exported for manual review, same workflow as every other
conflict in this project.
"""

import re
import unicodedata
from pathlib import Path

import pandas as pd
from datasets import load_dataset

HF_DATASET = "sidzzz07/scamshield-dataset"

CROSS_SPLIT_DUPES_PATH = Path("reports/scamshield_cross_split_duplicates.csv")

REPORT_PATH = Path("reports/scamshield_subsource_audit.md")

DUPLICATES_CSV_PATH = Path(
    "data/interim/scamshield_subsource_duplicates.csv"
)

CONFLICTS_FOR_REVIEW_PATH = Path(
    "data/interim/scamshield_subsource_conflicts_for_review.csv"
)

TARGET_TAGS = [
    "Indian_Telecom_SMS",
    "Kaggle_Hindi_Merged",
    "ysangam/Indian_Cyber_Scam_Hinglish",
    "Synthetic_Tier_C",
    "Benchmark_Ground_Truth",
]

EXPECTED_COUNTS = {
    "Indian_Telecom_SMS": 2033,
    "Kaggle_Hindi_Merged": 4567,
    "ysangam/Indian_Cyber_Scam_Hinglish": 743,
    "Synthetic_Tier_C": 3720,
    "Benchmark_Ground_Truth": 45,
}

EXPECTED_TOTAL_SCAMSHIELD_RECORDS = 85680


def normalize_text(text) -> str:
    text = unicodedata.normalize("NFKC", str(text))
    text = re.sub(r"\s+", " ", text)
    return text.strip().casefold()


def load_full_scamshield() -> pd.DataFrame:
    frames = []

    for split in ["train", "validation", "test"]:
        dataset = load_dataset(HF_DATASET, split=split)
        df = dataset.to_pandas()
        df["split"] = split
        frames.append(df)

    full = pd.concat(frames, ignore_index=True)
    full["normalized"] = full["text"].map(normalize_text)

    return full


def audit_within_tag_duplicates(full: pd.DataFrame, tag: str):
    subset = full[full["source_dataset"] == tag]

    duplicate_rows = []

    for normalized, group in subset.groupby("normalized", dropna=False):
        if len(group) <= 1:
            continue

        labels = sorted({
            int(v) for v in group["is_scam"].dropna().unique()
        })

        duplicate_rows.append({
            "source_dataset": tag,
            "normalized": normalized,
            "message": group["text"].iloc[0],
            "occurrence_count": len(group),
            "ids": "|".join(group["id"].tolist()),
            "labels": "|".join(str(v) for v in labels),
            "label_conflict": len(labels) > 1,
        })

    return subset, duplicate_rows


def audit_cross_tag_duplicates(full: pd.DataFrame) -> pd.DataFrame:
    grouped = (
        full.groupby("normalized", dropna=False)["source_dataset"]
        .agg(lambda values: tuple(sorted(set(values))))
    )

    cross_tag = grouped[grouped.map(len) > 1].reset_index()
    cross_tag.columns = ["normalized", "tags"]

    return cross_tag


def main():
    full = load_full_scamshield()

    assert len(full) == EXPECTED_TOTAL_SCAMSHIELD_RECORDS, (
        f"Expected {EXPECTED_TOTAL_SCAMSHIELD_RECORDS} ScamShield "
        f"records, got {len(full)}"
    )

    tag_counts = full["source_dataset"].value_counts()

    for tag, expected in EXPECTED_COUNTS.items():
        actual = int(tag_counts.get(tag, 0))
        assert actual == expected, (
            f"{tag}: expected {expected} records, got {actual}"
        )

    report_lines = [
        "# ScamShield Internal Sub-Source Audit",
        "",
        f"Generated from `{HF_DATASET}` (train + validation + test, "
        f"{len(full)} total records).",
        "",
    ]

    all_duplicate_rows = []

    for tag in TARGET_TAGS:
        subset, duplicate_rows = audit_within_tag_duplicates(full, tag)
        all_duplicate_rows.extend(duplicate_rows)

        label_dist = subset["is_scam"].value_counts(dropna=False).to_dict()
        lang_dist = subset["language"].value_counts(dropna=False).to_dict()
        missing_text = int(subset["text"].isna().sum())
        invalid_labels = int((~subset["is_scam"].isin([0, 1])).sum())

        conflict_rows = [r for r in duplicate_rows if r["label_conflict"]]

        report_lines += [
            f"## {tag}",
            "",
            f"- Total records: {len(subset)}",
            f"- Unique normalized messages: {subset['normalized'].nunique()}",
            f"- Duplicate groups (within tag): {len(duplicate_rows)}",
            f"- Duplicate groups with label conflict: {len(conflict_rows)}",
            f"- Missing text: {missing_text}",
            f"- Invalid is_scam values: {invalid_labels}",
            f"- Label distribution: {label_dist}",
            f"- Language distribution: {lang_dist}",
            "",
        ]

    cross_tag = audit_cross_tag_duplicates(full)
    cross_tag_involving_targets = cross_tag[
        cross_tag["tags"].map(lambda tags: any(t in TARGET_TAGS for t in tags))
    ]

    report_lines += [
        "## Cross-tag duplicates",
        "",
        "Same normalized message tagged under 2+ different "
        "`source_dataset` values within ScamShield.",
        "",
        f"- Total cross-tag duplicate groups (all 7 tags): {len(cross_tag)}",
        f"- ...involving at least one of the 5 target sub-sources: "
        f"{len(cross_tag_involving_targets)}",
        "",
    ]

    for _, row in cross_tag_involving_targets.head(20).iterrows():
        report_lines.append(
            f"- Tags: {row['tags']} | Message: {row['normalized'][:150]!r}"
        )

    report_lines.append("")

    cross_split = pd.read_csv(CROSS_SPLIT_DUPES_PATH, low_memory=False)
    id_to_tag = full.set_index("id")["source_dataset"]
    cross_split["source_dataset"] = cross_split["id"].map(id_to_tag)
    by_tag = cross_split["source_dataset"].value_counts()

    report_lines += [
        "## Cross-split duplicate records by source_dataset tag",
        "",
        "How many records involved in the already-known 27 cross-split "
        "duplicate groups (`reports/scamshield_cross_split_duplicates.csv`) "
        "belong to each tag.",
        "",
    ]

    for tag, count in by_tag.items():
        report_lines.append(f"- {tag}: {count} records")

    report_lines.append("")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(report_lines), encoding="utf-8")

    duplicate_columns = [
        "source_dataset", "normalized", "message", "occurrence_count",
        "ids", "labels", "label_conflict",
    ]
    duplicates_df = pd.DataFrame(all_duplicate_rows, columns=duplicate_columns)
    DUPLICATES_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    duplicates_df.to_csv(DUPLICATES_CSV_PATH, index=False)

    if len(duplicates_df) > 0:
        conflicts_df = duplicates_df[duplicates_df["label_conflict"]].copy()
    else:
        conflicts_df = duplicates_df

    if len(conflicts_df) > 0:
        conflicts_df.insert(
            0,
            "conflict_id",
            [f"SSS_{i:05d}" for i in range(1, len(conflicts_df) + 1)],
        )
        conflicts_df["review_label"] = ""
        conflicts_df["review_notes"] = ""
        conflicts_df.to_csv(CONFLICTS_FOR_REVIEW_PATH, index=False)

    print("===== SCAMSHIELD SUB-SOURCE AUDIT SUMMARY =====")
    print("Total ScamShield records:", len(full))

    for tag in TARGET_TAGS:
        print(f"\n--- {tag} ---")
        print("Records:", int(tag_counts.get(tag, 0)))

    print("\nWithin-tag duplicate groups (5 target tags):", len(all_duplicate_rows))
    print(
        "Within-tag duplicate groups with label conflict:",
        int(duplicates_df["label_conflict"].sum()) if len(duplicates_df) else 0,
    )
    print("Cross-tag duplicate groups (all 7 tags):", len(cross_tag))
    print(
        "Cross-tag duplicate groups involving a target sub-source:",
        len(cross_tag_involving_targets),
    )

    print("\nReport:", REPORT_PATH)
    print("Duplicate groups CSV:", DUPLICATES_CSV_PATH)

    if len(conflicts_df) > 0:
        print("Conflicts for review:", CONFLICTS_FOR_REVIEW_PATH)
    else:
        print("No label conflicts found within any of the 5 target tags.")


if __name__ == "__main__":
    main()
