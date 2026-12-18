/********************************************************************
0-compile_hpv_cx.do
BRFSS 2012-2024 (even years): HPV vaccination + cervical cancer screening
Compile / append main LLCP files (+ optional multiple-version files)

--------------------------------------------------------------------
VARIABLE CROSSWALK (from CDC variable layouts / codebooks / calc-var docs)
--------------------------------------------------------------------
                     2012      2014      2016      2018      2020      2022      2024
Sex                  SEX       SEX       SEX       SEX1      SEXVAR    SEXVAR    SEXVAR
                                                             _SEX      _SEX      _SEX
Age (single yr)      AGE/_IMPAGE _AGE80  _AGE80    _AGE80    _AGE80    _AGE80    _AGE80
Age 5-yr group       _AGEG5YR (all years)

CERVICAL (core Breast & Cervical section, even years)
 Ever Pap            HADPAP2   HADPAP2   HADPAP2   HADPAP2   HADPAP2   --        --
 Time since Pap      LASTPAP2  LASTPAP2  LASTPAP2  LASTPAP2  LASTPAP2  --        --
 Ever HPV test       --        HPVTEST   HPVTEST   HPVTEST   HPVTEST   --        --
 Time since HPV test --        HPLSTTST  HPLSTTST  HPLSTTST  HPLSTTST  --        --
 Ever cx screen test --        --        --        --        --        CERVSCRN  CERVSCRN
 Time since last test--        --        --        --        --        CRVCLCNC  CRVCLCNC
 Last test = Pap?    --        --        --        --        --        CRVCLPAP  CRVCLPAP
 Last test = HPV?    --        --        --        --        --        CRVCLHPV  CRVCLHPV
 Hysterectomy        HADHYST2 (all years)
 CDC calc var        _RFPAP32  _RFPAP3x  _RFPAP33  _RFPAP34  _RFPAP35  (none)    _RFPAP37
                                                                                 _HPV5YR1
                                                                                 _PAPHPV1
                                                                                 _CRVSCRN
 Timing codes (LASTPAP2/HPLSTTST/CRVCLCNC): 1 <1yr, 2 1-2yr, 3 2-3yr,
     4 3-5yr, 5 5+yr, 7 DK, 9 Refused

HPV VACCINATION (OPTIONAL module; asked age 18-49; both sexes)
 Ever HPV vaccine    HPVADVC2  HPVADVC2  HPVADVC2  HPVADVC2  HPVADVC4  HPVADVC4  HPVADVC4
     1 Yes, 2 No, 3 Doctor refused when asked, 7 DK, 9 Refused
 Number of shots     HPVADSHT  HPVADSHT  HPVADSHT  HPVADSHT  HPVADSHT  HPVADSHT  HPVADSH1
     HPVADSHT (2-digit): 1-2 = # shots, 3 = all shots, 77 DK, 99 Ref
     HPVADSH1 (1-digit, 2024): assumed 1-2 = # shots, 3 = all shots, 7 DK, 9 Ref
     -> CONFIRM against the 2024 codebook (tab check in 1-harmonize)
 Age at vaccination: NOT asked in any year.

 States using the HPV module (per CDC "Modules by State") are few (~5-11 per
 year) and several ran it on only ONE questionnaire version (e.g., MA, TX,
 CA, OK, NY in some years). Those respondents' HPV answers are MISSING in the
 main LLCP file and appear only in the version files (LLCPyyV1/V2/V3).
 -> set $use_versions = 1 and download the version files from each year's
    "Multiple Questionnaire Version Data" page to capture them.
********************************************************************/

clear all
set more off

*------------------------------------------------------------------*
* PATHS / OPTIONS  (edit)
*------------------------------------------------------------------*
global rawdir "C:\Users\jsemprini\OneDrive - Des Moines University\9-Internal-Collab\a-Devine_GLP1\1-stata"   // BRFSS20yy.dta lives here


global optdir "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data\optional"   // BRFSS20yy_V#.dta from 00-convert_versions.do
global outdir "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data"

* main files:     $rawdir/BRFSS20yy.dta
* version files:  $optdir/BRFSS20yy_V1.dta, _V2.dta, _V3.dta  (optional)
global use_versions 1     // append BRFSS20yy_V#.dta when present (see 00-convert_versions.do)
* Version files contribute ONLY HPV-module data for states that asked the
* module on a single questionnaire version (1-harmonize selects them);
* cervical outcomes always use the main file (src == 0).

