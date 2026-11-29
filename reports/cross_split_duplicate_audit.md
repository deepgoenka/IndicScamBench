
# Cross-Split Duplicate Audit

## Dataset
sidzzz07/scamshield-dataset

## Findings

- Original train samples: 69,286
- Original validation samples: 8,192
- Original test samples: 8,202
- Total cross-split duplicate groups: 27

## Pairwise Distribution

| Split Pair | Duplicate Groups |
|---|---:|
| Train - Validation | 12 |
| Train - Test | 13 |
| Validation - Test | 2 |

## Label Consistency

All 27 reported duplicate groups have consistent binary labels.

## Impact

Identical normalized SMS messages occurring across
training and evaluation splits can introduce data leakage
and inflate model evaluation results.

## Recommended Action

1. Preserve original splits for reproducibility.
2. Create a leakage-controlled split.
3. Group identical normalized messages before splitting.
4. Report both evaluation settings separately.

## Status

Audit completed. Leakage remediation pending.
