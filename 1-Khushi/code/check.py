"""Run from 1-Khushi with Python, openpyxl and python-docx."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from openpyxl import load_workbook
from docx import Document
import re
root=Path('original')
logs=Path('results')
w=load_workbook(root/'d-manuscript/results.xlsx')
with ZipFile(root/'CEBP_Submission_Package.zip') as z:
 s=load_workbook(BytesIO(z.read('CEBP_Submission_Package/05_Supplementary_Tables_S3_S4.xlsx')))
 doc=Document(BytesIO(z.read('CEBP_Submission_Package/02_Manuscript.docx')))
def rows(w,k):return list(w[k].values)[1:]
def read(k):return (logs/(k+'.log')).read_text(encoding='latin1')
def triples(b):
 ans=[]
 for line in b.splitlines():
  if '|' in line:
   fields=line.split('|')[-1].split()
   if len(fields)==6 and re.match(r'^-?\d*\.\d+',fields[0]):ans.append(tuple(float(fields[i]) for i in (0,4,5)))
 return ans
def n(b):return int(re.search(r'Number of obs\s*=\s*([\d,]+)',b)[1].replace(',',''))
t=read('summary')
t1=rows(w,'Table1')
tab1=[r.cells for r in doc.tables[0].rows if r.cells[1].text.replace(',','').isnumeric()]
for i,r in enumerate(t1[:15]):
 v=r[2].split()[0]
 m=re.search(r'\b'+v+r' +\| +([\d,]+) +(\.\d+)',t)
 assert int(m[1].replace(',',''))==r[3] and round(r[3]*float(m[2]))==r[4]
 if i==5:v='cx_concord_joint'
 assert float(re.search(r'\b'+v+r' +\| +(\.\d+)',t)[1])==r[6]
for i,r in enumerate(t1[:26]):
 assert [c.text for c in tab1[i][1:]]==[f'{r[4]:,}',f'{100*r[4]/r[3]:.1f}',f'{100*r[6]:.1f}'],i
ages=rows(w,'Age_single_year')[:29]
for a,num,_,pct in ages:
 assert re.search(r'\n +'+str(a)+r' +\| +'+format(num,',' )+' ',t)
 assert re.search(r'\n +'+str(a)+r' +\| +'+format(100*pct,'.1f')+r'\s*\n',t)
for i,(l,h) in enumerate([(21,26),(27,34),(35,45),(46,49)]):
 g=[r for r in ages if l<=r[0]<=h]
 assert sum(r[1] for r in g)==t1[i+15][4] and abs(sum(r[3] for r in g)-t1[i+15][6])<1e-6
for r in t1[19:26]:
 assert re.search(r'\| +'+format(r[4],',')+' ',t) and re.search(r'\| +'+format(r[6]*100,'.1f')+r'\s*\n',t.split('tabulate period2')[-1])
print('Table 1 checked against summary.log, including rounded age percentages')
def fmt(a):return '%.1f (%.1f–%.1f)'%tuple(x*100 for x in a)
blocks=read('regressions').split('Predictive margins')[1:]
assert len(blocks)==10
for i,b in enumerate(blocks):
 m0,m1,d,e=triples(b)
 r=rows(w,'Table2_AME')[i]
 assert n(b)==r[4] and r[5:8]==d and r[8]==e[0]
 assert [v[5:8] for v in rows(w,'Margins_tx')[2*i:2*i+2]]==[m0,m1]
 cells=doc.tables[1].rows[2+i//2+6*(i%2)].cells
 assert [c.text for c in cells[1:]]==[format(n(b),','),fmt(m0),fmt(m1),fmt(d),format(100*d[0]/m0[0],'.1f')],i
print('Table 2 checked against 20 margins and 10 AMEs with CIs and relative differences')
sub=rows(w,'Subgroups_dydx')
joint=rows(w,'Joint_tests')
s3=rows(s,'S3_Subgroup_AMEs')
s4=rows(s,'S4_Joint_tests')
assert len(sub)==len(s3)==268 and len(joint)==100
for i,r in enumerate(sub):
 assert r[7:10]+r[10:14]==s3[i][6:9]+s3[i][12:16]
for i,r in enumerate(joint):assert r[3:7]==s4[i][3:7]
for file,mods in [('log_regage',['agecat_hpv']),('regyear',['period2']),('regsub','nhw college highinc_50k married insured usualdoc costbarrier checkup_1yr'.split())]:
 blocks=read(file).split('Average marginal effects')[1:]
 assert len(blocks)==10*len(mods)
 for i,b in enumerate(blocks):
  y,x=rows(w,'Table2_AME')[i//len(mods)][1:4:2]
  mod=mods[i%len(mods)]
  a=[r for r in sub if (r[1],r[3],r[5])==(y,x,mod)]
  assert [r[7:10] for r in a]==triples(b) and all(r[14]==n(b) for r in a),(file,i)
  m=re.search(r'F\( *(\d+), *(\d+)\) = +([\d.]+)\s+Prob > F = +([\d.]+)',b)
  stats=tuple(float(m[j]) for j in (3,1,2,4))
  assert all(r[10:14]==stats for r in a)
  assert [r[3:7] for r in joint if r[:3]==(a[0][0],a[0][2],a[0][4])]==[stats]
  if file=='regsub' and stats[-1]<.05:
   if mod=='costbarrier':a.reverse()
   assert any([c.text for c in row.cells[2:4]]==[fmt(r[7:10]) for r in a] for row in doc.tables[2].rows),i
print('Table 3 pairs and S3/S4 numeric results checked. Positive, CIs including zero, P<.05, P<.0005')
print(sum(r[7]>0 for r in sub),sum(r[8]<=0<=r[9] for r in sub),sum(r[6]<.05 for r in joint),sum(r[6]<.0005 for r in joint))
