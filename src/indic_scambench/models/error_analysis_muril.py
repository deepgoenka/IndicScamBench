"""Error analysis for Baseline E3 (fine-tuned MuRIL-base).

Phase 7 — extending error analysis (`docs/PROJECT_PLAN.md` §10.5) beyond
XLM-RoBERTa to the other two Phase 6 transformers. Reads the per-row
validation predictions dumped by baseline_muril.py and inspects actual
false positives / false negatives rather than only aggregate metrics.
"""

from pathlib import Path

import pandas as pd

from indic_scambench.models.common import format_examples

PREDICTIONS_PATH = Path("data/interim/baseline_muril_validation_predictions.csv")
REPORT_PATH = Path("reports/error_analysis_muril.md")
N_EXAMPLES = 15


def main():
    df = pd.read_csv(PREDICTIONS_PATH)

    false_positives = df[(df["label"] == 0) & (df["pred"] == 1)]
    false_negatives = df[(df["label"] == 1) & (df["pred"] == 0)]

    fp_by_language = false_positives["language"].value_counts()
    fn_by_language = false_negatives["language"].value_counts()

    print(f"Validation rows: {len(df)}")
    print(f"False positives (benign predicted as scam): {len(false_positives)}")
    print(f"False negatives (scam predicted as benign): {len(false_negatives)}")
    print()
    print("False positives by language:")
    print(fp_by_language.to_string())
    print()
    print("False negatives by language:")
    print(fn_by_language.to_string())

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    report = f"""# Error Analysis: Baseline E3 (Fine-tuned MuRIL-base)

Phase 7 — extending error analysis (`docs/PROJECT_PLAN.md` §10.5) to
MuRIL-base. Based on {len(df):,} validation rows and their predictions from
`baseline_muril.py`
(`data/interim/baseline_muril_validation_predictions.csv`).

- False positives (benign messages predicted as scam): **{len(false_positives)}** ({len(false_positives) / len(df):.2%} of validation)
- False negatives (scam messages predicted as benign): **{len(false_negatives)}** ({len(false_negatives) / len(df):.2%} of validation)

## False positives by language

{fp_by_language.to_string()}

## False negatives by language

{fn_by_language.to_string()}

## {N_EXAMPLES} false positives the model was most confident about

These are benign messages the model was *most sure* were scams (highest
`prob_scam`) — the most informative failures to look at, since
low-confidence errors are less concerning than confident ones.

{format_examples(false_positives, N_EXAMPLES, ascending=False)}

## {N_EXAMPLES} false negatives the model was most confident about

These are scam messages the model was *most sure* were benign (lowest
`prob_scam`) — i.e. the model's real predicted P(scam) for each, not
inverted or adjusted in any way.

{format_examples(false_negatives, N_EXAMPLES, ascending=True)}

## Qualitative observations

Reading the actual examples above (not just the counts) surfaces two
distinct, concrete patterns.

**A cluster of clearly benign "forward"-style messages appears to be
gold-labeled scam.** Among the highest-confidence false negatives,
`ISC_007143` ("A small dot can stop a big sentence..."), `ISC_007178`
("The ups and downs in life are what make us who we are..."), `ISC_007123`
("What is status? Its spending the money which we dont have..."), and
`ISC_007191` ("Start by doing whats necessary...") are all generic
inspirational/motivational quote-forward texts with no scam content
whatsoever, yet are labeled `label=1` (scam) in the dataset. Also in this
group: `ISC_001385` ("For sale - arsenal dartboard...", a classified ad),
`ISC_005320` (a religious blessing/prayer-forward message), and
`ISC_006907` (a public-health Ebola-awareness message) — none of these read
as scam attempts. The four quote-messages' consecutive `ISC_0071xx` IDs
suggest they may come from the same batch/source tag rather than being
independent labeling mistakes. `ISC_007123` shows up again, with the same
`prob_scam≈0.000`, in `reports/error_analysis_indicbertv2.md`'s false
negatives — the same model-confident disagreement from a second,
independently fine-tuned model, which is more evidence this is a label
issue rather than noise specific to one model.

**A smaller set of false positives look like genuine phishing templates
mislabeled benign**, consistent with what `reports/error_analysis_xlmr.md`
already flagged for XLM-RoBERTa: `ISC_019641` ("Your delivery have be
return to your local PostOffice branch due to an unpaid parcel fee...") is
a textbook parcel-delivery-fee phishing template, and `ISC_050063` ("NAB
ALERT Your NAB acces S will be lock if you do not Authorise your
device...") reads as a bank-account-lock phishing message, yet both are
labeled benign. `ISC_019641` also appears in
`reports/error_analysis_indicbertv2.md`'s false positives with the same
pattern — again, a second model independently flagging the same record.

The remaining false positives (e.g. `ISC_005925` an Airtel data-bonus
promo, `ISC_009753`/`ISC_008880`/`ISC_008187` free-SMS/chat-site
invitations, `ISC_052114` a DND-activation confirmation) and the remaining
false negatives (e.g. `ISC_012985`, `ISC_014358`, `ISC_016161` — garbled
but recognizable parcel/KYC/PAN-card phishing templates the model likely
missed due to the heavy spelling corruption) look like more ordinary model
behavior: reasonable promotional-vs-scam boundary confusion, or genuine
misses on badly garbled text.

**This is not a label change being made here** — per project policy, labels
are never silently altered, and this file only reports what the *existing*
canonical labels and model predictions say. The cross-model-consistent
examples above (same record, same disagreement, independently flagged by
two separately fine-tuned models) are a stronger candidate for a future
manual label-quality spot-check than a single model's errors would be on
their own — still not acted on in this pass.

## Caveats

- Counts are on the `validation` split only; the frozen `test` split was not
  touched, per §7.2/§19.
- Single saved prediction run, not averaged over multiple seeds.
- No scam-category or social-engineering-tactic labels exist yet to break
  errors down further (`docs/PROJECT_PLAN.md` §10.3, blocked pending new
  annotation work).
- The qualitative observations above are illustrative spot-checks of a
  handful of examples, not a systematic label audit — drawing firm
  conclusions from them would require a dedicated manual review pass.
"""
    REPORT_PATH.write_text(report)
    print(f"\nWrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
