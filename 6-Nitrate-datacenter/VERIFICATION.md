# Data center development and nitrate in Iowa public water supplies

December 18, 2026

The November 11 3-claude.zip is the latest complete analysis and includes the observed-data manuscript. The two earlier analyses are historical inputs. The first contains simulated outcomes. Its estimates are presented only as an audit.

## Reproduction

Extract 3-claude.zip, install its requirements and run code/04_analyze.py followed by code/05_verify_pipeline.py from that directory. The supplied cleaned panel was used, without new downloads or changes to the estimation code. All 25 checks passed. All eight CSV result tables match to within 1e-12, including the two event studies. Largest absolute event-study difference was below 1.5 × 10⁻¹⁵. See revised/Reproduction.log. This check does not independently authenticate all historical construction dates or utility connections.

| Definition | Systems | Estimate, mg/L N | 95% randomization set | P |
|---|---:|---:|---|---:|
|Host|2|−0.136|−0.985 to 0.755|.546|
|5 km|1|−0.232|−1.280 to 0.800|.420|
|10 km|2|−0.136|−1.045 to 0.740|.593|
|15 km|7|+0.694|−0.190 to 1.140|.095|
|20 km|10|+0.355|−0.215 to 0.620|.199|

## Interpretation and scope

The 90% host set is −0.720 to 0.475. Only the wider host equivalence margin is met. The geography and period are limited to the observed 2012–2019 data. The second analysis archive excludes the external EPA guide and duplicate snapshots. Use the complete third package for reproduction.

## Files and review

The revised folder contains the Word redline and its accepted counterpart. The redline was checked against the baseline for text recovery and against the accepted version. Original editorial comments remain in the archived documents. Yellow fields require author input. Source_inventory.csv identifies reviewed Drive inputs and SHA-256 hashes, including items retained only in Drive.
