
import hashlib
from collections import defaultdict
from pathlib import Path

import pandas as pd
from datasets import load_dataset

DATASET_NAME = "sidzzz07/scamshield-dataset"
OUTPUT_PATH = Path("reports/scamshield_cross_split_duplicates.csv")


def normalize_text(text):
    if pd.isna(text):
        return ""
    return " ".join(str(text).lower().split())


def message_hash(message):
    return hashlib.sha256(message.encode("utf-8")).hexdigest()


def main():
    dataset = load_dataset(DATASET_NAME)
    message_records = defaultdict(list)
    total_records = 0

    for split_name, split_data in dataset.items():
        df = split_data.to_pandas()
        total_records += len(df)

        for row in df.itertuples(index=False):
            record = row._asdict()
            message = normalize_text(record["text"])

            if not message:
                continue

            message_records[message].append({
                "split": split_name,
                "id": record.get("id"),
                "label": record.get("is_scam"),
                "language": record.get("language"),
            })

    output_rows = []

    for message, records in message_records.items():
        splits = {record["split"] for record in records}

        if len(splits) <= 1:
            continue

        for record in records:
            output_rows.append({
                "message_hash": message_hash(message),
                "split": record["split"],
                "id": record["id"],
                "label": record["label"],
                "language": record["language"],
                "number_of_splits": len(splits),
            })

    output_df = pd.DataFrame(output_rows)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    output_df.to_csv(OUTPUT_PATH, index=False)

    print("===== SPLIT LEAKAGE REPORT =====")
    print("Total records:", total_records)
    print("Unique normalized messages:", len(message_records))
    print("Cross-split duplicate groups:", output_df["message_hash"].nunique())
    print("Duplicate records involved:", len(output_df))
    print("Output:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
