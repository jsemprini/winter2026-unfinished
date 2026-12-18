# Audit logs: six manuscript projects

**Repository:** https://github.com/jsemprini/winter2026-unfinished (commit e3b470a)
**Audit date:** 18 December 2026
**Scope:** Projects 1–6, newest version of each (the v3 package dated 18 December 2026). Each project has a draft log (first pass) and a final audit (second pass). Revised manuscripts (v4) are delivered as separate files with tracked changes against v3 Clean.

## Status key

| Code | Meaning |
|---|---|
| PASS | Checked against the supplied log, CSV, code or re-run output and matches |
| FIXED-v4 | Corrected by a tracked change in the v4 manuscript |
| NOTE-v4 | Bracketed "AUTHOR TO CONFIRM" note added as a tracked insertion in v4 |
| OPEN-AUTHOR | Needs an author action (source file, confirmation, or missing field) |
| OPEN-REPO | Repository README or VERIFICATION file needs a correction (not changed; push blocked) |
| UNVERIFIED | Cannot be checked from the files supplied |

## Method and limits

- **Draft pass:** checklist built from each v3 audit note and the logs, code and CSVs in the v3 package.
- **Final pass:** re-derived each table value from the supplied logs and CSVs; re-ran the scripts whose inputs were available; checked the tracked-change files; checked references.
- **Not run:** Stata was not installed, so `.do` files were not re-run. Logs were parsed. `check_coefficients.py` (Vape) needs a Drive CSV that is not in the repository.
- **Methods:** not critiqued or changed. Edits in v4 are wording, display, or author-confirm notes.
- **Re-runs performed:** Nitrate `04_analyze.py` and `05_verify_pipeline.py` (25 of 25 checks passed; all eight regenerated CSVs matched the supplied tables within 2.1e-15); Khushi `check.py` in a scratch copy (passed; output `268 10 35 7`).

## Summary

| Project | Draft issues | Fixed in v4 | Author notes in v4 | Open for author | Open in repo docs |
|---|---|---|---|---|---|
| 1 Khushi (BRFSS HPV/cervical screening) | 5 | 1 | 1 | 2 | 2 |
| 2 Hayden (chlorpyrifos and cancer) | 4 | 0 | 3 | 2 | 2 |
| 3 Alcohol and cancer | 6 | 0 | 2 | 4 | 2 |
| 4 Risk-factor early-onset cancer (eobc) | 6 | 1 | 1 | 1 | 2 |
| 5 Vape tax and overdose (UIOD) | 6 | 2 | 0 | 3 | 1 |
| 6 Nitrate and data centers | 6 | 1 | 2 | 1 | 1 |

Counts are for draft items only. "Open in repo docs" includes the README baseline claim, which applies to every project.

Each v4 tracked change was checked two ways: rejecting all changes reproduces v3 Clean paragraph for paragraph, and accepting all changes gives the intended text.

---

## Cross-project finding: the tracked-change baseline

The v3 README files state that the tracked manuscript compares the December clean Word file with v3, and that rejecting the changes recovers the baseline text. The reject-all text of each v3 Tracked file was compared with the December clean file (word-level similarity, difflib ratio):

| Project | Reject-all vs `revised/*_Clean.docx` | Closest earlier file (similarity) | Status |
|---|---|---|---|
| 1 Khushi | 0.887 | `original/HPV_Cervical_Screening_Manuscript_CEBP.docx` (0.992) | OPEN-REPO |
| 2 Hayden | 0.802 | `original/Baseline_text.md` (0.858) | OPEN-REPO |
| 3 Alcohol | 0.297 | `original/Manuscript-Alc-Cancer.docx` (0.734) | OPEN-REPO |
| 4 Risk-eobc | 0.189 | none above 0.40 | OPEN-REPO |
| 5 Vape | 0.150 | `original/IL_MD_methods_results.docx` (0.786) | OPEN-REPO |
| 6 Nitrate | 0.801 | `revised/Nitrate_Clean.docx` (0.801; differences remain in the abstract and declarations) | OPEN-REPO |

**Conclusion:** the README claim is not supported for any project. The v3 Tracked files were built on a baseline other than the December clean files. The v4 Tracked files in this delivery are built on v3 Clean, so their changes are correct relative to v3.

---

