"""Initial error analysis for Baseline 3 (fine-tuned XLM-RoBERTa-base).

Phase 5 exit criterion (docs/PROJECT_PLAN.md §16: "initial error analysis")
and a light version of the §10.5 error-analysis checklist. Reads the
per-row validation predictions dumped by baseline_xlmr.py and inspects
actual false positives / false negatives rather than only aggregate
metrics.
"""

from pathlib import Path

import pandas as pd

from indic_scambench.models.common import format_examples

PREDICTIONS_PATH = Path("data/interim/baseline_xlmr_validation_predictions.csv")
REPORT_PATH = Path("reports/error_analysis_xlmr.md")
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
    report = f"""# Initial Error Analysis: Baseline 3 (Fine-tuned XLM-RoBERTa-base)

Phase 5 exit criterion (`docs/PROJECT_PLAN.md` §16) / light version of the
§10.5 error-analysis checklist. Based on {len(df):,} validation rows and
their predictions from `baseline_xlmr.py`
(`data/interim/baseline_xlmr_validation_predictions.csv`).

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

Reading the actual examples above (not just the counts) surfaces something
worth flagging explicitly: **a handful of these "errors" look like they may
be gold-label quality issues in the source data, not genuine model
mistakes.** For example, among the high-confidence false positives,
`ISC_009274` ("CONGRATULATIONS! You won the lottery... APPLY HERE:
offer.1nuniyaz25qx.co") and `ISC_009135` ("Simple return of 45$ when you
submit easy info. http://...") both read as textbook scam templates
(lottery/prize-claim, too-good-to-be-true payout) yet are labeled benign
(`label=0`) in the dataset the model was trained and evaluated against.
Similarly, among the false negatives, `ISC_008954` ("Teamvier. Id: ...
Password: ...") matches a well-known tech-support/remote-access scam
pattern, and `ISC_040640` ("Dear Taxpayer sars have issue a Letter of
demand...") is a tax-authority impersonation phishing pattern — both are
labeled scam (`label=1`) but the model (reasonably, on the text alone)
called them benign.

**This is not a label change being made here** — per project policy,
labels are never silently altered, and this file only reports what the
*existing* canonical labels and model predictions say. It is flagged as a
candidate for a future manual label-quality spot-check, not acted on in
this pass.

Other false positives look like genuinely ambiguous spam-vs-scam boundary
cases consistent with known project limitations (e.g. `ISC_080101`, a
CARS24 car-selling promotional message, and `ISC_008421`, a legitimate
telecom USSD-failure notification) — these look like reasonable model
behavior on messages that *resemble* scam patterns (urgency, "call now",
links) without actually being fraudulent, which is exactly the
spam-vs-scam distinction the project's annotation policy is designed to
preserve.

## Caveats

- This is an *initial* pass per Phase 5's exit criteria, not the full
  robustness/category-wise evaluation planned for Phase 7 (`docs/PROJECT_PLAN.md`
  §10.3/§10.4) — no scam-category or social-engineering-tactic labels exist
  yet to break errors down further.
- Counts are on the `validation` split only; the frozen `test` split was not
  touched, per §7.2/§19.
- The qualitative observations above are illustrative spot-checks of a
  handful of examples, not a systematic label audit — drawing firm
  conclusions from them would require a dedicated manual review pass.
"""
    REPORT_PATH.write_text(report)
    print(f"\nWrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
