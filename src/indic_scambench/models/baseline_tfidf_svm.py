"""Baseline 2 (Phase 5, docs/PROJECT_PLAN.md §9.1): TF-IDF + Linear SVM.

Same evaluation protocol as Baseline 1 (train on train.parquet, evaluate
on validation.parquet only, test stays frozen per §7.2/§19) — the only
difference is the classifier, for a direct comparison between two
classical linear approaches.
"""

from pathlib import Path

from sklearn.metrics import confusion_matrix
from sklearn.svm import LinearSVC

from indic_scambench.models.common import (
    RANDOM_STATE,
    fit_tfidf,
    load_splits,
    overall_metrics,
    per_language_metrics,
    top_words,
    write_baseline_report,
)

REPORT_PATH = Path("reports/baseline_tfidf_svm.md")


def main():
    train, validation = load_splits()

    vectorizer, X_train = fit_tfidf(train["text"])
    X_val = vectorizer.transform(validation["text"])

    model = LinearSVC(random_state=RANDOM_STATE)
    model.fit(X_train, train["label"])

    y_pred = model.predict(X_val)
    y_true = validation["label"].to_numpy()

    overall = overall_metrics(y_true, y_pred)
    by_language = per_language_metrics(validation, y_pred)
    cm = confusion_matrix(y_true, y_pred)
    top_scam_words, top_benign_words = top_words(
        vectorizer.get_feature_names_out(), model.coef_[0]
    )

    print("Overall metrics (validation split):")
    for k, v in overall.items():
        print(f"  {k}: {v:.4f}")
    print()
    print("Per-language metrics:")
    print(by_language.to_string(index=False))
    print()
    print("Confusion matrix (rows=true, cols=pred, order=[benign, scam]):")
    print(cm)

    write_baseline_report(
        report_path=REPORT_PATH,
        title="Baseline 2: TF-IDF + Linear SVM",
        model_line=f"`sklearn.svm.LinearSVC(random_state={RANDOM_STATE})`.",
        train=train,
        validation=validation,
        overall=overall,
        by_language=by_language,
        cm=cm,
        top_scam_words=top_scam_words,
        top_benign_words=top_benign_words,
    )


if __name__ == "__main__":
    main()