## 1. Khushi: HPV vaccination and cervical cancer screening (BRFSS 2012–2024)

### Draft log (first pass)

- D1. `VERIFICATION.md` cites "42,047 of 52,320" main-file records. No log contains 42,047.
- D2. Manuscript reports P < 0.0001 for 2023–2024 HPV-test initiation. The log displays 0.000 for that period coefficient.
- D3. Logs have no outcome labels. Outcome mapping was inferred from N (56,955 ever; 56,919 Pap; 31,139 HPV test; 52,320 concordant; 52,309 any test).
- D4. Bonferroni threshold for the 80 covariate tests is P < 0.0005 (the 100-test threshold). The six significant results also pass 0.05/80 = 0.000625.
- D5. STROBE flow items (10, 13, 14) need counts that are not in the logs.

### Final audit (second pass)

**PASS**

- Table 1 weighted means: 22.0, 11.1, 85.4, 75.4, 44.9, 76.6, 50.5 (non-Hispanic White), 79.6 (insured).
- Table 2 AMEs and 95% CIs: ever 9.8 (7.7–12.0); Pap 9.1 (7.4–10.9); HPV test 18.8 (15.3–22.3); concordant 8.0 (6.2–9.7); any test 7.8 (5.8–9.8); completion 8.7, 8.5, 15.6, 7.8, 7.7.
- Predictive margins 93.1 vs 83.2, 82.6 vs 73.4, 58.6 vs 39.8; relative difference 47.3%.
- Period interactions: 9 of 10 joint tests P < 0.05; one Bonferroni result (HPV-test initiation). Values 29.2, 8.3, 15.1 points; 2021–2022 concordant and any-test P = 0.002–0.028.
- Age interactions: one joint test P < 0.05 (P = 0.0032), as stated.
- Heterogeneity: 268 subgroup estimates = 40 + 68 + 160; all positive; range 1.6–29.2; 10 CIs include zero; 35 of 100 joint tests P < 0.05; 7 at the Bonferroni threshold.
- Covariate modifiers: 25 of 80 P < 0.05; 6 Bonferroni; 24 of 25 in the stated direction (NHW is the exception).
- Code: sample definitions, weights (`wt_final`) and clustering match the Methods.

**Disposition of draft items**

| Item | Status | Note |
|---|---|---|
| D1 42,047 | OPEN-REPO | No log supports it. Correct or cite the source in `VERIFICATION.md`. Manuscript does not contain it. |
| D2 P < 0.0001 | FIXED-v4 | Changed to P < 0.001 (tracked). Joint-test wording is unchanged. |
| D3 outcome labels | OPEN-AUTHOR | Add outcome labels to the logs. No effect on results. |
| D4 Bonferroni threshold | NOTE-v4 | Tracked author-confirm note added in the covariate results paragraph. |
| D5 flow counts | OPEN-AUTHOR | Supply individual-level flow counts for STROBE items 10, 13 and 14. |

**Revised manuscript (v4) changes:** P < 0.0001 → P < 0.001 for 2023–2024 HPV-test initiation; author note on the Bonferroni threshold for 80 tests.

**Open for author:** author fields, degrees, ORCIDs, funding, competing interests, and data-availability statement.

---

## 2. Hayden: chlorpyrifos regulatory period and cancer incidence (ages 0–24)

### Draft log (first pass)

- D1. The v3 README says "every retained older-group row" matches the population field. This holds only for 15–24. For 5–14 and 0–4, Rate matches Count × 100,000 / Pop.
- D2. Case totals for 0–4 (86,838) and 5–14 (48,874), and mean rates 22.99 and 12.69, are not in any log. Public extracts give 86,433 and 48,162 with 59 and 128 blank count cells. The gaps (405 and 712) are consistent with suppressed cells (fewer than 10).
- D3. README baseline claim: reject-all similarity to `Baseline_text.md` is 0.858 (see cross-project finding).
- D4. The 15–24 population field needs an author decision before submission (the v3 "Hold" decision).

### Final audit (second pass)

**PASS**

