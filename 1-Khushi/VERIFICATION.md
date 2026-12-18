# Verification of the HPV vaccination and screening manuscript

December 18, 2026 • BRFSS 2012–2024 • 1-Khushi

The November 5 CEBP manuscript and 02_Manuscript.docx in the submission ZIP have identical SHA-256 hashes. They supersede the September draft and its individual sections. The tracked version compares directly with that November manuscript. The clean file accepts the edits. Yellow fields are templates for author completion. Original files remain unchanged.

## Evidence from September 25 Stata output

| Source | Result checked |
| --- | --- |
| summary.log | 56,955 observations. Weighted initiation 22.0%, completion 11.1% and screening concordance 76.6%. Table 1 age shares sum the displayed single-year percentages and inherit their rounding. |
| regressions.log | All 20 adjusted margins, 10 discrete differences, confidence limits, sample sizes and relative differences in Table 2 match at display precision. |
| log_regage.log | One of ten joint tests below .05. Completion and concordance varied by age (P = .0032). |
| regyear.log | Nine of ten below .05. The initiation and HPV testing interaction met the Bonferroni threshold. HPV testing has no 2012 estimate. |
| regsub.log | 25 of 80 below .05. Six met the Bonferroni threshold. Table 3 lists the cost-barrier groups in reverse order from the log, with the corresponding estimates correctly paired. |
| S3 and S4 | All 268 point estimates were positive, 10 confidence intervals included zero, 35 of 100 joint tests had P < .05 and 7 had P < .0005. Thresholds use the P values displayed in the logs. |

## Reading the denominators

The final program retains women aged 21–49 who reported no hysterectomy, had usable vaccination status and could be classified on joint screening concordance. It excludes territory code 78. For concordance, the survey-weighted descriptive estimate includes questionnaire-version records (56,955). The unweighted count and regression use main-file records (42,047 of 52,320). Table 1 of results.xlsx reports the count. The cx_concord row in results/summary.log gives 52,320 × 0.8036506 = 42,046.999392. Rounding yields 42,047. See Outcome_key.csv in the final package for the Stata outcome order. Any screening within three years uses 52,309 observations. Pap and HPV testing models use 56,919 and 31,139 respectively.

The models use the period-adjusted weight and eight binary controls, with state, age and period fixed effects and state-clustered standard errors. The age and period interaction models replace the corresponding absorbed effect with categorical main effects and interactions. Initiation compares any reported vaccination with none. Three-dose completion compares completion with all other responses, including unknown dose count. The relative differences in Table 2 use AME divided by the unexposed predictive margin. The separate eydx output is a different quantity.

## Scope and author follow-up

This audit compares the programs, five output logs, workbooks, tables and manuscript. No individual records were supplied and no Stata models were re-estimated. The exact number of questionnaire files actually loaded, state-by-year participation, CDC agreement counts, annual redesign diagnostics and dose nonresponse percentage cannot be independently reconstructed from these logs. The original supplement retains those historical statements. Check 3-diagnostics_hpv_cx.do output and upstream run records before submission. The covariate missingness tabs and sample filters occur before summary.log opens. Obtain their original output for STROBE items 10, 13 and 14.

Complete the highlighted author fields in the revised manuscript and synchronize the original cover letter and STROBE checklist before submission. No submission or author attestation has been made.

## Repeat the comparison

From the 1-Khushi directory, run `python code/check.py` with openpyxl and python-docx installed. This compares the original submission tables and workbook against the logs. The Python verification and plotting utilities supplied with the November package are also preserved inside its ZIP.
