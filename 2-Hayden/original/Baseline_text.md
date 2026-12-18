# Manuscript before revision

Text-only transcription. Comments and personal document metadata omitted. Original equations and illustrations are preserved in the Word redline.

State chlorpyrifos use and cancer incidence among children and young adults during the federal food tolerance revocation period

Abstract

Purpose To examine whether changes in cancer incidence during the federal chlorpyrifos regulatory transition differed according to states’ historical agricultural chlorpyrifos use.

Methods We linked state cancer incidence and agricultural pesticide-use estimates for 48 contiguous US states during 2004–2023, excluding 2020. Baseline use was the 2015–2019 mean application in kilograms. Linear incidence-rate and Poisson count models included state and year fixed effects and state-clustered standard errors. We interacted standardized baseline use with a 2021–2023 regulatory-transition indicator, which includes the announcement year before food tolerances expired in February 2022.

Results For ages 0–4 years, proportional associations per standard deviation higher baseline use were −0.0098 (95% CI −0.0194 to −0.0002) in the linear model and −0.0121 (−0.0215 to −0.0027) in the Poisson model. Estimates for ages 5–14 years were negative, but both confidence intervals included zero. Estimates for ages 15–24 years differed in direction between models, and both confidence intervals included zero.

Conclusion Higher historical application was associated with a small relative decline among children aged 0–4 years. The ecological design, inclusion of the announcement year, short follow-up, and absence of measured post-policy exposure changes prevent attribution of this association to a cancer-preventive effect of the food-use restriction.

Keywords Chlorpyrifos; Childhood cancer; Cancer incidence; Pesticide regulation; Ecological study; Environmental epidemiology

Introduction

Chlorpyrifos is an organophosphate insecticide historically used in US agriculture and other settings [1]. Prospective birth-cohort studies have associated prenatal chlorpyrifos exposure with adverse early developmental outcomes, lower childhood neurodevelopmental scores, and differences in brain morphology [2–4]. A systematic review of organophosphate pesticides likewise found greater support for adverse neurodevelopmental associations following prenatal than postnatal exposure [5]. These findings motivate concern about exposure during development, but they do not establish a carcinogenic effect.

Evidence on childhood cancer largely concerns pesticide classes, household use, or parental exposure rather than chlorpyrifos alone. Meta-analyses and pooled studies have reported associations between pesticide exposure and childhood leukemia, with particular concern about pregnancy exposures [6–9]. Compound-specific findings are less consistent. A California records-based case-control study reported a chlorpyrifos–childhood leukemia odds ratio of 1.29 (95% confidence interval [CI] 0.89–1.87) [10]. A separate study using household dust measurements did not find a positive chlorpyrifos association with acute lymphoblastic leukemia [11]. Among adult pesticide applicators, an Agricultural Health Study analysis found no excess for all cancers combined, although it reported a lung-cancer exposure–response association [12]. Neither broader pesticide findings nor adult occupational results establish chlorpyrifos-specific pediatric cancer risk.

The federal regulatory timeline provides a potential setting for population-level investigation. EPA published a rule revoking chlorpyrifos food tolerances in August 2021; the rule became effective in October 2021, and the tolerances expired on February 28, 2022 [13]. The Eighth Circuit vacated the rule on November 2, 2023, and its December 28, 2023 mandate reinstated the tolerances [14]. This was a restriction on food and feed uses, rather than a prohibition of every chlorpyrifos use. Earlier state actions also mattered: California ended virtually all agricultural use after December 31, 2020, with limited granular-product exceptions [15].

We examined whether changes in cancer incidence among people aged 0–4, 5–14, and 15–24 years differed according to historical state chlorpyrifos application. This ecological comparison evaluates variation in trends across baseline-use levels. It does not measure individual exposure or demonstrate policy-induced exposure reductions. Prenatal initiation and variable intervals between relevant exposures and diagnosis further limit the interpretation of short-term changes in childhood cancer incidence [16, 17].

Methods

Data and study population

