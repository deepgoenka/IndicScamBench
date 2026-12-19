# IndicScamBench — Master Project Blueprint & Execution Roadmap

**Project:** IndicScamBench  
**Category:** NLP / Multilingual AI / Cybersecurity / Trust & Safety  
**Primary focus:** Indian-language scam, phishing and smishing detection  
**Primary development environment:** Python 3.11, uv, Docker, VS Code  
**Primary distribution platform:** Hugging Face  
**Repository:** IndicScamBench  
**Project status:** Dataset auditing and conflict resolution in progress  
**Document purpose:** Single source of truth for project goals, architecture, execution, milestones and deliverables.

---

# 1. Project Vision

## 1.1 What are we building?

IndicScamBench aims to develop an open-source, multilingual benchmark and machine learning ecosystem for detecting scam and phishing messages targeting Indian users.

India has a rapidly growing digital ecosystem involving:
- UPI and digital payments.
- Internet banking and financial services.
- SMS and messaging applications.
- Telecom services.
- E-commerce and delivery services.
- Government and identity-related services.
- Social media and online marketplaces.

Users receive fraudulent messages designed to steal money, credentials, OTPs, personal information or gain unauthorized access to accounts.

Many existing spam and phishing detection datasets predominantly focus on English. There is a need for better evaluation and detection capabilities across Indian languages, regional language variations and code-mixed communication.

IndicScamBench aims to address this problem through:

1. Building a carefully audited dataset.
2. Creating reliable scam detection labels.
3. Developing a multilingual benchmark.
4. Training and fine-tuning transformer-based models.
5. Evaluating models across languages and scam categories.
6. Publishing datasets and models on Hugging Face.
7. Providing reproducible experiments and open-source tools.

## 1.2 Long-term objective

The long-term objective is to create a reliable foundation for Indian-language digital fraud detection.

The project should eventually support:

- SMS scam detection.
- Smishing detection.
- Phishing message detection.
- Hindi and Hinglish scam detection.
- Regional language scam detection.
- Code-mixed and transliterated text detection.
- Scam intent classification.
- Social engineering tactic classification.
- Explainable scam detection.
- Real-world inference through an API or lightweight application.

The initial research focus will be SMS and short-text messages. Email, URLs, chat conversations and other modalities can be considered in later extensions.

---

# 2. Project Scope and Research Questions

## 2.1 Primary task

Binary classification:

- `0` — Benign / Non-scam.
- `1` — Scam / Fraudulent message.

A scam message is one that attempts to deceive a recipient into transferring money, revealing credentials or OTPs, providing sensitive information, or taking an unauthorized action.

Important distinction:

**Spam and scam are not interchangeable.**

Examples:
- Legitimate telecom promotional messages may be spam but not scams.
- Marketing messages may be unsolicited but not fraudulent.
- A phishing message impersonating a bank is a scam.
- A fraudulent UPI payment request is a scam.
- A routine account balance notification is generally benign.

The project must preserve this distinction throughout annotation, dataset construction and model evaluation.

## 2.2 Research questions

The project should investigate:

**RQ1:** How effectively can multilingual transformer models identify scam messages in Indian-language contexts?

**RQ2:** How much does performance vary between English, Hindi and Hinglish?

**RQ3:** How does code-mixing and transliteration affect scam detection?

**RQ4:** Does multilingual fine-tuning outperform existing pretrained and zero-shot baselines?

**RQ5:** Can models identify different social-engineering strategies, such as urgency, fear, authority impersonation and financial pressure?

**RQ6:** How robust are models against previously unseen scam templates, paraphrases and message sources?

**RQ7:** Can lightweight models provide sufficiently accurate predictions for practical deployment?

---

# 3. Target Languages

## Initial development languages

| Language | Priority | Notes |
|---|---|---|
| English | High | Baseline and source-language evaluation |
| Hindi | High | Major Indic-language target |
| Hinglish | High | Hindi-English code-mixed text |

## Future expansion

- Bengali
- Tamil
- Telugu
- Marathi
- Gujarati
- Kannada
- Malayalam
- Punjabi
- Odia
- Urdu

Assamese and other Indian languages may be considered as additional extensions.

**Important:** Do not claim that the benchmark supports all these languages until genuine, sufficiently sized and quality-controlled data has been collected and evaluated for each language.

Language identification must also distinguish:
- Native-script text.
- Romanized Indian-language text.
- English.
- Code-mixed text.

---

# 4. Dataset Strategy

