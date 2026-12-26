# Baseline 2: TF-IDF + Linear SVM

Phase 5 baseline (`docs/PROJECT_PLAN.md` §9.1). Trained on `train.parquet`
(67,388 rows), evaluated on `validation.parquet` (8,424 rows).
The frozen `test` split was not touched.

- Vectorizer: `sklearn.feature_extraction.text.TfidfVectorizer` (default settings), fit on train text only.
- Model: `sklearn.svm.LinearSVC(random_state=42)`.

## Overall metrics (validation)

| n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|
| 8424 | 0.965 | 0.933 | 0.948 | 0.941 | 0.958 |

## Confusion matrix (validation)

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5769 | 169 |
| true_scam | 129 | 2357 |

## Per-language metrics (validation)

| language | n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|
| English | 7483 | 0.961 | 0.928 | 0.946 | 0.937 | 0.955 |
| Hindi | 635 | 0.994 | 1.000 | 0.933 | 0.966 | 0.981 |
| Hinglish | 301 | 0.987 | 0.986 | 0.986 | 0.986 | 0.987 |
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

## Top 20 words most indicative of "scam"

- `click` (+7.623)
- `download` (+6.699)
- `dial` (+6.091)
- `select` (+4.993)
- `redeem` (+4.276)
- `link` (+4.207)
- `credit` (+4.198)
- `sms` (+4.004)
- `voucher` (+3.965)
- `contact` (+3.889)
- `call` (+3.816)
- `service` (+3.739)
- `premium` (+3.674)
- `payment` (+3.658)
- `cash` (+3.522)
- `win` (+3.445)
- `http` (+3.413)
- `free` (+3.328)
- `reward` (+3.315)
- `subscription` (+3.293)

## Top 20 words most indicative of "benign"

- `141` (-3.284)
- `828` (-3.054)
- `1lrrbtb` (-3.054)
- `indyarocks` (-2.723)
- `me` (-2.617)
- `ok` (-2.297)
- `imps` (-2.220)
- `later` (-2.218)
- `07003000000` (-2.178)
- `mtnonline` (-2.028)
- `lt` (-2.016)
- `when` (-1.978)
- `5018` (-1.961)
- `haha` (-1.932)
- `pos` (-1.865)
- `n5000` (-1.853)
- `1418` (-1.851)
- `settled` (-1.843)
- `debited` (-1.817)
- `259` (-1.804)