- Lag: all 816 pesticide rows have Year − Pest_Year = 1; 240 baseline rows (48 states × 5).
- Table 2 (eydx, Poisson and linear): −.0098 (−.0194, −.0002), P = .045; Poisson −.0121 (−.0215, −.0027), P = .012; 5–14 −.0111 in both models; 15–24 +.0074 (linear) and −.0099 (Poisson).
- Native-scale coefficients: −.2283 (P = .051); −.1427 (P = .083); +.2246 (P = .180).
- Table 1 state baselines: mean 87,748.96; median 57,441.17; Q1 19,730.16; Q3 134,757.91; min 294.00; max 439,938.91; sample SD 97,712.66; total 4,211,949.98; California 439,938.9.
- Panel SD 96,742.52 is consistent with the 48-state SD × √(893/911).
- Rate reproduction: Count × 100,000 / Pop matches Rate within 0.01 for all usable 0–4 and 5–14 rows. For 15–24, Count × 100,000 / the second population field matches within 0.000002, and Pop differs by at least 12.82 in all 960 rows. The "Hold" decision is supported.
- Models: Poisson uses `exposure(Pop)` and `fweight max_pop`; clustered standard errors are used (lines 972 and 1060 of the log); unclustered SE lines (610, 698) are not used.
- 247,223 cases and 29.85 mean rate for 15–24 reproduce.

**Disposition of draft items**

| Item | Status | Note |
|---|---|---|
| D1 README wording | OPEN-REPO | Restrict to 15–24. |
| D2 case totals | NOTE-v4 (two notes); OPEN-AUTHOR | Confirm against the source workbook. Public extracts do not reproduce them. |
| D3 baseline claim | OPEN-REPO | Not supported (0.858). |
| D4 population field | NOTE-v4; OPEN-AUTHOR | Author confirms the denominator for each age group. |

**Revised manuscript (v4) changes:** author-confirm notes on the 15–24 denominator and the 0–4 and 5–14 case totals, in the Data section and the Methods summary.

**Open for author:** population-field decision; SEER or source workbook for case totals; supplement S1; AI-use statement; author fields; archive DOI.

---

## 3. Alcohol: state drinking patterns and cancer incidence (2001–2022)

### Draft log (first pass)

- D1. Table 4: the "Cross" and "Total" responsiveness rows report identical estimates and CIs in every column (0.251, −1.109, 0.346, −2.164).
- D2. Table 3: female breast cancer, spirits, age 50+: −11.4 [−20.4, −0.0]. The interval is asymmetric about the estimate (implied upper bound near −2.4).
- D3. Table 2: female under-50 esophagus 0.0 [0.0, 0.0] is not resolved at displayed precision.
- D4. SEER*Stat histology selection cannot be reconstructed from the labels given.
- D5. Figure alt text reads "AI-generated content may be incorrect" (automatic alt text).
- D6. Table 4 uses "Spirit" in one row and "Spirits" elsewhere.

### Final audit (second pass)

**PASS**

- Table 1 arithmetic: early 1,533,783 = 322,559 + 1,211,224; late 8,874,506 = 2,889,619 + 5,984,887; total 10,408,289; site rows sum to the total; 85.3%, 49.1%, 30.9% and 80.05% (breast + colorectal, 8,331,696) reproduce.
- Abstract, Results and Tables 2–4 values match the text (for example, male under 50 beer 1.5 [0.5, 2.4]; male 50+ 20.2 [6.6, 33.8]; colorectal 14.4 [6.5, 22.4]; breast female −1.6 and −7.9; increase-all −1.5 [−2.5, −0.5]; male 50+ −18.4 [−32.7, −4.2]; 2021 female 50+ −12.6 [−24.4, −0.9]).
- `Figure_2_check.csv`: 22 comparisons; each difference (above − below) recomputed correctly and matches Table 2 at displayed precision.
- Figure 1 (rendered, page 9) ends at 2022. The December VERIFICATION statement "Figure 1 ends in 2021" is superseded.

**UNVERIFIED:** the repository holds only six Word files. There is no regression code, no logs, no source data, and no notebook (`Alc-1-Figures.ipynb`). Inferential results cannot be checked.

**Disposition of draft items**

