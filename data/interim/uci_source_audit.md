
# UCI SMS Spam Collection — Source Audit

## Original Dataset

- Dataset: UCI SMS Spam Collection v1
- Original records: 5,574
- Ham: 4,827
- Spam: 747
- Unique normalized messages: 5,159

## ScamShield Comparison

- Dataset: sidzzz07/scamshield-dataset
- Source identifier: UCI_SMS_Spam
- Total records across splits: 5,154
- Train: 4,175
- Validation: 514
- Test: 465

## Matching Results

- Exact normalized matches: 5,154
- Original unique messages missing: 5
- Additional ScamShield messages: 0
- Conflicting labels: 0

## Missing Messages

- yup
- ok.
- ok
- :)
- 645

## Label Distribution in ScamShield

- Legitimate: 4,512
- Spam: 642

## Language Distribution

- English: 5,152
- Hinglish: 2

## Leakage Check

- Cross-split duplicate groups: 0

## Conclusion

All 5,154 UCI-attributed ScamShield records
matched messages from the original UCI dataset.

No binary label conflicts or exact normalized
cross-split duplicate groups were detected.

Five unique original messages were absent.

This audit establishes text-level provenance and
label consistency, but does not establish complete
independence from near-duplicate or related messages.
