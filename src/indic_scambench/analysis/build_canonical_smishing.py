from pathlib import Path

import pandas as pd

INPUT_PATH = Path(
    "data/processed/smishing/smishing_non_conflicting.csv"
)

OUTPUT_PATH = Path(
    "data/processed/smishing/smishing_canonical.csv"
)

EXPECTED_INPUT_RECORDS = 84692
EXPECTED_CANONICAL_RECORDS = 74022


def join_distinct(values) -> str:
    return " | ".join(sorted(set(str(v) for v in values.dropna())))


def build_group(normalized: str, group: pd.DataFrame) -> dict:
    group = group.sort_values("source_row_number")

    smishing_labels = group["smishing label"].dropna().unique()
    assert len(smishing_labels) == 1, (
        f"Unexpected smishing label conflict for normalized="
        f"{normalized!r}: {smishing_labels}"
    )

    canonical_row = group.iloc[0]
    spam_label_values = join_distinct(group["spam label"])

    return {
        "normalized": normalized,
        "message": canonical_row["message"],
        "smishing_label": int(smishing_labels[0]),
        "spam_label_values": spam_label_values,
        "spam_label_conflict": group["spam label"].astype(str).nunique(
            dropna=False
        ) > 1,
        "occurrence_count": len(group),
        "source_row_numbers": "|".join(
            str(n) for n in group["source_row_number"].tolist()
        ),
        "source_dataset": "smishing_dataset",
        "annotation_status": "non_conflicting",
    }


def main():
    df = pd.read_csv(INPUT_PATH, low_memory=False)

    assert len(df) == EXPECTED_INPUT_RECORDS, (
        f"Expected {EXPECTED_INPUT_RECORDS} input records, got {len(df)}"
    )
    assert df["source_row_number"].is_unique

    rows = [
        build_group(normalized, group)
        for normalized, group in df.groupby(
            "normalized", dropna=False, sort=False
        )
    ]
    canonical = pd.DataFrame(rows)

    # ----- Validation -----
    assert len(canonical) == EXPECTED_CANONICAL_RECORDS, (
        f"Expected {EXPECTED_CANONICAL_RECORDS} canonical records, "
        f"got {len(canonical)}"
    )
    assert canonical["normalized"].is_unique

    total_occurrences = canonical["occurrence_count"].sum()
    assert total_occurrences == EXPECTED_INPUT_RECORDS, (
        f"occurrence_count does not sum to {EXPECTED_INPUT_RECORDS}: "
        f"got {total_occurrences}"
    )

    all_source_rows = set()
    for row_numbers in canonical["source_row_numbers"]:
        all_source_rows.update(row_numbers.split("|"))
    assert len(all_source_rows) == EXPECTED_INPUT_RECORDS, (
        "source_row_numbers do not cover all input rows exactly once"
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    canonical.to_csv(OUTPUT_PATH, index=False)

    print("===== CANONICAL SMISHING BUILD SUMMARY =====")
    print("Input non-conflicting records:", len(df))
    print("Canonical records:", len(canonical))
    print("Duplicate groups (occurrence_count > 1):",
          (canonical["occurrence_count"] > 1).sum())
    print("Groups with spam_label conflict:",
          canonical["spam_label_conflict"].sum())
    print("\nCanonical smishing_label distribution:")
    print(canonical["smishing_label"].value_counts())
    print("\nOutput:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
