"""Run with original uiod-IL_MD_DC-tax.csv as the argument. Outputs model summaries only."""
import pandas as pd
import numpy as np
from pathlib import Path
import re,sys
data=pd.read_csv(sys.argv[1])
data=data.loc[data.state!='District of Columbia'].copy()
assert set(data.fips)=={17,24} and len(data)==1008
log=(Path(__file__).resolve().parents[1]/'results/my_analysis_log2.log').read_text(encoding='latin1')
coefficients=re.findall(r'1\.(?:tx|placebo) +\| +([.\d]+) +([.\d]+)',log)
assert len(coefficients)==6
for i,(coef,se) in enumerate(coefficients):
    subset=data[(data.age=='15-24')==(i<3)]
    sex=['Both','Male','Female'][i%3]
    if i%3:
        subset=subset[subset.sex==sex]
    design=pd.get_dummies(subset[['year','fips','sex']].astype(str),drop_first=True,dtype=float)
    design['constant']=1
    design['tax']=subset.tax
    design['tx']=subset.tax*(subset.year>=2016)
    estimate=np.linalg.lstsq(design,subset.rate,rcond=None)[0][-1]
    assert abs(estimate-float(coef))<.00001
    print('15-24' if i<3 else '45-64',sex,len(subset),round(estimate,6))
