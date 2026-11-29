
import re
import unicodedata
from collections import Counter

from datasets import load_dataset


ORIGINAL_FILE = (
    "data/raw/external/uci_sms_spam/SMSSpamCollection"
)

HF_DATASET = "sidzzz07/scamshield-dataset"


def normalize_text(text: str) -> str:
    """Normalize text for exact comparison."""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip().casefold()


def load_original():
    """Load original UCI SMS Spam Collection."""
    records = []

    with open(ORIGINAL_FILE, encoding="utf-8") as file:
        for line in file:
            label, text = line.rstrip("\n").split("\t", 1)

            records.append({
                "text": text,
                "normalized": normalize_text(text),
                "label": 0 if label == "ham" else 1,
            })

    return records



def load_scamshield():
    """Load UCI-attributed records from all ScamShield splits."""
    records = []

    for split in ["train", "validation", "test"]:
        dataset = load_dataset(
            HF_DATASET,
            split=split,
            streaming=True,
        )

        for row in dataset:
            if row["source_dataset"] != "UCI_SMS_Spam":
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

    # Check whether identical messages appear across multiple splits.
    split_map = {}

    for row in scamshield:
        split_map.setdefault(row["normalized"], set()).add(row["split"])

    cross_split_duplicates = {
        text: splits
        for text, splits in split_map.items()
        if len(splits) > 1
    }

    print("\n===== UCI CROSS-SPLIT DUPLICATES =====")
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

    print("\n===== UCI vs SCAMSHIELD COMPARISON =====")

    print("Original records:", len(original))
    print("ScamShield records:", len(scamshield))

    print("Unique original messages:", len(original_texts))
    print("Unique ScamShield messages:", len(scamshield_texts))

    print("\n===== MATCHING =====")
    print("Exact matching messages:", len(matched))
    print("Original messages missing:", len(missing))
    print("Additional ScamShield messages:", len(additional))

    print("\n===== LABEL VALIDATION =====")
    print("Matching label groups:", label_matches)
    print("Conflicting label groups:", len(label_conflicts))

    print("\n===== LABEL DISTRIBUTION =====")
    print("Original:", Counter(row["label"] for row in original))
    print("ScamShield:", Counter(row["label"] for row in scamshield))

    print("\n===== LANGUAGE DISTRIBUTION =====")
    print(Counter(row["language"] for row in scamshield))

    print("\n===== MISSING MESSAGE EXAMPLES =====")

    for text in list(missing)[:5]:
        print(text)

    print("\n===== ADDITIONAL MESSAGE EXAMPLES =====")

    for text in list(additional)[:5]:
        print(text)

    print("\n===== LABEL CONFLICT EXAMPLES =====")

    for text in label_conflicts[:5]:
        print(text)

    print(
        "ScamShield split distribution:",
        Counter(row["split"] for row in scamshield),
    )


if __name__ == "__main__":
    main()
