# NYTS v3 | Audit decisions

**21 December 2026 • Independent reanalysis of the v2 recommendations**

The primary estimates stand. The analysis now separates reasons for missing peer responses, incorporates both products in survey trend models, shows all trimming thresholds, expands sensitivity tests and adds three publications. Several numbers in the audit could not be reproduced, including its fixed self-report curve. The audit report acknowledged that the original microdata and code were unavailable to its reviewer.

## 1. Evidence and release integrity

**Scope.** Reviewed the complete v2 Google document, its six-file archive, both CSVs, README, two Python scripts and Stata script. Compared with the original project at commit a848ff82bc5583474d46288881fb46e4850f0990. Preserved the original release and private audit materials in their existing locations. The archive fingerprint is recorded in logs/v2_function_tests.txt.

**Verified.** Re-extracted the 11 public SAS data files from archives matching the original SHA-256 digests. The files contain 234,260 records. All 15 v1 CSVs reproduced byte for byte. The vaping peer item is present in 2015, both items in 2016 and 2020–2025, neither in 2017–2019. Retained the published weight and variance-stratum transitions. The proposed universal pre-2023 PSU2 name fails in early waves. We use PSU nested in variance stratum and year. No school linkage.

**Software verdict.** The first v2 script recalculates selected results from rounded constants. The second defines functions and prints a readiness message. It does not load waves, run quality or trend models, or produce the promised six tables. The archive contains no downloader, configuration file, harmonized dataset or model output. The Stata file assumes prepared data and flags, does not restore original weights before the second response model, and fits different response covariates. Its final regression covers vaping only. Stata was unavailable and no cross-language parity is claimed. The deliverable uses the requested Python workflow.

**Direct tests.** We executed the arithmetic script and tested the reviewed v2 decoding, trimming and threshold functions on newly prepared records. All 165 nonempty ceiling comparisons and 45 paired norm statistics agreed at displayed precision. We separately reconstructed paired means and gap standard errors, all threshold counts and means from category totals, and six trend slopes from weighted annual totals.

## 2. Trimming, selection and accuracy

**Trimming • accept the presentation change, reject the reported series.** The original table displayed selected cutoffs while trim.csv already contained every step and the empty endpoint. Page 4 now displays all 11 nonempty ceilings. At 90% the actual 2025 vaping means are 33.45% perceived and 3.82% current, versus the audit’s 34.12% and fixed 4.488%. At 0% they are 0% and 0.84%. Even the v2 helper produces changing self-report means. Holding self-report constant compares different groups and violates the requested paired design. The separate all-valid estimate remains available.

**Missing responses • expand.** Among students with known use, 6.41% and 4.72% by weight lacked vaping and smoking perceptions. Missing-to-observed user prevalence ratios were 3.455 and 4.592. The direct estimates rise 0.707 and 0.202 points when all valid answers are included. Most missing records were coded not displayed. Intentional skipping is unproven. The bounds in selection.csv apply only to missing perceptions among known-status respondents.

**Response weights • adopt as sensitivity.** We estimated a separate weighted logistic response model in every eligible wave and product. Categorical grade, sex, released race/ethnicity and own use enter both models, with missing categories retained. The extended model adds the fraction of prior product-harm ratings answered. The peer outcome is excluded from this predictor. We divide survey weights by their eligible mean before fitting, use a small ridge penalty (0.5 on nonintercept score coefficients) to handle sparse-category separation, then floor probabilities at 0.05. Approximate Taylor intervals include estimation of the response model. See ipw.csv for overlap, balance and Kish diagnostics.

The audit’s 40.85% and 5.12% vaping figures were unsupported by fitted output. The completion model produced 39.92% and 5.05%. An independent unpenalized 2025 fit yielded 39.918% and 5.051%. The original all-valid current estimate remains observable without modeling. We avoid using completion weights as the primary result because low response probabilities magnify instability.

**Accuracy • correct the interpretation.** Paired prevalence midpoints are 22.105% and 14.345% to three decimals. Under perfect specificity, the corresponding sensitivity thresholds are 20.31% and 8.31%. The latter are not prevalence thresholds. We include the mixed-denominator calculations in decomposition.csv for comparison only. Biomarkers cannot conclusively validate the NYTS 30-day product-specific estimates. The claimed universal 78–92% sensitivity range is not used.

## 3. New tests and decisions about inference

