
from collections import defaultdict

import pandas as pd
from datasets import load_dataset


DATASET_NAME = "sidzzz07/scamshield-dataset"


def main():
    dataset = load_dataset(DATASET_NAME)

    frames = []

    for split_name, split_data in dataset.items():
        df = split_data.to_pandas()
        df["actual_split"] = split_name
        frames.append(df)

    df = pd.concat(frames, ignore_index=True)

    print("=" * 75)
    print("SOURCE DATASET DISTRIBUTION")
    print("=" * 75)

    print(
        pd.crosstab(
            df["source_dataset"],
            df["actual_split"],
            margins=True,
        ).to_string()
    )

    print("\n" + "=" * 75)
    print("SPLIT GROUP DISTRIBUTION")
    print("=" * 75)

    print(
        pd.crosstab(
            df["split_group"],
            df["actual_split"],
            margins=True,
        ).to_string()
    )

    print("\n" + "=" * 75)
    print("SOURCE AND SPLIT GROUP CONSISTENCY")
    print("=" * 75)

    mapping = (
        df.groupby("split_group")["source_dataset"]
        .nunique()
    )

    print("Groups associated with multiple sources:", (mapping > 1).sum())

    print("\n" + "=" * 75)
    print("LABEL DISTRIBUTION BY SOURCE")
    print("=" * 75)

    print(
        pd.crosstab(
            df["source_dataset"],
            df["is_scam"],
            margins=True,
        ).to_string()
    )


if __name__ == "__main__":
    main()