We constructed annual state-level panels of cancer counts, age-adjusted incidence rates, and corresponding populations for ages 0–4, 5–14, and 15–24 years during 2004–2023. We excluded 2020 because of pandemic-related diagnostic disruptions. Alaska, Hawaii, and the District of Columbia were excluded, leaving the 48 contiguous states. National cancer incidence statistics combine data from CDC’s National Program of Cancer Registries and the National Cancer Institute’s Surveillance, Epidemiology, and End Results Program [18]. The analysis used state-level cancer incidence data for each age group. Excluding 2020 does not establish that later observations were unaffected by the pandemic [19].

Historical agricultural use and regulatory period

We defined baseline chlorpyrifos use as each state’s mean annual agricultural application during 2015–2019, expressed in kilograms. Agricultural-use estimates came from the US Geological Survey Pesticide National Synthesis Project, which provides state-by-crop estimates through 2019 [20]. These are estimates of agricultural application, not measurements of personal exposure. For most states, USGS combines farm-survey information and crop acreage; California estimates use pesticide-use reports [21].

We standardized baseline use and interacted it with an indicator for the 2021–2023 regulatory-transition period. This period encompasses the 2021 announcement and the subsequent interval of food-tolerance expiration; it does not represent three full years of the operative food-use restriction [13, 14]. Baseline use was fixed within each state, and the exposure contrast reflected its interaction with the time indicator. We did not measure individual exposure or actual post-policy changes in chlorpyrifos application.

Statistical analysis

Linear models related cancer incidence rates per 100,000 population to the interaction between standardized baseline use and the regulatory-period indicator. Poisson generalized linear models used cancer case counts, a log link, and the logarithm of the corresponding population as an offset. Both model specifications included state and year fixed effects, with robust standard errors clustered by state. We did not include additional time-varying covariates. With year fixed effects, a common national post-period indicator is absorbed; the estimable term is its interaction with baseline use. Thus, these models do not identify the nationwide average effect of the regulation.

The interaction compares changes over time across states with different historical application levels. A causal interpretation would require credible counterfactual trends across baseline-use levels, an appropriate relation between historical use and actual policy-induced exposure changes, and the absence of correlated state-specific changes that explain the outcome. Fixed effects alone do not establish these conditions. Continuous-treatment difference-in-differences methods highlight additional interpretation problems when dose comparisons or heterogeneous effects are summarized by conventional fixed-effects regressions [22]. We therefore interpret the results as associations.

We summarized the exposure–period associations on a proportional scale using post-estimation semi-elasticities. Multiplication by 100 provides an approximate percentage interpretation for these small estimates. The linear outcome is an age-adjusted rate, whereas the Poisson count model with a population offset models an incidence rate without automatically reproducing direct age standardization. The two model families therefore provide complementary, potentially differently weighted summaries rather than identical estimands.

We evaluated three age groups in two model families and report nominal 95% CIs and P values without adjustment across the six model summaries. The analyses are exploratory. We do not interpret estimates evaluated at selected multiples of the same standardized-use interaction as independent evidence of a nonlinear dose–response relationship. Analyses used Stata version 19.

Use of generative artificial intelligence

ChatGPT was used to assist literature identification, reference checking, manuscript drafting, and editorial revision. No individual-level records were supplied to the tool, and it was not used to re-estimate the statistical models. The authors retain responsibility for reviewing the sources, verifying the analyses, and approving the final manuscript.

Results

Baseline application

Historical chlorpyrifos application varied substantially across the 48 states. Across states, application had a mean of 87,748.96 kg and a median of 57,441.17 kg (interquartile range 19,730.16–134,757.95). Values ranged from 294.00 kg in Rhode Island to 439,938.90 kg in California. Descriptive statistics are shown in Table 1, and all state values are provided in Supplementary Table S1. These are total application masses, which reflect agricultural scale as well as application practices; they are not population-normalized exposure measures.

Associations by age group

The six proportional summaries are presented in Table 2 and Figure 1. Among children aged 0–4 years, the linear-model summary was −0.0098 (95% CI −0.0194 to −0.0002; P = 0.045) per standard deviation higher baseline application, corresponding to an approximately 0.98% lower regulatory-period incidence. The Poisson summary was −0.0121 (95% CI −0.0215 to −0.0027; P = 0.012), approximately 1.21% lower incidence. These findings are based on nominal inference.

