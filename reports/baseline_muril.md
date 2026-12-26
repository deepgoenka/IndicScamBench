# Phase 6 (E3): Fine-tuned MuRIL-base

Phase 6 baseline, experiment E3 (`docs/PROJECT_PLAN.md` §9.2). Trained on `train.parquet`
(67,388 rows), evaluated on `validation.parquet` (8,424 rows).
The frozen `test` split was not touched.

- Model: `google/muril-base-cased` fine-tuned for sequence classification (2 epochs, batch size 16, lr 2e-05, max_length 128, random_state=42).

## Overall metrics (validation)

| n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|
| 8424 | 0.981 | 0.961 | 0.974 | 0.967 | 0.977 |

## Confusion matrix (validation)

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5839 | 99 |
| true_scam | 64 | 2422 |

## Per-language metrics (validation)

| language | n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|
| English | 7483 | 0.979 | 0.958 | 0.973 | 0.965 | 0.975 |
| Hindi | 635 | 0.997 | 0.983 | 0.983 | 0.983 | 0.991 |
| Hinglish | 301 | 0.997 | 1.000 | 0.993 | 0.996 | 0.997 |
| Unknown | 5 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |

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