The dataset is the foundation of this project. Dataset quality, source traceability, licensing and leakage prevention take priority over model training.

## 4.1 Existing datasets and sources

### A. ScamShield dataset

Hugging Face source:

https://huggingface.co/datasets/sidzzz07/scamshield-dataset

This is an important existing source for the initial benchmark.

Original split statistics:

| Split | Records |
|---|---:|
| Train | 69,286 |
| Validation | 8,192 |
| Test | 8,202 |
| Total | 85,680 |

Languages include English, Hindi and Hinglish.

Original training language distribution:
- English: 61,058
- Hindi: 5,436
- Hinglish: 2,792

The source also contains social-engineering attributes, scam-intent information and metadata.

Important work already performed:
- Source inspection.
- Language distribution analysis.
- Label distribution analysis.
- Duplicate detection.
- Cross-split leakage audit.

The audit identified 27 exact normalized-message groups occurring across multiple splits, involving 54 records.

All 27 groups had consistent labels.

The original splits must be preserved for reproducibility. A separately constructed leakage-controlled evaluation setup must be created.

### B. Smishing Dataset

Original file:

`Combined-Labeled-Dataset.csv`

Location:

`data/raw/external/smishing_dataset/`

Original statistics:
- Total records: 84,863.
- Columns: `message`, `spam label`, `smishing label`.
- Two different label concepts are present.

This source has been a major focus of the current data-cleaning work.

The source contains:
- Duplicate messages.
- Conflicting smishing labels.
- Non-binary spam labels such as `Smishing`.
- Telecom notifications.
- Marketing messages.
- Legitimate service notifications.
- Potential phishing and fraudulent messages.

Its source-level licensing and provenance must be verified before redistribution.

### C. UCI SMS Spam Collection

Official source:

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

Original records: 5,574.

Existing comparison work found:
- 5,159 unique normalized original messages.
- 5,154 records overlapping with ScamShield.
- Five unique original messages unmatched.

Do not count overlapping messages as independent new samples.

The original UCI label is spam/ham, not necessarily scam/benign. Therefore, it must not automatically be treated as a scam detection ground truth.

### D. Additional sources

Other sources currently identified:

| Source | Records | Status |
|---|---:|---|
| Indian Telecom SMS | 1,627 | Provenance/license review |
| Kaggle Hindi Merged | 3,652 | Provenance/license review |
| Indian Cyber Scam Hinglish | 597 | Provenance/license review |
| Synthetic Tier C | 3,720 | Generation provenance review |
| Benchmark Ground Truth | 40 | Annotation and provenance review |

The source registry is maintained in:

`configs/source_registry.yaml`

This file must be updated whenever a source is added, removed or reclassified.

## 4.2 Dataset source policy

Every source must have:
- Original dataset name.
- Publisher.
- Original URL.
- License.
- Collection method.
- Original record count.
- Language coverage.
- Label definitions.
- Processing history.
- Redistribution permission.

Never assume that a dataset can be republished merely because it is publicly downloadable.

Where redistribution permission is unavailable, investigate whether derived annotations or separately licensed data can be released instead. Preserve attribution and comply with the original terms.

---

# 5. Current Dataset-Cleaning Progress

The following work has already been completed.

## 5.1 Smishing source audit

The original source contains 84,863 records.

A label-quality audit identified:
- Conflicting labels for identical normalized messages.
- Non-binary values in the spam label.
- Duplicate messages.
- Legitimate operator messages incorrectly classified as smishing in some occurrences.

## 5.2 Conflict review

A total of 45 conflicting message groups were identified, involving 171 original records.

A group-level manual review file was created:

`data/interim/smishing_conflict_groups_reviewed.csv`

Review outcome:

| Review result | Groups |
|---|---:|
| Benign (0) | 33 |
| Scam (1) | 9 |
| Unresolved (-1) | 3 |
| Total | 45 |

The unresolved groups must remain quarantined.

No majority voting should be used to resolve conflicting labels.

## 5.3 Conflict resolution

The conflict-resolution process produced:

| Category | Records |
|---|---:|
| Non-conflicting records | 84,692 |
| Resolved conflicting records | 162 |
| Quarantined conflicting records | 9 |
| Total | 84,863 |

Output files:

`data/processed/smishing/smishing_non_conflicting.csv`

`data/processed/smishing/smishing_conflicts_resolved.csv`

`data/processed/smishing/smishing_conflicts_quarantined.csv`

The resolved records contain the reviewed label in:

`smishing_label_reviewed`

