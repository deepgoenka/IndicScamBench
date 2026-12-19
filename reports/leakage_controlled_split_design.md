# Leakage-Controlled Benchmark Split (Configuration B)

Built from `data/processed/canonical/indic_scambench_canonical.csv` (84236 unique, deduplicated messages). Random seed: 42. Target proportions: 80/10/10 (train/validation/test).

## Why this is leakage-free

Every row in the input canonical file is already a unique normalized message (deduplication happened during the canonical build, which merged UCI + Smishing Dataset + ScamShield and resolved all cross-source duplicates to one row each). Splitting this file row-wise therefore cannot place the same message's duplicates in more than one split - there are no duplicates left to split apart. This avoids ScamShield's original-split problem (27 duplicate groups spanning train/validation/test) without needing a separate ScamShield-only leakage-controlled split step.

ScamShield's own original split membership is preserved unchanged in the `scamshield_splits` column for reproducibility (Configuration A per docs/PROJECT_PLAN.md Sec 7.3) - this script only adds the new `split` column (Configuration B), it does not modify `scamshield_splits`.

## Split sizes

| Split | Rows | % |
|---|---:|---:|
| train | 67388 | 80.0% |
| validation | 8424 | 10.0% |
| test | 8424 | 10.0% |

## Stratification

Stratified jointly on (language, label) - the two dimensions most central to the project's core research questions (per-language performance, overall scam/benign detection). Source dataset and annotation tier were **not** hard-stratified on, since combining all four dimensions (label x language x source x tier) would create strata too small to reliably split (e.g. the 'Unknown' language group has only 49 rows total, all label 0). Their post-hoc distributions are reported below to confirm no severe skew was introduced.

### Label distribution by split (%)

| | 0 | 1 |
|---|---:|---:|
| test | 70.49 | 29.51 |
| train | 70.48 | 29.52 |
| validation | 70.49 | 29.51 |

### Language distribution by split (%)

| | English | Hindi | Hinglish | Unknown |
|---|---:|---:|---:|---:|
| test | 88.84 | 7.54 | 3.56 | 0.06 |
| train | 88.84 | 7.54 | 3.56 | 0.06 |
| validation | 88.83 | 7.54 | 3.57 | 0.06 |

### Synthetic-data distribution by split (%)

| | False | True |
|---|---:|---:|
| test | 95.8 | 4.2 |
| train | 95.56 | 4.44 |
| validation | 95.54 | 4.46 |

### Annotation tier distribution by split (%)

| | A | B |
|---|---:|---:|
| test | 7.15 | 92.85 |
| train | 7.01 | 92.99 |
| validation | 7.17 | 92.83 |

### Redistribution-status distribution by split (%)

| | assumed_lower_risk_synthetic | assumed_unverified | cleared_cc_by_4_0 |
|---|---:|---:|---:|
| test | 4.2 | 89.86 | 5.94 |
| train | 4.44 | 89.47 | 6.1 |
| validation | 4.46 | 89.06 | 6.48 |

## Known limitations

- This is a random stratified split over unique messages, not a template-held-out or source-held-out split. docs/PROJECT_PLAN.md Sec 7.2 suggests considering a separate source-held-out or template-held-out evaluation to measure generalization beyond familiar message templates - not built here, left as a documented future addition, not part of this first benchmark version.
- The 1,415 quarantined records (data/processed/canonical/indic_scambench_quarantine.csv) are excluded entirely from this split, per project policy (quarantined/ambiguous records must never enter supervised training or evaluation).
