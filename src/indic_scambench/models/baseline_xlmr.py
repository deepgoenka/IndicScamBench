"""Baseline 3 (Phase 5, docs/PROJECT_PLAN.md §9.1): fine-tuned XLM-RoBERTa-base.

A single lightweight fine-tuning run (not the full multi-model comparison
that Phase 6 will do later) to get one transformer-based number into the
baseline comparison table. Trains on train.parquet, evaluates on
validation.parquet only; test stays frozen per §7.2/§19.

Pin a GPU before running, e.g.:
    CUDA_VISIBLE_DEVICES=2 python3 -m src.indic_scambench.models.baseline_xlmr
"""

from pathlib import Path

import numpy as np
import torch
from datasets import Dataset
from sklearn.metrics import confusion_matrix
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
)

from indic_scambench.models.common import (
    RANDOM_STATE,
    load_splits,
    overall_metrics,
    per_language_metrics,
    write_baseline_report,
)

MODEL_NAME = "FacebookAI/xlm-roberta-base"
MAX_LENGTH = 128
NUM_EPOCHS = 2
BATCH_SIZE = 16
LEARNING_RATE = 2e-5
CACHE_DIR = Path("data/.cache/xlmr_baseline_run")
REPORT_PATH = Path("reports/baseline_xlmr.md")
PREDICTIONS_PATH = Path("data/interim/baseline_xlmr_validation_predictions.csv")


def main():
    train, validation = load_splits()

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    def tokenize(batch):
        return tokenizer(batch["text"], truncation=True, max_length=MAX_LENGTH)

    train_ds = Dataset.from_pandas(train[["text", "label"]], preserve_index=False)
    val_ds = Dataset.from_pandas(validation[["text", "label"]], preserve_index=False)
    train_ds = train_ds.map(tokenize, batched=True)
    val_ds = val_ds.map(tokenize, batched=True)
    train_ds = train_ds.rename_column("label", "labels")
    val_ds = val_ds.rename_column("label", "labels")

    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2)

    args = TrainingArguments(
        output_dir=str(CACHE_DIR),
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        learning_rate=LEARNING_RATE,
        eval_strategy="epoch",
        save_strategy="no",
        logging_steps=200,
        bf16=torch.cuda.is_available(),
        seed=RANDOM_STATE,
        report_to="none",
    )

    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=train_ds,
        eval_dataset=val_ds,
        processing_class=tokenizer,
    )

    trainer.train()

    predictions = trainer.predict(val_ds)
    y_pred = np.argmax(predictions.predictions, axis=1)
    y_true = validation["label"].to_numpy()

    logits = torch.tensor(predictions.predictions)
    probs = torch.softmax(logits, dim=1).numpy()
    PREDICTIONS_PATH.parent.mkdir(parents=True, exist_ok=True)
    pred_df = validation.copy()
    pred_df["pred"] = y_pred
    pred_df["prob_scam"] = probs[:, 1]
    pred_df.to_csv(PREDICTIONS_PATH, index=False)
    print(f"Wrote {PREDICTIONS_PATH}")

    overall = overall_metrics(y_true, y_pred)
    by_language = per_language_metrics(validation, y_pred)
    cm = confusion_matrix(y_true, y_pred)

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
        title="Baseline 3: Fine-tuned XLM-RoBERTa-base",
        model_line=(
            f"`{MODEL_NAME}` fine-tuned for sequence classification "
            f"({NUM_EPOCHS} epochs, batch size {BATCH_SIZE}, lr {LEARNING_RATE}, "
            f"max_length {MAX_LENGTH}, random_state={RANDOM_STATE})."
        ),
        train=train,
        validation=validation,
        overall=overall,
        by_language=by_language,
        cm=cm,
        vectorizer_line=None,
    )


if __name__ == "__main__":
    main()
