clear all

cd "C:\Users\jsemprini\OneDrive - Des Moines University\4-DMU-Research\c-Vape-Cig-UIOD\1-prelim\a-STATA"

* Start a log file
log using "my_analysis_log2.log", replace text

import delimited "C:\Users\jsemprini\OneDrive - Des Moines University\4-DMU-Research\c-Vape-Cig-UIOD\1-prelim\a-STATA\uiod-IL_MD_DC-tax.csv"

gen young=0
replace young=1 if age=="15-24"

gen first_half=0
replace first_half=1 if half==1

gen date_var = mdy(1 + (first_half == 0) * 6, 1, year)
format date_var %td

drop if state=="District of Columbia"

cd "C:\Users\jsemprini\OneDrive - Des Moines University\4-DMU-Research\c-Vape-Cig-UIOD"

reg rate i.date_var##i.tax if sex=="Male" & young==1
margins date_var#tax
marginsplot, scheme(tab2) xline(2014.5) noci ylab(0(1)10)
graph save uiod_male-co.gph, replace

reg rate i.date_var##i.tax if sex=="Female" & young==1
margins date_var#tax
marginsplot, scheme(tab2) xline(2014.5) noci
graph save uiod_female-co.gph, replace

graph combine uiod_male-co.gph uiod_female-co.gph , ycommon

reg rate i.date_var##i.tax if young==1
margins date_var#tax
marginsplot, scheme(tab2) xline(2014.5) noci
graph save uiod_alll-co.gph, replace

gen tx=0
replace tx=1 if tax==1 & year>=2016

tab sex, gen(dum_sex)

areg rate i.tx i.year i.tax i.dum_sex1 if young==1 , vce(cluster fips) absorb(fips)

boottest 1.tx , boottype(wild) bootcluster(fips) cluster(fips) nograph 


areg rate i.tx i.year i.tax if young==1 & sex=="Male" , vce(cluster fips) absorb(fips)

boottest 1.tx , boottype(wild) bootcluster(fips) cluster(fips) nograph 

areg rate i.tx i.year i.tax if young==1 & sex=="Female"  , vce(cluster fips) absorb(fips)

boottest 1.tx , boottype(wild) bootcluster(fips) cluster(fips) nograph

gen placebo=0
replace placebo=1 if tax==1 & year>=2016

areg rate i.placebo i.year i.tax i.dum_sex1 if young==0 , vce(cluster fips) absorb(fips)

boottest 1.placebo , boottype(wild) bootcluster(fips) cluster(fips) nograph

areg rate i.placebo i.year i.tax if young==0 & sex=="Male"  , vce(cluster fips) absorb(fips)

boottest 1.placebo , boottype(wild) bootcluster(fips) cluster(fips) nograph

areg rate i.placebo i.year i.tax if young==0 & sex=="Female"  , vce(cluster fips) absorb(fips)

boottest 1.placebo , boottype(wild) bootcluster(fips) cluster(fips)  nograph

log close
