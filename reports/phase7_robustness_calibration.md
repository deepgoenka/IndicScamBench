# Phase 7 — Robustness and Calibration Analysis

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

## XLM-RoBERTa-base

### Cross-source evaluation

| scamshield_source_tags | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| Smishing_Dataset | 6775 | 2194 | 0.982 | 0.967 | 0.977 | 0.972 | 0.979 |
| UCI_SMS_Spam | 544 | 49 | 0.993 | 0.979 | 0.939 | 0.958 | 0.977 |
| Kaggle_Hindi_Merged | 454 | 7 | 0.996 | 0.778 | 1.000 | 0.875 | 0.936 |
| Synthetic_Tier_C | 376 | 104 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Indian_Telecom_SMS | 199 | 75 | 0.965 | 0.972 | 0.933 | 0.952 | 0.962 |
| ysangam/Indian_Cyber_Scam_Hinglish | 65 | 56 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| (no single ScamShield sub-tag) | 5 | 0 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Benchmark_Ground_Truth | 5 | 1 | 0.400 | 0.250 | 1.000 | 0.400 | 0.400 |
| Smishing_Dataset|UCI_SMS_Spam | 1 | 0 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |

### Message-length robustness

| length_bucket | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| medium (41-120 chars) | 3333 | 542 | 0.986 | 0.956 | 0.956 | 0.956 | 0.974 |
| long (>120 chars) | 3211 | 1941 | 0.972 | 0.972 | 0.982 | 0.977 | 0.971 |
| short (<=40 chars) | 1880 | 3 | 0.999 | 0.667 | 0.667 | 0.667 | 0.833 |

### URL-presence robustness

`has_url` = text contains `http://`, `https://`, `www.`, `bit.ly`, or
`tinyurl` (case-insensitive substring match, not full obfuscation
detection — see module docstring).

| has_url | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| False | 7786 | 1897 | 0.985 | 0.967 | 0.973 | 0.970 | 0.980 |
| True | 638 | 589 | 0.961 | 0.970 | 0.988 | 0.979 | 0.846 |

### Calibration

Validation messages binned into 10 equal-width `prob_scam` buckets.
`mean_predicted_prob` is the model's average predicted probability in that
bucket; `observed_scam_rate` is the actual fraction labeled scam. A
well-calibrated model has these two columns close together in every row.

| prob_scam_bucket | n | mean_predicted_prob | observed_scam_rate |
|---|---|---|---|
| (-0.001, 0.1] | 5892 | 0.001 | 0.008 |
| (0.1, 0.2] | 12 | 0.135 | 0.583 |
| (0.2, 0.3] | 6 | 0.250 | 0.333 |
| (0.3, 0.4] | 3 | 0.356 | 0.333 |
| (0.4, 0.5] | 4 | 0.453 | 0.750 |
| (0.5, 0.6] | 3 | 0.547 | 0.667 |
| (0.6, 0.7] | 5 | 0.661 | 0.400 |
| (0.7, 0.8] | 4 | 0.747 | 0.250 |
| (0.8, 0.9] | 9 | 0.867 | 0.333 |
| (0.9, 1.0] | 2486 | 0.999 | 0.973 |

**Brier score: 0.0150** (lower is better; 0 = perfect, 0.25 = a
model that always predicts 0.5, 1.0 = always confidently wrong).

## MuRIL-base

### Cross-source evaluation

| scamshield_source_tags | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| Smishing_Dataset | 6775 | 2194 | 0.978 | 0.960 | 0.974 | 0.967 | 0.975 |
| UCI_SMS_Spam | 544 | 49 | 0.994 | 0.960 | 0.980 | 0.970 | 0.983 |
| Kaggle_Hindi_Merged | 454 | 7 | 0.996 | 0.857 | 0.857 | 0.857 | 0.927 |
| Synthetic_Tier_C | 376 | 104 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Indian_Telecom_SMS | 199 | 75 | 0.970 | 0.973 | 0.947 | 0.959 | 0.968 |
| ysangam/Indian_Cyber_Scam_Hinglish | 65 | 56 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| (no single ScamShield sub-tag) | 5 | 0 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Benchmark_Ground_Truth | 5 | 1 | 0.200 | 0.200 | 1.000 | 0.333 | 0.167 |
| Smishing_Dataset|UCI_SMS_Spam | 1 | 0 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |

### Message-length robustness

| length_bucket | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| medium (41-120 chars) | 3333 | 542 | 0.981 | 0.935 | 0.948 | 0.941 | 0.965 |
| long (>120 chars) | 3211 | 1941 | 0.970 | 0.968 | 0.982 | 0.975 | 0.968 |
| short (<=40 chars) | 1880 | 3 | 0.999 | 0.667 | 0.667 | 0.667 | 0.833 |

### URL-presence robustness

`has_url` = text contains `http://`, `https://`, `www.`, `bit.ly`, or
`tinyurl` (case-insensitive substring match, not full obfuscation
detection — see module docstring).