For ages 5–14 years, both point estimates were negative and similar in magnitude: −0.0111 (95% CI −0.0235 to 0.0012; P = 0.077) in the linear model and −0.0111 (95% CI −0.0227 to 0.0006; P = 0.063) in the Poisson model. Both CIs included zero. The data therefore do not establish an association in this age group, despite the direction of the point estimates.

For ages 15–24 years, the linear estimate was positive, 0.0074 (95% CI −0.0033 to 0.0182; P = 0.173), whereas the Poisson estimate was negative, −0.0099 (95% CI −0.0205 to 0.0007; P = 0.067). Both CIs included zero. This disagreement in direction indicates sensitivity to model specification and does not support a consistent association among older adolescents and young adults.

Discussion

In this ecological analysis, higher historical state chlorpyrifos use was associated with a small relative decline in cancer incidence among children aged 0–4 years during the regulatory-transition period. Both model families yielded negative estimates in this age group. Estimates for ages 5–14 years were negative but imprecise, and results for ages 15–24 years differed in direction between models. Statistical significance in one age group and its absence in another do not establish that the associations differ by age; these results do not provide a formal cross-age comparison.

The literature supports investigating pesticide exposures during pregnancy and childhood, particularly in relation to leukemia [6–9]. However, the chlorpyrifos-specific evidence is limited and inconsistent [10–12]. Our all-cancer outcome combines diseases with different etiologies, exposure windows, and diagnostic pathways. A small aggregate association cannot resolve whether any particular cancer subtype is related to chlorpyrifos. More generally, contemporary pesticide–cancer reviews emphasize the need for better compound-specific exposure assessment and explicit consideration of mixtures [23].

The timing of the association warrants particular caution. The federal food tolerances expired in February 2022, while the regulatory-transition period starts in 2021. Follow-up through 2023 provides little opportunity to observe changes in cancers with prenatal origins or longer intervals between exposure and diagnosis [16, 17]. Children diagnosed at ages 0–4 years during this period may have experienced relevant prenatal exposures before the restriction. The age pattern therefore does not validate a mechanism of rapid cancer prevention.

Pre-existing trends and pandemic-era diagnosis patterns provide competing explanations. A national analysis documented declining childhood and adolescent cancer incidence after 2016, several years before the tolerance revocation [24]. Year fixed effects absorb common annual shocks, but not declines that differ systematically across states according to agricultural use. National pandemic research also documented changes in diagnoses in 2020 and 2021 [19], while an analysis of 2020–2022 found higher-than-expected late-stage pediatric incidence [25]. These findings make differential pre-trend and pandemic-sensitivity analyses important to interpretation.

Historical use is also an imperfect proxy for the policy’s incremental effect. California had the largest baseline application mass in the baseline data, but virtually all agricultural use there had already ended before the federal food-tolerance expiration [15]. Food distribution across state boundaries can further separate application location from dietary exposure. Demonstrating that higher-use states experienced larger subsequent reductions in application, environmental concentrations, or human exposure would strengthen the policy argument. Until such evidence is available, historical application identifies an ecological contrast rather than a measured treatment dose.

Limitations

Several limitations restrict interpretation. First, the regulatory-transition period begins in 2021, before the February 2022 expiration of food tolerances, and combines announcement and implementation intervals. Anticipatory changes in use and timing differences between regulatory action and disease diagnosis can introduce exposure misclassification. The estimates should not be interpreted as effects of three fully exposed post-restriction years.

Second, this national policy supplied no contemporaneous untreated states. Baseline-use contrasts may be confounded by state-specific changes in agriculture, population composition, health care access, diagnostic practices, cancer registration, environmental conditions, or earlier pesticide restrictions. State and year fixed effects address stable state characteristics and shared national changes, but do not establish parallel counterfactual trends across use levels [22]. We did not establish differential pre-policy trends or report placebo-timing or leave-one-state-out estimates.

