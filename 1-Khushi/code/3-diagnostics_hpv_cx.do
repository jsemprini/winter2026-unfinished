/********************************************************************
3-diagnostics_hpv_cx.do
Pre-analysis diagnostics: BRFSS 2012-2024 HPV vaccination + cervical screening
Run after 0-2 (re-run with the patched 0/1/2 files first).
********************************************************************/

clear all
set more off
global outdir "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"
use "$outdir/brfss_hpv_cx_2012_2024-toanalyze.dta", clear

cd "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"


log using "$outdir/diagnostics3.log", replace text


*==================================================================*
* 0. STATES CONTRIBUTING TO EACH OUTCOME, BY YEAR (all 2012-2024)
*==================================================================*

preserve
gen byte in_cx    = samp_cx  & !missing(cx_concord)
gen byte in_hpv   = samp_hpv
gen byte in_hpvv  = samp_hpv & src > 0          // came from a version file
gen byte in_joint = samp_joint & !missing(vax_screen)
collapse (max) in_* territory (sum) n_cx=in_cx n_hpv=in_hpv, by(survey_year _state)
foreach v in in_cx in_hpv in_hpvv in_joint {
    di as text _n "---- # jurisdictions: `v' (cols: 0 = state/DC, 1 = territory) ----"
    tab survey_year territory if `v'
}
table survey_year, statistic(sum n_cx n_hpv) nformat(%10.0fc)
restore


*==================================================================*
* 1. STRUCTURE, WEIGHTS, DESIGN
*==================================================================*

* Weights present and positive in the main file
count if src == 0 & (missing(wt) | wt <= 0)

* Weighted population by year (main file, all retained records) --
* should be stable year to year; big jumps = compile problem
table survey_year if src == 0, statistic(sum wt) statistic(count wt) nformat(%14.0fc)

* State-years present in main file (expect ~53-54 per year)
egen byte _tagsy = tag(survey_year _state) if src == 0
tab survey_year if _tagsy
drop _tagsy

* Singleton strata / PSU structure
svyset psu_id [pw = wt_cx_pool], strata(strata_id) singleunit(centered)
svydescribe if samp_cx, single


*==================================================================*
* 2. UNIVERSE / SKIP-PATTERN CHECKS
*==================================================================*

* (a) Were cervical items asked of anyone but women? (esp. 2022)
tab survey_year female if !missing(cx_ever), missing

* (b) Cervical items by age (who is in universe each year)
tab agecat_cx survey_year if female == 1 & !missing(cx_ever)
tab agecat_cx survey_year if female == 1 &  missing(cx_ever)

* (c) Hysterectomy missingness -- 2016 has ~50k more missing than other years
tab survey_year hyst if female == 1, row missing
tab agecat_cx hyst if female == 1 & survey_year == 2016, row missing
tab _state survey_year if female == 1 & missing(hyst) & inrange(agey, 21, 65) & survey_year == 2016

* (d) HPV module: respondents outside 18-49 by state-year
tab _state survey_year if !missing(hpv_raw) & agey > 49
tab agey if !missing(hpv_raw) & agey > 49

* (e) HPV test item: where was it actually asked? (2014 = module only)
tab _state survey_year if hpvtest_asked == 1 & survey_year == 2014
tab survey_year hpvtest_asked if samp_cx


*==================================================================*
* 3. ITEM NONRESPONSE WITHIN ANALYTIC SAMPLES
*==================================================================*

foreach y in cx_concord cx_concord_strict cx_pap3yr cx_any3yr cx_never cx_hpvbased {
    di as text _n "---- missing `y' in samp_cx ----"
    tab survey_year if samp_cx, summarize(`y') means
    gen byte _m = missing(`y') if samp_cx
    tab survey_year _m if samp_cx, row nofreq
    drop _m
}

* Raw HPV item DK/Ref (hpv_raw 7/9) and doses DK among initiators
tab survey_year hpv_raw if hpv_src_use & inrange(agey, 18, 49), row missing
tab survey_year hpv_doses_dk if samp_hpv & hpv_ever == 1, row

* Are nonrespondents different? (MAR plausibility) -- e.g., doses DK by age/sex
logit hpv_doses_dk i.agecat_hpv i.female i.race5 i.educ4 i.survey_year if samp_hpv & hpv_ever == 1

* Covariate missingness in each sample
foreach x in race5 educ4 income5 insured usualdoc costbarrier checkup_1yr married metro sexminority {
    gen byte _m = missing(`x')
    di as text _n "---- % missing `x' ----"
    tab survey_year _m if samp_cx,  row nofreq
    tab survey_year _m if samp_hpv, row nofreq
    drop _m
}


*==================================================================*
* 4. MEASUREMENT DISCONTINUITY (2012-2020 vs 2022 vs 2024)
*==================================================================*

svyset psu_id [pw = wt], strata(strata_id) singleunit(centered)

* Weighted outcome by year (single-year weights)
svy, subpop(samp_cx): mean cx_concord cx_pap3yr cx_any3yr cx_never, over(survey_year)

* Is the 2022 drop concentrated in never-screened? (item wording change)
svy, subpop(samp_cx): proportion cx_time, over(survey_year)
svy, subpop(if samp_cx & inlist(survey_year, 2020, 2022, 2024)): ///
    mean cx_never, over(survey_year agecat_cx)

* 2022+ type-of-test profile
svy, subpop(if samp_cx & cx_newitems): proportion cx_lasttype, over(survey_year)

* Own measure vs CDC calculated variables
tab cx_pap3yr cdc_rfpap if samp_cx, missing
tab cx_concord cdc_paphpv if samp_cx & survey_year == 2024, missing
* who is "not concordant" for us but missing for CDC _PAPHPV1?
tab cx_ever cx_time if samp_cx & survey_year == 2024 & cx_concord == 0 & missing(cdc_paphpv), missing

* Logical consistency
count if cx_ever == 0 & (pap_3yr == 1 | hpvt_5yr == 1)       // should be 0
count if pap_3yr == 1 & cx_any3yr == 0 & samp_cx             // should be 0
count if hpv_ever == 0 & inrange(hpv_doses, 1, 3)            // should be 0
count if samp_joint & !samp_hpv                              // should be 0


*==================================================================*
* 5. HPV SAMPLE COMPOSITION (not nationally representative)
*==================================================================*

svyset psu_id [pw = wt_hpv], strata(strata_id) singleunit(centered)

* State-year panel and cell sizes
tab _state survey_year if samp_hpv
tab survey_year female if hpv_catchup_elig == 1          // concordance denominators

* Initiation by state-year (spot outlier states)
table (_state) (survey_year) if samp_hpv, statistic(mean hpv_init) nformat(%5.3f)

* Trend net of state composition
svy, subpop(samp_hpv): logit hpv_init i.survey_year i._state i.agecat_hpv i.female

* Territories in HPV sample (VI 2024)
tab territory survey_year if samp_hpv

* Cohort structure: routine/catch-up/aged-out by year (age-period-cohort overlap)
tab survey_year hpv_cohort if samp_hpv, row


*==================================================================*
* 6. PRECISION / SMALL CELLS
*==================================================================*

* Flag estimates with n < 50 or RSE > 30% (NCHS-style suppression)
svy, subpop(if hpv_catchup_elig == 1): mean hpv_concord, over(survey_year female)
estat cv
svy, subpop(samp_joint): proportion vax_screen, over(survey_year)
estat cv


*==================================================================*
* 7. EXTERNAL BENCHMARK
*==================================================================*
* Compare cx_pap3yr (2012-2020) and CDC-comparable 2024 estimates to the
* BRFSS Prevalence & Trends Data tool (Cancer Screening -> Pap test)
* for the same years/ages. Differences > ~1-2 pts suggest a coding issue.
svy, subpop(samp_cx): mean cx_pap3yr, over(survey_year)

log close
