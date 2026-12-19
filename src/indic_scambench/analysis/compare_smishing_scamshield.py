
import re
import unicodedata
from collections import Counter

import pandas as pd
from datasets import load_dataset


ORIGINAL_FILE = (
    "data/raw/external/smishing_dataset/"
    "Combined-Labeled-Dataset.csv"
)

HF_DATASET = "sidzzz07/scamshield-dataset"

SCAMSHIELD_SOURCE_TAG = "Smishing_Dataset"


def normalize_text(text: str) -> str:
    """Normalize text for exact comparison."""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip().casefold()


def load_original():
    """Load the raw Smishing dataset (our independently-sourced copy)."""
    df = pd.read_csv(ORIGINAL_FILE, low_memory=False)

    records = []

    for _, row in df.iterrows():
        message = row["message"]

        if pd.isna(message):
            continue

        records.append({
            "text": message,
            "normalized": normalize_text(str(message)),
            "label": row["smishing label"],
        })

    return records


def load_scamshield():
    """Load Smishing_Dataset-attributed records from all ScamShield splits."""
    records = []

    for split in ["train", "validation", "test"]:
        dataset = load_dataset(
            HF_DATASET,
            split=split,
            streaming=True,
        )

        for row in dataset:
            if row["source_dataset"] != SCAMSHIELD_SOURCE_TAG:
                continue

            records.append({
                "id": row["id"],
                "text": row["text"],
                "normalized": normalize_text(row["text"]),
                "label": row["is_scam"],
                "language": row["language"],
                "split": split,
            })

    return records


def main():
    original = load_original()
    scamshield = load_scamshield()

    # Check whether identical messages appear across multiple ScamShield splits.
    split_map = {}

    for row in scamshield:
        split_map.setdefault(row["normalized"], set()).add(row["split"])

    cross_split_duplicates = {
        text: splits
        for text, splits in split_map.items()
        if len(splits) > 1
    }

    print("\n===== SMISHING_DATASET CROSS-SPLIT DUPLICATES (within ScamShield) =====")
    print("Duplicate message groups:", len(cross_split_duplicates))

    for text, splits in list(cross_split_duplicates.items())[:10]:
        print(f"Splits: {sorted(splits)} | Message: {text}")

    original_map = {}

    for row in original:
        original_map.setdefault(row["normalized"], []).append(row)

    scamshield_map = {}

    for row in scamshield:
        scamshield_map.setdefault(row["normalized"], []).append(row)

    original_texts = set(original_map)
    scamshield_texts = set(scamshield_map)

    matched = original_texts & scamshield_texts
    missing = original_texts - scamshield_texts
    additional = scamshield_texts - original_texts

    label_matches = 0
    label_conflicts = []

    for text in matched:
        original_labels = {
            row["label"] for row in original_map[text]
        }

        scamshield_labels = {
            row["label"] for row in scamshield_map[text]
        }

        if original_labels == scamshield_labels:
            label_matches += 1
        else:
            label_conflicts.append(text)

    print("\n===== SMISHING (RAW) vs SCAMSHIELD[Smishing_Dataset] COMPARISON =====")

    print("Raw Smishing records (non-empty message):", len(original))
    print("ScamShield Smishing_Dataset records:", len(scamshield))

    print("Unique raw Smishing messages:", len(original_texts))
    print("Unique ScamShield Smishing_Dataset messages:", len(scamshield_texts))

    print("\n===== MATCHING =====")
    print("Exact matching messages:", len(matched))
    print("Raw messages not found in ScamShield:", len(missing))
    print("ScamShield messages not found in raw file:", len(additional))

    print("\n===== LABEL VALIDATION (smishing label vs is_scam) =====")
    print("Matching label groups:", label_matches)
    print("Conflicting label groups:", len(label_conflicts))

    print("\n===== LABEL DISTRIBUTION =====")
    print("Raw Smishing (smishing label):", Counter(row["label"] for row in original))
    print("ScamShield Smishing_Dataset (is_scam):", Counter(row["label"] for row in scamshield))

    print("\n===== LANGUAGE DISTRIBUTION (ScamShield side) =====")
    print(Counter(row["language"] for row in scamshield))

    print("\n===== MISSING MESSAGE EXAMPLES (raw, not in ScamShield) =====")

    for text in list(missing)[:5]:
        print(text)

    print("\n===== ADDITIONAL MESSAGE EXAMPLES (ScamShield, not in raw) =====")

    for text in list(additional)[:5]:
        print(text)

    print("\n===== LABEL CONFLICT EXAMPLES =====")

    for text in label_conflicts[:5]:
        print(text)

    print(
        "\nScamShield Smishing_Dataset split distribution:",
        Counter(row["split"] for row in scamshield),
    )


if __name__ == "__main__":
    main()