Third, agricultural application mass is not an individual exposure measure. Ecological aggregation obscures within-state exposure and confounding differences and cannot identify individual risk [26]. USGS estimates contain survey and extrapolation uncertainty and do not incorporate state restrictions directly into the estimation procedure [21]. Total kilograms also track state size and crop mix. Residential mobility, occupational take-home pathways, nonagricultural use, and food supply chains were not measured.

Fourth, actual post-policy use, adherence, and personal exposure were unavailable. The proposed exposure-reduction mechanism therefore remains untested. Substitution toward other pesticides could also alter correlated exposures, but was not observed here. The findings cannot separate a chlorpyrifos-specific association from mixtures or broader agricultural changes.

Fifth, follow-up was short and all cancers were pooled. Etiologically relevant exposures can predate diagnosis and the regulatory change [16, 17]. Age-specific analyses do not replace cancer-specific or birth-cohort analyses. Excluding 2020 may reduce one disruption but cannot remove all pandemic-related changes in ascertainment [19, 25]. The older-age disagreement between linear and Poisson models also requires investigation of population weighting, age composition, influential states, sample differences, and model fit.

Finally, inference spans three age groups and two model families without adjustment across the six summaries. The age 0–4 findings are nominal and should be interpreted in the context of this multiplicity. Proportional post-estimation summaries also depend on the transformation and, for linear models, the prediction used as a denominator. The modest associations require replication using clearly specified estimands and complete reporting of analysis samples.

Conclusion

Historical state chlorpyrifos application was inversely associated with regulatory-period cancer incidence among children aged 0–4 years. Associations were uncertain in the other age groups. These ecological results do not demonstrate that restricting chlorpyrifos prevented cancer. More spatially resolved exposure assessment, direct evidence of policy-induced exposure reductions, alternative temporal definitions, and longer cancer-specific follow-up are needed before preventive implications can be drawn.

References

1. US Environmental Protection Agency (n.d.) Chlorpyrifos. https://www.epa.gov/ingredients-used-pesticide-products/chlorpyrifos. Accessed 5 November 2026

2. Rauh VA, Garfinkel R, Perera FP, Andrews HF, Hoepner L, Barr DB, Whitehead R, Tang D, Whyatt RW (2006) Impact of prenatal chlorpyrifos exposure on neurodevelopment in the first 3 years of life among inner-city children. Pediatrics 118:e1845-59. https://doi.org/10.1542/peds.2006-0338

3. Rauh V, Arunajadai S, Horton M, Perera F, Hoepner L, Barr DB, Whyatt R (2011) Seven-year neurodevelopmental scores and prenatal exposure to chlorpyrifos, a common agricultural pesticide. Environ Health Perspect 119:1196-1201. https://doi.org/10.1289/ehp.1003160

4. Rauh VA, Perera FP, Horton MK, Whyatt RM, Bansal R, Hao X, Liu J, Barr DB, Slotkin TA, Peterson BS (2012) Brain anomalies in children exposed prenatally to a common organophosphate pesticide. Proc Natl Acad Sci U S A 109:7871-7876. https://doi.org/10.1073/pnas.1203396109

5. Sapbamrer R, Hongsibsong S (2019) Effects of prenatal and postnatal exposure to organophosphate pesticides on child neurodevelopment in different age groups: a systematic review. Environ Sci Pollut Res Int 26:18267-18290. https://doi.org/10.1007/s11356-019-05126-w

6. Chen M, Chang CH, Tao L, Lu C (2015) Residential Exposure to Pesticide During Childhood and Childhood Cancers: A Meta-Analysis. Pediatrics 136:719-729. https://doi.org/10.1542/peds.2015-0006

7. Karalexi MA, Tagkas CF, Markozannes G et al (2021) Exposure to pesticides and childhood leukemia risk: A systematic review and meta-analysis. Environ Pollut 285:117376. https://doi.org/10.1016/j.envpol.2021.117376

8. Van Maele-Fabry G, Gamet-Payrastre L, Lison D (2019) Household exposure to pesticides and risk of leukemia in children and adolescents: Updated systematic review and meta-analysis. Int J Hyg Environ Health 222:49-67. https://doi.org/10.1016/j.ijheh.2018.08.004

