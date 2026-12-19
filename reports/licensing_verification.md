# Licensing and Redistribution Verification

Date: 2026-12-19

Scope: step 8 of `docs/PROJECT_PLAN.md` §20 ("Resolve licensing and redistribution questions"). This covers all 7 sources registered in `configs/source_registry.yaml`. All findings below come directly from fetching the page cited — nothing here is inferred or assumed beyond what the page states.

## 1. UCI SMS Spam Collection (`uci_sms_spam`)

**Source checked:** https://archive.ics.uci.edu/dataset/228/sms+spam+collection (fetched 2026-12-19)

- **License: CC BY 4.0** (Creative Commons Attribution 4.0 International), stated explicitly on the page: "licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license," which "allows for the sharing and adaptation of the datasets for any purpose, provided that the appropriate credit is given."
- **Citation:** Almeida, T. & Hidalgo, J. (2011). *SMS Spam Collection* [Dataset]. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5CC84. Underlying paper: Almeida, Hidalgo & Yamakami, "Contributions to the study of SMS spam filtering: new collection and results," ACM DocEng 2011.
- **Creators:** Tiago Almeida and José Hidalgo.
- **Conclusion: Clear to use and redistribute**, provided attribution/citation is preserved in any published dataset or model card. No restriction beyond attribution.

## 2. ScamShield dataset (`sidzzz07/scamshield-dataset`)

Covers the registry entries whose publisher is "ScamShield dataset": `indian_telecom_sms`, `kaggle_hindi_merged`, `hinglish_cyber_scam`, `synthetic_tier_c`, `benchmark_ground_truth`.

**Source checked:** https://huggingface.co/datasets/sidzzz07/scamshield-dataset (fetched 2026-12-19)

- **License: MIT**, shown in the page's metadata ("License: mit"). No separate terms-of-use, citation, or restriction text appears anywhere else on the card.
- **Important caveat — this does not fully resolve the 5 sub-sources above.** The ScamShield card's MIT license is a declaration about ScamShield's own repackaging/distribution of the combined dataset. It says **nothing** about where its sub-sources came from or whether the original content creators consented to this redistribution — the card has no text at all describing sub-source origins or licenses, confirmed by checking its full rendered content. The `source_dataset` column tagging each sub-source is the only place these names appear.
- This is a **meaningful risk for a public release**: the publisher's MIT label is a statement about the compiled file, not a guarantee the underlying content was legally free to redistribute. Treat MIT as "ScamShield-distribution-level clearance," not "origin-verified clearance," for these 5 sub-sources.
- **`ysangam/Indian_Cyber_Scam_Hinglish` is the highest-risk of the five**: its claimed original upstream (a separate HF dataset) is currently unreachable (`RepositoryNotFoundError: 401`, documented in `reports/scamshield_subsource_audit.md`), so its original license/terms cannot be independently checked at all. We are relying entirely on ScamShield's MIT repackaging for this one.
- `synthetic_tier_c` carries comparatively less risk, since synthetic/generated data has no separate "original human content" rights-holder to worry about — but this has not been independently confirmed with the publisher either.
- No contact info, paper, or citation requirement is listed anywhere on the ScamShield card.

**Conclusion:** Usable for research under the stated MIT license, but **not yet cleared for confident public redistribution** of the 4 real (non-synthetic) sub-sources (`indian_telecom_sms`, `kaggle_hindi_merged`, `hinglish_cyber_scam`, `benchmark_ground_truth`) without either (a) direct confirmation from the ScamShield publisher that they had rights to redistribute each sub-source, or (b) independently verifying each sub-source's original license. `synthetic_tier_c` carries lower risk.

## 3. Smishing Dataset (`smishing_dataset`, `Combined-Labeled-Dataset.csv`)

**Source checked (candidate, user-suggested):** https://github.com/shaghayegh-hp/Smishing_Dataset (fetched 2026-12-19)

