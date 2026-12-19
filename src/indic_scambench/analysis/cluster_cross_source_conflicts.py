import re
from collections import Counter
from pathlib import Path

import pandas as pd

CONFLICTS_PATH = Path(
    "data/interim/cross_source_label_conflicts_for_review.csv"
)

CLUSTERS_CSV_PATH = Path(
    "data/interim/cross_source_conflict_clusters.csv"
)

CLUSTERS_REPORT_PATH = Path(
    "reports/cross_source_conflict_clusters.md"
)

URL_PATTERN = re.compile(r"(https?://\S+|www\.\S+)")
DIGIT_PATTERN = re.compile(r"\d+")


def templatize(normalized_message: str) -> str:
    text = URL_PATTERN.sub("<url>", normalized_message)
    text = DIGIT_PATTERN.sub("#", text)
    return text


def parse_label_values(raw) -> set:
    if pd.isna(raw):
        return set()

    return {int(float(v)) for v in str(raw).split("|")}


def direction(row) -> str:
    smishing_values = parse_label_values(row["smishing_labels"])
    scamshield_values = parse_label_values(row["scamshield_labels"])

    if not smishing_values or not scamshield_values:
        return "other (one side missing)"

    if len(smishing_values) > 1 or len(scamshield_values) > 1:
        return "other (multi-value within a source)"

    smishing = next(iter(smishing_values))
    scamshield = next(iter(scamshield_values))

    if smishing == 0 and scamshield == 1:
        return "smishing=benign, scamshield=scam"
    if smishing == 1 and scamshield == 0:
        return "smishing=scam, scamshield=benign"

    return "other"


def main():
    conflicts = pd.read_csv(CONFLICTS_PATH, low_memory=False)

    conflicts["template"] = conflicts["normalized"].map(templatize)
    conflicts["direction"] = conflicts.apply(direction, axis=1)

    direction_counts = Counter(conflicts["direction"])

    print("===== DISAGREEMENT DIRECTION (all 7,341 conflicts) =====")
    for key, count in direction_counts.most_common():
        print(f"{key}: {count}")

    clusters = []

    for template, group in conflicts.groupby("template", sort=False):
        clusters.append({
            "template": template,
            "cluster_size": len(group),
            "example_message": group["message"].iloc[0],
            "conflict_ids": "|".join(group["conflict_id"].tolist()),
            "direction_breakdown": " ; ".join(
                f"{d}: {n}"
                for d, n in Counter(group["direction"]).most_common()
            ),
        })

    clusters_df = pd.DataFrame(clusters).sort_values(
        "cluster_size", ascending=False
    )

    assert clusters_df["cluster_size"].sum() == len(conflicts)

    CLUSTERS_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    clusters_df.to_csv(CLUSTERS_CSV_PATH, index=False)

    size_1 = (clusters_df["cluster_size"] == 1).sum()
    size_2_4 = clusters_df["cluster_size"].between(2, 4).sum()
    size_5_plus = (clusters_df["cluster_size"] >= 5).sum()

    covered_by_5_plus = clusters_df.loc[
        clusters_df["cluster_size"] >= 5, "cluster_size"
    ].sum()
    covered_by_2_plus = clusters_df.loc[
        clusters_df["cluster_size"] >= 2, "cluster_size"
    ].sum()

    print("\n===== CLUSTER SIZE DISTRIBUTION =====")
    print("Total conflict groups:", len(conflicts))
    print("Total templates (clusters):", len(clusters_df))
    print("Singleton templates (size 1):", size_1)
    print("Small templates (size 2-4):", size_2_4)
    print("Large templates (size 5+):", size_5_plus)
    print(
        f"Conflicts covered by size>=5 clusters: {covered_by_5_plus} "
        f"({covered_by_5_plus / len(conflicts):.1%})"
    )
    print(
        f"Conflicts covered by size>=2 clusters: {covered_by_2_plus} "
        f"({covered_by_2_plus / len(conflicts):.1%})"
    )

    top_clusters = clusters_df[clusters_df["cluster_size"] >= 5]

    lines = [
        "# Cross-Source Conflict Clusters",
        "",
        "Conflicts grouped by message template (digits and URLs replaced "
        "with placeholders), largest first. Only clusters with 5 or more "
        "members are listed individually here; everything (including "
        "singletons) is in "
        f"`{CLUSTERS_CSV_PATH}`.",
        "",
        f"- Total conflict groups: {len(conflicts)}",
        f"- Total distinct templates: {len(clusters_df)}",
        f"- Conflicts covered by clusters of 5+: {covered_by_5_plus} "
        f"({covered_by_5_plus / len(conflicts):.1%})",
        f"- Conflicts covered by clusters of 2+: {covered_by_2_plus} "
        f"({covered_by_2_plus / len(conflicts):.1%})",
        "",
        "## Disagreement direction (all conflicts)",
        "",
    ]

    for key, count in direction_counts.most_common():
        lines.append(f"- {key}: {count}")

    lines += ["", "## Clusters with 5+ members", ""]

    for _, row in top_clusters.iterrows():
        lines.append(f"### Cluster size {row['cluster_size']}")
        lines.append("")
        lines.append(f"Example message: `{row['example_message']}`")
        lines.append("")
        lines.append(f"Direction breakdown: {row['direction_breakdown']}")
        lines.append("")
        lines.append(f"Conflict IDs: {row['conflict_ids']}")
        lines.append("")

    CLUSTERS_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    CLUSTERS_REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print("\nCluster CSV:", CLUSTERS_CSV_PATH)
    print("Cluster report:", CLUSTERS_REPORT_PATH)


if __name__ == "__main__":
    main()