The quarantined records contain unresolved review labels of `-1`.

## 5.4 Duplicate audit

The 84,692 non-conflicting records were checked for exact normalized duplicates.

Results:

| Metric | Value |
|---|---:|
| Records | 84,692 |
| Unique normalized messages | 74,022 |
| Duplicate groups | 5,713 |
| Records belonging to duplicate groups | 16,383 |
| Groups with consistent labels | 5,713 |
| Groups with conflicting labels | 0 |
| Missing smishing labels | 0 |

This means the dataset still requires canonical deduplication.

The expected number of records after retaining one canonical record per exact normalized-message group is 74,022.

The deduplication process must preserve:
- All original source row references.
- All original labels.
- Review decisions.
- Source provenance.
- Duplicate occurrence counts.

Do not simply drop duplicates and lose provenance.

## 5.5 Existing split-leakage audit

For ScamShield, 27 duplicate groups were identified across original train, validation and test splits.

| Split pair | Groups |
|---|---:|
| Train–Validation | 12 |
| Train–Test | 13 |
| Validation–Test | 2 |

The original source splits must be retained as an auditable baseline.

A new leakage-controlled dataset configuration must be created separately.

---

# 6. Data Quality and Annotation Policy

The existing policy file is:

`configs/data_quality_policy.yaml`

This should remain the central reference for all preprocessing decisions.

Core principles:

1. Never overwrite raw source data.
2. Preserve original message text.
3. Preserve original labels.
4. Normalize only for matching and duplicate detection.
5. Retain source provenance.
6. Quarantine ambiguous labels.
7. Never use majority voting to resolve label conflicts.
8. Distinguish spam, marketing and scams.
9. Keep synthetic and real-world data distinguishable.
10. Avoid leakage across evaluation splits.

## 6.1 Normalization

Use Unicode NFKC normalization.

For duplicate detection:
- Case-fold.
- Trim whitespace.
- Collapse repeated whitespace.
- Preserve punctuation and meaningful content unless a separate normalization experiment justifies changing it.

Keep both original and normalized messages.

Near-duplicate detection should initially flag potential matches rather than automatically merge them.

## 6.2 Annotation levels

Each record should ideally contain:

| Field | Description |
|---|---|
| text | Original message |
| normalized_text | Normalized matching representation |
| label | Binary scam label |
| language | English, Hindi, Hinglish, etc. |
| source_dataset | Original source |
| source_record_id | Original identifier or row reference |
| annotation_status | Original, reviewed, verified, weak |
| annotation_notes | Review explanation |
| scam_category | Optional scam category |
| social_engineering | Relevant tactics |
| is_synthetic | Whether the example is synthetic |

Only fields that are reliably supported by source information should be populated.

## 6.3 Label quality tiers

Introduce explicit annotation confidence levels:

- **Tier A:** Manually reviewed or independently verified.
- **Tier B:** High-confidence source annotation with documented definitions.
- **Tier C:** Weakly labeled or synthetic examples.

Keep these categories distinguishable.

Do not silently mix all three into a single gold-standard evaluation set.

---

# 7. Dataset Construction and Splitting

Once the source audits and cleaning are complete, construct the canonical dataset.

## 7.1 Required outputs

Create:

1. Canonical deduplicated dataset.
2. High-confidence manually reviewed subset.
3. Weakly labeled subset.
4. Synthetic subset.
5. Quarantine dataset.
6. Source and annotation audit reports.

## 7.2 Splitting methodology

The primary benchmark should use leakage-controlled splits.

Recommended initial proportions:

- Training: 80%
- Validation: 10%
- Test: 10%

However, the split must be stratified where feasible by:
- Scam label.
- Language.
- Source dataset.
- Annotation quality.

All exact duplicate messages must belong to one split only.

If near-duplicate clusters can be reliably identified, investigate grouping those as well.

Consider a separate source-held-out or template-held-out evaluation to measure generalization beyond familiar message templates.

Do not tune models against the final test set.

## 7.3 Multiple evaluation configurations

Publish two distinguishable evaluation settings:

**Configuration A — Original source splits**

Retain the upstream ScamShield split assignments for reproducibility.

**Configuration B — Leakage-controlled benchmark**

Construct new grouped splits after canonicalization and deduplication.

Report both separately. Never describe results from the original split as leakage-free.

---

# 8. Dataset Schema and Hugging Face Publication

The first major public deliverable is an IndicScamBench dataset repository on Hugging Face.

## 8.1 Proposed repository

