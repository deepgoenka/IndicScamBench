"""Build the first leakage-controlled benchmark split (plan step 11).

Source: data/processed/canonical/indic_scambench_canonical.csv (84,236 rows,
one row per unique normalized message - deduplication already happened
during the canonical build, so splitting this file row-wise cannot
reintroduce exact-duplicate leakage across splits, unlike ScamShield's
original splits which had 27 such leakage groups).

Stratified 80/10/10 train/validation/test split, stratified on
(language, label) jointly - per docs/PROJECT_PLAN.md Sec 7.2, "stratified
where feasible by: scam label, language, source dataset, annotation
quality." Source dataset and annotation tier are reported post-hoc instead
of hard-stratified on, since combining all four dimensions would create
strata too small to reliably split (e.g. "Unknown" language has only 49
rows total, all label 0).

ScamShield's own original train/validation/test split membership is
preserved as-is in the scamshield_splits column (Configuration A per
Sec 7.3) - this script only adds the new leakage-controlled split
(Configuration B) as a separate `split` column, it does not touch
scamshield_splits.
"""

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

INPUT_PATH = Path("data/processed/canonical/indic_scambench_canonical.csv")
OUTPUT_PATH = Path("data/processed/canonical/indic_scambench_core_splits.csv")
REPORT_PATH = Path("reports/leakage_controlled_split_design.md")

def crosstab_to_markdown(crosstab: pd.DataFrame) -> str:
    header = "| | " + " | ".join(str(c) for c in crosstab.columns) + " |"
    separator = "|---|" + "|".join("---:" for _ in crosstab.columns) + "|"
    rows = [
        f"| {idx} | " + " | ".join(f"{v}" for v in row) + " |"
        for idx, row in crosstab.iterrows()
    ]
    return "\n".join([header, separator, *rows])


RANDOM_SEED = 42
TRAIN_FRACTION = 0.8
VAL_FRACTION = 0.1
TEST_FRACTION = 0.1

EXPECTED_ROWS = 84236


def main():
    df = pd.read_csv(INPUT_PATH, low_memory=False)

    assert len(df) == EXPECTED_ROWS, (
        f"Expected {EXPECTED_ROWS} rows in {INPUT_PATH}, got {len(df)}"
    )
    assert df["normalized_text"].is_unique, (
        "Canonical input must have one row per unique normalized message; "
        "if this fails, splitting would risk duplicate-message leakage."
    )

    strata = df["language"].astype(str) + "__" + df["label"].astype(str)

    train_val_idx, test_idx = train_test_split(
        df.index,
        test_size=TEST_FRACTION,
        stratify=strata,
        random_state=RANDOM_SEED,
    )

    train_val_strata = strata.loc[train_val_idx]
    relative_val_fraction = VAL_FRACTION / (TRAIN_FRACTION + VAL_FRACTION)

    train_idx, val_idx = train_test_split(
        train_val_idx,
        test_size=relative_val_fraction,
        stratify=train_val_strata,
        random_state=RANDOM_SEED,
    )

    df["split"] = None
    df.loc[train_idx, "split"] = "train"
    df.loc[val_idx, "split"] = "validation"
    df.loc[test_idx, "split"] = "test"

    assert df["split"].isna().sum() == 0, "Every row must be assigned to a split"
    assert len(train_idx) + len(val_idx) + len(test_idx) == EXPECTED_ROWS

    # Exact-duplicate leakage is structurally impossible here (each row is
    # already a unique normalized message), but assert it explicitly so this
    # invariant is never silently broken by a future change to this script.
    assert df["normalized_text"].is_unique

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    split_counts = df["split"].value_counts()
    split_pct = (split_counts / len(df) * 100).round(2)

    def pct_crosstab(column: str) -> pd.DataFrame:
        return (pd.crosstab(df["split"], df[column], normalize="index") * 100).round(2)

    label_by_split = pct_crosstab("label")
    language_by_split = pct_crosstab("language")
    synthetic_by_split = pct_crosstab("is_synthetic")
    tier_by_split = pct_crosstab("annotation_tier")
    redistribution_by_split = pct_crosstab("redistribution_status")

    report_lines = [
        "# Leakage-Controlled Benchmark Split (Configuration B)",
        "",
        f"Built from `{INPUT_PATH}` ({len(df)} unique, deduplicated messages). "
        f"Random seed: {RANDOM_SEED}. Target proportions: "
        f"{int(TRAIN_FRACTION*100)}/{int(VAL_FRACTION*100)}/{int(TEST_FRACTION*100)} "
        "(train/validation/test).",
        "",
        "## Why this is leakage-free",
        "",
        "Every row in the input canonical file is already a unique "
        "normalized message (deduplication happened during the canonical "
        "build, which merged UCI + Smishing Dataset + ScamShield and "
        "resolved all cross-source duplicates to one row each). Splitting "
        "this file row-wise therefore cannot place the same message's "
        "duplicates in more than one split - there are no duplicates left "
        "to split apart. This avoids ScamShield's original-split problem "
        "(27 duplicate groups spanning train/validation/test) without "
        "needing a separate ScamShield-only leakage-controlled split step.",
        "",
        "ScamShield's own original split membership is preserved unchanged "
        "in the `scamshield_splits` column for reproducibility "
        "(Configuration A per docs/PROJECT_PLAN.md Sec 7.3) - this script "
        "only adds the new `split` column (Configuration B), it does not "
        "modify `scamshield_splits`.",
        "",
        "## Split sizes",
        "",
        "| Split | Rows | % |",
        "|---|---:|---:|",
    ]

    for name in ["train", "validation", "test"]:
        report_lines.append(
            f"| {name} | {split_counts[name]} | {split_pct[name]}% |"
        )

    report_lines += [
        "",
        "## Stratification",
        "",
        "Stratified jointly on (language, label) - the two dimensions most "
        "central to the project's core research questions (per-language "
        "performance, overall scam/benign detection). Source dataset and "
        "annotation tier were **not** hard-stratified on, since combining "
        "all four dimensions (label x language x source x tier) would "
        "create strata too small to reliably split (e.g. the 'Unknown' "
        "language group has only 49 rows total, all label 0). Their "
        "post-hoc distributions are reported below to confirm no severe "
        "skew was introduced.",
        "",
        "### Label distribution by split (%)",
        "",
        crosstab_to_markdown(label_by_split),
        "",
        "### Language distribution by split (%)",
        "",
        crosstab_to_markdown(language_by_split),
        "",
        "### Synthetic-data distribution by split (%)",
        "",
        crosstab_to_markdown(synthetic_by_split),
        "",
        "### Annotation tier distribution by split (%)",
        "",
        crosstab_to_markdown(tier_by_split),
        "",
        "### Redistribution-status distribution by split (%)",
        "",
        crosstab_to_markdown(redistribution_by_split),
        "",
        "## Known limitations",
        "",
        "- This is a random stratified split over unique messages, not a "
        "template-held-out or source-held-out split. "
        "docs/PROJECT_PLAN.md Sec 7.2 suggests considering a separate "
        "source-held-out or template-held-out evaluation to measure "
        "generalization beyond familiar message templates - not built "
        "here, left as a documented future addition, not part of this "
        "first benchmark version.",
        "- The 1,415 quarantined records (data/processed/canonical/"
        "indic_scambench_quarantine.csv) are excluded entirely from this "
        "split, per project policy (quarantined/ambiguous records must "
        "never enter supervised training or evaluation).",
    ]

    REPORT_PATH.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print(f"Wrote {OUTPUT_PATH} ({len(df)} rows)")
    print(f"Split sizes: {split_counts.to_dict()}")
    print(f"Wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
