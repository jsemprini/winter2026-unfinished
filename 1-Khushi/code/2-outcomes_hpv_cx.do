/********************************************************************
2-outcomes_hpv_cx.do
Create analytic samples, outcomes, and guideline-concordance measures
BRFSS 2012-2024 (even years)

GUIDELINES APPLIED
 Cervical (USPSTF 2012 / 2018; average-risk, intact cervix):
   21-29: Pap every 3 years (HPV testing not recommended <30)
   30-65: Pap every 3 yrs OR hrHPV test (primary or co-test) every 5 yrs
   >65 with adequate prior screening, or hysterectomy: screening NOT recommended
 HPV vaccine (ACIP):
   Routine age 11-12; catch-up through 26 (females since 2006; males
   through 21 until the June 2019 harmonization, through 26 thereafter);
   27-45 shared clinical decision-making (2019+).
   2 doses if started before 15th birthday (Dec 2016+), otherwise 3 doses.
********************************************************************/

clear all
set more off

global outdir "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"

use "$outdir/brfss_hpv_cx_2012_2024-harmonized.dta", clear

cd "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"

log using outcomes3.log, replace


*==================================================================*
* A. CERVICAL CANCER SCREENING OUTCOMES
*==================================================================*

* Guideline population: women 21-65, no hysterectomy, main file only
gen byte samp_cx = (src == 0 & female == 1 & inrange(agey, 21, 65) & hyst == 0)
label variable samp_cx "Cx sample: women 21-65, intact cervix (main file)"

*---- A1. Primary: USPSTF concordance ----*
* HPV-test DK / not asked is treated as "no HPV test" when Pap is not current
gen byte cx_concord = .
replace cx_concord = pap_3yr                  if samp_cx & inrange(agey, 21, 29)
replace cx_concord = 1                        if samp_cx & inrange(agey, 30, 65) & (pap_3yr == 1 | hpvt_5yr == 1)
replace cx_concord = 0                        if samp_cx & inrange(agey, 30, 65) & pap_3yr == 0 & hpvt_5yr != 1
label values cx_concord yesno_lbl
label variable cx_concord "USPSTF-concordant cervical screening (primary)"

*---- A2. Sensitivity: HPV DK -> missing (years HPV test asked) ----*
gen byte cx_concord_strict = cx_concord
replace cx_concord_strict = . if samp_cx & inrange(agey, 30, 65) & pap_3yr == 0 ///
                                & missing(hpvt_5yr) & hpvtest_asked
label variable cx_concord_strict "USPSTF-concordant (HPV DK set to missing)"

*---- A3. Pap-only (comparable across ALL years incl. 2012; ~CDC _RFPAP) ----*
gen byte cx_pap3yr = pap_3yr if samp_cx
label variable cx_pap3yr "Pap within 3 yrs, women 21-65 w/o hysterectomy"

*---- A4. Any test within 3 years / never screened ----*
gen byte cx_any3yr = inrange(cx_time, 1, 3) if samp_cx & (!missing(cx_time) | cx_ever == 0)
gen byte cx_never  = (cx_ever == 0) if samp_cx & !missing(cx_ever)
label variable cx_any3yr "Any cervical screening test within 3 yrs"
label variable cx_never  "Never screened for cervical cancer"

*---- A5. Primary HPV / co-testing (2022+ only; women 30-65) ----*
gen byte cx_hpvbased = inlist(cx_lasttype, 2, 3) if samp_cx & inrange(agey, 30, 65) & !missing(cx_lasttype)
label variable cx_hpvbased "Most recent screen included HPV test (2022+, 30-65)"

*---- A6. Potential over-/low-value screening ----*
* Screened within past year (intervals shorter than recommended)
gen byte cx_annual = (cx_time == 1) if samp_cx & (!missing(cx_time) | cx_ever == 0)
label variable cx_annual "Screened <1 yr ago (potential over-screening), 21-65"