`<HUGGINGFACE_USERNAME>/indic-scambench`

Final repository name to be confirmed.

## 8.2 Proposed dataset configurations

- `core`: Curated, canonical scam detection dataset.
- `high_confidence`: High-confidence reviewed examples.
- `weak_labels`: Weakly labeled examples.
- `synthetic`: Synthetic examples.
- `quarantine`: Unresolved records, only if appropriate for release.
- `original_splits`: Reproducibility-oriented source split data, subject to licensing.

Only publish configurations that have passed the licensing, quality and privacy checks.

## 8.3 Suggested record schema

```python
{
    "id": "ISC_000001",
    "text": "Your account has been suspended...",
    "label": 1,
    "language": "English",
    "source_dataset": "source_name",
    "source_record_id": "original_id",
    "annotation_status": "reviewed",
    "annotation_tier": "A",
    "scam_category": "account_phishing",
    "social_engineering": {
        "urgency": True,
        "fear": True,
        "authority_impersonation": True,
        "reward_bait": False,
        "financial_pressure": False
    },
    "is_synthetic": False
}
```

This is a proposed schema, not a requirement to invent missing annotations.

## 8.4 Dataset repository deliverables

- Hugging Face dataset repository.
- Dataset card (`README.md`).
- Dataset loading instructions.
- Data schema documentation.
- Label definitions.
- Source registry and attribution.
- Dataset statistics.
- Language distribution.
- Label distribution.
- Data quality report.
- Deduplication report.
- Split leakage report.
- Limitations and ethical considerations.
- Citation information.
- Version history.

Prefer Parquet for the canonical public dataset where appropriate, with CSV or JSONL for supplementary inspection and interchange.

Test that the published files load correctly using the Hugging Face Datasets library.

---

# 9. Model Development Strategy

Model development begins only after the first canonical dataset and its evaluation splits are stable.

The goal is to compare multiple approaches rather than train one model and declare it successful.

## 9.1 Baseline models

Start with inexpensive, interpretable baselines.

**Baseline 1: TF-IDF + Logistic Regression**

Purpose:
- Establish a classical NLP baseline.
- Identify how much performance can be achieved without deep learning.

**Baseline 2: TF-IDF + Linear SVM**

Purpose:
- Compare classical discriminative methods.

**Baseline 3: Multilingual pretrained transformer**

Candidates:
- XLM-RoBERTa.
- IndicBERT.
- MuRIL.

These are candidates, not guaranteed winners. Check model licenses, language coverage, tokenizer behavior and hardware requirements.

## 9.2 Fine-tuning experiments

Fine-tune suitable pretrained models for binary classification.

Candidate experiments:

| Experiment | Model family |
|---|---|
| E1 | XLM-RoBERTa |
| E2 | IndicBERT |
| E3 | MuRIL |
| E4 | mBERT |
| E5 | Best-performing lightweight multilingual model |

Prioritize models with actual Hindi and relevant Indic-language support.

For each experiment, document:
- Base checkpoint.
- Tokenizer.
- Dataset version.
- Training configuration.
- Random seed.
- Hyperparameters.
- Hardware.
- Training time.
- Validation performance.
- Final test performance.

## 9.3 Advanced experiments

After establishing reliable baselines:

- Class-weighted training.
- Focal loss if justified by experiments.
- Data augmentation.
- Back-translation.
- Transliteration augmentation.
- Code-mixed text augmentation.
- Hard-negative mining.
- Domain adaptation.
- Parameter-efficient fine-tuning using LoRA.
- Cross-language transfer learning.

Do not introduce every technique simultaneously. Run controlled experiments to identify what actually improves performance.

## 9.4 Model selection

Select the final model based on:
- Scam recall.
- Precision.
- F1-score.
- PR-AUC.
- False-positive rate.
- Per-language performance.
- Inference latency.
- Model size.

For scam detection, false negatives and false positives have different operational costs. Report both rather than relying solely on accuracy.

---

# 10. Model Evaluation and Benchmarking

Evaluation is one of the most important research deliverables.

## 10.1 Overall metrics

Report:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Macro-F1.
- PR-AUC.
- ROC-AUC.
- Confusion matrix.
- False-positive rate.
- False-negative rate.

## 10.2 Language-wise evaluation

Report metrics separately for:
- English.
- Hindi.
- Hinglish.
- Every additional language that meets the minimum evaluation requirements.

Do not allow strong English performance to conceal poor Hindi or Hinglish performance.

## 10.3 Category-wise evaluation

