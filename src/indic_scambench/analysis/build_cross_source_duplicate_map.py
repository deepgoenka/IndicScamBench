
import re
import unicodedata
from pathlib import Path

import pandas as pd
from datasets import load_dataset

UCI_PATH = Path("data/raw/external/uci_sms_spam/SMSSpamCollection")

SMISHING_NON_CONFLICTING_PATH = Path(
    "data/processed/smishing/smishing_non_conflicting.csv"
)
SMISHING_RESOLVED_PATH = Path(
    "data/processed/smishing/smishing_conflicts_resolved.csv"
)
SMISHING_QUARANTINED_PATH = Path(
    "data/processed/smishing/smishing_conflicts_quarantined.csv"
)

HF_DATASET = "sidzzz07/scamshield-dataset"

MAP_OUTPUT_PATH = Path("data/interim/cross_source_duplicate_map.csv")

CONFLICTS_OUTPUT_PATH = Path(
    "data/interim/cross_source_label_conflicts_for_review.csv"
)

EXPECTED_UCI_ROWS = 5574
EXPECTED_SMISHING_ROWS = 84863
EXPECTED_SCAMSHIELD_ROWS = 85680


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", str(text))
    text = re.sub(r"\s+", " ", text)
    return text.strip().casefold()


def load_uci_rows():
    rows = []

    with open(UCI_PATH, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            label, text = line.rstrip("\n").split("\t", 1)

            rows.append({
                "origin": "uci",
                "text": text,
                "normalized": normalize_text(text),
                "label": 0 if label == "ham" else 1,
                "source_tag": None,
                "row_ref": f"uci_row_{line_number}",
                "split": None,
                "language": None,
            })

    assert len(rows) == EXPECTED_UCI_ROWS, (
        f"Expected {EXPECTED_UCI_ROWS} UCI rows, got {len(rows)}"
    )

    return rows


def load_smishing_rows():
    # Reuse the already-reviewed labels instead of the raw, unreviewed
    # "smishing label" column: non-conflicting rows keep their original
    # label (already known consistent per group), resolved rows use the
    # manually-adjudicated smishing_label_reviewed, and quarantined rows
    # are carried with label=None so they can never silently resolve a
    # cross-source conflict (per data_quality_policy.yaml: no majority
    # voting, quarantine stays quarantined).
    non_conflicting = pd.read_csv(SMISHING_NON_CONFLICTING_PATH, low_memory=False)
    resolved = pd.read_csv(SMISHING_RESOLVED_PATH, low_memory=False)
    quarantined = pd.read_csv(SMISHING_QUARANTINED_PATH, low_memory=False)

    total = len(non_conflicting) + len(resolved) + len(quarantined)
    assert total == EXPECTED_SMISHING_ROWS, (
        f"Expected {EXPECTED_SMISHING_ROWS} raw Smishing rows, got {total}"
    )

    rows = []

    def add_rows(df, label_column):
        for message, label, source_row_number in zip(
            df["message"], df[label_column], df["source_row_number"]
        ):
            text = "" if pd.isna(message) else str(message)

            rows.append({
                "origin": "smishing_raw",
                "text": text,
                "normalized": normalize_text(text),
                "label": label,
                "source_tag": None,
                "row_ref": f"smishing_row_{int(source_row_number)}",
                "split": None,
                "language": None,
            })

    add_rows(non_conflicting, "smishing label")
    add_rows(resolved, "smishing_label_reviewed")

    for message, source_row_number in zip(
        quarantined["message"], quarantined["source_row_number"]
    ):
        text = "" if pd.isna(message) else str(message)

        rows.append({
            "origin": "smishing_raw",
            "text": text,
            "normalized": normalize_text(text),
            "label": None,
            "source_tag": None,
            "row_ref": f"smishing_row_{int(source_row_number)}",
            "split": None,
            "language": None,
        })

    return rows


def load_scamshield_rows():
    rows = []

    for split in ["train", "validation", "test"]:
        dataset = load_dataset(HF_DATASET, split=split)

        for record in dataset:
            rows.append({
                "origin": "scamshield",
                "text": record["text"],
                "normalized": normalize_text(record["text"]),
                "label": record["is_scam"],
                "source_tag": record["source_dataset"],
                "row_ref": record["id"],
                "split": split,
                "language": record["language"],
            })

    assert len(rows) == EXPECTED_SCAMSHIELD_ROWS, (
        f"Expected {EXPECTED_SCAMSHIELD_ROWS} ScamShield rows, got {len(rows)}"
    )

    return rows


def join_distinct(values) -> str:
    cleaned = sorted({str(v) for v in values if pd.notna(v)})
    return "|".join(cleaned)


def build_group_row(normalized: str, group: pd.DataFrame) -> dict:
    origins_present = sorted(set(group["origin"]))

    uci = group[group["origin"] == "uci"]
    smishing = group[group["origin"] == "smishing_raw"]
    scamshield = group[group["origin"] == "scamshield"]

    # UCI's label is spam/ham, a different concept from scam/benign
    # (see configs/data_quality_policy.yaml: spam_is_not_equivalent_to_smishing).
    # Only smishing_raw and scamshield carry an actual scam/benign label,
    # so label_conflict must be computed from those two alone.
    scam_axis_labels = sorted({
        int(v)
        for v in pd.concat([smishing["label"], scamshield["label"]]).dropna()
    })

    # Representative message: prefer our own raw Smishing text, then
    # ScamShield, then UCI, so the canonical text favors our primary source.
    if len(smishing) > 0:
        message = smishing["text"].iloc[0]
    elif len(scamshield) > 0:
        message = scamshield["text"].iloc[0]
    else:
        message = uci["text"].iloc[0]

    return {
        "normalized": normalized,
        "message": message,
        "occurrence_count_total": len(group),
        "origins": "|".join(origins_present),
        "uci_occurrence_count": len(uci),
        "uci_spam_labels": join_distinct(uci["label"]),
        "smishing_occurrence_count": len(smishing),
        "smishing_labels": join_distinct(smishing["label"]),
        "smishing_source_row_numbers": "|".join(smishing["row_ref"].tolist()),
        "scamshield_occurrence_count": len(scamshield),
        "scamshield_labels": join_distinct(scamshield["label"]),
        "scamshield_source_tags": join_distinct(scamshield["source_tag"]),
        "scamshield_ids": "|".join(scamshield["row_ref"].tolist()),
        "scamshield_splits": join_distinct(scamshield["split"]),
        "scamshield_languages": join_distinct(scamshield["language"]),
        "scam_axis_labels": "|".join(str(v) for v in scam_axis_labels),
        "label_conflict": len(scam_axis_labels) > 1,
    }


def main():
    rows = (
        load_uci_rows()
        + load_smishing_rows()
        + load_scamshield_rows()
    )

    combined = pd.DataFrame(rows)

    total_input_rows = (
        EXPECTED_UCI_ROWS + EXPECTED_SMISHING_ROWS + EXPECTED_SCAMSHIELD_ROWS
    )
    assert len(combined) == total_input_rows

    output_rows = [
        build_group_row(normalized, group)
        for normalized, group in combined.groupby(
            "normalized", dropna=False, sort=False
        )
    ]

    duplicate_map = pd.DataFrame(output_rows)

    # ----- Validation -----
    assert duplicate_map["normalized"].is_unique

    assert duplicate_map["uci_occurrence_count"].sum() == EXPECTED_UCI_ROWS
    assert (
        duplicate_map["smishing_occurrence_count"].sum()
        == EXPECTED_SMISHING_ROWS
    )
    assert (
        duplicate_map["scamshield_occurrence_count"].sum()
        == EXPECTED_SCAMSHIELD_ROWS
    )
    assert (
        duplicate_map["occurrence_count_total"].sum() == total_input_rows
    )

    MAP_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    duplicate_map.to_csv(MAP_OUTPUT_PATH, index=False)

    conflicts = duplicate_map[duplicate_map["label_conflict"]].copy()
    conflicts.insert(
        0,
        "conflict_id",
        [f"CSX_{i:06d}" for i in range(1, len(conflicts) + 1)],
    )
    conflicts["review_label"] = ""
    conflicts["review_notes"] = ""

    conflicts.to_csv(CONFLICTS_OUTPUT_PATH, index=False)

    print("===== CROSS-SOURCE DUPLICATE MAP SUMMARY =====")
    print("Total input rows (UCI + Smishing raw + ScamShield):",
          total_input_rows)
    print("Unique normalized messages across all sources:", len(duplicate_map))
    print("Messages appearing in 2+ origins:",
          (duplicate_map["origins"].str.contains(r"\|")).sum())
    print("Messages in all 3 origins:",
          (duplicate_map["origins"] == "scamshield|smishing_raw|uci").sum())
    print("Label conflict groups:", len(conflicts))
    print("\nMap output:", MAP_OUTPUT_PATH)
    print("Conflict review export:", CONFLICTS_OUTPUT_PATH)


if __name__ == "__main__":
    main()
