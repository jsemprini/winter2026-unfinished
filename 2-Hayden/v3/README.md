# 2-Hayden  |  Version 3 audit log

[Download the v3 manuscript and audit package](2-Hayden_v3.zip)

18 December 2026  ·  State chlorpyrifos use and cancer incidence among children and young adults during the federal food tolerance revocation period

**Decision — Hold submission until the authors confirm the population field for ages 15–24. No model was changed.**

## Panel and exposure

Accepted the audit’s lag correction. All 816 pesticide rows map application year to the next panel year. The baseline uses 2014–2018 applications. Script names alone do not establish an independent unlagged test. Each both-sex panel contains 48 states × 19 years (2004–2019 and 2021–2023). The three case totals are 86,838, 48,874 and 247,223. Mean rates are 22.99, 12.69 and 29.85 per 100,000.

## Table 1 and supplement

Accepted Q3 of 134,757.91 kg using the midpoint of ordered state means 36 and 37. Qualified the audit’s exact-match statement. Averaging stored annual values at double precision before rounding yields a sum of 4,211,949.98 kg and California at 439,938.91 kg. Earlier displays gave 4,211,950.08 and 439,938.90. S1 and the attached CSV use the same source. The 48-state SD is 97,712.66 kg and repeated-panel SD is 96,742.52 kg. The regression standardization is unchanged.

## Table 2 and Figure 1

The archived extraction script reads all six margins from pest0004, pest0514 and pest1524 logs. The youngest linear semi-elasticity has P = .045 and the rate coefficient has P = .051. These are distinct scales. Both older groups have intervals spanning zero in both model families.

## Population-field finding

Confirmed for every retained 15–24 row. Count × 100,000 / v7 reproduces Rate within 0.000002. Using Pop differs by at least 12.82 per 100,000. The script computes max(Pop) before filtering and specifies exposure(Pop). Both fits use this weight. The opposite signs cannot be attributed to a single cause from the stored results. We documented the fields in Methods and Table 2 and retained the reported estimates. Confirm the intended denominator before release. Private reviewer suggestions remain in Drive.

## Review record

The v3 tracked manuscript starts from `Revised_manuscript_CLEAN_2026-12-18.docx` in the Drive directory e-revised-2026-12. Rejecting the changes reproduces its concatenated body and table text. Accepting them reproduces v3 Clean text. The earlier revised directory is a separate draft. [Baseline hashes](../final/Version_record.csv) · [Later audit](../final/). Layout and file metadata are outside this comparison. Earlier drafts remain in Drive. Complete author fields and confirm declarations before submission.

[Analysis files and earlier verification](https://github.com/jsemprini/winter2026-unfinished/tree/main/2-Hayden)
