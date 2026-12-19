"""Merge the manually-reviewed cross-source label conflicts back into the
full cross-source duplicate map, producing one canonical scam/benign label
per unique message across UCI, raw Smishing, and ScamShield.

Non-conflicting messages keep their already-consistent scam_axis label.
Conflicting messages (previously exported to
cross_source_label_conflicts_for_review.csv) take the human-reviewed
review_label from cross_source_label_conflicts_reviewed.csv:
  1  -> scam
  0  -> benign
 -1  -> unresolved, stays quarantined (never silently resolved)

Never used to resolve: majority voting, picking a "preferred" source by
default, or inventing a label where none of the scam-axis sources (raw
Smishing, ScamShield) actually provided one.
"""

from pathlib import Path

import pandas as pd

MAP_PATH = Path("data/interim/cross_source_duplicate_map.csv")

FOR_REVIEW_PATH = Path(
    "data/interim/cross_source_label_conflicts_for_review.csv"
)

REVIEWED_PATH = Path(
    "data/interim/cross_source_label_conflicts_reviewed.csv"
)

OUTPUT_PATH = Path(
    "data/processed/cross_source/cross_source_canonical_labels.csv"
)

VALID_REVIEW_LABELS = {-1, 0, 1}


def load_and_validate_reviewed():
    for_review = pd.read_csv(FOR_REVIEW_PATH, low_memory=False)
    reviewed = pd.read_csv(REVIEWED_PATH, low_memory=False)

    assert len(for_review) == len(reviewed), (
        f"Row count changed: for-review had {len(for_review)}, "
        f"reviewed has {len(reviewed)}"
    )

    key_columns = ["conflict_id", "normalized", "message"]
    before = for_review[key_columns].reset_index(drop=True)
    after = reviewed[key_columns].reset_index(drop=True)

    assert before.equals(after), (
        "conflict_id/normalized/message columns were altered between "
        "the original export and the reviewed file"
    )

    assert reviewed["review_label"].notna().all(), (
        "Some rows still have no review_label"
    )

    review_labels = set(reviewed["review_label"].unique())
    assert review_labels.issubset(VALID_REVIEW_LABELS), (
        f"Unexpected review_label values: "
        f"{review_labels - VALID_REVIEW_LABELS}"
    )

    assert reviewed["normalized"].is_unique

    return reviewed


def parse_scam_axis(raw) -> set:
    if pd.isna(raw) or raw == "":
        return set()

    return {int(v) for v in str(raw).split("|")}


def main():
    reviewed = load_and_validate_reviewed()
    duplicate_map = pd.read_csv(MAP_PATH, low_memory=False)

    review_label_by_normalized = reviewed.set_index("normalized")[
        "review_label"
    ]

    canonical_labels = []
    label_sources = []

    for _, row in duplicate_map.iterrows():
        if row["label_conflict"]:
            label = review_label_by_normalized.loc[row["normalized"]]
            source = "manually_reviewed"
        else:
            scam_axis = parse_scam_axis(row["scam_axis_labels"])

            assert len(scam_axis) == 1, (
                f"Non-conflicting row has {len(scam_axis)} scam-axis "
                f"labels (expected exactly 1): normalized="
                f"{row['normalized']!r}"
            )

            label = next(iter(scam_axis))
            source = "consistent_across_sources"

        canonical_labels.append(label)
        label_sources.append(source)

    duplicate_map["canonical_scam_label"] = canonical_labels
    duplicate_map["canonical_label_source"] = label_sources

    # ----- Validation -----
    assert len(duplicate_map) == 85651

    manually_reviewed = duplicate_map[
        duplicate_map["canonical_label_source"] == "manually_reviewed"
    ]
    assert len(manually_reviewed) == len(reviewed)

    reviewed_label_counts = reviewed["review_label"].value_counts()
    merged_label_counts = manually_reviewed["canonical_scam_label"].value_counts()
    assert reviewed_label_counts.equals(
        merged_label_counts.reindex(reviewed_label_counts.index)
    ), "Merged review labels don't match the reviewed file's counts"

    assert duplicate_map["canonical_scam_label"].isin(
        [-1, 0, 1]
    ).all()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    duplicate_map.to_csv(OUTPUT_PATH, index=False)

    print("===== CROSS-SOURCE CANONICAL LABEL SUMMARY =====")
    print("Total unique messages:", len(duplicate_map))
    print("\nBy label source:")
    print(duplicate_map["canonical_label_source"].value_counts())
    print("\nFinal canonical_scam_label distribution:")
    print(duplicate_map["canonical_scam_label"].value_counts())
    print("\n(-1 = quarantined/unresolved, must stay excluded from training)")
    print("\nOutput:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