Where annotations are available, evaluate:
- Bank impersonation.
- UPI/payment fraud.
- KYC and account suspension scams.
- OTP theft.
- Delivery scams.
- Lottery and reward scams.
- Job scams.
- Investment scams.
- Government impersonation.
- Telecom-related scams.

Categories must be based on actual annotation evidence.

## 10.4 Robustness evaluation

Include:
- Unseen scam templates.
- Unseen source datasets.
- Spelling variations.
- Transliteration variations.
- Code-mixing.
- Obfuscated URLs.
- Short messages.
- Long messages.
- Benign promotional messages.
- Legitimate financial and telecom notifications.

## 10.5 Error analysis

For every final model:
- Inspect false positives.
- Inspect false negatives.
- Identify language-specific failures.
- Identify recurring scam patterns missed by the model.
- Investigate legitimate notifications incorrectly flagged as scams.

Publish an error-analysis report.

---

# 11. Hugging Face Model Publication

The second major public deliverable is one or more model repositories.

Proposed names:

`<HUGGINGFACE_USERNAME>/indic-scambench-xlm-roberta`

`<HUGGINGFACE_USERNAME>/indic-scambench-indicbert`

Names will depend on the actual selected models.

Each model repository should include:
- Model weights.
- Tokenizer.
- Model card.
- Intended use.
- Supported languages.
- Training dataset reference and version.
- Training procedure.
- Evaluation metrics.
- Language-wise results.
- Limitations.
- License.
- Inference examples.

The model card must accurately describe what the model can and cannot do.

Do not market the model as a guaranteed fraud detector.

---

# 12. Inference and Application Development

After dataset and model publication, create an easy-to-use inference interface.

## 12.1 Python inference package

Provide a simple interface:

```python
from indic_scambench import ScamDetector

detector = ScamDetector.from_pretrained(
    "<username>/indic-scambench-model"
)

result = detector.predict(
    "Your bank account will be blocked..."
)

print(result)
```

Expected output:

```python
{
    "label": "scam",
    "scam_probability": 0.97,
    "language": "English",
    "confidence": "high"
}
```

The example probability is illustrative, not an actual model result.

Confidence thresholds must be calibrated on validation data.

## 12.2 API

Develop a FastAPI service with:

`POST /predict`

`POST /predict/batch`

`GET /health`

`GET /model-info`

The API should return the prediction, probability, detected language and model version.

## 12.3 Optional demonstration interface

A lightweight Streamlit application can demonstrate:
- Single-message detection.
- Batch CSV detection.
- Scam probability.
- Language information.
- Explanation of potential warning indicators.

The application is optional and secondary to the research deliverables.

---

# 13. Research and Publication Strategy

IndicScamBench should be developed with the possibility of a research paper in mind.

Potential paper direction:

**IndicScamBench: A Multilingual Benchmark for Scam and Phishing Detection in Indian Languages**

Possible contributions:

1. A carefully curated multilingual scam detection dataset.
2. A documented annotation and quality-control methodology.
3. Leakage-controlled evaluation.
4. Comparative analysis of multilingual transformer models.
5. Language-wise and code-mixed performance analysis.
6. Robustness evaluation against unseen scam patterns.

Potential research outputs:
- Technical report.
- Dataset paper.
- Benchmark paper.
- Model evaluation paper.
- Open-source software release.

Do not claim novelty merely because multiple datasets have been merged. The contribution must be supported by the quality of the benchmark, annotation, experimental design and findings.

---

# 14. Repository Architecture

The repository should gradually evolve toward the following organization.