* Recent screening after hysterectomy (reason for hysterectomy unknown)
gen byte samp_cx_hyst = (src == 0 & female == 1 & agey >= 21 & hyst == 1)
gen byte cx_lowval_hyst = inrange(cx_time, 1, 3) if samp_cx_hyst & (!missing(cx_time) | cx_ever == 0)
label variable cx_lowval_hyst "Screened w/in 3 yrs despite hysterectomy"

* Recent screening age >65 (prior adequate screening not observable)
gen byte samp_cx_65 = (src == 0 & female == 1 & agey > 65 & hyst == 0)
gen byte cx_lowval_65 = inrange(cx_time, 1, 3) if samp_cx_65 & (!missing(cx_time) | cx_ever == 0)
label variable cx_lowval_65 "Screened w/in 3 yrs, age 66+ (potential low-value)"

* Screening before age 21
gen byte samp_cx_u21 = (src == 0 & female == 1 & inrange(agey, 18, 20))
gen byte cx_lowval_u21 = (cx_ever == 1) if samp_cx_u21 & !missing(cx_ever)
label variable cx_lowval_u21 "Ever screened, age 18-20 (not recommended <21)"

* Measurement flags
gen byte cx_hpv_notasked = (hpvtest_asked == 0)
label variable cx_hpv_notasked "HPV test not asked in state-year (30-65 concordance = Pap only)"


*==================================================================*
* B. HPV VACCINATION OUTCOMES
*==================================================================*

* Maximal sample: every valid HPV response (module universe is 18-49, but
* some states asked older adults). samp_hpv1849 = CDC module universe.
gen byte samp_hpv = (hpv_src_use == 1 & agey >= 18 & !missing(agey) & !missing(hpv_ever))
label variable samp_hpv "HPV sample: all valid responses, age 18+"
gen byte samp_hpv1849 = (samp_hpv & inrange(agey, 18, 49))
label variable samp_hpv1849 "HPV sample restricted to module universe 18-49"

*---- B1. Initiation ----*
gen byte hpv_init = hpv_ever if samp_hpv
label values hpv_init yesno_lbl
label variable hpv_init "HPV vaccine initiation (>=1 dose)"

*---- B2. Completion ----*
* (a) Conservative: 3 shots / "all shots"
gen byte hpv_complete3 = (hpv_doses == 3) if samp_hpv & !missing(hpv_doses)
label variable hpv_complete3 "HPV series complete: 3 / all shots"

* (b) ACIP-approximate: 3/all shots, OR 2 shots if birth cohort could have
*     started <15 under the 2-dose schedule (born ~2002+). Age at initiation
*     is NOT collected, so this is an approximation.
gen byte hpv_complete_acip = .
replace hpv_complete_acip = 0 if samp_hpv & inrange(hpv_doses, 0, 2)
replace hpv_complete_acip = 1 if samp_hpv & hpv_doses == 3
replace hpv_complete_acip = 1 if samp_hpv & hpv_doses == 2 & byear >= 2002 & !missing(byear)
label variable hpv_complete_acip "HPV series complete (ACIP-approx, 2-dose if born 2002+)"

* (c) Doses among initiators
gen byte hpv_doses_init = hpv_doses if samp_hpv & hpv_ever == 1
label values hpv_doses_init doses_lbl
label variable hpv_doses_init "Number of doses among initiators"

*---- B3. Guideline eligibility ----*
gen byte hpv_catchup_elig = 0 if samp_hpv
replace hpv_catchup_elig = 1 if samp_hpv & female == 1 & inrange(agey, 18, 26)
replace hpv_catchup_elig = 1 if samp_hpv & female == 0 & inrange(agey, 18, 21) & survey_year <= 2019
replace hpv_catchup_elig = 1 if samp_hpv & female == 0 & inrange(agey, 18, 26) & survey_year >= 2020
label variable hpv_catchup_elig "In ACIP routine/catch-up age range at survey"

gen byte hpv_scdm_elig = (inrange(agey, 27, 45) & survey_year >= 2020) if samp_hpv
label variable hpv_scdm_elig "ACIP shared decision-making age 27-45 (2020+)"

