# IndicScamBench

### Indic Language Scam and Phishing Detection

IndicScamBench is an open-source machine learning project focused on detecting scam and phishing messages across Indian language communication, including multilingual and code-mixed text.

The project explores transformer-based NLP approaches for distinguishing legitimate messages from potentially fraudulent ones, with an emphasis on English, Hindi, and Hinglish SMS-style communication.

The repository covers dataset preparation, preprocessing, model fine-tuning, evaluation, and experimentation with multilingual transformer architectures.

---

## 🎯 Project Objectives

- Develop machine learning solutions for SMS scam and phishing detection.
- Explore multilingual NLP for Indian language communication.
- Investigate the effectiveness of pretrained transformer architectures.
- Evaluate models on benign and scam/phishing message classification.
- Establish a foundation for extending scam detection to additional Indic languages.

## 🌐 Language Support

The current dataset and model development focus on:

- **English**
- **Hindi** (Devanagari script)
- **Hinglish** (Romanized Hindi-English code-mixed text)

Expanding language coverage is an important direction for future development.

## 📊 Dataset

The project uses the IndicScamBench dataset, developed as part of this initiative.

The dataset is based on the publicly available ScamShield dataset and undergoes preprocessing, cleaning, duplicate analysis, and label validation.

**Dataset statistics:**

| Attribute           | Details                  |
| ------------------- | ------------------------ |
| Total samples       | 75,678                   |
| Training samples    | 69,286                   |
| Validation samples  | 8,192                    |
| Test samples        | 8,202                    |
| Languages           | English, Hindi, Hinglish |
| Benign label        | 0                        |
| Scam/Phishing label | 1                        |
| Unresolved label    | -1                       |

Unresolved samples are excluded from supervised model training.

**Explore the dataset:**
[IndicScamBench on Hugging Face](https://huggingface.co/datasets/deepgoenka/IndicScamBench)

## 🤖 Fine-Tuned Model

A multilingual classification model has been fine-tuned using the IndicScamBench dataset.

**Current model:** XLM-RoBERTa-base

The model is designed for binary classification:

- `0` – Benign
- `1` – Scam / Phishing

**Model Performance:**

| Metric         |  Score |
| -------------- | -----: |
| Accuracy       | 98.77% |
| Scam Precision | 97.56% |
| Scam Recall    | 98.27% |
| Scam F1-Score  | 97.92% |
| Macro F1-Score | 98.52% |

The model was also evaluated against other multilingual transformer architectures, including MuRIL and IndicBERTv2.

**Explore the fine-tuned model:**
[IndicScamBench-XLM-RoBERTa](https://huggingface.co/deepgoenka/IndicScamBench-XLM-RoBERTa)

## 🛠️ Technology Stack

- **Programming Language:** Python
- **Deep Learning:** PyTorch
- **NLP Framework:** Hugging Face Transformers
- **Model Architecture:** XLM-RoBERTa
- **Dataset Management:** Hugging Face Datasets
- **Experimentation:** Scikit-learn
- **Environment & Dependency Management:** uv
- **Version Control:** Git and GitHub

## 📁 Repository Structure

The repository is organized around dataset preparation, model development, and evaluation.

```text
IndicScamBench/
│
├── data/                 # Dataset-related resources
├── notebooks/            # Exploratory analysis and experiments
├── src/                  # Source code
├── configs/              # Configuration files
├── outputs/              # Training and evaluation outputs
│
├── pyproject.toml        # Project dependencies and configuration
├── uv.lock               # Dependency lock file
├── .gitignore
└── README.md
```

*Note: The structure above represents the intended organization; adjust it to match the actual repository contents.*

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- Git
- uv

### 1. Clone the repository

```bash
git clone https://github.com/deepgoenka/IndicScamBench.git

cd IndicScamBench
```

### 2. Install uv

If uv is not already installed, follow the official installation instructions:

[https://docs.astral.sh/uv/getting-started/installation/](https://docs.astral.sh/uv/getting-started/installation/)

### 3. Install dependencies

```bash
uv sync
```

### 4. Activate the environment

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

## 🔬 Methodology

The project follows a structured machine learning workflow:

1. **Dataset Collection:** Obtain SMS-style benign and scam/phishing messages.
2. **Data Cleaning:** Handle missing values, duplicates, inconsistent labels, and unresolved samples.
3. **Exploratory Data Analysis:** Examine class distributions and language composition.
4. **Dataset Preparation:** Prepare training, validation, and test splits.
5. **Model Selection:** Explore multilingual pretrained transformer architectures.
6. **Fine-Tuning:** Adapt selected transformer models for binary text classification.
7. **Evaluation:** Measure accuracy, precision, recall, F1-score, and other relevant metrics.
8. **Model Publication:** Publish the fine-tuned model on Hugging Face.

## 📈 Evaluation

Model evaluation focuses on:

- Accuracy
- Precision
- Recall
- F1-score
- Macro F1-score
- Confusion matrix
- Classification performance across supported languages

Particular attention is given to scam-class recall and F1-score because missing fraudulent messages is an important concern in scam detection.

## ⚠️ Limitations

- The current language coverage is limited to English, Hindi, and Hinglish.
- Dataset distributions may not represent real-world scam prevalence.
- Performance on unseen scam campaigns and evolving fraud patterns may differ.
- High aggregate test performance does not guarantee equivalent performance across individual languages or message categories.
- The model is intended for research and experimentation, not as a standalone production fraud detection system.

## 🔮 Future Work

- Expand support for additional Indian languages.
- Improve detection of code-mixed and transliterated messages.
- Explore additional multilingual and Indic-specific transformer architectures.
- Improve robustness against unseen scam and phishing patterns.
- Investigate cross-lingual generalization.
- Explore deployment through lightweight inference pipelines and APIs.

## 🤝 Contributions

Contributions, suggestions, and discussions are welcome!

If you would like to contribute:

1. Fork this repository.
2. Create a new feature branch.
3. Implement your changes.
4. Submit a pull request with a clear description.

For major changes, please open an issue first to discuss the proposed improvements.

## 📜 License

The project source code and dataset are subject to their respective licenses. Please refer to the repository's license file and the Hugging Face dataset card for applicable terms before redistribution or reuse.

## 👨‍💻 Author

**Deep Kumar Goenka**

- GitHub: [@deepgoenka](https://github.com/deepgoenka)
- Hugging Face: [@deepgoenka](https://huggingface.co/deepgoenka)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/deepkumargoenka/)

---

⭐ If you find this project useful, consider giving the repository a star!

**Building towards safer digital communication through multilingual AI.**