```text
IndicScamBench/
│
├── configs/
│   ├── source_registry.yaml
│   ├── data_quality_policy.yaml
│   ├── dataset_schema.yaml
│   ├── language_config.yaml
│   ├── training_config.yaml
│   └── evaluation_config.yaml
│
├── data/
│   ├── raw/
│   │   └── external/
│   ├── interim/
│   ├── processed/
│   │   ├── smishing/
│   │   ├── scamshield/
│   │   ├── canonical/
│   │   └── splits/
│   └── .cache/
│
├── notebooks/
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_label_analysis.ipynb
│   ├── 03_language_analysis.ipynb
│   ├── 04_model_baselines.ipynb
│   └── 05_error_analysis.ipynb
│
├── src/
│   └── indic_scambench/
│       ├── analysis/
│       ├── data/
│       ├── preprocessing/
│       ├── annotation/
│       ├── dataset/
│       ├── models/
│       ├── training/
│       ├── evaluation/
│       ├── inference/
│       └── api/
│
├── tests/
│   ├── test_normalization.py
│   ├── test_deduplication.py
│   ├── test_labels.py
│   ├── test_dataset_schema.py
│   ├── test_splits.py
│   └── test_inference.py
│
├── reports/
│   ├── data_quality/
│   ├── duplicate_audits/
│   ├── leakage_audits/
│   ├── annotation/
│   ├── benchmark/
│   └── error_analysis/
│
├── scripts/
│   ├── audit_data.py
│   ├── build_dataset.py
│   ├── create_splits.py
│   ├── train.py
│   ├── evaluate.py
│   └── publish_hf.py
│
├── docs/
│   ├── PROJECT_PLAN.md
│   ├── DATA_DICTIONARY.md
│   ├── ANNOTATION_GUIDELINES.md
│   ├── DATASET_CARD_DRAFT.md
│   ├── MODEL_CARD_DRAFT.md
│   └── EXPERIMENT_LOG.md
│
├── pyproject.toml
├── uv.lock
├── Dockerfile
├── docker-compose.yml
├── .gitignore
├── LICENSE
└── README.md
```

This is the target architecture, not a requirement to create all directories immediately. Preserve the current working code and migrate incrementally.

Raw datasets, private credentials, model caches, large generated files and unpublished licensed data must not accidentally enter Git.

---

# 15. Development Standards

## Environment

- Python 3.11.
- uv for dependency management.
- Docker for reproducible execution.
- VS Code for development.
- Git and GitHub for version control.
- Hugging Face Hub for public datasets and models.

## Code quality

Use:
- Ruff for linting and formatting.
- Pytest for testing.
- Mypy for static type checking.
- Type hints.
- Clear module separation.
- Structured logging.
- Configuration-driven pipelines.

## Engineering principles

1. No uncontrolled modification of raw data.
2. No hardcoded machine-specific paths.
3. No unexplained data transformations.
4. Every major pipeline step must be reproducible.
5. Every dataset release must have a version.
6. Every experiment must have a configuration and log.
7. Every public artifact must have appropriate documentation.
8. Training and evaluation must be independent of exploratory notebooks.

Use CLI commands and Python modules for production workflows. Notebooks should primarily be used for exploration and visualization.

---

# 16. Execution Roadmap and Milestones

## Phase 0 — Project foundation

**Status: Partially completed**

Deliverables:
- Git repository.
- Python package.
- Docker environment.
- uv environment.
- Source registry.
- Data-quality policy.
- Project documentation.

## Phase 1 — Source auditing

**Status: Substantially completed; remaining source verification**

Tasks:
- Audit all source datasets.
- Verify original label meanings.
- Check licensing and provenance.
- Analyze missing values.
- Analyze label distributions.
- Detect exact duplicates.
- Detect cross-split leakage.
- Generate source-level reports.

Exit criteria:
- Every source has documented provenance.
- Every source has a documented label mapping decision.
- Redistribution restrictions are understood.

## Phase 2 — Data cleaning and annotation

**Status: In progress**

Completed:
- Smishing label-quality audit.
- 45 conflicting groups identified.
- Manual group review completed.
- 42 groups resolved.
- 3 groups quarantined.
- 162 conflicting records assigned reviewed labels.
- Duplicate audit of 84,692 non-conflicting records.

Remaining:
- Complete canonical deduplication.
- Preserve occurrence-level provenance.
- Audit the other source datasets.
- Verify binary labels.
- Review source-specific weak labels.
- Establish annotation tiers.
- Create annotation guidelines.
- Validate the final schema.

Exit criteria:
- No unexplained label conflicts in the canonical training data.
- Unresolved records excluded from supervised training.
- Every released record has traceable provenance.
- Duplicate groups have one canonical training representation.

## Phase 3 — Canonical dataset construction

Tasks:
- Merge eligible sources.
- Normalize text.
- Map source labels only after reviewing their definitions.
- Remove exact duplicate leakage.
- Preserve source IDs.
- Create annotation tiers.
- Separate synthetic examples.
- Generate dataset statistics.
- Create leakage-controlled splits.
- Run automated validation.

Exit criteria:
- Reproducible dataset-building pipeline.
- Stable canonical schema.
- No exact duplicate group across splits.
- Language and label distributions documented.
- Test set frozen.

## Phase 4 — Hugging Face dataset release

