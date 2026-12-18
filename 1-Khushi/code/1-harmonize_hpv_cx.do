/********************************************************************
1-harmonize_hpv_cx.do
Clean + harmonize HPV vaccination, cervical screening, and covariates
BRFSS 2012-2024 (even years)

Convention: 7/77 (DK) and 9/99 (Refused) -> missing (.) unless noted.
One harmonized variable per concept; raw source vars dropped at end.
********************************************************************/

clear all
set more off

global outdir "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"

use "$outdir/brfss_hpv_cx_2012_2024-compiled.dta", clear

cd "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"

log using harmonize3.log, replace

* Make sure every source var exists (missing where not asked) so code runs
foreach v in sex sex1 sexvar _sex age_raw _impage _age80 ///
    hpvadvc2 hpvadvc3 hpvadvc4 hpvadsht hpvadsh1 ///
    hadpap2 lastpap2 hpvtest hplsttst hadhyst2 ///
    cervscrn crvclcnc crvclpap crvclhpv pregnant ///
    chcocncr chcocnc1 _racegr2 _racegr3 _racegr4 _imprace _educag _incomg _incomg1 marital ///
    hlthpln1 _hlthpln _hlthpl1 _hlthpl2 persdoc2 persdoc3 medcost medcost1 checkup1 ///
    sxorient somale sofemale trnsgndr _metstat _urbstat {
    capture confirm variable `v'
    if _rc gen byte `v' = .
}


*==================================================================*
* 1. SEX AND AGE
*==================================================================*

