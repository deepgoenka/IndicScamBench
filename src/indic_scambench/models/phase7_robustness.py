"""Phase 7 — robustness and calibration analysis (docs/PROJECT_PLAN.md §10.4).

Reuses the per-row validation predictions already saved by the Phase 5/6
transformer baselines plus source-provenance metadata from the internal
canonical file (`id` -> `scamshield_source_tags`). No retraining happens
here.

Scope, decided deliberately after inspecting the actual data (not assumed):
- Cross-source evaluation: by ScamShield's own sub-source tag.
- Message-length robustness: short / medium / long buckets.
- URL-presence robustness: messages containing a URL-like substring vs not.
  Named "URL-presence", not "obfuscated URL", because a manual check of the
  validation text found almost no genuinely obfuscated URLs (spaced-out
  "h t t p", "(dot)" evasions, etc.) — most URLs appear as plain `www.`/
  `http://` substrings. Testing real obfuscation-evasion would need
  synthetic adversarial examples, which is out of scope here.
- Calibration: reliability table (prob_scam deciles vs observed scam rate)
  and Brier score.
- Deliberately NOT attempted: a code-mixing "intensity" score. Hindi-tagged
  messages are in Devanagari script; Hinglish-tagged messages are
  essentially all romanized (Latin-script) Hindi+English mixing, so a
  script-based heuristic (e.g. Devanagari character fraction) would not
  capture it, and no proper word-level language-ID tool is set up in this
  project. The existing per-language breakdown (`phase7_eval_metrics.py`)
  already reports the Hinglish subset directly, which is the best
  evidence on hand. A finer intensity-based breakdown is flagged as a
  limitation, not faked with a weak heuristic.
- Deliberately NOT attempted: unseen-scam-template evaluation. Defining
  "template" needs near-duplicate/cluster analysis that doesn't exist yet;
  flagged as a limitation, not scoped into this report.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd

from indic_scambench.models.common import format_table, overall_metrics

PREDICTIONS_DIR = Path("data/interim")
CANONICAL_PATH = Path("data/processed/canonical/indic_scambench_core_splits.csv")
REPORT_PATH = Path("reports/phase7_robustness_calibration.md")

MODELS = {
    "XLM-RoBERTa-base": "baseline_xlmr_validation_predictions.csv",
    "MuRIL-base": "baseline_muril_validation_predictions.csv",
    "IndicBERTv2": "baseline_indicbertv2_validation_predictions.csv",
}

URL_PATTERN = re.compile(r"https?://|www\.|bit\.ly|tinyurl", re.IGNORECASE)


def metrics_by_group(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    rows = []
    for key, group in df.groupby(group_col, dropna=False):
        m = overall_metrics(group["label"].to_numpy(), group["pred"].to_numpy())
        rows.append(
            {
                group_col: key,
                "n": len(group),
                "n_scam": int(group["label"].sum()),
                **m,
            }
        )
    return pd.DataFrame(rows).sort_values("n", ascending=False)


def length_bucket(text: str) -> str:
    n = len(text)
    if n <= 40:
        return "short (<=40 chars)"
    if n <= 120:
        return "medium (41-120 chars)"
    return "long (>120 chars)"


def calibration_table(df: pd.DataFrame) -> tuple[pd.DataFrame, float]:
    bins = np.linspace(0, 1, 11)
    df = df.assign(bucket=pd.cut(df["prob_scam"], bins=bins, include_lowest=True))
    rows = []
    for bucket, group in df.groupby("bucket", observed=True):
        rows.append(
            {
                "prob_scam_bucket": str(bucket),
                "n": len(group),
                "mean_predicted_prob": group["prob_scam"].mean(),
                "observed_scam_rate": group["label"].mean(),
            }
        )
    table = pd.DataFrame(rows)
    brier = ((df["prob_scam"] - df["label"]) ** 2).mean()
    return table, brier


def main() -> None:
    source_tags = pd.read_csv(CANONICAL_PATH, usecols=["id", "scamshield_source_tags"])
    source_tags["scamshield_source_tags"] = source_tags["scamshield_source_tags"].fillna(
        "(no single ScamShield sub-tag)"
    )

    sections = []
    for model_name, filename in MODELS.items():
        df = pd.read_csv(PREDICTIONS_DIR / filename)
        df = df.merge(source_tags, on="id", how="left")
        df["length_bucket"] = df["text"].astype(str).map(length_bucket)
        df["has_url"] = df["text"].astype(str).str.contains(URL_PATTERN, na=False)

        by_source = metrics_by_group(df, "scamshield_source_tags")
        by_length = metrics_by_group(df, "length_bucket")
        by_url = metrics_by_group(df, "has_url")
        calib_table, brier = calibration_table(df)

        sections.append(
            {
                "model": model_name,
                "by_source": by_source,
                "by_length": by_length,
                "by_url": by_url,
                "calib_table": calib_table,
                "brier": brier,
            }
        )

    float_cols = ["accuracy", "precision_scam", "recall_scam", "f1_scam", "macro_f1"]
    calib_float_cols = ["mean_predicted_prob", "observed_scam_rate"]

    report = """# Phase 7 — Robustness and Calibration Analysis

