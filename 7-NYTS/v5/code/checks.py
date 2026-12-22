"""Independent checks, sensitivity analysis & external comparisons."""
import numpy as np,pandas as pd
from pathlib import Path
def read(x):return pd.read_csv('results/'+x+'.csv')
d=read('design')
b=read('paired').query("group=='all'")
assert len(b)==15 and len(read('self'))==220
assert len(read('subgroups'))==360 and len(read('trim'))==180
assert np.allclose(b.peer-b.current,b.gap,atol=.000002)
print('Archive N',d.drop_duplicates('year').N.sum())
mtf={'vape':[18.0,13.3,13.8,11.8,10.1],'smoke':[4.2,2.3,2.1,2.1,1.6]}
# MTF merged grades 8/10/12. Cigarettes 2020 is 4.2, see MTF p.2.
bench=[];bounds=[];audit=[];rep=[]
for y in range(2015,2026):
 a=pd.read_pickle('../raw/%s.pkl'%y)
 w=a['FINWGT' if y<=2022 else 'WT_ANALYSIS']
 grade=pd.to_numeric(a.Q3,errors='coerce')+5
 for pr,k in [('vape','CELCIGT'),('smoke','CCIGT')]:
  info=d[(d.year==y)&(d['product']==pr)].iloc[0]
  c=(2-a[k])*100
  days=pd.to_numeric(a['Q'+str(info.day_item)],errors='coerce')
  m=grade.between(6,12)&c.notna()
  def mean(x,z):return np.average(x[z],weights=w[z])
  observed=days.between(int(y<2019),7 if y<2019 else 30)&m
  audit.append([y,pr,m.sum(),mean(c,m),observed.sum(),(observed&((c>0)!=(days>int(y<2019)))).sum()])
  if pd.isna(info.peer_item):continue
  p=(pd.to_numeric(a['Q'+str(int(info.peer_item))],errors='coerce')-1)*10
  z=m&p.notna()
  row=b[(b.year==y)&(b['product']==pr)].iloc[0]
  assert abs(mean(p,z)-row.peer)<1e-6
  # Independent design check via grouped PSU totals of paired residuals.
  u=((p-c-row.gap)*w/w[z].sum()).where(z,0)
  totals=u.groupby([a.get('V_STRATUM',a.STRATUM),a.PSU]).sum()
  ss=totals.groupby(level=0)
  assert abs(np.sqrt((ss.var()*ss.size()).sum())-row.gap_se)<1e-6
  lo=mean(p.fillna(0),m);hi=mean(p.fillna(100),m)
  midpoint=(row.peer+row.current)/2
  fit=p.copy()
  gr=grade.map({j:mean(c,m&(grade==j)) for j in range(6,13)})
  for tol in [0,5,10]:
   rep.append([y,pr,tol,mean(100.*(p>gr+tol),z),mean(100.*(p<gr-tol),z)])
  # Saturated poststratification of peer responses by grade x current status.
  for j in range(6,13):
   for status in [0,100]:
    cell=m&(grade==j)&(c==status)
    fit.loc[cell]=mean(p,cell&z)
  bounds.append([y,pr,lo,hi,mean(fit,m),mean(c,m),midpoint,100*row.current/midpoint,100*row.current/row.peer])
  if 2020<=y<=2024:
   T=grade.isin([8,10,12])
   bench.append([y,pr,mtf[pr][y-2020],mean(c,T&m),mean(p,T&z)])
for key,rows,fields in [('benchmarks',bench,'year product mtf nyts_self nyts_peer'),('selection',bounds,'year product peer_min peer_max poststrat_peer full_current matched_midpoint sensitivity_tie_pct sensitivity_equal_peer_pct'),('classification',rep,'year product tolerance_pp above_pct below_pct'),('audit',audit,'year product n current raw_days_valid paired_recoding_disagreements')]:
 tab=pd.DataFrame(rows,columns=fields.split())
 tab.to_csv('results/'+key+'.csv',index=False,float_format='%.6f')
 print(key,tab.tail(4).round(3).to_string(index=False))
print('Verified all available paired means and Taylor gap SEs independently.')