* Sex: _SEX (2019+) > SEXVAR (2019+) > SEX1 (2018) > SEX (2012-2016)
gen byte female = .
foreach sv in _sex sexvar sex1 sex {
    replace female = (`sv' == 2) if missing(female) & inlist(`sv', 1, 2)
}
label define female_lbl 0 "Male" 1 "Female", replace
label values female female_lbl
label variable female "Female (harmonized)"

* Single-year age: _AGE80 (2013+), _IMPAGE / AGE (2012)
gen int agey = _age80
replace agey = _impage if missing(agey) & inrange(_impage, 18, 99)
replace agey = age_raw if missing(agey) & inrange(age_raw, 18, 99)
label variable agey "Age in years (80 = 80+)"

gen byte agecat_cx = .
replace agecat_cx = 1 if inrange(agey, 21, 29)
replace agecat_cx = 2 if inrange(agey, 30, 39)
replace agecat_cx = 3 if inrange(agey, 40, 49)
replace agecat_cx = 4 if inrange(agey, 50, 65)
replace agecat_cx = 5 if agey > 65 & !missing(agey)
label define agecx_lbl 1 "21-29" 2 "30-39" 3 "40-49" 4 "50-65" 5 "66+", replace
label values agecat_cx agecx_lbl

gen byte agecat_hpv = .
replace agecat_hpv = 1 if inrange(agey, 18, 26)
replace agecat_hpv = 2 if inrange(agey, 27, 34)
replace agecat_hpv = 3 if inrange(agey, 35, 45)
replace agecat_hpv = 4 if inrange(agey, 46, 65)
label define agehpv_lbl 1 "18-26" 2 "27-34" 3 "35-45" 4 "46-65", replace
label values agecat_hpv agehpv_lbl

* Approximate birth year (+/- 1 yr; interview date vs birthday unknown)
gen int byear = survey_year - agey
label variable byear "Approximate birth year"


*==================================================================*
* 2. HPV VACCINATION (optional module)
*==================================================================*

* Raw ever-vaccinated: HPVADVC2 (2012-2018), HPVADVC4 (2020-2024)
gen byte hpv_raw = .
foreach v in hpvadvc2 hpvadvc3 hpvadvc4 {
    replace hpv_raw = `v' if missing(hpv_raw) & !missing(`v')
}

gen byte hpv_ever = .
replace hpv_ever = 1 if hpv_raw == 1
replace hpv_ever = 0 if inlist(hpv_raw, 2, 3)          // 3 = doctor refused -> not vaccinated
label define yesno_lbl 0 "No" 1 "Yes", replace
label values hpv_ever yesno_lbl
label variable hpv_ever "Ever received HPV vaccine"

gen byte hpv_docrefused = (hpv_raw == 3) if inlist(hpv_raw, 1, 2, 3)
label variable hpv_docrefused "HPV vaccine: doctor refused when asked"

* Raw number of shots: HPVADSHT (2012-2022), HPVADSH1 (2024)
gen byte hpv_shots_raw = hpvadsht
replace hpv_shots_raw = hpvadsh1 if missing(hpv_shots_raw) & !missing(hpvadsh1)

* >>> CHECK: confirm 2024 HPVADSH1 coding matches (1,2 = #, 3 = all, 7 DK, 9 Ref)
tab survey_year hpv_shots_raw if hpv_ever == 1, missing

gen byte hpv_doses = .
replace hpv_doses = 0 if hpv_ever == 0
replace hpv_doses = hpv_shots_raw if hpv_ever == 1 & inlist(hpv_shots_raw, 1, 2, 3)
* A few 2016/2018 records report 4-8 shots on HPVADSHT -> treat as 3+ (complete)
replace hpv_doses = 3 if hpv_ever == 1 & inrange(hpv_shots_raw, 4, 8) & survey_year < 2024
label define doses_lbl 0 "None" 1 "1 shot" 2 "2 shots" 3 "3 / all shots", replace
label values hpv_doses doses_lbl
label variable hpv_doses "HPV vaccine doses (3 = 3 or 'all shots')"

gen byte hpv_doses_dk = (hpv_ever == 1 & missing(hpv_doses)) if hpv_ever == 1
label variable hpv_doses_dk "Vaccinated but # doses DK/refused"


*------------------------------------------------------------------*
* HPV analytic source selection (main vs. version files)
*   - If the state-year asked HPV in the MAIN file, use main records.
*   - Otherwise use version-file records where HPV was asked.
*   - If >1 version used in a state-year, weights are rescaled by
*     each version's share of the state-year HPV sample.
*------------------------------------------------------------------*

bysort survey_year _state src: egen byte _hpv_asked_src = max(!missing(hpv_raw))
bysort survey_year _state:     egen byte _hpv_in_main   = max(src == 0 & !missing(hpv_raw))

gen byte hpv_src_use = 0
replace hpv_src_use = 1 if src == 0 & _hpv_in_main == 1
replace hpv_src_use = 1 if src >  0 & _hpv_in_main == 0 & _hpv_asked_src == 1
label variable hpv_src_use "Record from file used for HPV estimates"

bysort survey_year _state src: gen double _n_src   = _N
bysort survey_year _state:     egen double _n_state = total(hpv_src_use)
gen double wt_hpv = .
replace wt_hpv = wt                        if hpv_src_use == 1 & src == 0
replace wt_hpv = wt * (_n_src / _n_state)  if hpv_src_use == 1 & src >  0
label variable wt_hpv "Weight for HPV analyses (version-adjusted)"

drop _hpv_asked_src _hpv_in_main _n_src _n_state

* States contributing HPV data, by year and file
tab _state survey_year if hpv_src_use == 1 & !missing(hpv_raw)
tab src survey_year    if hpv_src_use == 1 & !missing(hpv_raw)

* Module universe check (should be 18-49)
sum agey if !missing(hpv_raw)


*==================================================================*
* 3. CERVICAL CANCER SCREENING (core)
*    2012-2020: HADPAP2 / LASTPAP2 (+ HPVTEST / HPLSTTST 2014-2020)
*    2022-2024: CERVSCRN / CRVCLCNC / CRVCLPAP / CRVCLHPV
*==================================================================*

* Redesigned items (CERVSCRN...) start in 2021
gen byte cx_newitems = (survey_year >= 2021)
label variable cx_newitems "2021+ redesigned cervical screening items"

* Clean timing codes (1-5 valid)
foreach v in lastpap2 hplsttst crvclcnc {
    gen byte _`v' = `v' if inrange(`v', 1, 5)
}

*---- Pap test ----*
gen byte pap_ever = .                                  // not identifiable 2022+
replace pap_ever = 1 if hadpap2 == 1 & !cx_newitems
replace pap_ever = 0 if hadpap2 == 2 & !cx_newitems
label variable pap_ever "Ever had Pap test (2012-2020 only)"

gen byte pap_time = .                                  // 1 <1y ... 5 5+y
replace pap_time = _lastpap2 if hadpap2 == 1 & !cx_newitems
replace pap_time = _crvclcnc if cervscrn == 1 & crvclpap == 1 & cx_newitems
label variable pap_time "Time since last Pap (2022+: last screen included Pap)"

gen byte pap_3yr = .
replace pap_3yr = inrange(pap_time, 1, 3) if !missing(pap_time)
replace pap_3yr = 0 if hadpap2 == 2 & !cx_newitems
* 2022+: no screen, last screen >3y, or last screen had no Pap -> 0 (matches CDC _RFPAP37)
replace pap_3yr = 0 if cx_newitems & (cervscrn == 2 | inrange(_crvclcnc, 4, 5) | ///
                       (cervscrn == 1 & crvclpap == 2 & !missing(_crvclcnc)))
label variable pap_3yr "Pap test within past 3 years"

*---- HPV test ----*
* HPV-test item availability is defined at the STATE-YEAR level: in 2014
* HPVTEST/HPLSTTST sat in the optional HPV module (~14k valid responses),
* not the core; 2016-2024 it is core; 2012 not asked.
bysort survey_year _state: egen byte hpvtest_asked = ///
    max(inlist(hpvtest, 1, 2) | (cx_newitems & inlist(crvclhpv, 1, 2)))
label variable hpvtest_asked "HPV test item asked in this state-year"

gen byte hpvt_time = .
replace hpvt_time = _hplsttst if hpvtest == 1 & !cx_newitems
replace hpvt_time = _crvclcnc if cervscrn == 1 & crvclhpv == 1 & cx_newitems
label variable hpvt_time "Time since last HPV test (2022+: last screen included HPV)"

gen byte hpvt_5yr = .
replace hpvt_5yr = inrange(hpvt_time, 1, 4) if !missing(hpvt_time)
replace hpvt_5yr = 0 if hpvtest == 2 & !cx_newitems
replace hpvt_5yr = 0 if cx_newitems & (cervscrn == 2 | _crvclcnc == 5 | ///
                        (cervscrn == 1 & crvclhpv == 2 & !missing(_crvclcnc)))
label variable hpvt_5yr "HPV test within past 5 years (missing if DK/not asked)"

gen byte hpvt_dk = (hpvtest == 7) if !cx_newitems & hpvtest_asked & inlist(hpvtest, 1, 2, 7)
replace hpvt_dk = (crvclhpv == 7) if cx_newitems & cervscrn == 1 & inlist(crvclhpv, 1, 2, 7)
label variable hpvt_dk "Don't know whether had HPV test"

*---- Any cervical screening test ----*
gen byte cx_ever = .
replace cx_ever = 1 if (hadpap2 == 1 | hpvtest == 1) & !cx_newitems
replace cx_ever = 0 if hadpap2 == 2 & hpvtest != 1 & !cx_newitems
replace cx_ever = 1 if cervscrn == 1 & cx_newitems
replace cx_ever = 0 if cervscrn == 2 & cx_newitems
label variable cx_ever "Ever had cervical screening test (Pap or HPV)"

gen byte cx_time = .
replace cx_time = min(pap_time, hpvt_time) if !cx_newitems   // min() ignores missing
replace cx_time = _crvclcnc if cervscrn == 1 & cx_newitems
label define time_lbl 1 "<1 yr" 2 "1-2 yrs" 3 "2-3 yrs" 4 "3-5 yrs" 5 "5+ yrs", replace
foreach v in pap_time hpvt_time cx_time {
    label values `v' time_lbl
}
label variable cx_time "Time since most recent cervical screening test"

* Type of most recent test (2022+ only)
gen byte cx_lasttype = .
replace cx_lasttype = 1 if cx_newitems & cervscrn == 1 & crvclpap == 1 & crvclhpv == 2
replace cx_lasttype = 2 if cx_newitems & cervscrn == 1 & crvclpap == 2 & crvclhpv == 1
replace cx_lasttype = 3 if cx_newitems & cervscrn == 1 & crvclpap == 1 & crvclhpv == 1
replace cx_lasttype = 4 if cx_newitems & cervscrn == 1 & crvclpap == 2 & crvclhpv == 2
label define lasttype_lbl 1 "Pap only" 2 "HPV only (primary)" 3 "Co-test" 4 "Neither/other", replace
label values cx_lasttype lasttype_lbl
label variable cx_lasttype "Most recent screen type (2022+)"

drop _lastpap2 _hplsttst _crvclcnc

*---- Hysterectomy ----*
gen byte hyst = .
replace hyst = 1 if hadhyst2 == 1
replace hyst = 0 if hadhyst2 == 2
label values hyst yesno_lbl
label variable hyst "Had hysterectomy"

*---- CDC calculated variables (for validation only) ----*
gen byte cdc_rfpap = .
capture unab rfvars : _rfpap*
foreach v of local rfvars {
    replace cdc_rfpap = `v' if missing(cdc_rfpap) & inlist(`v', 1, 2)
}
label variable cdc_rfpap "CDC _RFPAP3x: 1 Pap w/in 3y, 2 no (universe differs by year)"