Tasks:
- Finalize public release scope.
- Resolve licensing.
- Convert canonical data into suitable public formats.
- Create Dataset Card.
- Create loading examples.
- Publish dataset.
- Verify loading and Dataset Viewer.
- Tag the first release.

Exit criteria:
- Publicly accessible, documented dataset repository.
- Correct license and attribution.
- Reproducible loading.
- Dataset version recorded.

## Phase 5 — Baseline modeling

Tasks:
- TF-IDF + Logistic Regression.
- TF-IDF + Linear SVM.
- Pretrained multilingual model baseline.
- Evaluate on frozen splits.
- Generate confusion matrices.
- Record language-wise metrics.

Exit criteria:
- Reproducible baseline results.
- Experiment logs.
- Initial error analysis.

## Phase 6 — Transformer fine-tuning

Tasks:
- Fine-tune XLM-RoBERTa.
- Fine-tune IndicBERT.
- Fine-tune MuRIL where suitable.
- Compare training strategies.
- Tune hyperparameters using validation data.
- Evaluate the best configurations.

Exit criteria:
- Comparative experiment report.
- Selected model.
- Complete training configuration.

## Phase 7 — Advanced benchmarking

Tasks:
- Language-wise evaluation.
- Cross-source evaluation.
- Unseen-template evaluation.
- Code-mixing robustness.
- Transliteration robustness.
- Class imbalance analysis.
- False-positive and false-negative analysis.
- Calibration analysis.

Exit criteria:
- Full benchmark report.
- Documented model limitations.
- Defensible final results.

## Phase 8 — Hugging Face model release

Tasks:
- Export model and tokenizer.
- Create Model Card.
- Publish model weights.
- Document inference.
- Publish evaluation metrics.
- Tag model version.
- Verify loading using `from_pretrained()`.

Exit criteria:
- Public model repository.
- Reproducible inference.
- Complete documentation.

## Phase 9 — Inference package and demo

Tasks:
- Python inference package.
- FastAPI service.
- Batch prediction.
- Optional Streamlit interface.
- Docker deployment.
- Integration tests.

Exit criteria:
- A working end-to-end inference workflow.

## Phase 10 — Research publication

Tasks:
- Consolidate related work.
- Formulate research contributions.
- Document methodology.
- Prepare tables and figures.
- Report experiments.
- Discuss limitations.
- Prepare reproducibility materials.
- Submit to an appropriate research venue.

Exit criteria:
- Complete technical report or research manuscript.

---

# 17. Final Project Deliverables

The project will be considered substantially complete when the following deliverables exist.

| ID | Deliverable | Priority |
|---|---|---|
| D1 | Audited source registry | Critical |
| D2 | Data-quality and annotation policy | Critical |
| D3 | Canonical deduplicated dataset | Critical |
| D4 | Leakage-controlled benchmark splits | Critical |
| D5 | Dataset documentation and reports | Critical |
| D6 | Public Hugging Face dataset | Critical |
| D7 | Classical ML baselines | High |
| D8 | Multilingual transformer models | High |
| D9 | Comparative benchmark report | Critical |
| D10 | Public Hugging Face model | High |
| D11 | Python inference package | Medium |
| D12 | FastAPI service | Medium |
| D13 | Streamlit demonstration | Optional |
| D14 | Research paper or technical report | High |
| D15 | Reproducible Docker environment | High |

---

# 18. Success Criteria

Do not set arbitrary accuracy targets before the baseline experiments.

Instead, measure success using these criteria:

### Dataset success
- Transparent source provenance.
- Verified redistribution rights.
- Reliable annotation methodology.
- No exact duplicate leakage across splits.
- Documented language coverage.
- Reproducible preprocessing.

### Model success
- Better performance than classical baselines.
- Strong scam recall without an unacceptable false-positive rate.
- Transparent per-language performance.
- Robustness against unseen templates.
- Reproducible training and evaluation.

### Research success
- Clear research questions.
- Defensible methodology.
- Fair comparisons.
- Meaningful error analysis.
- Reproducible experiments.
- Open documentation.

### Engineering success
- Clean modular Python package.
- Automated tests.
- Reproducible Docker execution.
- Working Hugging Face integration.
- Easy-to-use inference interface.

---

# 19. Important Decisions and Things We Must Avoid

