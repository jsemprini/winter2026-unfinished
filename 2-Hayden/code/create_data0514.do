clear all
import excel "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\raw\3-land.xlsx", sheet("Sheet2") firstrow
merge 1:m State using "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\stata\2-peststate.dta"
drop _merge
merge 1:m State Year using "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\stata\1-pedstate0514.dta"
drop if inlist(State, "Hawaii",  "Alaska", "District of Columbia")
tab _merge
gen pest=Total if Total!=.
replace pest=0 if Total!=.
drop pest
gen pest=Total if Total!=.
replace pest=0 if Total==.