gen byte cdc_paphpv = .
capture confirm variable _paphpv1
if !_rc replace cdc_paphpv = _paphpv1 if inlist(_paphpv1, 1, 2)
label variable cdc_paphpv "CDC _PAPHPV1 (2024): 1 concordant, 2 not"


*==================================================================*
* 4. COVARIATES
*==================================================================*

* Race/ethnicity: _RACEGR2 (2012), _RACEGR3 (2014-2020, 2024), _RACEGR4 (2022)
*   same coding: 1 NH White, 2 NH Black, 3 NH Other, 4 NH Multiracial, 5 Hispanic, 9 DK/Ref
gen byte race5 = _racegr3 if inrange(_racegr3, 1, 5)
replace race5 = _racegr4 if missing(race5) & inrange(_racegr4, 1, 5)
replace race5 = _racegr2 if missing(race5) & inrange(_racegr2, 1, 5)
recode race5 (4 = 3)
label define race_lbl 1 "NH White" 2 "NH Black" 3 "NH Other/Multiracial" 5 "Hispanic", replace
label values race5 race_lbl

* Education
gen byte educ4 = _educag if inrange(_educag, 1, 4)
label define educ_lbl 1 "<HS" 2 "HS/GED" 3 "Some college" 4 "College grad", replace
label values educ4 educ_lbl

