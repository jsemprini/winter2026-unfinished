/********************************************************************
00-convert_versions.do
Convert BRFSS multiple-questionnaire version files (SAS transport) to
Stata files named BRFSS20yy_V#.dta in the SAME optional folder.
Original downloads (.zip / .XPT) are left untouched.

Needed ONLY for the HPV vaccination module: state-years where CDC placed
the HPV module on a single questionnaire version.

  File        State(s) with HPV module on that version
  ----------  ------------------------------------------
  LLCP14V2    Colorado, Texas
  LLCP15V1    Florida
  LLCP15V2    Colorado, Texas
  LLCP16V2    California, Massachusetts
  LLCP17V1    Massachusetts
  LLCP18V1    Massachusetts
  LLCP19V1    Massachusetts
  LLCP20V2    Massachusetts
  LLCP21V1    Massachusetts
  LLCP22V1    Massachusetts
  LLCP22V2    Oklahoma
  LLCP22V3    New York
  LLCP23V1    Maryland
  LLCP23V3    Massachusetts
  LLCP24V1    Wyoming (optional; WY also in 2024 main file)

The optional folder may hold either the downloaded zips
(LLCPyyV#_XPT.zip) or the unzipped .XPT files. If only the zip is
present, this file unzips it (the zip is kept).
Note: some CDC zips extract as "LLCPyyV#.XPT " (trailing space). If a
file is found but will not import, rename it to remove the space.
********************************************************************/

clear all
set more off

global optdir "C:\Users\jsemprini\OneDrive - Des Moines University\6-Student-Research\Su26-Elective\i-Khushi\1-HPV-Cervix\a-data\optional"

cd "$optdir"

local vfiles 14V2 15V1 15V2 16V2 17V1 18V1 19V1 20V2 21V1 22V1 22V2 22V3 23V1 23V3 24V1

foreach f of local vfiles {
    local yy = substr("`f'", 1, 2)
    local v  = substr("`f'", 4, 1)

    di as text _n "=========== LLCP`f' ==========="

    * 1. find the .XPT (Windows file matching is case-insensitive)
    local xpt : dir "$optdir" files "LLCP`f'*.xpt*"
    local xpt : word 1 of `xpt'

    * 2. if no .XPT, unzip the download (zip is kept)
    if "`xpt'" == "" {
        local zip : dir "$optdir" files "LLCP`f'*.zip"
        local zip : word 1 of `zip'
        if "`zip'" == "" {
            di as error "  no LLCP`f' .XPT or .zip in optional folder -- skipped"
            continue
        }
        di as text "  unzipping `zip'"
        unzipfile "`zip'", replace
        local xpt : dir "$optdir" files "LLCP`f'*.xpt*"
        local xpt : word 1 of `xpt'
        if "`xpt'" == "" {
            di as error "  unzipped `zip' but no .XPT found -- check folder"
            continue
        }
    }

    * 3. import and save
    di as text "  importing `xpt'"
    capture noisily import sasxport5 "$optdir/`xpt'", clear
    if _rc {
        di as error "  could not import `xpt' (trailing space in name?) -- rename and re-run"
        continue
    }
    rename *, lower

    * women 18-49 only (same rule as 0-compile); saves space
    capture confirm variable _ageg5yr
    if !_rc keep if inrange(_ageg5yr, 1, 10)

    compress
    save "$optdir/BRFSS20`yy'_V`v'.dta", replace
}

* list what was created
dir "$optdir/BRFSS20*_V*.dta"
