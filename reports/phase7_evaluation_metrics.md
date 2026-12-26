# Phase 7 — Consolidated Evaluation Metrics

Phase 7 — advanced benchmarking (`docs/PROJECT_PLAN.md` §10.1, §10.2). Built
entirely from the per-row validation predictions already saved by the
Phase 5/6 transformer baselines — no retraining was done for this report.
Covers the three fine-tuned transformers only (XLM-RoBERTa-base, MuRIL-base,
IndicBERTv2); the classical TF-IDF baselines never saved per-row
probabilities, so PR-AUC/ROC-AUC aren't available for them here. All numbers
are on the frozen `validation` split (8,424 rows); `test` was not touched.

## §10.1 — Full overall metrics (validation)

| model | n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 | fpr | fnr | pr_auc | roc_auc |
|---|---|---|---|---|---|---|---|---|---|---|
| XLM-RoBERTa-base | 8424 | 0.983 | 0.968 | 0.976 | 0.972 | 0.980 | 0.013 | 0.024 | 0.995 | 0.998 |
| MuRIL-base | 8424 | 0.981 | 0.961 | 0.974 | 0.967 | 0.977 | 0.017 | 0.026 | 0.982 | 0.990 |
| IndicBERTv2 | 8424 | 0.983 | 0.968 | 0.975 | 0.971 | 0.980 | 0.014 | 0.025 | 0.994 | 0.997 |

`fpr`/`fnr` are the false-positive/false-negative rates (fraction of true
benign/scam messages misclassified). `pr_auc`/`roc_auc` are computed from
each model's predicted `prob_scam`, so they are threshold-independent —
unlike accuracy/F1, they don't depend on the default 0.5 decision threshold.

## Confusion matrices (validation)

**XLM-RoBERTa-base**

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5858 | 80 |
| true_scam | 59 | 2427 |

**MuRIL-base**

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5839 | 99 |
| true_scam | 64 | 2422 |

**IndicBERTv2**

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5857 | 81 |
| true_scam | 62 | 2424 |

## §10.2 — Per-language metrics, consolidated across models (validation)

| model | language | n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| IndicBERTv2 | English | 7483 | 0.982 | 0.966 | 0.974 | 0.970 | 0.978 |
| MuRIL-base | English | 7483 | 0.979 | 0.958 | 0.973 | 0.965 | 0.975 |
| XLM-RoBERTa-base | English | 7483 | 0.982 | 0.967 | 0.975 | 0.971 | 0.979 |
| IndicBERTv2 | Hindi | 635 | 0.997 | 0.968 | 1.000 | 0.984 | 0.991 |
| MuRIL-base | Hindi | 635 | 0.997 | 0.983 | 0.983 | 0.983 | 0.991 |
| XLM-RoBERTa-base | Hindi | 635 | 0.997 | 0.968 | 1.000 | 0.984 | 0.991 |
| IndicBERTv2 | Hinglish | 301 | 0.990 | 0.993 | 0.986 | 0.989 | 0.990 |
| MuRIL-base | Hinglish | 301 | 0.997 | 1.000 | 0.993 | 0.996 | 0.997 |
| XLM-RoBERTa-base | Hinglish | 301 | 0.993 | 0.993 | 0.993 | 0.993 | 0.993 |
| IndicBERTv2 | Unknown | 5 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| MuRIL-base | Unknown | 5 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| XLM-RoBERTa-base | Unknown | 5 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |

Note: the `Unknown`-language group (49 records project-wide, 5 in this
validation split) has very few examples and, in this split, contains **no
scam-labeled examples at all** — so `precision_scam`/`recall_scam` are
mathematically undefined there (shown as 0 via `zero_division=0`), and its
`macro_f1` is not comparable to the other rows: since no "scam" label is
present in either the true or predicted values for this subgroup,
scikit-learn's macro average silently collapses to averaging over just the
one label actually present (benign), which happens to be predicted
perfectly. Treat this row as not meaningfully evaluable, not as a genuine
100%-benign-detection result.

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