**Response quality • test without automatic deletion.** The original 24 paired exclusions per product came from a union of age, frequency and consistency checks. Reporting own use while estimating zero peers is plausible. There were 42 vaping and 25 smoking pairs with that pattern in 2025. The audit’s description of the original rule is incorrect.

We tested six or more affirmative current product indicators, uniform complete harm ratings, adjacent opposite endpoints and completion below half of the harm battery. Product lists differ across years and can overlap. The battery uses analogous harm questions only. General beliefs can coincide across products, and different risks can justify opposite ratings. The graded items do not establish a same-product contradiction. Low completion is a proxy, not proof of breakoff. We did not adopt the undocumented 184-record screen or claim replication of a published psychometric method. See quality.csv for exact item lists, counts and both estimates after each exclusion. The extreme all-diagnostic union is a stress test only.

**Trends • adopt new model and keep the original.** The v1 change.csv already contained both products. The narrative omitted smoking APCs. We report all three outcome series for both products, using individual survey weights, log-link Poisson scores, wave-specific strata and PSU score totals. Robust variance allows fractional perceived outcomes. Independent waves yield 351 design degrees of freedom. We retain unweighted log-mean trends as sensitivity. The audit’s narrow intervals are not reproduced. Both paired smoking intervals include zero. No proof of rigidity or delayed adjustment follows from four waves.

**Reliability • adapt.** The v2 materials alternate between 30 and 50 observations. [NCHS guidance](https://wwwn.cdc.gov/nchs/NHANES/tutorials/ReliabilityOfEstimates.aspx) on proportions does not define a universal rule for these continuous perception means. We suppress means with n below 30 or relative SE above 30%, and mark remaining n below 50. Nine of 360 means merit caution and none were suppressed. Retain the unscreened analytic file for reproducibility.

**Monitoring the Future • retain with corrected precision.** There are five years by two products, combining grades 8, 10 and 12. These are not independent grade-specific cells. Using six-decimal NYTS estimates yields mean absolute differences of 2.193 and 33.613 points for vaping and 0.227 and 26.926 for smoking. The audit used rounded table inputs. Both calculations favor direct reports in 10 of 10 comparisons. MTF is a comparator with its own reporting error.

## 4. Literature reconciliation and remaining limits

**Inventory • expand from six to nine related papers.** Two compare perceived and measured prevalence directly. Seven use related exposures or covariates. The additions correct omissions in the first review. Nine is a verified working inventory, not a guarantee of exhaustive coverage. The reviewed article links are embedded in pages 7–8 of the report.

| Source | Decision and evidence |
|:--|:--|
| Fulmer et al. | Keep the 2012 two-item structural model. No unsupported conversion to a single-product odds ratio. |
| El-Toukhy and Choi | Keep the continuous 0–10 covariate. The audit narrative says quartiles, conflicting with the article and its own CSV. |
| Lee et al. | Add for broad perceived tobacco use. Both reported relative risk ratios relate to polytobacco use among smokers. They are not two separate outcomes. |
| Feng and Zhou | Add the two-item composite in selected strata. Yang Feng is the first author, Ting Zhou the second. The PDF has inconsistent issue headers. Cite the issue 10 source without assigning a definitive year from the cover. |
| Agaku et al., 2019 | Retain published 74% and 61% separately from our 73.78% and 60.94% five-point comparison. Matching rounded results does not establish identical methods. |
| Agaku et al., 2020 | Retain the published 24,353 never-users across 2016–17, with 2016 vaping perception. Do not adopt 27,517 or infer school IDs. |
| Park-Lee et al. | Add the 50% series and distinguish paired from peer-available denominators. The latter reproduce 40.0% and 20.5% in 2021. Setting effects are observational. |
| Dai et al. | Retain the continuous measure in 889 quit attempters. Avoid implying a general null effect across cessation strategies. |
| Liu, Tan and Lee | Add the 2022 none/any perceived-use covariate, verified in Table 2. Cannabis outcomes are not direct measures of tobacco prevalence. |

**Reporting • revise.** Use descriptive links and DOIs where available. No duplicate-URL defect was necessary to justify improving references. Keep one record per study in the report. The joint classification file uses the common two-product sample. The product field identifies the final processing pass, not a cigarette-only sample. All analyses are descriptive. Sensitivity tables cannot explain individual intent or establish the accuracy of each school’s estimate.
