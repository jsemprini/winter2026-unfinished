# NYTS v5 | Final audit log

**21 December 2026 • Grades 6–12 • 2015–2025**

**Verdict.** Retain the verified prevalence estimates. All 25 analytical CSV files from v3 reproduced byte for byte from the 11 public archives. Version 5 adds one analysis of the association between perceived use and respondents’ own behavior, a two-page summary, and the reporting changes below.

## Evidence and release decisions

**Inputs reviewed.** I read the v4 release summary and all seven files in its ZIP, including the scorecard, reference inventory, trimming table and Python script. I ran the verification script and compared its results with the new microdata run. The script performs secondary arithmetic. Its final success message does not test every assertion in the audit and its monotonicity function allows ties. The new checks require each claimed increase to be strictly positive.

**Version record.** The v4 document points to a848ff8 as the v3 baseline. That commit contains the original project. The verified v3 commit is bf26c0b6b8423ad06f2a3de300b4ac7e64fd3a78. Version 4 is a review of that analysis. The release manifest distinguishes the original 25 result files from the new gradient.csv.

**D1 • Accept with scope clarified.** Keep old working drafts, third-party scripts, private review materials and respondent data outside this release. Earlier project versions remain archived. The v5 audit log is written for public reproducibility. The replication ZIP includes analysis code, aggregate results, figures, documentation and test logs. It does not contain the superseded v2 materials.

**D2 • Accept the complete thresholds.** All 66 displayed values for retained weight, perceived use and own use in the 2025 v4 table matched the survey output at the stated precision. Reconstructing means from rounded retained percentages introduces maximum discrepancies of 0.03293 and 0.01221 points against the printed vaping and smoking columns. The audit’s 0.03 and 0.01 are rounded summaries. Use the direct estimates in distribution.csv for individual response categories.

The complement of the 40% ceiling confirms that 41.63% of vaping pairs and 23.70% of smoking pairs perceived at least half of classmates as users. Every ceiling recalculates both outcomes among the same people. All 165 nonempty ceilings across waves passed checks against weighted category totals.

## What changed in the findings

### New analysis of the response categories

Among students answering ten versus zero classmates, the 2025 current vaping prevalence ratio was **12.92** (95% CI 8.78–19.00). The corresponding estimates were 10.91% and 0.84%. The 10.95% obtained by subtracting rounded cumulative estimates in the audit is less precise. The vaping series increased at all ten steps in 2025. This pattern also occurred in 2020, but in no other measured vaping wave.

| Ten versus zero, 2025 | Vaping | Smoking |
|:--|--:|--:|
| Paired observations | 21,799 | 22,015 |
| Steps with increasing estimates | 10 of 10 | 6 of 10 |
| Crude difference, points | 10.06 | 1.93 |
| Grade-adjusted difference, points | 9.12 | 1.79 |
| Adjusted 95% interval | 7.61–10.62 | 0.97–2.60 |

**Method.** Compare disjoint response categories, retaining shared survey-design covariance in both the difference and log-ratio variance. The adjusted model includes indicators for each response level and grade. Taylor standard errors use survey weights, stratum-specific PSU totals and annual design degrees of freedom. The adjusted comparison is exploratory and cannot show that perceptions caused use. Overlapping adjacent intervals also limit claims about individual steps.

**D3 • Accept and clarify denominators.** Unweighted counts give 980/1,530 (64.1%) and 756/1,118 (67.6%) of missing peer records coded not displayed. A display code alone does not identify why an item was absent. Reweighting for completion yielded 39.92% and 27.80% perceived use. Adding the completion predictor reduced weight-only Kish effective sample sizes by 38.8% and 36.5%. The probability floor affected 40 and 24 observed records. Retain reweighting as sensitivity only.

**D4 • Accept with a coding clarification.** The narrow screen removed 24 paired records per product using several indicators. The six-product flag alone removed 84 vaping pairs and 87 smoking pairs. Only its union with the narrow screen removed 96 and 99. Uniform harm ratings can reflect genuine beliefs. Retaining them avoids excluding 46.75% of weighted vaping pairs on that basis alone.

## Inference, literature and final checks

**D5 • Accept all six trends.** The primary 2022–2025 log-link models use individual survey weights and a robust sandwich variance with wave-specific strata and PSUs (351 design degrees of freedom). Each of the six slopes also matched a separate solution using annual weighted totals. The 95% intervals for all three smoking series include zero. Two earlier studies of overestimation do not provide a basis for inferring a causal lag here. Log-mean OLS remains a sensitivity analysis for both products.

**D6 • Resolve rounding.** The paired prevalence midpoints are approximately 22.10455% for vaping and 14.34463% for smoking. Both are below the half-cent cutoffs. Direct two-decimal rounding gives **22.10% and 14.34%**. Do not round already rounded three-decimal midpoints a second time. Under perfect specificity, the corresponding implied self-report sensitivities at a tie are 20.31% and 8.31%. The data cannot identify true prevalence.

**D7 • Retain the nine-study inventory.** Two studies directly compare perceived and measured prevalence. Seven use related measures, including composite exposures and covariates. The study matrix and report use nine distinct source identifiers. The report distinguishes the 2016 five-point tolerance check from published classifications, and the 2021 peer-available estimates from complete pairs. This is a targeted review and does not claim to capture every publication.

**D8 • Accept the external comparison.** Using grades 8, 10 and 12 combined, mean absolute differences from Monitoring the Future were 2.193 versus 33.613 percentage points for vaping and 0.227 versus 26.926 for cigarettes (self versus perception). Direct reports were closer in all ten product-year comparisons. The surveys share potential reporting error. Keep descriptive link text, since line-wrapped PDF annotations can produce repeated extracted addresses.

### Release checks and limits

Python regenerated the annual results from 234,260 survey records. The package includes input hashes, the original results hashes, new verification logs, and a checksum manifest. The ten-page report, two-page executive summary and three-page audit log were checked for pagination and consistency. The survey data are never published in the bundle.

This release supports manuscript preparation. Author order, affiliations, funding, disclosures, institutional determination and journal requirements remain author decisions. No journal submission, external deposit or author certification was made.
