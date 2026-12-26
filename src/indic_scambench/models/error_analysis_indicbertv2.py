"""Error analysis for Baseline E2 (fine-tuned IndicBERTv2).

Phase 7 — extending error analysis (`docs/PROJECT_PLAN.md` §10.5) beyond
XLM-RoBERTa to the other two Phase 6 transformers. Reads the per-row
validation predictions dumped by baseline_indicbertv2.py and inspects actual
false positives / false negatives rather than only aggregate metrics.
"""

from pathlib import Path

import pandas as pd

from indic_scambench.models.common import format_examples

PREDICTIONS_PATH = Path("data/interim/baseline_indicbertv2_validation_predictions.csv")
REPORT_PATH = Path("reports/error_analysis_indicbertv2.md")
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
    report = f"""# Error Analysis: Baseline E2 (Fine-tuned IndicBERTv2)

Phase 7 — extending error analysis (`docs/PROJECT_PLAN.md` §10.5) to
IndicBERTv2. Based on {len(df):,} validation rows and their predictions from
`baseline_indicbertv2.py`
(`data/interim/baseline_indicbertv2_validation_predictions.csv`).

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

Reading the actual examples above (not just the counts) surfaces three
patterns, two of which corroborate findings already flagged for the other
two transformers and one that looks specific to IndicBERTv2.

**Cross-model-consistent gold-label candidates.** `ISC_019641` ("Your
delivery have be return to your local PostOffice branch due to an unpaid
parcel fee...", a textbook parcel-delivery phishing template) is labeled
benign here too, matching `reports/error_analysis_muril.md`. `ISC_009274`
("CONGRATULATIONS! You won the lottery...") and `ISC_080101` (a CARS24
car-selling promo) are labeled benign here as well, matching
`reports/error_analysis_xlmr.md`'s findings for XLM-RoBERTa. And
`ISC_007123` ("What is status? Its spending the money which we dont
have..." — a generic motivational quote, not scam content) is labeled scam
here too, matching the inspirational-quote-cluster finding in
`reports/error_analysis_muril.md`. Three separately fine-tuned models all
disagreeing with the same gold labels, on the same records, is stronger
evidence of a real label-quality issue than any one model's errors alone.

**A possible spam-vs-scam conflation cluster, specific to this model's
false negatives.** `ISC_026315` (a sunglasses clearance-sale promo),
`ISC_065116` (a coffee-brand introductory-offer promo), and `ISC_048776`
(a perfume discount-code promo mentioning a State Bank debit card) are all
labeled scam but read as ordinary retail/promotional spam rather than
fraud attempts — no urgency, no credential/payment request, no
impersonation. This lines up with a risk already documented in
`docs/PROJECT_STATUS.md`'s "Known data-quality issues": the project's own
policy says "do not conflate marketing/telecom notifications with scams,"
and these three look like candidate instances of exactly that conflation
in the source labels, not model errors.

**A broader false-positive net on ordinary personal/informal messages.**
Several of IndicBERTv2's highest-confidence false positives are mundane
personal texts with no promotional or scam-like framing at all —
`ISC_064127` (a casual personal message about being busy with family),
`ISC_006145` (a Facebook birthday-reminder notification), `ISC_046460`
(a personal scheduling message about availability), `ISC_039571` (a
generic work-report request), and `ISC_008908` (a raw speedtest result).
Unlike the XLM-RoBERTa/MuRIL false positives (mostly promotional templates
sharing surface features with scams), these look like the model latching
onto superficial patterns — numbers, abbreviations, informal punctuation —
in otherwise unremarkable personal SMS. This is a plausible, if
unconfirmed, genuine model weakness rather than a label issue, since none
of these texts resemble scam templates even loosely.

**This is not a label change being made here** — per project policy, labels
are never silently altered, and this file only reports what the *existing*
canonical labels and model predictions say. The cross-model-consistent
examples above are flagged as stronger candidates for a future manual
label-quality spot-check; the spam-vs-scam conflation and
personal-message false-positive observations are flagged as worth
revisiting too, but none of this is acted on in this pass.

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