* ALL years 2012-2024 (odd years add HPV-module state-years and, where asked,
* cervical items: 2013/2015/2017/2019 HADPAP2 etc.; 2021/2023 CERVSCRN etc.)
global years 12 13 14 15 16 17 18 19 20 21 22 23 24


/********************************************************************
MASTER VARIABLE LIST (kept only when present in a given year/file)
********************************************************************/

local wanted ///
    _state _psu _ststr _llcpwt _lcpwtv*                           ///
    sex sex1 sexvar _sex birthsex                                 ///
    age _impage _age80 _ageg5yr _age65yr _age_g                   ///
    hpv* hplsttst                                                 ///
    hadpap2 lastpap2 hadhyst2                                     ///
    cervscrn crvclcnc crvclpap crvclhpv                           ///
    _rfpap* _crvscrn _hpv5yr* _paphpv*                            ///
    pregnant                                                      ///
    chcocncr chcocnc1 cncrtyp1 cncrtyp2                           ///
    _racegr* _imprace _hispanc                                    ///
    _educag _incomg _incomg1                                      ///
    marital employ1                                               ///
    hlthpln1 _hlthpl* _hcvu65* primins*                           ///
    persdoc2 persdoc3 medcost medcost1 checkup1                   ///
    genhlth _metstat _urbstat mscode                              ///
    sxorient somale sofemale trnsgndr                             ///
    _smoker3 _bmi5cat


/********************************************************************
LOOP: years x file source (0 = main LLCP, 1-3 = questionnaire versions)
********************************************************************/

tempfile master
save `master', emptyok replace

local maxsrc = cond($use_versions == 1, 3, 0)

foreach yy of global years {

    forvalues s = 0/`maxsrc' {

        if `s' == 0 {
            local f   "BRFSS20`yy'"
            local dir "$rawdir"
        }
        else {
            local f   "BRFSS20`yy'_V`s'"
            local dir "$optdir"
        }

        capture confirm file "`dir'/`f'.dta"
        if _rc {
            if `s' == 0 di as error "  MAIN FILE `f'.dta not found in `dir' -- skipped"
            else        di as text  "  (no `f'.dta in optional folder -- skipped)"
            continue
        }

        di as text "=========== Loading `f'.dta ==========="
        use "`dir'/`f'.dta", clear
        rename *, lower

        * ---- year-specific keep list ----
        local keepvars
        foreach v of local wanted {
            capture unab found : `v'
            if !_rc local keepvars `keepvars' `found'
        }
        local keepvars : list uniq keepvars
        keep `keepvars'

        * 2012 raw single-year age is named AGE -> avoid clashes later
        capture rename age age_raw

        * ---- source / year ----
        gen int  survey_year = 2000 + `yy'
        gen byte src = `s'
        label variable src "Data source: 0 main LLCP, 1-3 questionnaire version"

        * ---- analysis weight for this file ----
        gen double wt = .
        if `s' == 0 {
            replace wt = _llcpwt
        }
        else {
            capture confirm variable _lcpwtv`s'
            if !_rc replace wt = _lcpwtv`s'
            else di as error "  WARNING: _lcpwtv`s' not in `f' -- check weight name"
        }
        label variable wt "File-specific final weight (_LLCPWT or _LCPWTV#)"

        * ---- sample restriction: women 18-49 ----
        gen byte _fem = .
        foreach sv in _sex sexvar sex1 sex {
            capture confirm variable `sv'
            if !_rc replace _fem = (`sv' == 2) if missing(_fem) & inlist(`sv', 1, 2)
        }
        * ANALYTIC SAMPLE: women only, age 18-49 (_ageg5yr 1-7)
        keep if _fem == 1 & inrange(_ageg5yr, 1, 7)
        drop _fem

        append using `master'
        save `master', replace
    }
}


/********************************************************************
FINAL
********************************************************************/

use `master', clear
order survey_year src _state _psu _ststr wt, first
sort survey_year src _state

tab survey_year src, missing

compress
save "$outdir/brfss_hpv_cx_2012_2024-compiled.dta", replace
