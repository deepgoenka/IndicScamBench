"""Phase 8 (docs/PROJECT_PLAN.md §11): final fine-tuned IndicBERTv2.

The deliberate, one-time exception to "never touch the frozen test split":
this is the final training+evaluation run for the model to be published to
the Hugging Face Hub as `<HUGGINGFACE_USERNAME>/indic-scambench-indicbertv2`.
Same hyperparameters as the Phase 6 baseline (`baseline_indicbertv2.py`),
but trains once more, saves the actual checkpoint, and evaluates on
`test.parquet` instead of `validation.parquet`.

Uses `ai4bharat/IndicBERTv2-MLM-only` with `use_safetensors=True`, same
safe-checkpoint-format reasoning as the Phase 6 baseline.

Pin a GPU before running, e.g.:
    CUDA_VISIBLE_DEVICES=2 python3 -m src.indic_scambench.models.final_indicbertv2
"""

from pathlib import Path

from indic_scambench.models.final_common import run_final_finetune

MODEL_NAME = "ai4bharat/IndicBERTv2-MLM-only"
CHECKPOINT_DIR = Path("data/models/indicbertv2_final")
CACHE_DIR = Path("data/.cache/indicbertv2_final_run")
REPORT_PATH = Path("reports/final_indicbertv2_test_eval.md")
PREDICTIONS_PATH = Path("data/interim/final_indicbertv2_test_predictions.csv")


def main():
    run_final_finetune(
        model_name=MODEL_NAME,
        title="Final Model: Fine-tuned IndicBERTv2 (Phase 8)",
        phase_line="Phase 8 final model run (`docs/PROJECT_PLAN.md` §11), for Hub publication.",
        checkpoint_dir=CHECKPOINT_DIR,
        cache_dir=CACHE_DIR,
        report_path=REPORT_PATH,
        predictions_path=PREDICTIONS_PATH,
        use_safetensors=True,
    )


if __name__ == "__main__":
    main()