*---- B4. Guideline-concordant vaccination ----*
gen byte hpv_concord = hpv_complete_acip if hpv_catchup_elig == 1
label values hpv_concord yesno_lbl
label variable hpv_concord "ACIP-concordant: series complete among catch-up-eligible"

gen byte hpv_concord_init = hpv_init if hpv_catchup_elig == 1
label variable hpv_concord_init "Initiated among catch-up-eligible"

*---- B5. Birth-cohort exposure to recommendation ----*
* Age when routine recommendation began: females 2006, males 2011
gen int age_at_rec = cond(female == 1, 2006 - byear, 2011 - byear) if !missing(byear, female)
gen byte hpv_cohort = .
replace hpv_cohort = 1 if age_at_rec <= 12                      // could be vaccinated at routine age
replace hpv_cohort = 2 if inrange(age_at_rec, 13, 26)           // catch-up only
replace hpv_cohort = 3 if age_at_rec > 26 & !missing(age_at_rec) // aged out before rec
label define cohort_lbl 1 "Routine-age cohort" 2 "Catch-up cohort" 3 "Aged out at rec", replace
label values hpv_cohort cohort_lbl
label variable hpv_cohort "Birth cohort relative to ACIP rec (F 2006, M 2011)"


*==================================================================*
* C. JOINT VACCINATION x SCREENING (women 21-49, HPV module states)
*    Uses version-file records where applicable -> use wt_hpv
*==================================================================*

gen byte samp_joint = (samp_hpv & female == 1 & inrange(agey, 21, 65) & hyst == 0)

* concordance for joint sample (computed on any src)
gen byte _cxc = .
replace _cxc = pap_3yr if samp_joint & inrange(agey, 21, 29)
replace _cxc = 1       if samp_joint & inrange(agey, 30, 65) & (pap_3yr == 1 | hpvt_5yr == 1)
replace _cxc = 0       if samp_joint & inrange(agey, 30, 65) & pap_3yr == 0 & hpvt_5yr != 1

gen byte vax_screen = .
replace vax_screen = 1 if samp_joint & hpv_ever == 1 & _cxc == 1
replace vax_screen = 2 if samp_joint & hpv_ever == 1 & _cxc == 0
replace vax_screen = 3 if samp_joint & hpv_ever == 0 & _cxc == 1
replace vax_screen = 4 if samp_joint & hpv_ever == 0 & _cxc == 0
label define vs_lbl 1 "Vaccinated, screened" 2 "Vaccinated, not screened" ///
                    3 "Unvaccinated, screened" 4 "Unvaccinated, not screened", replace
label values vax_screen vs_lbl
label variable vax_screen "HPV vaccination x USPSTF-concordant screening"
rename _cxc cx_concord_joint
label variable cx_concord_joint "USPSTF-concordant screening (joint sample)"


*==================================================================*
* D. POOLED WEIGHTS + SURVEY DESIGN
*==================================================================*

quietly levelsof survey_year if src == 0
local nyrs = r(r)
gen double wt_cx_pool  = wt / `nyrs'     if src == 0
gen double wt_hpv_pool = wt_hpv / `nyrs' if hpv_src_use == 1
label variable wt_cx_pool  "Pooled weight, main file (/# years)"
label variable wt_hpv_pool "Pooled weight, HPV analyses (/# years)"

