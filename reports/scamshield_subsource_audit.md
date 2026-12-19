# ScamShield Internal Sub-Source Audit

Generated from `sidzzz07/scamshield-dataset` (train + validation + test, 85680 total records).

## Indian_Telecom_SMS

- Total records: 2033
- Unique normalized messages: 2033
- Duplicate groups (within tag): 0
- Duplicate groups with label conflict: 0
- Missing text: 0
- Invalid is_scam values: 0
- Label distribution: {0: 1297, 1: 736}
- Language distribution: {'English': 2024, 'Hinglish': 9}

## Kaggle_Hindi_Merged

- Total records: 4567
- Unique normalized messages: 4567
- Duplicate groups (within tag): 0
- Duplicate groups with label conflict: 0
- Missing text: 0
- Invalid is_scam values: 0
- Label distribution: {0: 4474, 1: 93}
- Language distribution: {'Hindi': 4567}

## ysangam/Indian_Cyber_Scam_Hinglish

- Total records: 743
- Unique normalized messages: 743
- Duplicate groups (within tag): 0
- Duplicate groups with label conflict: 0
- Missing text: 0
- Invalid is_scam values: 0
- Label distribution: {1: 633, 0: 110}
- Language distribution: {'Hinglish': 693, 'English': 50}

## Synthetic_Tier_C

- Total records: 3720
- Unique normalized messages: 3720
- Duplicate groups (within tag): 0
- Duplicate groups with label conflict: 0
- Missing text: 0
- Invalid is_scam values: 0
- Label distribution: {0: 2716, 1: 1004}
- Language distribution: {'Hinglish': 1945, 'Hindi': 1775}

## Benchmark_Ground_Truth

- Total records: 45
- Unique normalized messages: 45
- Duplicate groups (within tag): 0
- Duplicate groups with label conflict: 0
- Missing text: 0
- Invalid is_scam values: 0
- Label distribution: {0: 32, 1: 13}
- Language distribution: {'English': 27, 'Hindi': 10, 'Hinglish': 8}

## Cross-tag duplicates

Same normalized message tagged under 2+ different `source_dataset` values within ScamShield.

- Total cross-tag duplicate groups (all 7 tags): 6
- ...involving at least one of the 5 target sub-sources: 2

- Tags: ('Benchmark_Ground_Truth', 'Smishing_Dataset') | Message: '25% discount - get ultra 50gb from mytelenor app in load of rs.675 https://telenor.page.link/2jaf to stop this promotion, send reg to 3627'
- Tags: ('Indian_Telecom_SMS', 'Smishing_Dataset') | Message: 'ok thanks'

## Independent upstream verification attempted for ysangam/Indian_Cyber_Scam_Hinglish

`ysangam/Indian_Cyber_Scam_Hinglish` is the only one of the 5 target sub-sources with a registry URL pointing to a dataset *outside* ScamShield (`configs/source_registry.yaml`). An attempt to fetch it directly (both via `datasets.load_dataset` and `huggingface_hub.HfApi.dataset_info`, with no auth token) failed with `RepositoryNotFoundError: 401 ... Repository Not Found`. This indicates the repo has been deleted, renamed, or made private since the registry entry was written — it is **not currently possible** to independently verify this sub-source against its claimed upstream. The 743 records embedded in ScamShield (tagged `ysangam/Indian_Cyber_Scam_Hinglish`) are therefore being treated, for now, as ScamShield-only content, same as the other 4 target tags.

## Cross-split duplicate records by source_dataset tag

How many records involved in the already-known 27 cross-split duplicate groups (`reports/scamshield_cross_split_duplicates.csv`) belong to each tag.

- Smishing_Dataset: 52 records
- UCI_SMS_Spam: 1 records
- Indian_Telecom_SMS: 1 records
