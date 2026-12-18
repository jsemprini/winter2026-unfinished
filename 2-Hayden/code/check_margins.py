"""Extract clustered eydx summaries using the original Stata log order."""
from pathlib import Path
import re
import csv
import sys
output=csv.writer(sys.stdout)
output.writerow(['Age','Model','Estimate','SE','P','Lower','Upper'])
for group in ('0004','0514','1524'):
    text=(Path(__file__).resolve().parents[1]/'results'/('pest'+group+'.log')).read_text(encoding='latin1')
    lines=re.findall(r'^\s*D\s*\|(.+)$',text,re.MULTILINE)
    for model,line in [('Linear',lines[1]),('Poisson',lines[-1])]:
        est,se,z,p,lo,hi=line.split()
        assert float(lo)<float(est)<float(hi)
        output.writerow([group,model,est,se,p,lo,hi])
