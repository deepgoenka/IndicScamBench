# Baseline 1: TF-IDF + Logistic Regression

Phase 5 baseline (`docs/PROJECT_PLAN.md` §9.1). Trained on `train.parquet`
(67,388 rows), evaluated on `validation.parquet` (8,424 rows).
The frozen `test` split was not touched.

- Vectorizer: `sklearn.feature_extraction.text.TfidfVectorizer` (default settings), fit on train text only.
- Model: `sklearn.linear_model.LogisticRegression(max_iter=1000, random_state=42)`.

## Overall metrics (validation)

| n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|
| 8424 | 0.958 | 0.921 | 0.938 | 0.929 | 0.950 |

## Confusion matrix (validation)

|  | pred_benign | pred_scam |
|---|---|---|
| true_benign | 5738 | 200 |
| true_scam | 155 | 2331 |

## Per-language metrics (validation)

| language | n | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|
| English | 7483 | 0.954 | 0.915 | 0.937 | 0.926 | 0.946 |
| Hindi | 635 | 0.987 | 1.000 | 0.867 | 0.929 | 0.961 |
| Hinglish | 301 | 0.990 | 0.993 | 0.986 | 0.989 | 0.990 |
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

- `click` (+13.874)
- `download` (+12.602)
- `call` (+10.596)
- `dial` (+10.515)
- `free` (+9.681)
- `http` (+9.155)
- `sms` (+8.429)
- `contact` (+8.146)
- `link` (+7.831)
- `service` (+7.354)
- `win` (+7.321)
- `select` (+6.724)
- `account` (+6.285)
- `cash` (+6.089)
- `credit` (+6.079)
- `here` (+5.795)
- `claim` (+5.672)
- `payment` (+5.595)
- `text` (+5.542)
- `delivery` (+5.497)

## Top 20 words most indicative of "benign"

- `me` (-5.853)
- `haha` (-4.723)
- `when` (-4.538)
- `later` (-4.310)
- `ok` (-4.196)
- `lol` (-3.929)
- `ll` (-3.784)
- `hey` (-3.598)
- `going` (-3.367)
- `lt` (-3.331)
- `got` (-3.308)
- `airtime` (-3.297)
- `can` (-3.223)
- `then` (-3.182)
- `my` (-3.148)
- `what` (-3.061)
- `imps` (-3.039)
- `so` (-2.993)
- `don` (-2.930)
- `sorry` (-2.914)