| has_url | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| False | 7786 | 1897 | 0.982 | 0.956 | 0.972 | 0.964 | 0.976 |
| True | 638 | 589 | 0.959 | 0.975 | 0.981 | 0.978 | 0.851 |

### Calibration

Validation messages binned into 10 equal-width `prob_scam` buckets.
`mean_predicted_prob` is the model's average predicted probability in that
bucket; `observed_scam_rate` is the actual fraction labeled scam. A
well-calibrated model has these two columns close together in every row.

| prob_scam_bucket | n | mean_predicted_prob | observed_scam_rate |
|---|---|---|---|
| (-0.001, 0.1] | 5872 | 0.001 | 0.008 |
| (0.1, 0.2] | 14 | 0.150 | 0.429 |
| (0.2, 0.3] | 5 | 0.231 | 0.800 |
| (0.3, 0.4] | 8 | 0.355 | 0.500 |
| (0.4, 0.5] | 4 | 0.461 | 0.500 |
| (0.5, 0.6] | 1 | 0.583 | 0.000 |
| (0.6, 0.7] | 4 | 0.644 | 0.500 |
| (0.7, 0.8] | 5 | 0.772 | 0.200 |
| (0.8, 0.9] | 11 | 0.870 | 0.545 |
| (0.9, 1.0] | 2500 | 0.994 | 0.965 |

**Brier score: 0.0175** (lower is better; 0 = perfect, 0.25 = a
model that always predicts 0.5, 1.0 = always confidently wrong).

## IndicBERTv2

### Cross-source evaluation

| scamshield_source_tags | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| Smishing_Dataset | 6775 | 2194 | 0.981 | 0.968 | 0.974 | 0.971 | 0.979 |
| UCI_SMS_Spam | 544 | 49 | 0.991 | 0.940 | 0.959 | 0.949 | 0.972 |
| Kaggle_Hindi_Merged | 454 | 7 | 0.996 | 0.778 | 1.000 | 0.875 | 0.936 |
| Synthetic_Tier_C | 376 | 104 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Indian_Telecom_SMS | 199 | 75 | 0.970 | 0.973 | 0.947 | 0.959 | 0.968 |
| ysangam/Indian_Cyber_Scam_Hinglish | 65 | 56 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| (no single ScamShield sub-tag) | 5 | 0 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| Benchmark_Ground_Truth | 5 | 1 | 0.400 | 0.250 | 1.000 | 0.400 | 0.400 |
| Smishing_Dataset|UCI_SMS_Spam | 1 | 0 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 |

### Message-length robustness

| length_bucket | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| medium (41-120 chars) | 3333 | 542 | 0.985 | 0.952 | 0.954 | 0.953 | 0.972 |
| long (>120 chars) | 3211 | 1941 | 0.973 | 0.973 | 0.981 | 0.977 | 0.971 |
| short (<=40 chars) | 1880 | 3 | 0.998 | 0.400 | 0.667 | 0.500 | 0.749 |

### URL-presence robustness

`has_url` = text contains `http://`, `https://`, `www.`, `bit.ly`, or
`tinyurl` (case-insensitive substring match, not full obfuscation
detection — see module docstring).

| has_url | n | n_scam | accuracy | precision_scam | recall_scam | f1_scam | macro_f1 |
|---|---|---|---|---|---|---|---|
| False | 7786 | 1897 | 0.985 | 0.967 | 0.971 | 0.969 | 0.980 |
| True | 638 | 589 | 0.959 | 0.968 | 0.988 | 0.978 | 0.838 |

### Calibration

Validation messages binned into 10 equal-width `prob_scam` buckets.
`mean_predicted_prob` is the model's average predicted probability in that
bucket; `observed_scam_rate` is the actual fraction labeled scam. A
well-calibrated model has these two columns close together in every row.

| prob_scam_bucket | n | mean_predicted_prob | observed_scam_rate |
|---|---|---|---|
| (-0.001, 0.1] | 5891 | 0.001 | 0.009 |
| (0.1, 0.2] | 15 | 0.145 | 0.400 |
| (0.2, 0.3] | 3 | 0.264 | 0.333 |
| (0.3, 0.4] | 7 | 0.329 | 0.429 |
| (0.4, 0.5] | 3 | 0.449 | 0.000 |
| (0.5, 0.6] | 5 | 0.554 | 0.400 |
| (0.6, 0.7] | 6 | 0.655 | 0.333 |
| (0.7, 0.8] | 9 | 0.766 | 0.556 |
| (0.8, 0.9] | 16 | 0.865 | 0.500 |
| (0.9, 1.0] | 2469 | 0.997 | 0.975 |

**Brier score: 0.0153** (lower is better; 0 = perfect, 0.25 = a
model that always predicts 0.5, 1.0 = always confidently wrong).

## Limitations

- Code-mixing intensity scoring and unseen-scam-template evaluation were
  deliberately not attempted here — see the module docstring for why.
- Cross-source groups are overlapping catalogue tags, not independent data
  sources (see caution note above); some groups are very small (n < 50).
- Single saved prediction run per model, same caveat as
  `reports/phase7_evaluation_metrics.md`.