* Cervical screening (and anything using main-file records only):
*   svyset psu_id [pw = wt_cx_pool], strata(strata_id) singleunit(centered)
*   svy, subpop(samp_cx): mean cx_concord, over(survey_year)
*   svy, subpop(if samp_cx & survey_year == 2024): mean cx_concord
*
* HPV vaccination / joint:
*   svyset psu_id [pw = wt_hpv_pool], strata(strata_id) singleunit(centered)
*   svy, subpop(samp_hpv): mean hpv_init hpv_complete3 hpv_complete_acip, over(survey_year)
*   svy, subpop(if hpv_catchup_elig == 1): mean hpv_concord, over(female)
*   svy, subpop(samp_joint): proportion vax_screen
*
* POOLED CROSS-SECTION MODELS (maximal sample; year + state FE absorb
* differences in which states/years contribute and item-wording changes):
*   svy, subpop(samp_hpv): logit hpv_init i.agecat_hpv i.female i.race5 ///
*        i.educ4 i.income5 i.insured i.survey_year i._state
*   svy, subpop(samp_cx): logit cx_concord i.agecat_cx i.race5 i.educ4 ///
*        i.income5 i.insured i.usualdoc i.survey_year i._state
*   (i.survey_year absorbs the 2021+ cervical item redesign; add
*    i.cx_newitems#<covariate> to test whether associations differ.)
*
* NOTE: for single-year estimates use wt (not the pooled weight).
* NOTE: HPV estimates reflect only states using the module each year;
*       they are NOT nationally representative. Include state FE or
*       restrict to a balanced state panel for trends.

*==================================================================*
* D2. TWO-YEAR PERIODS
*   Buckets start on odd years so the 2021 cervical item redesign falls
*   on a boundary (no bucket mixes old and new items):
*     2012 | 2013-14 | 2015-16 | 2017-18 | 2019-20 | 2021-22 | 2023-24
*   2012 stands alone (no 2011). Cervical data in odd years come from
*   only 0-5 jurisdictions, so each bucket's cervical estimate is
*   dominated by its even year.
*==================================================================*
 
gen byte period2 = .
replace period2 = 1 if survey_year == 2012
replace period2 = 2 if inlist(survey_year, 2013, 2014)
replace period2 = 3 if inlist(survey_year, 2015, 2016)
replace period2 = 4 if inlist(survey_year, 2017, 2018)
replace period2 = 5 if inlist(survey_year, 2019, 2020)
replace period2 = 6 if inlist(survey_year, 2021, 2022)
replace period2 = 7 if inlist(survey_year, 2023, 2024)
label define period2_lbl 1 "2012" 2 "2013-14" 3 "2015-16" 4 "2017-18" ///
                         5 "2019-20" 6 "2021-22" 7 "2023-24", replace
label values period2 period2_lbl
label variable period2 "Two-year survey period"
 
* Weights for period estimates: divide by # years in the bucket
* (proportions/ORs unchanged; totals = average annual population)
gen byte _nyrs_p = cond(period2 == 1, 1, 2)
gen double wt_cx_p2  = wt / _nyrs_p     if src == 0
gen double wt_hpv_p2 = wt_hpv / _nyrs_p if hpv_src_use == 1
drop _nyrs_p
label variable wt_cx_p2  "Weight for 2-year periods, main file"
label variable wt_hpv_p2 "Weight for 2-year periods, HPV/joint"
 
*   svyset psu_id [pw = wt_cx_p2], strata(strata_id) singleunit(centered)
*   svy, subpop(samp_cx): mean cx_concord, over(period2)
*   svyset psu_id [pw = wt_hpv_p2], strata(strata_id) singleunit(centered)
*   svy, subpop(samp_hpv): mean hpv_init, over(period2)
*   Models: use i.period2 in place of i.survey_year.
 
tab period2 samp_cx if src == 0
tab period2 samp_hpv
*==================================================================*
* E. CHECKS
*==================================================================*

* Compare own Pap measure to CDC calculated var (universes differ in 2012)
tab cx_pap3yr cdc_rfpap if samp_cx, missing
* Compare own concordance to CDC _PAPHPV1 (2024)
tab cx_concord cdc_paphpv if samp_cx & survey_year == 2024, missing

tab survey_year cx_concord if samp_cx, row missing
tab survey_year hpv_init   if samp_hpv, row missing
tab survey_year hpv_doses_init, row missing


*==================================================================*
* F. SAVE
*==================================================================*

order survey_year src _state strata_id psu_id wt wt_cx_pool wt_hpv wt_hpv_pool ///
      samp_cx samp_hpv samp_joint female agey
compress
save "$outdir/brfss_hpv_cx_2012_2024-toanalyze.dta", replace

log close