* Income (collapse 2021+ _INCOMG1 top categories to match _INCOMG)
gen byte income5 = _incomg if inrange(_incomg, 1, 5)
replace income5 = min(_incomg1, 5) if missing(income5) & inrange(_incomg1, 1, 7)
label define inc_lbl 1 "<$15k" 2 "$15-25k" 3 "$25-35k" 4 "$35-50k" 5 "$50k+", replace
label values income5 inc_lbl

* Marital
gen byte married = inlist(marital, 1, 6) if inrange(marital, 1, 6)
label variable married "Married/unmarried couple"

* Insurance: HLTHPLN1 (2012-2020), _HLTHPLN (2021+)
gen byte insured = .
replace insured = 1 if hlthpln1 == 1
replace insured = 0 if hlthpln1 == 2
replace insured = 1 if missing(insured) & _hlthpln == 1
replace insured = 0 if missing(insured) & _hlthpln == 2
replace insured = 1 if missing(insured) & (_hlthpl1 == 1 | _hlthpl2 == 1)   // 2023, 2024
replace insured = 0 if missing(insured) & (_hlthpl1 == 2 | _hlthpl2 == 2)
label values insured yesno_lbl

* Territories flag (GU 66, PR 72, VI 78) -- exclude for 50 states + DC analyses
gen byte territory = inlist(_state, 66, 72, 78)

