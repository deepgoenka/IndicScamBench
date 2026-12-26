"""Phase 8 (docs/PROJECT_PLAN.md §11): final fine-tuned XLM-RoBERTa-base.

The deliberate, one-time exception to "never touch the frozen test split":
this is the final training+evaluation run for the model to be published to
the Hugging Face Hub as `<HUGGINGFACE_USERNAME>/indic-scambench-xlm-roberta`.
Same hyperparameters as the Phase 5 baseline (`baseline_xlmr.py`), but
trains once more, saves the actual checkpoint, and evaluates on
`test.parquet` instead of `validation.parquet`.

Pin a GPU before running, e.g.:
    CUDA_VISIBLE_DEVICES=2 python3 -m src.indic_scambench.models.final_xlmr
"""

from pathlib import Path

from indic_scambench.models.final_common import run_final_finetune

MODEL_NAME = "FacebookAI/xlm-roberta-base"
CHECKPOINT_DIR = Path("data/models/xlmr_final")
CACHE_DIR = Path("data/.cache/xlmr_final_run")
REPORT_PATH = Path("reports/final_xlmr_test_eval.md")
PREDICTIONS_PATH = Path("data/interim/final_xlmr_test_predictions.csv")


def main():
    run_final_finetune(
        model_name=MODEL_NAME,
        title="Final Model: Fine-tuned XLM-RoBERTa-base (Phase 8)",
        phase_line="Phase 8 final model run (`docs/PROJECT_PLAN.md` §11), for Hub publication.",
        checkpoint_dir=CHECKPOINT_DIR,
        cache_dir=CACHE_DIR,
        report_path=REPORT_PATH,
        predictions_path=PREDICTIONS_PATH,
        use_safetensors=False,
    )


if __name__ == "__main__":
    main()