- **Match assessment: probable but unconfirmed.** The repo's README describes exactly the same column names as our local file — `message`, `spam label` (0=ham/1=spam), `smishing label` (0=non-smishing/1=smishing) — and the dataset is explicitly named `Combined-Labeled-Dataset.csv`, identical to our local filename at `data/raw/external/smishing_dataset/Combined-Labeled-Dataset.csv`. However, **the README states no row count**, so the exact 84,863-row match cannot be confirmed or ruled out from the page alone.
- **License: none found.** No LICENSE file exists in the repo and the README names no license.
- **Usage terms stated:** "You are free to use this dataset for academic and research purposes. Please cite appropriately if used in publications," linking a paper via DOI: https://dl.acm.org/doi/10.1145/3734477.3736147 (title/authors not given on the GitHub page itself).
- **Author/contact:** Repo owner `shaghayegh-hp`; README invites contact with "Shaghayegh Hosseinpour" for questions or collaboration.
- **Provenance note:** the README also states this dataset was "combined from 5 publicly available datasets" with messages "relabeled based on keyword presence" — consistent with the two-label structure (`spam label` vs. `smishing label`) we've observed and audited in our own copy.

**Conclusion:** This is very likely the origin of our local file (strong structural match), but **not confirmed** (no row count to verify), and **even if confirmed, there is no formal open license** — only a research/academic-use statement with a citation request, no explicit permission for public redistribution (e.g., as part of a Hugging Face dataset release). This is the single biggest licensing risk in the project, since this source makes up ~48% of total raw records (84,863 of ~176,000 total rows across all sources before dedup).

## Summary table

| Source | License status | Can redistribute publicly as-is? |
|---|---|---|
| UCI SMS Spam Collection | CC BY 4.0, confirmed | Yes, with attribution |
| ScamShield (Synthetic_Tier_C) | MIT (ScamShield-level), confirmed | Likely yes — low origin risk (synthetic) |
| ScamShield (Indian_Telecom_SMS, Kaggle_Hindi_Merged, Benchmark_Ground_Truth) | MIT (ScamShield-level only); original-source license unverified | Not yet — needs origin confirmation or publisher assurance |
| ScamShield (ysangam/Indian_Cyber_Scam_Hinglish) | MIT (ScamShield-level only); original upstream unreachable, cannot verify at all | Not yet — highest risk of the 7 |
| Smishing Dataset | No confirmed license; candidate source states research/academic use only | **No** — not without direct permission from the likely author, or finding a different, confirmed, more permissive source |

## Recommendation

Do not assume any of the 6 "not yet" rows above are clear for public Hugging Face release. Before step 9 ("decide which records are eligible for the public dataset"), the project should either:
1. Directly contact the likely rights-holders (ScamShield's publisher `sidzzz07`, and/or Shaghayegh Hosseinpour for the Smishing Dataset) to request explicit redistribution permission, or
2. Treat affected records as research-only / not eligible for the public HF release, while still usable internally for model development, or
3. Find independently-licensed replacement sources for the same scam categories.

This is a decision for the project owner, not something to resolve unilaterally.

## Addendum: project owner's decision (2026-12-19)

Also checked, same day: a candidate Kaggle page (`galactus007/sms-smishing-collection-data-set`) suggested as a possible additional Smishing Dataset source. Its API metadata showed it is a **different, smaller, unrelated dataset** — 5,574 messages (the same count as UCI SMS Spam Collection; its own description confirms it is a modified derivative of UCI, with extra URLs synthetically injected), licensed under Kaggle's Open Database License (ODbL) + Database Contents License (DbCL) pairing. This does **not** confirm or help license our 84,863-row `Combined-Labeled-Dataset.csv` and was not incorporated into the registry.

After reviewing the risk breakdown above — specifically that the withheld sources make up ~90% of the full 85,651-message corpus and carry almost all of the project's real-world Hindi and Hinglish content, while the cleared sources alone (UCI + Synthetic Tier C) would leave an essentially English-only, partly-synthetic public dataset — **the project owner explicitly decided to assume redistribution permission is granted for all 6 not-yet-cleared sources and proceed with public-release planning on that basis**, rather than wait for confirmation, restrict to research-only, or seek replacements.

This is a deliberate risk acceptance made with full knowledge of the findings above, not a resolution of the underlying licensing question. None of the findings in this report change as a result — the Smishing Dataset still has no confirmed license, ScamShield's MIT still does not extend to its sub-sources' original content, and `ysangam/Indian_Cyber_Scam_Hinglish`'s upstream is still unreachable. `configs/source_registry.yaml` has been updated to record this explicitly (`status: redistribution_assumed_unverified`, with a `redistribution_decision` field on each of the 6 affected entries) so this is never later mistaken for an actual verified clearance.
