clear all

use "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data\brfss_hpv_cx_2012_2024-toanalyze.dta"

drop if agecat_cx==4

gen byte samp_both = samp_joint & !missing(cx_concord_joint)
label variable samp_both "Valid HPV vaccine AND cervical screening response (any file)"
keep if samp_both
drop if _state==78
tab survey_year period2

***check controls*****
foreach x in  race5 educ4 income5 married insured usualdoc costbarrier checkup_1yr   {
	tab  `x', missing
}

gen nhw=0
replace nhw=1 if race5==1

gen college=0
replace college=1 if educ4>=3 & educ4!=.

gen highinc_50k=0
replace highinc_50k=1 if income5==5

replace married=0 if married==.
replace insured=0 if insured==.
replace usualdoc=0 if usualdoc==.
replace costbarrier=0 if costbarrier==.
replace checkup_1yr=0 if checkup_1yr==.


global controls nhw college highinc_50k married insured usualdoc costbarrier checkup_1yr 

gen double wt_final = cond(missing(wt_hpv_p2), wt_cx_p2, wt_hpv_p2)

foreach x in cx_ever pap_3yr hpvt_5yr cx_concord cx_any3yr {
	tab survey_year `x', missing
}

gen hpv_complete=0
replace hpv_complete=1 if hpv_doses==3

***summary***
cd "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\c-results"

log using summary.log, replace

		svyset psu_id [pw = wt_final], strata(strata_id) singleunit(centered)

	sum hpv_ever hpv_complete cx_ever pap_3yr hpvt_5yr cx_concord cx_any3yr $controls 

	foreach x in hpv_ever hpv_complete cx_ever pap_3yr hpvt_5yr cx_concord_joint cx_any3yr $controls{
svy, : mean `x'
	}

tab agey

svy, : tabulate agey,  percent format(%5.1f)

tab period2

svy, : tabulate period2,  percent format(%5.1f)

	
log close

global outcomes cx_ever pap_3yr hpvt_5yr cx_concord cx_any3yr
global tx hpv_ever hpv_complete

log using regressions.log, replace

foreach y in $outcomes {
	foreach x in $tx{
qui: reghdfe `y' i.`x' i.($controls) [pw=wt_final] , vce(cluster _state) absorb(_state agey period2)

margins `x'
margins , dydx(`x')
margins , eydx(`x')

	}
}


log close

log using log_regage.log, replace

foreach y in $outcomes {
    foreach x in $tx {

        qui reghdfe `y' i.`x'##i.agecat_hpv i.($controls) [pw=wt_final], ///
            vce(cluster _state) ///
            absorb(_state  period2)

        * Treatment association within each age category
        margins agecat_hpv, dydx(`x')

        * Joint test that treatment association varies by age category
        testparm i.`x'#i.agecat_hpv
    }
}


log close

log using regyear.log , replace

foreach y in $outcomes {
    foreach x in $tx {

        qui reghdfe `y' i.`x'##i.period2 i.($controls) [pw=wt_final], ///
            vce(cluster _state) ///
            absorb(_state  agey)

        * Treatment association within each age category
        margins period2, dydx(`x')

        * Joint test that treatment association varies by age category
        testparm i.`x'#i.period2
    }
}

log close


log using regsub.log , replace

foreach y in $outcomes {
    foreach x in $tx {
		foreach s in nhw college highinc_50k married insured usualdoc costbarrier checkup_1yr {

        qui reghdfe `y' i.`x'##i.`s' i.($controls) [pw=wt_final], ///
            vce(cluster _state) ///
            absorb(_state period2  agey)

        * Treatment association within each age category
        margins `s', dydx(`x')

        * Joint test that treatment association varies by age category
        testparm i.`x'#i.`s'
    }
}
}

log close