| Item | Status | Note |
|---|---|---|
| D1 Cross/Total rows | NOTE-v4; OPEN-AUTHOR | Confirm against source output. |
| D2 spirits CI | NOTE-v4; OPEN-AUTHOR | Confirm bounds against source output. |
| D3 esophagus precision | OPEN-AUTHOR | Report more decimals or an exact-count note. Not changed. |
| D4 histology selection | OPEN-AUTHOR | Supply the SEER*Stat selection file or notes. |
| D5 alt text | OPEN-AUTHOR | Replace the automatic alt text with a description. Not changed in v4. |
| D6 label | OPEN-AUTHOR | Use one spelling ("Spirits"). Not changed in v4. |
| Figure 1 end year | OPEN-REPO | Correct the VERIFICATION statement to 2022. |

**Open for author:** regression code and logs; ethics; funding; competing interests; author degrees; contribution statement.

---

## 4. Risk-factor early-onset cancer (4-Risk-eobc)

### Draft log (first pass)

- D1. Text says the Midwest had the highest mean APC in four groups. Regions.csv shows the Midwest highest in all six groups analysed (all sites, obesity and physical inactivity, nitrate, alcohol, tobacco, HPV). It is also highest in a seventh row, "Other", which the manuscript does not define.
- D2. Table 2 ties at third place are not shown. Obesity and physical inactivity: Oklahoma and West Virginia both +2.6%/yr (2.2–3.1). HPV: Kansas and West Virginia both +0.5%/yr (different CIs). Table 2 lists Oklahoma and Kansas only.
- D3. VERIFICATION says the draft's 35 significant increases do not match. The manuscript reports 26 intervals above zero, which is consistent.
- D4. West Virginia HPV duplicate for 2002 is not in `2-Trends-long.csv`. Unverifiable without the workbook.
- D5. Workbook row counts (440, 194; Wyoming label) cannot be checked without the workbook.
- D6. Reference: Sung et al., *Lancet Oncology* 2025, volume 26, pages 51–63 (PMID 39674189). Check online.

### Final audit (second pass)

**PASS**

- All-site APC (N = 50): mean +0.282, SD 0.44, median +0.30, IQR 0.00–0.575; 36 positive; 26 intervals above zero; 3 below; 21 include zero. Mississippi is missing (as stated).
- District of Columbia −1.2 (−1.9, −0.5), Rhode Island −0.7, Massachusetts −0.5; North Dakota +1.2 (0.8, 1.6), Minnesota +1.0, Utah +1.0.
- Female all-site: 41 increasing, 0 decreasing; male: 4 increasing, 21 decreasing; means +0.65 and −0.28.
- Category means and counts (obesity and physical inactivity +1.65, 47 increasing, 0 decreasing, 3 stable; nitrate +0.95, 42 increasing; alcohol +0.68, 45 increasing; tobacco +0.12; HPV −0.44, 16 of 44 declining). Table 1 check CSV reproduces the rate pairs (for example, obesity and physical inactivity 37.1 → 53.6).
- Census-region means recomputed from `1-APC-long.csv` match `Regions.csv` for all groups. Northeast lowest for obesity, nitrate and HPV; South lowest for alcohol and tobacco.
- Oklahoma and West Virginia: both +28.8 absolute (32.7 → 61.5; 42.5 → 71.3).
- `check_apc.py` assertion `[50, 0.282, 26, 3, 21]` reproduces.
- Reference: the citation (authors, *Lancet Oncology*, volume 26, pages 51–63, 2025) matches a published reference list. The DOI is 10.1016/s1470-2045(24)00600-4. The PMID 39674189 was not confirmed.

**Disposition of draft items**

| Item | Status | Note |
|---|---|---|
| D1 Midwest "four" | FIXED-v4 | Text now says all six groups analysed, with values. |
| D2 Table 2 ties | NOTE-v4 | Tie note added (West Virginia tied with Oklahoma and Kansas; not listed). |
| D3 count of 35 vs 26 | PASS | Consistent. No action. |
| D4 West Virginia 2002 duplicate | UNVERIFIED | Needs the workbook. |
| D5 workbook counts | UNVERIFIED | Needs the workbook. |
| D6 PMID | OPEN-AUTHOR | Confirm PMID 39674189. Author list, journal, volume, pages and DOI match a published reference list; the PMID was not found in the sources checked. |

**Revised manuscript (v4) changes:** Midwest sentence corrected; Table 2 tie note added.

**Open for author:** SEER*Stat settings; annual extract confirmation; author credentials (Barnes); affiliations; ethics; disclosures. The "Other" row in `Regions.csv` should be defined or dropped from the analysis description.