* Usual source of care: PERSDOC2 (2012-2020), PERSDOC3 (2021+)
gen byte persdoc = persdoc2
replace persdoc = persdoc3 if missing(persdoc)
gen byte usualdoc = inlist(persdoc, 1, 2) if inrange(persdoc, 1, 3)
label values usualdoc yesno_lbl
drop persdoc

* Cost barrier: MEDCOST (2012-2020), MEDCOST1 (2021+)
gen byte costbarrier = .
replace costbarrier = 1 if medcost == 1 | medcost1 == 1
replace costbarrier = 0 if missing(costbarrier) & (medcost == 2 | medcost1 == 2)
label values costbarrier yesno_lbl

* Routine checkup in past year
gen byte checkup_1yr = (checkup1 == 1) if inlist(checkup1, 1, 2, 3, 4, 8)
label values checkup_1yr yesno_lbl

* Sexual minority (optional SOGI module; SXORIENT 2014-2016, SOMALE/SOFEMALE 2018+)
*   SXORIENT: 1 straight, 2 gay/lesbian, 3 bisexual, 4 other
*   SOMALE/SOFEMALE: 1 gay/lesbian, 2 straight, 3 bisexual, 4 something else
gen byte sexminority = .
replace sexminority = 0 if sxorient == 1
replace sexminority = 1 if inlist(sxorient, 2, 3, 4)
replace sexminority = 0 if missing(sexminority) & (somale == 2 | sofemale == 2)
replace sexminority = 1 if missing(sexminority) & (inlist(somale, 1, 3, 4) | inlist(sofemale, 1, 3, 4))
label values sexminority yesno_lbl

* Other flags
gen byte preg = (pregnant == 1) if inlist(pregnant, 1, 2)
gen byte othcancer = .
replace othcancer = 1 if chcocncr == 1 | chcocnc1 == 1
replace othcancer = 0 if missing(othcancer) & (chcocncr == 2 | chcocnc1 == 2)
label variable othcancer "Ever told other (non-skin) cancer"

gen byte metro = .
replace metro = 1 if _metstat == 1
replace metro = 0 if _metstat == 2
label variable metro "Metropolitan county (_METSTAT; not available all years)"


*==================================================================*
* 5. SURVEY DESIGN IDs (unique across years and files)
*==================================================================*

egen long strata_id = group(survey_year src _ststr)
egen long psu_id    = group(survey_year src _ststr _psu)


*==================================================================*
* 6. KEEP / SAVE
*==================================================================*

keep survey_year src _state strata_id psu_id wt wt_hpv hpv_src_use     ///
     female agey agecat_cx agecat_hpv byear                             ///
     hpv_raw hpv_ever hpv_docrefused hpv_shots_raw hpv_doses hpv_doses_dk ///
     cx_newitems hpvtest_asked pap_ever pap_time pap_3yr                ///
     hpvt_time hpvt_5yr hpvt_dk cx_ever cx_time cx_lasttype hyst        ///
     cdc_rfpap cdc_paphpv                                               ///
     race5 educ4 income5 married insured usualdoc costbarrier           ///
     checkup_1yr sexminority preg othcancer metro territory

*---- quick checks ----*
foreach x in hpv_ever hpv_doses pap_3yr hpvt_5yr cx_ever cx_time hyst ///
    race5 educ4 income5 insured usualdoc {
    tab survey_year `x' if src == 0, missing
}

compress
save "$outdir/brfss_hpv_cx_2012_2024-harmonized.dta", replace

log close
