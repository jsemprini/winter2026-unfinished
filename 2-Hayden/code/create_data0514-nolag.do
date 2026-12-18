clear all
import excel "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\raw\3-land.xlsx", sheet("Sheet2") firstrow
merge 1:m State using "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\stata\2-peststate.dta"
drop _merge

replace Year=Year-1


merge 1:m State Year using "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\stata\1-pedstate0514.dta"
drop if inlist(State, "Hawaii",  "Alaska", "District of Columbia")
tab _merge
gen pest=Total if Total!=.
replace pest=0 if Total!=.
drop pest
gen pest=Total if Total!=.
replace pest=0 if Total==.

bysort State: egen max_pop = max(Pop)
recast long max_pop

egen id=group(State)
egen sex_id=group(Sex)

gen pest_psqm=pest/Totalland

* Mean pesticide utilization during pre-ban period
bysort State: egen baseline_pest = mean(cond(inrange(Year, 2015, 2019), pest, .))

sort State Year
list State Year pest baseline_pest if inlist(Year, 2019, 2021), sepby(State)

gen post = Year >= 2020
drop if Year==2003

drop if Year==2020

keep if Sex=="Both"
xtset id Year



egen baseline_pest_sd = std(baseline_pest)

reghdfe Rate c.baseline_pest_sd#1.post if sex_id==1 , absorb(Year id) vce(cluster id)

sum Rate

gen D=baseline_pest_sd*post



***no lag
log using "no_lag_pest0514.log", replace


reg Rate i.Year
margins Year
marginsplot, scheme(tab1)

xtreg Rate D i.Year  [fweight = max_pop] , fe vce(cluster id)

margins, eydx(D) 


xtreg Rate 1.post#c.baseline_pest_sd i.Year [fweight = max_pop], fe vce(cluster id)


margins, eydx(post) at(baseline_pest_sd=(0 .5 1 1.5 2 2.5 3))
marginsplot, scheme(tab3)

margins, eydx(post) at(baseline_pest_sd=(0 .5 1 1.5 2 2.5 3)) pwcompare 

margins, eydx(post) at(baseline_pest_sd=(0 .5 1 1.5 2 2.5 3)) pwcompare mcompare(bon)




****glm****

glm Count D i.Year i.id [fw=max_pop],  family(poisson) link(log) exposure(Pop) vce(cluster id)

margins , eydx(D)

glm Count 1.post#c.baseline_pest_sd i.Year i.id [fw=max_pop],  family(poisson) link(log) exposure(Pop) vce(cluster id)


margins, eydx(post) at(baseline_pest_sd=(0 .5 1 1.5 2 2.5 3)) 

margins, eydx(post) at(baseline_pest_sd=(0 .5 1 1.5 2 2.5 3)) pwcompare 

margins, eydx(post) at(baseline_pest_sd=(0 .5 1 1.5 2 2.5 3)) pwcompare mcompare(bon)


log close