---

## 5. Vape tax and unintentional overdose (5-Vape-Cig-UIOD)

### Draft log (first pass)

- D1. Bootstrap uses four Rademacher draws (two state clusters). Bootstrap P values can only be 0, 0.25, 0.50, 0.75 or 1. A reported "P < .001" means no draw was as extreme.
- D2. Results sentence: "the overall youth association was primarily driven by the male youth subgroup." The sex difference was not tested (the Discussion says so).
- D3. The Discussion sentence about older-adult and youth point estimates (2.59 vs 0.85) is correct.
- D4. Introduction literature citations not verified.
- D5. Ethics, funding and competing-interest placeholders remain.
- D6. Mortality query (multiple vs underlying cause) cannot be verified: no query file in the repository.

### Final audit (second pass)

**PASS**

- Six coefficients and SEs match `Estimates.txt` and the logs: youth 0.8504708 (SE 0.2430151); male 1.27932 (0.0085114); female 0.4216219 (0.4957991); placebo combined 2.592084 (8.797606); placebo male 5.162933 (14.24525); placebo female 0.0212339 (3.657945).
- Conventional P values reproduce as t(1) with two clusters: t = 3.50 → .177; t = 150.3 → .004; t = 0.85 → .551; placebo .818, .779, .996.
- Bootstrap P values match the logs: youth and male 0.0000; female and placebos 0.5000. Confidence sets match: youth [0.611, 1.09]; male [1.27, 1.288]; female [−0.069, 0.912]; placebo combined [−6.05, 11.23]; placebo male [−8.85, 19.18]; placebo female [−3.58, 3.62].
- Sample: 1,260 − 252 (District of Columbia, dropped in the manuscript) = 1,008; 336 youth; 672 older.

**UNVERIFIED:** `check_coefficients.py` needs the Drive CSV (`uiod-IL_MD_DC-tax.csv`) and was not run. The CDC WONDER query is absent.

**Disposition of draft items**

| Item | Status | Note |
|---|---|---|
| D1 discrete bootstrap P | FIXED-v4 | Methods note added. Explains the four-draw limit and the meaning of "P < .001". No method change. |
| D2 "primarily driven" | FIXED-v4 | Reworded: male estimate (1.28) larger than female (0.42), sex difference not tested formally. |
| D3 older vs youth | PASS | No action. |
| D4 literature citations | OPEN-AUTHOR | Not verified in this pass. |
| D5 placeholders | OPEN-AUTHOR | Ethics, funding and competing interests. |
| D6 query file | OPEN-AUTHOR | Provide the CDC WONDER query and the query-to-cause mapping. |

**Revised manuscript (v4) changes:** bootstrap discreteness note in Methods; "primarily driven" wording corrected.

**Open for author:** original `areg` and `boottest` run files; CDC WONDER query; ethics; funding.

---

## 6. Nitrate and data centers in Iowa (6-Nitrate-datacenter)

### Draft log (first pass)

- D1. Abstract: "The highest modeled export scenario added 0.070 mg/L at mean Raccoon River flow." Table 5 and `results.json` show larger bounds: the full 2,000-acre Apple site (2,771 acres) gives 0.181 mg/L at mean flow and 2.381 mg/L at Q90 flow (118 cfs) under the 250 kg/ha/yr ceiling. Section 6.6 has the same omission.
- D2. Table 5 omits the full-site mean-flow and Q90 rows that the analysis output contains.
- D3. Section 6.6: "about 23.3 million kg/yr" basin load and "about four times the agricultural yield" do not appear in any supplied table.
- D4. Abstract word count is stated as 213. A whitespace count gives about 225 after removing the four section labels. Counting rules vary, so this needs a recount. The section count (3,468) was not checked.
- D5. README: "Rejecting text revisions recovers the baseline text." Not supported (see cross-project finding).
- D6. Discussion numbers: only three decimal numbers appear in Sections 7–8, and all three match the regenerated outputs.

### Final audit (second pass)

**PASS**

