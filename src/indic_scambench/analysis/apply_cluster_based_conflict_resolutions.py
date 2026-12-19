"""Resolve the handful of cross-source conflicts that form large,
unambiguous template clusters (see cluster_cross_source_conflicts.py).

Only clusters that are (a) size >= 5 and (b) unanimous in their
disagreement direction are resolved here. Everything else is left
untouched in cross_source_label_conflicts_for_review.csv for manual
review.
"""

from datetime import date
from pathlib import Path

import pandas as pd

CONFLICTS_PATH = Path(
    "data/interim/cross_source_label_conflicts_for_review.csv"
)

CLUSTERS_PATH = Path(
    "data/interim/cross_source_conflict_clusters.csv"
)

MIN_CLUSTER_SIZE = 5

RESOLUTION_DATE = date.today().isoformat()


def main():
    conflicts = pd.read_csv(CONFLICTS_PATH, low_memory=False)
    clusters = pd.read_csv(CLUSTERS_PATH, low_memory=False)

    large_clusters = clusters[clusters["cluster_size"] >= MIN_CLUSTER_SIZE]

    resolved_ids = {}

    for _, cluster in large_clusters.iterrows():
        breakdown = cluster["direction_breakdown"]

        assert "smishing=scam, scamshield=benign" in breakdown, (
            f"Cluster is not unanimously in the expected direction: "
            f"{breakdown}"
        )
        assert ";" not in breakdown, (
            f"Cluster mixes more than one direction, refusing to "
            f"auto-resolve: {breakdown}"
        )

        example = cluster["example_message"]
        note = (
            f"Resolved {RESOLUTION_DATE}: unambiguous phishing template "
            f"cluster (cluster_size={cluster['cluster_size']}); "
            f"ScamShield's is_scam=0 appears to be a labeling error for "
            f"this template; adopted smishing_label=1 as correct. "
            f"Example: {example[:120]!r}"
        )

        for conflict_id in str(cluster["conflict_ids"]).split("|"):
            resolved_ids[conflict_id] = note

    mask = conflicts["conflict_id"].isin(resolved_ids)

    assert mask.sum() == len(resolved_ids), (
        f"Expected {len(resolved_ids)} matching rows, found {mask.sum()}"
    )

    # Both columns were written as empty strings and get inferred as an
    # all-NaN float64 column on read; widen them to object dtype so we can
    # assign real string/int values without a dtype error.
    conflicts["review_label"] = conflicts["review_label"].astype("object")
    conflicts["review_notes"] = conflicts["review_notes"].astype("object")

    conflicts.loc[mask, "review_label"] = 1
    conflicts.loc[mask, "review_notes"] = conflicts.loc[
        mask, "conflict_id"
    ].map(resolved_ids)

    conflicts.to_csv(CONFLICTS_PATH, index=False)

    remaining = conflicts["review_label"].isna().sum()

    print("===== CLUSTER-BASED CONFLICT RESOLUTION =====")
    print("Clusters resolved:", len(large_clusters))
    print("Conflict rows resolved:", mask.sum())
    print("Conflict rows still needing manual review:", remaining)
    print("Updated file:", CONFLICTS_PATH)


if __name__ == "__main__":
    main()
