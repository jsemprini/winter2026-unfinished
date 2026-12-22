# NYTS v3 | Perceived grade-level use and self-reported tobacco use

[Read the analysis](Analysis.md) · [Nine-page report](NYTS_Analysis_v3.pdf) · [Audit decisions](NYTS_Audit_Log_v3.pdf) · [Tables](results) · [Python](code) · [Audit logs](logs)

**2025.** Students put vaping at 39.72% on average, versus 4.49% reporting past-month use among those answering both questions. Cigarettes were 27.50% versus 1.19%. For surveillance, keep everyone with valid own-use data in grades 6–12 (5.20% and 1.39%). The peer item asks about perceived use without specifying a period. No external criterion here establishes true use.

![Perceived prevalence and own use](figures/trend.png)

## Reproduce from this directory

Use Python 3.12, a writable parent directory, and approximately 5 GB available. Review the [FDA terms](https://www.fda.gov/tobacco-products/youth-and-tobacco/national-youth-tobacco-survey-nyts) before downloading. National aggregate use only. Do not identify respondents or schools. Individual records and the supplied private protocol are excluded.

```bash
python -m pip install -r requirements.txt
mkdir -p logs results figures
python code/prepare.py > logs/archives.log
OPENBLAS_NUM_THREADS=1 python code/analyze.py > logs/analysis.log
python code/checks.py > logs/checks.log
OPENBLAS_NUM_THREADS=1 python code/verify_v3.py > logs/v3_checks.txt
python code/figures.py
```

The source list covers 11 public SAS releases. Preparation verifies pinned SHA-256 hashes before re-extracting data and overwrites local working caches. Put downloaded ZIPs in the sibling raw directory named by year if prefetching. Preparation reads ZIPs, creates local trusted pickle caches and logs selected metadata and unweighted frequencies. Compare archive SHA-256 values with the original log before interpreting a rerun. The analysis requires a fresh preparation or its trusted local cache. The checks independently aggregate linearized PSU totals, compare available raw days with released recodes, calculate selection bounds and add MTF benchmarks from the cited table. The 2019 vaping audit found one discordant valid day record. I kept the released indicator consistently. The check uses no external individual data.

Optional commands are python code/search.py for updated Europe PMC results and python code/render.py and python code/render_audit.py to typeset the report and audit with Pandoc and PyMuPDF. The latter needs the PNGs. Narrative and report tables are a reviewed snapshot, not automatically refreshed on rerun. Preserve original search logs because indexes change.

## Post-audit additions

The v2 review was a separate document and partial software archive. Version 3 reuses the original Python design, reproduces all 15 core tables and adds ten files. The original private review and scripts remain in Drive. Optional verification of the reviewed v2 helpers uses python code/compare_v2.py followed by the path to NYTS_v2_Replication_Package.zip. The script requires the exact reviewed digest. No Stata execution is claimed. The audit log records the decisions and explains disagreements.

| Additional file | Interpretation |
|---|---|
| ceilings.csv | Highest retained perception from 100 to zero. Each row uses the same retained sample for both outcomes. |
| quality.csv | Unweighted full-wave and paired exclusions, weighted exclusion share, all-valid self and paired contrasts. The broad criteria are sensitivity scenarios. |
| ipw.csv | Survey-weighted response models with and without preceding harm-item completion. The effective n uses weights only. Maximum balance difference is in predictor units. |
| decomposition.csv | Missingness, selection, paired and mixed-denominator tipping estimates. |
| missing_reasons_2025.csv | N means unanswered and Z means not displayed among graded respondents with valid self-reports. |
| norms.csv | Paired and all-valid grade benchmarks. The separate ge50_peer_available field requires no current-use answer. |
| joint.csv | Two-product joint categories for students with both pairs. Read above_for for the category. The product field records the second processing pass. |
| poisson.csv | Survey-weighted 2022–25 annual changes. Both current and peer use complete pairs, all_current uses all valid status answers. |
| publication_subgroups.csv | Perception mean relative SE in percent. Suppression for n below 30 or RSE above 30%, caution for remaining n below 50. |
| mtf_mae.csv | Absolute differences averaged over five combined-grade comparisons for each product. |

## Output guide

| File in results | Unit and interpretation |
|---|---|
| design.csv | Wave and product, questionnaire numbers, design degrees of freedom, flag counts, grade and sex composition. Female share uses all graded records as denominator. |
| self.csv | All valid own reports by wave, grade or school level. Different outcomes have separate denominators. |
| paired.csv | Peer and current complete pairs. Ever and frequent contrasts additionally require their respective answers. |
| domains.csv | Product user, nonuser, sex, 2021 home or school. Within own-use domains current is fixed by definition. |
| subgroups.csv | Four mutually exclusive two-product groups by sex and current or ever status. Comparator includes all paired respondents in those grades. Small cells marked below 50. |
| models.csv | Annual weighted linear models. Male, grade 6 and neither product are references. Joint Wald tests cover the three interaction terms. Values rounded to zero for p mean below display precision. |
| distribution.csv | Weighted share and own use by exact perception. |
| trim.csv | Retain peer answers below exclude_ge. 110 keeps everyone, 10 keeps zeros and 0 leaves an empty domain. |
| screen.csv | One-at-a-time exclusions and their union. self_all is the separately screened all-valid mean. |
| missing.csv, selection.csv | Missingness, reweighting and sensitivity thresholds. Min and max assign missing perceptions 0 and 100. Tipping calculations use paired values under perfect specificity. |
| change.csv | 2025 minus 2022 in points, log-linear percent per year over four waves, normal 95% intervals. |
| classification.csv | Percent more than 0, 5 or 10 points above or below grade-specific all-valid current use. Descriptive, no inferred error labels. |
| audit.csv, benchmarks.csv | Raw day comparisons and external aggregate checks. |

Percentages run from 0 to 100. Differences and model coefficients are percentage points. Counts are unweighted unless specified. SE, lo and hi are Taylor standard errors and 95% limits. Linear intervals can exceed natural bounds in rare cells. No pooling across years. The 2015 vaping item is Q78. Both products appear in 2016 and 2020–25. The codebook and SAS labels show no compatible peer item in 2017–19. Never interpolate these waves.

## Decisions and limits

- The severe mismatch screen flags age at most 10 in grade 11–12 or age at least 18 in grade 6. Maximum-use straight-lining requires the daily maximum for every measured product-day item in that year. Product menus vary. Contradictions use raw never versus positive days. Brand/flavor inconsistencies were not harmonized across routing and check-all changes. No flags prove intent.
- Treat grade-year benchmarks as national references only. Group estimates cannot isolate homophily, perception, reporting error or local variation. Household indicators use explicit selection versus unchecked on an answered item. Extended models drop missing household responses and in 2021 other or unknown settings.
- Search negatives include the LMTS perception measure in PMC3037046, Florida data in PMC4679461 and a separate online survey in PMC13032074. Included studies, years, methods, findings and limitations are in the analysis. Search logs give candidate records, not a full PRISMA review.
- The external comparison uses exactly the 2020–2024 columns of the MTF combined-grade series. PATH and historical biomarker research inform interpretation only. No contemporary linked validation sample was available.

## Prompt for the next wave

Add the newest NYTS release after checking survey wording, numeric storage, skip patterns, product scope, design fields, weight totals, response rates and raw recode agreement against the codebook. Preserve all earlier waves and flag new mode breaks. Reproduce grade-matched paired and all-valid estimates, survey contrasts, user-by-sex models, missingness bounds, quality screens, and every trimming threshold. Compare absolute and relative changes within compatible periods. Refresh like-grade external benchmarks, run a sensitivity analysis for repeated PSU dependence if supported, audit references, and document each change. Do not interpret a perceived norm as independent validation. Report which new evidence could change the recommendation.
