# Local e-cigarette taxes and unintentional overdose mortality among young people in Illinois and Maryland, 1999–2019

December 18, 2026

The June 18 IL_MD_methods_results.docx is the latest dated analysis draft. The earlier letter supplied context. The separate state-level female analysis was kept outside this Illinois and Maryland paper.

## Independent replication

Using the complete Drive CSV and the test-ilmd.do specification, ordinary least squares with indicator columns reproduced all six point estimates to within 0.00001. SEs, confidence sets and bootstrap P values were transcribed from my_analysis_log2.log. The two FIPS codes represent states. The code absorbs and clusters by state. The pooled youth conventional P is .177. The separate bootstrap test displays .0000. The manuscript presents both. The program uses 1999–2019 half-years and a common 2016 cutoff.

| Ages | Sex | N | Recomputed estimate | Logged SE | Logged bootstrap P |
|---|---|---:|---:|---:|---:|
|15–24|Both|336|0.850471|.2430151|0.0000|
|15–24|Male|168|1.279320|.0085114|0.0000|
|15–24|Female|168|0.421622|.4957991|0.5000|
|45–64|Both|672|2.592084|8.797606|0.5000|
|45–64|Male|336|5.162933|14.24525|0.5000|
|45–64|Female|336|0.021234|3.657945|0.5000|

## Files

The state analysis in test.do and my_analysis_log1.log has 1,008 female state-years across 48 jurisdictions. The fixed-effects estimate is 1.221852 (P = .373) and the imputation estimate is 1.175543 (P = .255). These are separate results. Mortality inputs are retained in Drive because the source contains small counts and linked rates. Use the original Drive files with the programs after adjusting local paths. Confidential reviewer correspondence and administrative materials remain in Drive. Confirm the underlying mortality query and the supplied rate construction before submission.

## Files and review

The revised folder contains the Word redline and its accepted counterpart. The redline was checked against the baseline for text recovery and against the accepted version. Original editorial comments remain in the archived documents. Yellow fields require author input. Source_inventory.csv identifies reviewed Drive inputs and SHA-256 hashes, including items retained only in Drive.