9. Bailey HD, Infante-Rivard C, Metayer C et al (2015) Home pesticide exposures and risk of childhood leukemia: Findings from the childhood leukemia international consortium. Int J Cancer 137:2644-2663. https://doi.org/10.1002/ijc.29631

10. Nguyen A, Crespi CM, Vergara X, Kheifets L (2023) Pesticides as a potential independent childhood leukemia risk factor and as a potential confounder for electromagnetic fields exposure. Environ Res 238:116899. https://doi.org/10.1016/j.envres.2023.116899

11. Madrigal JM, Jones RR, Gunier RB, Whitehead TP, Reynolds P, Metayer C, Ward MH (2021) Residential exposure to carbamate, organophosphate, and pyrethroid insecticides in house dust and risk of childhood acute lymphoblastic leukemia. Environ Res 201:111501. https://doi.org/10.1016/j.envres.2021.111501

12. Lee WJ, Blair A, Hoppin JA, Lubin JH, Rusiecki JA, Sandler DP, Dosemeci M, Alavanja MC (2004) Cancer incidence among pesticide applicators exposed to chlorpyrifos in the Agricultural Health Study. J Natl Cancer Inst 96:1781-1789. https://doi.org/10.1093/jnci/djh324

13. US Environmental Protection Agency (2021) Chlorpyrifos; tolerance revocations. Federal Register 86:48315–48333. https://www.federalregister.gov/documents/2021/08/30/2021-18091/chlorpyrifos-tolerance-revocations. Accessed 5 November 2026

14. US Environmental Protection Agency (2024) Chlorpyrifos; reinstatement of tolerances. Federal Register 89:7625–7627. https://www.federalregister.gov/documents/2024/02/05/2024-02153/chlorpyrifos-reinstatement-of-tolerances. Accessed 5 November 2026

15. California Department of Pesticide Regulation (2019) Agreement reached to end sale of chlorpyrifos in California by February 2020. https://www.cdpr.ca.gov/2019/10/09/agreement-reached-to-end-sale-of-chlorpyrifos-in-california-by-february-2020/. Accessed 5 November 2026

16. Greaves M (2006) Infection, immune responses and the aetiology of childhood leukaemia. Nat Rev Cancer 6:193-203. https://doi.org/10.1038/nrc1816

17. International Agency for Research on Cancer (n.d.) Environmental exposure and risk of childhood leukemia an overview. https://www.iarc.who.int/reference/environmental-exposure-and-risk-of-childhood-leukemia-an-overview/. Accessed 5 November 2026

18. Centers for Disease Control and Prevention (n.d.) About the US Cancer Statistics Data Visualizations tool. https://www.cdc.gov/united-states-cancer-statistics/dataviz/index.html. Accessed 5 November 2026

19. Siegel DA, Kava CM, Spector LG, Lupo PJ, Durbin EB, Tai E, Henley SJ (2025) Pediatric and Young Adult Cancer Incidence in the United States During the COVID-19 Pandemic. Pediatr Blood Cancer 72:e31976. https://doi.org/10.1002/pbc.31976

20. Wieben CM (2022) Estimated annual agricultural pesticide use by major crop or crop group for states of the conterminous United States, 1992–2019. US Geological Survey data release. https://doi.org/10.5066/P900FZ6Y

21. US Geological Survey (n.d.) Pesticide National Synthesis Project estimated annual agricultural pesticide use methods and limitations. https://water.usgs.gov/nawqa/pnsp/usage/maps/about.php. Accessed 5 November 2026

22. Callaway B, Goodman-Bacon A, Sant’Anna PHC (forthcoming) Difference-in-differences with a continuous treatment. Am Econ Rev. https://doi.org/10.1257/aer.20240137

23. Cavalier H, Trasande L, Porta M (2023) Exposures to pesticides and risk of cancer: Evaluation of recent epidemiological evidence in humans and paths forward. Int J Cancer 152:879-912. https://doi.org/10.1002/ijc.34300

