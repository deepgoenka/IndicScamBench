# Phase 6: Model Comparison Summary

Consolidates Phase 5's two classical baselines and Phase 6's transformer
comparison (`docs/PROJECT_PLAN.md` §9.2/§16). All models trained on
`train.parquet` (67,388 rows), evaluated on `validation.parquet` (8,424
rows) only — the frozen `test` split has not been touched by any model in
this comparison, per §7.2/§19.

## Results (validation split)

| Model | Accuracy | Precision (scam) | Recall (scam) | F1 (scam) | Macro-F1 | Report |
|---|---:|---:|---:|---:|---:|---|
| TF-IDF + Logistic Regression | 95.8% | 92.1% | 93.8% | 92.9% | 95.0% | `baseline_tfidf_logreg.md` |
| TF-IDF + Linear SVM | 96.5% | 93.3% | 94.8% | 94.1% | 95.8% | `baseline_tfidf_svm.md` |
| XLM-RoBERTa-base (E1) | 98.3% | 96.8% | 97.6% | 97.2% | 98.0% | `baseline_xlmr.md` |
| MuRIL-base (E3) | 98.1% | 96.1% | 97.4% | 96.7% | 97.7% | `baseline_muril.md` |
| IndicBERTv2 (E2) | 98.3% | 96.8% | 97.5% | 97.1% | 98.0% | `baseline_indicbertv2.md` |

All three transformer models fine-tuned with the same hyperparameters (2
epochs, batch size 16, lr 2e-5, max_length 128, `seed=42`) for a fair
first-pass comparison — no per-model hyperparameter tuning has been done
yet, which §9.2 lists as part of this phase's intended scope.

## Interpretation

- **All three transformers clearly beat both classical baselines** — the
  expected and confirmed result (RQ4 in `docs/PROJECT_PLAN.md` §2.2).
- **No clear winner among the three transformers.** XLM-RoBERTa and
  IndicBERTv2 are statistically indistinguishable here (98.3% accuracy,
  98.0% macro-F1, each), with MuRIL a little behind on this specific run.
  This gap is **smaller than the run-to-run variance already observed**
  for XLM-RoBERTa alone (97.2–97.5% F1-scam across two identical-seed
  runs, due to GPU training non-determinism — see
  `docs/DAILY_LOG.md`'s 2026-12-25 entry). Treating any one of these
  three as definitively "the best" from a single run each would overstate
  the confidence this comparison actually supports.
- **Worth noting, not over-interpreting:** MuRIL — despite being
  pretrained specifically on Indian languages and their transliterated
  forms — did not come out ahead of the general-purpose multilingual
  XLM-RoBERTa on this dataset. Looking at the per-language breakdown,
  MuRIL's Hindi recall is in fact perfect (100%) and comparable to or
  better than the other two models on Hindi/Hinglish; the overall
  ranking is driven by English, which is ~89% of the validation set.
  This is a genuine, non-obvious finding worth keeping in mind for
  Phase 7's language-wise evaluation, not a reason to discard MuRIL.

## Known limitations of this comparison

- Single run per model (except XLM-RoBERTa, run twice) — no
  multi-seed averaging, so small differences between models are not
  statistically reliable.
- No hyperparameter tuning performed — all models used the same
  standard defaults rather than a per-model search.
- mBERT (plan's E4) and further hyperparameter sweeps were considered
  out of scope for this first Phase 6 pass; may be revisited if a
  clearer model choice is needed before Phase 7/8.

## Recommendation

Given the near-tie and the stated limitations, no single model is
selected as final yet. **XLM-RoBERTa-base** is a reasonable default to
carry forward into Phase 7 (advanced benchmarking) given its strong,
consistent performance and status as the most widely-used general
multilingual baseline (easiest to contextualize against outside
literature) — but this is a provisional choice, not a conclusively
justified one, and should be revisited if Phase 7's more thorough
evaluation (language-wise, robustness, category-wise) reveals a
meaningful difference.
