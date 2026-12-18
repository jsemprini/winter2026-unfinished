# HPV vaccination and cervical screening • Final audit

[Download final files](1-Khushi_Final.zip) · [Author checklist and six journal options](To_Do.md) · [Version history](Version_record.csv)

18 December 2026

**Complete participant reporting before submission. The saved estimates reconcile.**

## D1 • Retain 42,047 and document its derivation

Table 1 does contain the count. The summary.log row for cx_concord gives 52,320 × 0.8036506 = 42,046.999392, which rounds to 42,047. The unweighted proportion is 80.4%. The weighted result uses cx_concord_joint (0.7658174) across 56,955 records. The audit correctly noted that the integer was absent from the log, but it is recoverable. VERIFICATION now shows the calculation.

## D2 • Accept the precision change

The 2023–2024 initiation contrast for HPV testing is +15.1 percentage points. A three-decimal display of 0.000 supports P < .001. We retained that wording. The four values .0019 to .0281 concern joint period interactions, not the 2021–2022 stratum estimates. The results now make this distinction explicit.

## D3–D4 • Preserve labels and the original test family

Outcome_key.csv maps the Stata outcomes macro to the five model sizes. No raw log was edited. The 80 covariate tests belong to the stated 100-test family. Six covariate tests plus one period test meet .05/100. Applying a separate .05/80 rule would redefine the family. The manuscript retains .0005 and removes the author query.

## D5 • Keep flow counts open

The check script validated weighted descriptors, 20 margins, ten differences, 268 positive subgroup estimates, ten intervals including zero and 35 nominal joint tests. The saved summaries cannot establish stepwise exclusions or all variable-specific missing counts. These are separate from the verified regression denominators.

## Version record

The v3 redline starts with HPV_Cervical_Screening_Manuscript_CEBP_Revised_Clean.docx in e-revised-2026-12. The independent audit compared a different draft. We verified the concatenated Word body and table text in both directions for December → v3 → v4 → Final. Version_record.csv gives file hashes. Text checks exclude layout, pictures and empty paragraph marks.