24. Shiels MS, Haque AT, Jones RR, Kitahara CM, Glod JW, Widemann BC, Morton LM, Chanock SJ, Savage SA (2026) Trends in Childhood and Adolescent Cancer Incidence Rates in the United States between 2001 and 2022. Cancer Discov 16:686-696. https://doi.org/10.1158/2159-8290.cd-25-1493

25. Burus T, Semprini J (2026) Pandemic-era increases in late-stage pediatric cancer diagnoses, 2020-2022. JNCI Cancer Spectr 10:pkag067. https://doi.org/10.1093/jncics/pkag067

26. Wakefield J (2008) Ecologic studies revisited. Annu Rev Public Health 29:75-90. https://doi.org/10.1146/annurev.publhealth.29.020907.090821

Statements and Declarations

Funding [AUTHOR CONFIRMATION REQUIRED — list all funding and grant identifiers, or confirm that no funding supported the work.]

Competing interests [AUTHOR CONFIRMATION REQUIRED — obtain disclosures from both authors. Include relevant consulting and nonfinancial relationships; do not assume that none exist.]

Author contributions [AUTHOR CONFIRMATION REQUIRED — assign actual contributions for Hayden Palmer and Jason Semprini and obtain approval of the final manuscript.]

Ethics approval [AUTHOR CONFIRMATION REQUIRED — provide the institutional determination and reference number if applicable. Aggregate public data do not justify inventing an IRB exemption.]

Consent The manuscript reports state-level aggregate results and contains no identifiable participant details. [Confirm the applicable consent-to-participate and consent-to-publish statements with the institutional determination.]

Data and code availability Public source documentation is cited in references 18, 20, and 21. [Add the exact cancer-data release and extraction settings, pesticide series, analysis dataset access conditions, and an archived analysis-code link or a truthful availability statement.]

Tables

Table 1  Historical state chlorpyrifos application during 2015 to 2019

Computed from the 48 state values displayed in the original manuscript, one record per state. Quartiles use the average of adjacent observations at exact rank boundaries. This descriptive SD is not asserted to be the SD used to standardize the regression exposure. All state values appear in Supplementary Table S1.

Table 2  Associations per standard deviation higher baseline chlorpyrifos use

Values are semi-elasticities with nominal confidence intervals. Linear models used incidence rates; Poisson models used counts with a log population offset. Both included state and year fixed effects with state-clustered standard errors. Multiplying these small proportional summaries by 100 gives an approximate percentage interpretation; this is not an independently verified rate ratio.

Figure legend

Figure 1  Proportional association summaries by age group. Points and horizontal bars reproduce the six semi-elasticities and nominal 95% confidence intervals in Table 2, multiplied by 100 for an approximate percentage scale. The dashed vertical line indicates zero. SD denotes the source analysis’s standardization of 2015–2019 baseline state application. The original draft described a 2021–2023 regulatory-transition indicator; these estimates have not been recoded to the operative February 2022 restriction or re-estimated. The figure does not show measured exposure reductions, prevented cases, or a nonlinear dose–response relationship.

| Statistic | Application in kg |
|---|---|
| States | 48 |
| Mean | 87,748.96 |
| Sample standard deviation across states | 97,712.66 |
| Median | 57,441.17 |
| 25th percentile | 19,730.16 |
| 75th percentile | 134,757.95 |
| Minimum | 294.00 |
| Maximum | 439,938.90 |

| Age in years | Model | Proportional summary | 95% CI | P value |
|---|---|---|---|---|
| 0–4 | Linear | -0.0098 | -0.0194 to -0.0002 | 0.045 |
| 0–4 | Poisson | -0.0121 | -0.0215 to -0.0027 | 0.012 |
| 5–14 | Linear | -0.0111 | -0.0235 to 0.0012 | 0.077 |
| 5–14 | Poisson | -0.0111 | -0.0227 to 0.0006 | 0.063 |
| 15–24 | Linear | 0.0074 | -0.0033 to 0.0182 | 0.173 |
| 15–24 | Poisson | -0.0099 | -0.0205 to 0.0007 | 0.067 |

