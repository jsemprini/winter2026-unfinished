clear all

* Start a log file
log using "my_analysis_log1.log", replace text

import excel "C:\Users\jsemprini\OneDrive - Des Moines University\4-DMU-Research\c-Vape-Cig-UIOD\1-prelim\a-STATA\CDC-UIOD-1999-2023.xlsx", sheet("UIOD-youth") firstrow

keep Year State FIPS Sex Population UIOD UIODRate
keep if Year <2020
drop if State=="Minnesota" | State=="Illinois" | State=="Maryland"
gen tax=0
foreach s in Minnesota Louisiana "North Carolina" "District of Columbia" "West Virginia" Pennsylvania California Kansas Delaware "New Jersey" "New Mexico" Vermont{
    replace tax = 1 if State == "`s'"
}

gen tx=0
gen first_tx=0
replace first_tx=2015 if State=="Louisiana" | State=="North Carolina" 

replace tx=1 if (State=="Louisiana" | State=="North Carolina" ) & Year>=2015

replace first_tx=2016 if State=="West Virginia" | State=="Pennsylvania" | State=="District of Columbia"

replace tx=1 if (State=="West Virginia" | State=="Pennsylvania" | State=="District of Columbia") & Year>=2016


replace first_tx=2017 if State=="California" | State=="Kansas"

replace tx=1 if (State=="California" | State=="Kansas") & Year>=2017

replace first_tx=2018 if  State=="Delaware"
replace tx=1 if State=="Delaware" & Year>=2018

replace first_tx=2019 if State=="Vermont" | State=="New Jersey" | State=="New Mexico"
replace tx=1 if (State=="Vermont" | State=="New Jersey" | State=="New Mexico") & Year>=2019


cd "C:\Users\jsemprini\OneDrive - Des Moines University\4-DMU-Research\c-Vape-Cig-UIOD"

reg UIODRate i.Year##i.tax if Sex=="Male"
margins Year#tax
marginsplot, scheme(tab2) xline(2014.5) noci
graph save uiod_male.gph, replace

reg UIODRate i.Year##i.tax if Sex=="Female"
margins Year#tax
marginsplot, scheme(tab2) xline(2014.5) noci
graph save uiod_female.gph, replace

graph combine uiod_male.gph uiod_female.gph , ycommon

keep if Sex=="Female"

xtset FIPS Year


xtreg UIODRate i.tx i.Year , vce(cluster FIPS) fe

ssc install bacondecomp

	bacondecomp UIODRate tx, ddetail vce(cluster FIPS) 
	
graph save bd_test.gph , replace
graph export bd_test.png, replace



replace first_tx=. if first_tx==0
foreach y in UIODRate{
eststo: did_imputation `y' FIPS Year first_tx , cluster(FIPS) autosample pretrend(5)
}

log close
