clear all

use "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\stata\merged_toanalyze1524.dta"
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

gen D=baseline_pest_sd*post




cd "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\ii-Hayden\a-State\results"

log using "pest1524.log", replace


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
