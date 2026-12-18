# Iowa data centers and drinking-water nitrate • Final audit

[Download final files](6-Nitrate-datacenter_Final.zip) · [Author checklist and six journal options](To_Do.md) · [Version history](Version_record.csv)

18 December 2026

**Complete author and archive declarations. The numerical audit items are resolved.**

## D1–D2 • Accept and complete the footprint correction

Under the 250 kg N/ha/yr ceiling, mean-flow change is 0.070 mg/L for 1,071 acres. Including the full Apple site gives 2,771 total acres. The corresponding mean, median and Q90 changes are 0.181, 0.468 and 2.381 mg/L. Added the missing mean and Q90 rows across all three scenarios from table4_mass_balance.csv. The brief now separates modeled bounds from observations.

## D3 • Retain the basin calculation with a source

The mass_balance_inputs.json reference file supplies 3,441 square miles and 26.1 kg N/ha/yr. The results.json field basin_mean_load_kg_yr is 23,260,726. The ratio 100/26.1 is 3.83. The text identifies the benchmark as historical basin yield. Schilling and Zhang [8] report 26.1 kg/ha. https://doi.org/10.1016/j.jhydrol.2004.03.010

## D4–D5 • Replace the stale counts and clarify provenance

Whitespace counts give 245 abstract words with labels and 3,519 in sections 1–8 including headings and captions, excluding table cells. Journal software may count differently. The earlier redline comparison used a different baseline. The version record names the actual source.

## D6 • Preserve the observed study’s scope

All 25 verification checks passed on the supplied panel. All eight regenerated tables agree at absolute tolerance 10⁻¹². The host estimate is −0.14 mg/L, with 95% set −0.99 to 0.76. The 90% set satisfies ±1.0 but exceeds ±0.5. Dropping DMWW changes +0.69 to +0.09 at 15 km. Simulated results, observed outcomes and mass balance remain separate. No post-2019 effect is inferred.

## Version record

The v3 redline starts with Iowa_DataCenters_Nitrate_Manuscript_CLEAN.docx in e-revised-2026-12. The independent audit compared a different draft. We verified the concatenated Word body and table text in both directions for December → v3 → v4 → Final. Version_record.csv gives file hashes. Text checks exclude layout, pictures and empty paragraph marks.