- Manifest: 57 entries in `3-claude.zip`; 0 mismatches. Repository code matches archive copies.
- Re-run: `04_analyze.py` exit 0 (about 2 minutes); `05_verify_pipeline.py` 25 of 25 checks passed.
- Regenerated CSVs versus supplied: all eight match within 2.1e-15 (tolerance 1e-12); `results.json` has 2,363 keys; 1,513 numeric values compared; no key mismatches.
- Table 3 (main estimates; CSV `table2`): host −0.136 (95% CI −0.985, 0.755; 90% −0.72, 0.475; P = .546); 5 km −0.232 (one unit); 10 km −0.136 (95% CI −1.045, 0.74; P = .593); 15 km +0.694 (95% CI −0.19, 1.14; P = .095); 20 km +0.355 (ten units; P = .199).
- Table 4 (sensitivity and negative controls; CSV `table3_sensitivity` and `table3b`): effects, randomization P values and the 95% sets for the 13 specification rows (15 km and host) match the CSV under ties-away-from-zero rounding (for example, 15 km strict controls 0.709 → 0.71, 95% set −0.20 to 1.13). Negative controls: 2.58 (P = .17) and 1.71 (P = .21) match.
- DMWW sensitivity: 15 km excluding DMWW 0.093 (+0.09).
- Randomization draws: 2,000 re-sitings for the main estimates; 1,000 for the sensitivity analyses (as stated). The host region-by-source-by-year specification used 999 valid draws (as stated).
- Original specification on observed data: operational −0.15 (SE 0.16); construction −0.16 (SE 0.19, P = .39); equivalence test interval for construction −0.48 to 0.16 (90%).
- Cleaning counts: 16,603 entry-point samples; 845 community water systems.
- Mass balance (Table 5): documented central-Iowa campus values match the CSV (low-input −0.007; 100 kg ceiling 0.023 and 0.060; 250 kg ceiling 0.070, 0.181, 0.920). Missouri and Cedar values match. Basin share 0.049% reproduces (1,071 acres of 3,441 mi² × 640 acres/mi²).
- Re-siting universe: "Iowa places with at least 2,000 residents" matches `04_analyze.py`.
- Discussion arithmetic: 0.07 × 10 mg/L = 0.7 mg/L (blend illustration).

**Disposition of draft items**

| Item | Status | Note |
|---|---|---|
| D1 abstract "highest" | FIXED-v4 | Abstract and Section 6.6 now name the documented-campus bound (0.070) and the full-site bounds (0.181 mean; 2.381 Q90). |
| D2 Table 5 rows | NOTE-v4; OPEN-AUTHOR | Note added; authors should add the rows or confirm the omission. |
| D3 basin load and yield | NOTE-v4; OPEN-AUTHOR | Source needed. |
| D4 abstract word count | OPEN-AUTHOR | Recount under the journal's rule. Section count not checked. |
| D5 README baseline claim | OPEN-REPO | Not supported (0.80 similarity to `Nitrate_Clean.docx`). |
| D6 Discussion numbers | PASS | All matched. |

**Revised manuscript (v4) changes:** abstract result sentence corrected; Section 6.6 full-site bounds added; author notes on Table 5 and on the basin-load source.

**Open for author:** post-2019 monitoring and operating records (not in scope); author fields; funding; competing interests; AI-use statement; archive DOI for code and data.

---

## Repository corrections (not made; push blocked)

These corrections belong in the repository's README and VERIFICATION files. They cannot be pushed until GitHub is connected.

1. **1-Khushi `VERIFICATION.md`:** remove or source "42,047 of 52,320".
2. **2-Hayden `README.md`:** replace "every retained older-group row" with "every retained 15–24 row".
3. **3-Alcohol `VERIFICATION.md`:** replace "Figure 1 ends in 2021" with "Figure 1 ends in 2022".
4. **4-Risk-eobc `README.md`:** replace "four groups" with "all six groups analysed".
5. **All six `README.md` files:** replace "Rejecting text revisions recovers the baseline text" with the baseline that each file actually matches (see the cross-project table).

## Items the authors must complete before submission

- Author names, degrees, affiliations, ORCIDs, corresponding-author details (all projects).
- Funding, competing interests, ethics, and contribution statements (all projects).
- Source files named in the notes above: Khushi logs with outcome labels and flow counts; Hayden source workbook; Alcohol regression code and logs; Risk workbook and PMID; Vape query file and Drive CSV; Nitrate basin-load source and Table 5 rows.
