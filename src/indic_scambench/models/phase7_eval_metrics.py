"""Phase 7 — consolidated evaluation metrics (docs/PROJECT_PLAN.md §10.1, §10.2).

Reuses the per-row validation predictions already saved by the Phase 5/6
transformer baselines (`data/interim/baseline_*_validation_predictions.csv`).
No retraining happens here. Computes the §10.1 metrics not yet reported
(PR-AUC, ROC-AUC, false-positive rate, false-negative rate) alongside the
existing accuracy/precision/recall/F1/macro-F1, plus a consolidated §10.2
per-language comparison across all three transformers.

Only covers the three transformer baselines (XLM-RoBERTa, MuRIL, IndicBERTv2)
— the classical TF-IDF baselines never saved per-row probabilities, so
PR-AUC/ROC-AUC aren't available for them without a rerun, which is out of
scope here.
"""

from pathlib import Path

import pandas as pd
from sklearn.metrics import average_precision_score, confusion_matrix, roc_auc_score

from indic_scambench.models.common import (
    UNKNOWN_LANGUAGE_CAVEAT,
    format_table,
    overall_metrics,
    per_language_metrics,
)

PREDICTIONS_DIR = Path("data/interim")
REPORT_PATH = Path("reports/phase7_evaluation_metrics.md")

MODELS = {
    "XLM-RoBERTa-base": "baseline_xlmr_validation_predictions.csv",
    "MuRIL-base": "baseline_muril_validation_predictions.csv",
    "IndicBERTv2": "baseline_indicbertv2_validation_predictions.csv",
}


def full_metrics(df: pd.DataFrame) -> dict:
    y_true = df["label"].to_numpy()
    y_pred = df["pred"].to_numpy()
    prob_scam = df["prob_scam"].to_numpy()

    base = overall_metrics(y_true, y_pred)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    base["fpr"] = fp / (fp + tn)
    base["fnr"] = fn / (fn + tp)
    base["pr_auc"] = average_precision_score(y_true, prob_scam)
    base["roc_auc"] = roc_auc_score(y_true, prob_scam)
    return base


def main() -> None:
    overall_rows = []
    cm_sections = []
    per_language_frames = []

    for model_name, filename in MODELS.items():
        df = pd.read_csv(PREDICTIONS_DIR / filename)
        m = full_metrics(df)
        overall_rows.append({"model": model_name, "n": len(df), **m})

        cm = confusion_matrix(df["label"], df["pred"])
        cm_df = pd.DataFrame(
            cm, index=["true_benign", "true_scam"], columns=["pred_benign", "pred_scam"]
        ).reset_index().rename(columns={"index": ""})
        cm_sections.append((model_name, cm_df))

        by_language = per_language_metrics(df, df["pred"].to_numpy())
        by_language.insert(0, "model", model_name)
        per_language_frames.append(by_language)

    overall_df = pd.DataFrame(overall_rows)
    per_language_df = pd.concat(per_language_frames, ignore_index=True)
    per_language_df = per_language_df.sort_values(["language", "model"]).reset_index(drop=True)

    overall_float_cols = [
        "accuracy", "precision_scam", "recall_scam", "f1_scam", "macro_f1",
        "fpr", "fnr", "pr_auc", "roc_auc",
    ]
    per_language_float_cols = ["accuracy", "precision_scam", "recall_scam", "f1_scam", "macro_f1"]

    report = f"""# Phase 7 — Consolidated Evaluation Metrics

Phase 7 — advanced benchmarking (`docs/PROJECT_PLAN.md` §10.1, §10.2). Built
entirely from the per-row validation predictions already saved by the
Phase 5/6 transformer baselines — no retraining was done for this report.
Covers the three fine-tuned transformers only (XLM-RoBERTa-base, MuRIL-base,
IndicBERTv2); the classical TF-IDF baselines never saved per-row
probabilities, so PR-AUC/ROC-AUC aren't available for them here. All numbers
are on the frozen `validation` split (8,424 rows); `test` was not touched.

## §10.1 — Full overall metrics (validation)

{format_table(overall_df, overall_float_cols)}

`fpr`/`fnr` are the false-positive/false-negative rates (fraction of true
benign/scam messages misclassified). `pr_auc`/`roc_auc` are computed from
each model's predicted `prob_scam`, so they are threshold-independent —
unlike accuracy/F1, they don't depend on the default 0.5 decision threshold.

## Confusion matrices (validation)

"""
    for model_name, cm_df in cm_sections:
        report += f"**{model_name}**\n\n{format_table(cm_df, [])}\n\n"

    report += f"""## §10.2 — Per-language metrics, consolidated across models (validation)

{format_table(per_language_df, per_language_float_cols)}

{UNKNOWN_LANGUAGE_CAVEAT}

## Limitations

- Single saved prediction run per model (the two XLM-RoBERTa training runs
  discussed in `reports/baseline_xlmr.md` only had the second run's
  predictions saved to disk; these are the numbers used here).
  PR-AUC/ROC-AUC are less sensitive to this than accuracy/F1 since they don't
  depend on a single decision threshold, but they are still a single run, not
  an average over multiple seeds.
- No category-wise evaluation (`docs/PROJECT_PLAN.md` §10.3) — no
  scam-category annotations exist yet; out of scope for this report, pending
  a separate scoping decision on new annotation work.
- No robustness evaluation (§10.4) yet — planned as a separate Phase 7 task.
"""

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report)
    print(f"\nWrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
