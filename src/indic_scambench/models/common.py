"""Shared utilities for Phase 5 baseline models (docs/PROJECT_PLAN.md §9).

All baselines train on `train.parquet`, evaluate on `validation.parquet`
only, and never touch `test.parquet` (frozen per §7.2/§19).
"""

from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support

DATA_DIR = Path("data/processed/huggingface_release")
RANDOM_STATE = 42
TOP_N_WORDS = 20


def load_splits() -> tuple[pd.DataFrame, pd.DataFrame]:
    train = pd.read_parquet(DATA_DIR / "train.parquet")
    validation = pd.read_parquet(DATA_DIR / "validation.parquet")
    return train, validation


def fit_tfidf(train_texts: pd.Series):
    vectorizer = TfidfVectorizer()
    X_train = vectorizer.fit_transform(train_texts)
    return vectorizer, X_train


def overall_metrics(y_true, y_pred) -> dict:
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average="binary", pos_label=1, zero_division=0
    )
    _, _, macro_f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average="macro", zero_division=0
    )
    accuracy = (y_true == y_pred).mean()
    return {
        "accuracy": accuracy,
        "precision_scam": precision,
        "recall_scam": recall,
        "f1_scam": f1,
        "macro_f1": macro_f1,
    }


def per_language_metrics(df: pd.DataFrame, y_pred) -> pd.DataFrame:
    df = df.assign(pred=y_pred)
    rows = []
    for language, group in df.groupby("language"):
        m = overall_metrics(group["label"].to_numpy(), group["pred"].to_numpy())
        rows.append({"language": language, "n": len(group), **m})
    return pd.DataFrame(rows).sort_values("n", ascending=False)


def format_table(df: pd.DataFrame, float_cols: list[str]) -> str:
    df = df.copy()
    for col in float_cols:
        df[col] = df[col].map(lambda v: f"{v:.3f}")
    header = "| " + " | ".join(df.columns) + " |"
    sep = "|" + "|".join(["---"] * len(df.columns)) + "|"
    body = "\n".join(
        "| " + " | ".join(str(v) for v in row) + " |" for row in df.to_numpy()
    )
    return "\n".join([header, sep, body])


def format_examples(df: pd.DataFrame, n: int, ascending: bool) -> str:
    if df.empty:
        return "_None in this split._"
    sample = df.sort_values("prob_scam", ascending=ascending).head(n)
    lines = []
    for _, row in sample.iterrows():
        lines.append(
            f"- `{row['id']}` [{row['language']}, prob_scam={row['prob_scam']:.3f}] "
            f"\"{row['text'][:200]}\""
        )
    return "\n".join(lines)


def top_words(feature_names, coefs, n: int = TOP_N_WORDS):
    top_scam_idx = coefs.argsort()[::-1][:n]
    top_benign_idx = coefs.argsort()[:n]
    top_scam = [(feature_names[i], coefs[i]) for i in top_scam_idx]
    top_benign = [(feature_names[i], coefs[i]) for i in top_benign_idx]
    return top_scam, top_benign

UNKNOWN_LANGUAGE_CAVEAT = """Note: the `Unknown`-language group (49 records project-wide, 5 in this
validation split) has very few examples and, in this split, contains **no
scam-labeled examples at all** — so `precision_scam`/`recall_scam` are
mathematically undefined there (shown as 0 via `zero_division=0`), and its
`macro_f1` is not comparable to the other rows: since no "scam" label is
present in either the true or predicted values for this subgroup,
scikit-learn's macro average silently collapses to averaging over just the
one label actually present (benign), which happens to be predicted
perfectly. Treat this row as not meaningfully evaluable, not as a genuine
100%-benign-detection result."""


def write_baseline_report(
    report_path: Path,
    title: str,
    model_line: str,
    train: pd.DataFrame,
    validation: pd.DataFrame,
    overall: dict,
    by_language: pd.DataFrame,
    cm,
    top_scam_words=None,
    top_benign_words=None,
    vectorizer_line: str | None = (
        "`sklearn.feature_extraction.text.TfidfVectorizer` (default settings), fit on train text only."
    ),
    phase_line: str = "Phase 5 baseline (`docs/PROJECT_PLAN.md` §9.1).",
    eval_split_name: str = "validation",
) -> None:
    report_path.parent.mkdir(parents=True, exist_ok=True)
    overall_df = pd.DataFrame([{"n": len(validation), **overall}])
    cm_df = pd.DataFrame(
        cm,
        index=["true_benign", "true_scam"],
        columns=["pred_benign", "pred_scam"],
    ).reset_index().rename(columns={"index": ""})

    if eval_split_name == "validation":
        frozen_split_line = "The frozen `test` split was not touched."
    else:
        frozen_split_line = (
            "**This is the frozen `test` split, evaluated here for the first "
            "and only time** — these are the final reported metrics; no "
            "further tuning follows this evaluation."
        )

    report = f"""# {title}

{phase_line} Trained on `train.parquet`
({len(train):,} rows), evaluated on `{eval_split_name}.parquet` ({len(validation):,} rows).
{frozen_split_line}
{f"{chr(10)}- Vectorizer: {vectorizer_line}" if vectorizer_line else ""}
- Model: {model_line}

## Overall metrics ({eval_split_name})

{format_table(overall_df, ["accuracy", "precision_scam", "recall_scam", "f1_scam", "macro_f1"])}

## Confusion matrix ({eval_split_name})

{format_table(cm_df, [])}

## Per-language metrics ({eval_split_name})

{format_table(by_language, ["accuracy", "precision_scam", "recall_scam", "f1_scam", "macro_f1"])}

{UNKNOWN_LANGUAGE_CAVEAT}
"""
    if top_scam_words is not None and top_benign_words is not None:
        report += f"""
## Top {TOP_N_WORDS} words most indicative of "scam"

{chr(10).join(f"- `{w}` ({c:+.3f})" for w, c in top_scam_words)}

## Top {TOP_N_WORDS} words most indicative of "benign"

{chr(10).join(f"- `{w}` ({c:+.3f})" for w, c in top_benign_words)}
"""
    report_path.write_text(report)
    print(f"\nWrote {report_path}")
