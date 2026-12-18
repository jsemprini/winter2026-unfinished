# 4-Risk-eobc  |  Version 3 audit log

[Download the v3 manuscript and audit package](4-Risk-eobc_v3.zip)

18 December 2026  ·  State-Level Trends in Risk-Factor–Associated Early-Onset Cancer Incidence in the United States, 2001–2022

**Decision — Retain the complete 2001–2022 series. Confirm annual extracts before release.**

## Data lineage

The later workbook extends only three groups to 2023. Mixing endpoints would change the comparison. The March workbook and 1-APC-long.csv agree on all 918 matched APC rows, including limits and missingness. All Sites comes from the long files. The saved nitrate definition supports the site list, without establishing measured exposure.

## Annual rates and tables

The APC reconciliation does not extend to the Trends sheet. Of 20,196 workbook rows, 440 lack an exact sex/site/state/year match in 2-Trends-long.csv. Another 194 matched rows differ, including missing values, all labeled Wyoming for alcohol, nitrate or Other. West Virginia HPV has duplicate 2002 keys for both sexes combined. No row was reassigned. For Table 1 we used the workbook for risk groups and averaged available endpoint rates among jurisdictions with an APC. The CSV records both denominators. Check the annual export against SEER*Stat before release. The original session is needed to verify coding and reasons for missing cells.

## Findings and interpretation

Of 50 overall APCs, 36 are positive but only 26 intervals lie above zero. Three lie below and 21 include zero. Retained the audit’s correction to 26. The Midwest ranks highest for all sites and each of the five reported groups, including the least negative HPV mean. The South has the lowest alcohol and tobacco means. The Northeast does not rank lowest in every group. Reconciled displayed quartiles, removed percentages inconsistent with changes in mean rates and aligned both abstracts. Overlapping sites preclude assigning the trends to particular exposures.

## Reference check

The colorectal registry article is Sung et al., Lancet Oncology 2025, volume 26, pages 51–63 (PMID 39674189). Replaced the online-year citation and removed the unresolved alternative author query. Confirm author order, journal, ethics and disclosures.

## Review record

The v3 tracked manuscript starts from `EO-Risk_Manuscript_Clean_2026-12.docx` in the Drive directory e-revised-2026-12. Rejecting the changes reproduces its concatenated body and table text. Accepting them reproduces v3 Clean text. The earlier revised directory is a separate draft. [Baseline hashes](../final/Version_record.csv) · [Later audit](../final/). Layout and file metadata are outside this comparison. Earlier drafts remain in Drive. Complete author fields and confirm declarations before submission.

[Analysis files and earlier verification](https://github.com/jsemprini/winter2026-unfinished/tree/main/4-Risk-eobc)
