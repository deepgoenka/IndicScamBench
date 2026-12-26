"""Shared training/evaluation logic for Phase 8 final model runs.

Unlike the Phase 5/6 baseline scripts (train on train.parquet, evaluate on
validation.parquet, test frozen), these are the deliberate, one-time
exception: they evaluate on the frozen `test.parquet` split for the first
and only time, as the final reported numbers for the two models being
published to the Hugging Face Hub (docs/PROJECT_PLAN.md §11). They also
save the actual model checkpoint (safetensors), which the Phase 5/6
baselines deliberately did not do (`save_strategy="no"`).
"""

from pathlib import Path

import numpy as np
import pandas as pd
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
    DATA_DIR,
    RANDOM_STATE,
    overall_metrics,
    per_language_metrics,
    write_baseline_report,
)

MAX_LENGTH = 128
NUM_EPOCHS = 2
BATCH_SIZE = 16
LEARNING_RATE = 2e-5


def load_train_and_test() -> tuple[pd.DataFrame, pd.DataFrame]:
    train = pd.read_parquet(DATA_DIR / "train.parquet")
    test = pd.read_parquet(DATA_DIR / "test.parquet")
    return train, test


def run_final_finetune(
    model_name: str,
    title: str,
    phase_line: str,
    checkpoint_dir: Path,
    cache_dir: Path,
    report_path: Path,
    predictions_path: Path,
    use_safetensors: bool = False,
) -> None:
    train, test = load_train_and_test()

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    def tokenize(batch):
        return tokenizer(batch["text"], truncation=True, max_length=MAX_LENGTH)

    train_ds = Dataset.from_pandas(train[["text", "label"]], preserve_index=False)
    test_ds = Dataset.from_pandas(test[["text", "label"]], preserve_index=False)
    train_ds = train_ds.map(tokenize, batched=True)
    test_ds = test_ds.map(tokenize, batched=True)
    train_ds = train_ds.rename_column("label", "labels")
    test_ds = test_ds.rename_column("label", "labels")

    model_kwargs = {"num_labels": 2}
    if use_safetensors:
        model_kwargs["use_safetensors"] = True
    model = AutoModelForSequenceClassification.from_pretrained(model_name, **model_kwargs)

    args = TrainingArguments(
        output_dir=str(cache_dir),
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
        eval_dataset=test_ds,
        processing_class=tokenizer,
    )

    trainer.train()

    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    trainer.save_model(str(checkpoint_dir))
    tokenizer.save_pretrained(str(checkpoint_dir))
    print(f"Saved final checkpoint + tokenizer to {checkpoint_dir}")

    predictions = trainer.predict(test_ds)
    y_pred = np.argmax(predictions.predictions, axis=1)
    y_true = test["label"].to_numpy()

    logits = torch.tensor(predictions.predictions)
    probs = torch.softmax(logits, dim=1).numpy()
    predictions_path.parent.mkdir(parents=True, exist_ok=True)
    pred_df = test.copy()
    pred_df["pred"] = y_pred
    pred_df["prob_scam"] = probs[:, 1]
    pred_df.to_csv(predictions_path, index=False)
    print(f"Wrote {predictions_path}")

    overall = overall_metrics(y_true, y_pred)
    by_language = per_language_metrics(test, y_pred)
    cm = confusion_matrix(y_true, y_pred)

    print("Overall metrics (FROZEN TEST split — final, one-time evaluation):")
    for k, v in overall.items():
        print(f"  {k}: {v:.4f}")
    print()
    print("Per-language metrics:")
    print(by_language.to_string(index=False))
    print()
    print("Confusion matrix (rows=true, cols=pred, order=[benign, scam]):")
    print(cm)

    write_baseline_report(
        report_path=report_path,
        title=title,
        model_line=(
            f"`{model_name}` fine-tuned for sequence classification "
            f"({NUM_EPOCHS} epochs, batch size {BATCH_SIZE}, lr {LEARNING_RATE}, "
            f"max_length {MAX_LENGTH}, random_state={RANDOM_STATE})."
        ),
        train=train,
        validation=test,
        overall=overall,
        by_language=by_language,
        cm=cm,
        vectorizer_line=None,
        phase_line=phase_line,
        eval_split_name="test",
    )
