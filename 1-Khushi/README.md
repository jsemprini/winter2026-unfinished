# HPV vaccination and cervical cancer screening

**[Final review and manuscript package](final/)** · [Author tasks and journal shortlist](final/To_Do.md)

Complete participant reporting before submission. The saved estimates reconcile.

## Earlier project materials

This project examines five screening measures among 56,955 women aged 21–49 in the 2012–2024 Behavioral Risk Factor Surveillance System. It includes the original study materials, analysis logs and manuscript revisions. The estimates describe associations in participating states.

## Analysis

Obtain the [CDC annual BRFSS data](https://www.cdc.gov/brfss/annual_data/annual_data.htm). Individual records are external to this repository. Prepare annual main files as BRFSS2012.dta through BRFSS2024.dta. Place questionnaire version downloads in the optional directory. Adapt the local paths in working copies of the Stata programs, including the input and log locations in 4-analysis.do. Use Stata with reghdfe and its dependencies installed.

Run 00-convert_versions, 0-compile, 1-harmonize, 2-outcomes, 3-diagnostics and 4-analysis in that order. The final program writes five logs. The manuscript uses the discrete probability differences from margins, dydx(). Relative differences divide those estimates by the corresponding reference margins.

The November CEBP package contains the original supplement, figures, checklist, reference files, cover letter and Python scripts. Use results.xlsx as the input for the figure and verification scripts. The original package predates the revision. See the verification notes for the scope of the log checks and outstanding confirmations.