Phase 7 — advanced benchmarking (`docs/PROJECT_PLAN.md` §10.4). All numbers
are on the frozen `validation` split (8,424 rows); `test` was not touched.
Built from the saved per-row predictions for the three transformer
baselines, joined against `scamshield_source_tags` from the internal
canonical file (`data/processed/canonical/indic_scambench_core_splits.csv`)
for cross-source grouping. See this file's module docstring
(`src/indic_scambench/models/phase7_robustness.py`) for what was
deliberately scoped out and why (code-mixing intensity scoring,
unseen-template evaluation).

**Caution on cross-source numbers:** ScamShield, Smishing, and UCI are
**not independent sources** (documented in `docs/PROJECT_STATUS.md` —
substantial verbatim overlap between them). `scamshield_source_tags`
reflects which ScamShield sub-tag (if any) a message is catalogued under,
not a guarantee of a genuinely disjoint origin. Some groups are also very
small (e.g. `Benchmark_Ground_Truth`, `ysangam/Indian_Cyber_Scam_Hinglish`)
— treat those rows as indicative, not statistically solid.

**Watch `n_scam` in every table below.** Several subgroups have very few
scam-labeled examples even when `n` (total rows) looks reasonably large —
e.g. the "short (<=40 chars)" length bucket has 1,880 rows but only 3 are
scam, and `Kaggle_Hindi_Merged` has 454 rows but only 7 are scam. In those
rows, `precision_scam`/`recall_scam`/`f1_scam` are each decided by a
handful of examples and swing sharply with just one or two flips — do not
read them as precise estimates.

"""

    for s in sections:
        report += f"""## {s['model']}

### Cross-source evaluation

{format_table(s['by_source'], float_cols)}

### Message-length robustness

{format_table(s['by_length'], float_cols)}

### URL-presence robustness

`has_url` = text contains `http://`, `https://`, `www.`, `bit.ly`, or
`tinyurl` (case-insensitive substring match, not full obfuscation
detection — see module docstring).

{format_table(s['by_url'], float_cols)}

### Calibration

Validation messages binned into 10 equal-width `prob_scam` buckets.
`mean_predicted_prob` is the model's average predicted probability in that
bucket; `observed_scam_rate` is the actual fraction labeled scam. A
well-calibrated model has these two columns close together in every row.

{format_table(s['calib_table'], calib_float_cols)}

**Brier score: {s['brier']:.4f}** (lower is better; 0 = perfect, 0.25 = a
model that always predicts 0.5, 1.0 = always confidently wrong).

"""

    report += """## Limitations

- Code-mixing intensity scoring and unseen-scam-template evaluation were
  deliberately not attempted here — see the module docstring for why.
- Cross-source groups are overlapping catalogue tags, not independent data
  sources (see caution note above); some groups are very small (n < 50).
- Single saved prediction run per model, same caveat as
  `reports/phase7_evaluation_metrics.md`.
"""

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report)
    print(f"\nWrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
