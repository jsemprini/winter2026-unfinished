# 5-Vape-Cig-UIOD  |  Version 3 audit log

[Download the v3 manuscript and audit package](5-Vape-Cig-UIOD_v3.zip)

18 December 2026  ·  Local e-cigarette taxes and unintentional overdose mortality among young people in Illinois and Maryland, 1999–2019

**Decision — Restore a full article around the audited two-state analysis. Confirm the original mortality query before release.**

## Scope and design

The December file stops after Methods, Results and Table 1. Restored the abstract, introduction, discussion, limitations, conclusion, declarations and references from the fuller project draft. The title and cover letter now identify the design and geography. Excluded the separate national analysis. Its saved run selects females, so it cannot supply a corresponding national male estimate.

## Sample and implementation

Confirmed 1,260 rows less 252 for DC leaves 1,008. Two areas per state, two states, two sexes and 42 half-years yield 336 youth observations. The two older age strata contribute 672. The 2016 split is the common exposure code. State FIPS 17 and 24 define the absorbed effects and two clusters. The observations outside each treated county are aggregated within state.

## Six estimates and uncertainty

Reconstructed the six coefficients from the supplied rates using the archived checking script. The attached text gives group, sample size and coefficient. All match the logged estimates. The original areg and boottest output supplies uncertainty. The pooled youth conventional P = .177 and bootstrap P < .001 answer the same contrast with different reference distributions. The four Rademacher assignments are enumerated. A printed .0000 is reported as < .001. Male conventional P = .004. Female and all three older bootstrap P values equal .50. Kept all six confidence sets and removed the implication that older estimates prove specificity.

## Data and release

The draft names multiple cause of death while source sheets refer to underlying cause. Generalized the citation to NCHS mortality records. Confirm the original query and cause filters. Historical trend graphics do not establish alignment with these six fits and some source cells are small. This package contains the model table and aggregate coefficient check only. Confirm ethics, funding, conflicts and journal details.

## Review record

The v3 tracked manuscript starts from `IL_MD_methods_results_Revised_Clean_2026-12.docx` in the Drive directory e-revised-2026-12. Rejecting the changes reproduces its concatenated body and table text. Accepting them reproduces v3 Clean text. The earlier revised directory is a separate draft. [Baseline hashes](../final/Version_record.csv) · [Later audit](../final/). Layout and file metadata are outside this comparison. Earlier drafts remain in Drive. Complete author fields and confirm declarations before submission.

[Analysis files and earlier verification](https://github.com/jsemprini/winter2026-unfinished/tree/main/5-Vape-Cig-UIOD)