1. Do not train a model on the current raw merged datasets.
2. Do not assume that spam means scam.
3. Do not assume that a source's license permits redistribution.
4. Do not delete duplicate records without retaining their provenance.
5. Do not use majority voting for conflicting annotations.
6. Do not include unresolved records in supervised training.
7. Do not allow duplicate messages across benchmark splits.
8. Do not use synthetic examples as a substitute for real-world test data.
9. Do not tune against the test set.
10. Do not report only overall accuracy.
11. Do not claim support for languages without sufficient evaluation data.
12. Do not publish private or sensitive information.
13. Do not upload raw datasets to GitHub or Hugging Face without checking their redistribution terms.
14. Do not create unnecessary abstractions or prematurely build a complex application before the dataset is ready.

---

# 20. Immediate Next Steps

The current work should continue from the dataset-cleaning stage, not jump directly into model training.

The next sequence should be:

1. Review the existing conflict-resolution and deduplication scripts.
2. Verify that all 84,863 original Smishing records are accounted for exactly once across the three output categories.
3. Build a canonical deduplicated Smishing dataset containing 74,022 unique normalized messages, retaining complete provenance.
4. Validate that all duplicate groups have consistent reviewed labels.
5. Audit the ScamShield source independently and design the leakage-controlled version of its splits.
6. Compare Smishing and ScamShield for cross-source duplicate messages.
7. Audit all remaining datasets and their label definitions.
8. Resolve licensing and redistribution questions.
9. Decide which records are eligible for the public dataset.
10. Build the first complete IndicScamBench dataset version.
11. Freeze the first benchmark splits.
12. Publish the dataset.
13. Begin model baselines.

Do not skip ahead simply to get a model running.

---

# 21. Instructions for Claude Code

Claude Code will be the primary coding assistant for this repository.

It should follow these rules:

## First: understand before modifying

Before implementing anything:
- Inspect the repository.
- Read `README.md`.
- Read `configs/source_registry.yaml`.
- Read `configs/data_quality_policy.yaml`.
- Inspect existing source files.
- Inspect the reports.
- Inspect current Git status.
- Understand the existing data-processing pipeline.

Do not assume the proposed architecture has already been implemented.

## Second: preserve existing work

- Never overwrite raw datasets.
- Never delete reviewed annotation files.
- Never regenerate manual review files without preserving previous decisions.
- Never modify existing labels without a documented reason.
- Never discard source provenance.
- Never make destructive changes without explaining their impact.

## Third: work incrementally

For every milestone:

1. Explain the objective.
2. Explain the proposed implementation.
3. Identify the files that will change.
4. Implement one logical step.
5. Run relevant tests.
6. Show the output and explain it.
7. Verify the results.
8. Update documentation and progress.
9. Explain the next step.

Do not implement the entire project in one enormous change.

## Fourth: follow the development environment

- Use Python 3.11.
- Use uv, not pip.
- Use Docker where appropriate.
- Do not require sudo or root permissions.
- Avoid installing dependencies globally.
- Use the existing project virtual environment.
- Use Ruff, Pytest and Mypy.
- Avoid unnecessary GPU usage for data-cleaning operations.

## Fifth: maintain project documentation

Keep these documents updated:

- `docs/PROJECT_PLAN.md`
- `docs/DATA_DICTIONARY.md`
- `docs/ANNOTATION_GUIDELINES.md`
- `docs/EXPERIMENT_LOG.md`
- `reports/`

Record completed milestones and remaining work.

## Sixth: communicate honestly

Claude Code must distinguish:
- Completed.
- Partially completed.
- Pending.
- Blocked.
- Proposed.

Never claim a dataset has been validated, published or trained unless the corresponding operation was actually performed and verified.

---

# 22. Project End State

At the end of this project, IndicScamBench should provide:

**Dataset**
- A high-quality, documented Indian-language scam detection dataset.
- Transparent source provenance.
- Reviewed labels.
- Reproducible preprocessing.
- Leakage-controlled benchmark splits.
- Public Hugging Face dataset release, subject to licensing.

**Models**
- Classical ML baselines.
- Fine-tuned multilingual transformer models.
- Language-wise benchmark results.
- Robustness evaluation.
- Public Hugging Face model repositories.

**Software**
- Reusable Python package.
- Inference pipeline.
- API.
- Optional interactive demonstration.
- Docker-based reproducibility.

**Research**
- Dataset methodology.
- Comparative model evaluation.
- Error analysis.
- Technical report or research publication.

The guiding principle is:

**Build a trustworthy dataset first, establish a defensible benchmark second, develop models third, and deploy only after demonstrating reliable performance.**

IndicScamBench should be useful as both an open-source resource for the NLP community and a serious research contribution to multilingual cybersecurity.