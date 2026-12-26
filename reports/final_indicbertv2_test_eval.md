# Final Model: Fine-tuned IndicBERTv2 (Phase 8)

Phase 8 final model run (`docs/PROJECT_PLAN.md` §11), for Hub publication. Trained on `train.parquet`
(67,388 rows), evaluated on `test.parquet` (8,424 rows).
**This is the frozen `test` split, evaluated here for the first and only time** — these are the final reported metrics; no further tuning follows this evaluation.

- Model: `ai4bharat/IndicBERTv2-MLM-only` fine-tuned for sequence classification (2 epochs, batch size 16, lr 2e-05, max_length 128, random_state=42).

## Overall metrics (test)

| n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|
| 8424 | 0.983 | 0.973 | 0.970 | 0.972 | 0.980 |

## Confusion matrix (test)

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5871 | 67 |
| true_scam | 74 | 2412 |

## Per-language metrics (test)

| language | n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|
| English | 7484 | 0.982 | 0.971 | 0.969 | 0.970 | 0.978 |
| Hindi | 635 | 0.995 | 0.983 | 0.967 | 0.975 | 0.986 |
| Hinglish | 300 | 0.997 | 0.993 | 1.000 | 0.996 | 0.997 |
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
