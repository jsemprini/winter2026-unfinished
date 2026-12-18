# State chlorpyrifos use and cancer incidence among children and young adults during the federal food tolerance revocation period

December 18, 2026

The November 5 Revised_manuscript.docx is the latest full paper. The subsequent ASHEcon plan proposes other work and was kept separate. The November submission package is an archive. Its supplementary exposure labels should be read using the year mapping below.

## Code and data

The three 1-test programs read merged_toanalyze files. Pest_Year equals Year minus one in all five baseline years in all three panels. Diagnosis years 2015–2019 therefore correspond to application in 2014–2018. Dropping 2020 leaves 2021–2023 as the transition. No model was changed. The no_lag logs refer to separate runs. The maximum population frequency weight is constructed before sample selection. The descriptive SD across 48 states is 97,712.66 kg. Repeating the exposure over 19 years gives 96,742.52 kg.

## Logged semi-elasticities

| Age | Log | Linear (95% CI) | Poisson (95% CI) | Cases |
|---|---|---|---|---:|
|0–4|pest0004.log|−.0098129 (−.0193986, −.0002271)|−.012116 (−.0215269, −.0027051)|86,838|
|5–14|pest0514.log|−.0111447 (−.0234869, .0011975)|−.011057 (−.0226961, .0005822)|48,874|
|15–24|pest1524.log|.0074438 (−.0032721, .0181596)|−.0099259 (−.0205455, .0006938)|247,223|

Each age panel contains 912 both-sex rows. The final clustered Poisson output in pest0004.log is the match. Table 2 and Figure 1 retain the original estimates. Verification used Stata logs and direct data summaries. Original input files containing small counts remain in Drive. Where provided, public extracts omit counts below 10 and linked rates. Confirm the registry release, extraction settings and USGS series before submission. The high-estimate text file alone ends in 2016 and cannot establish the full series.

## Files and review

The revised folder contains the Word redline and its accepted counterpart. The redline was checked against the baseline for text recovery and against the accepted version. Original editorial comments remain in the archived documents. Yellow fields require author input. Source_inventory.csv identifies reviewed Drive inputs and SHA-256 hashes, including items retained only in Drive.
