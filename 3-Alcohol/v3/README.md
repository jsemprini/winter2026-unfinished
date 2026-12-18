# 3-Alcohol  |  Version 3 audit log

[Download the v3 manuscript and audit package](3-Alcohol_v3.zip)

18 December 2026  ·  Title: Do state-level alcohol consumption measures predict state-level cancer incidence?

**Decision — Retain the descriptive results. Hold inferential sign-off pending the original regression output.**

## Data sources and dates

Accepted the audit’s distinction between APIS excise taxes and NIAAA Surveillance Report 120 sales (1977–2021). Cancer incidence spans 2001–2022. The original figures and table notes support the latter endpoint. The abstract now reports the primary contrasts in fewer than 200 words. The conclusion distinguishes state sales from individual risk.

## Tables 1 and 2

The age totals of 1,533,783 and 8,874,506 reconcile to 10,408,289, as do sex-by-age and site counts. Breast and colorectal cancer account for 8,331,696 diagnoses. Both input blocks of Alc-1-Figures.ipynb agree. Figure_2_check.csv records all 44 rates and 22 above-minus-below comparisons, rounded at the displayed precision. All 22 agree. This checks site point estimates only. The two Figure 2 images now use blue for above and orange for below, with separate vertical scales. The image replacement is shared by both Word versions and is outside the text redline.

## Unresolved source checks

The notebook contains plotting values. It cannot verify uncertainty, stars, the combined-site regression, or beverage and tax models. The earlier instrumental-variable scripts address a different analysis. Obtain the actual estimation program and logs before signing off Tables 2–4. Retained Table 3’s older female breast cancer estimate for spirits, −11.4 [−20.4, −0.0]. Asymmetry alone does not identify a replacement upper limit. Retained identical Cross and Total responsiveness rows in Table 4 pending that output.

## Supplement and approvals

Removed the dangling Supplemental Table 1 callout. The available site labels cannot reconstruct a SEER*Stat histology selection. Obtain the original export for a code-level supplement. Confirm author degrees, roles, ethics and declarations.

## Review record

The v3 tracked manuscript starts from `Manuscript-Alc-Cancer_Revised_Clean_2026-12-18.docx` in the Drive directory e-revised-2026-12. Rejecting the changes reproduces its concatenated body and table text. Accepting them reproduces v3 Clean text. The earlier revised directory is a separate draft. [Baseline hashes](../final/Version_record.csv) · [Later audit](../final/). Layout and file metadata are outside this comparison. Earlier drafts remain in Drive. Complete author fields and confirm declarations before submission.

[Analysis files and earlier verification](https://github.com/jsemprini/winter2026-unfinished/tree/main/3-Alcohol)
