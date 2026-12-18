# Local e-cigarette taxes and overdose mortality • Final audit

[Download final files](5-Vape-Cig-UIOD_Final.zip) · [Author checklist and six journal options](To_Do.md) · [Version history](Version_record.csv)

18 December 2026

**Confirm the mortality query before release. All six point estimates reproduce.**

## D1 • Retain discreteness and report actual output

The Stata record enumerates four Rademacher sign assignments for two state clusters. The log labels its comparison Prob>|t|. We show the printed 0.0000 for pooled and male youth, with the four-assignment explanation. We avoid claiming a specific treatment of ties or interpreting this as a precisely measured tail probability. The pooled conventional P = .177 and male P = .004 remain visible. Female and all older-group bootstrap values are .5000.

## D2–D3 • Accept the subgroup wording

Youth estimates are 0.85 pooled, 1.28 male and 0.42 female per 100,000 per half-year. No formal sex contrast was estimated. The older pooled point estimate is larger (2.59) and has a wider set. The older male and female estimates are 5.16 and 0.02. None of the six original confidence sets changed.

## D4 • Verify both background references

PubMed 36841634 gives Diaz et al. pages 797–804. Corrected the last page and added DOI 10.1016/j.amepre.2023.01.015. PubMed 35852452 confirms Friedman and Pesko, DOI 10.1111/add.16002. They support nicotine-use context only. https://pubmed.ncbi.nlm.nih.gov/36841634/ and https://pubmed.ncbi.nlm.nih.gov/35852452/

## D5–D6 • Resolve the input question, retain the query request

The Drive CSV and check_coefficients.py reproduce the coefficients in my_analysis_log2.log. Of 1,260 observations, 252 are DC, leaving 336 youth and 672 older observations. The local Stata script and log are available. The CSV cannot distinguish underlying from multiple cause. The historical national female-only run remains separate. No small-cell records are included.

## Version record

The v3 redline starts with IL_MD_methods_results_Revised_Clean_2026-12.docx in e-revised-2026-12. The independent audit compared a different draft. We verified the concatenated Word body and table text in both directions for December → v3 → v4 → Final. Version_record.csv gives file hashes. Text checks exclude layout, pictures and empty paragraph marks.
