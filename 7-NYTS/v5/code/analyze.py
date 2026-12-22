"""Independent annual Taylor designs. All outcomes on a 0–100 scale."""
import extensions
import pandas as pd,numpy as np
from scipy.stats import t,norm,f
from collections import defaultdict
out=defaultdict(list)
def save(key,**kw):out[key].append(dict(year=y,product=prod,**kw))
def var(u):
 # With-replacement PSU sums, within variance stratum, including zero domains.
 b=np.bincount(unit,weights=u,minlength=len(h))
 d=b-np.bincount(h,weights=b)[h]/nh[h]
 return d*np.sqrt(nh[h]/(nh[h]-1))
def stat(x,m):
 a=w*m
 mu=np.nansum(a*x)/a.sum()
 return mu,a*np.nan_to_num(x-mu)/a.sum()
def ci(k,x,u):
 se=np.linalg.norm(var(u))
 return {k:x,k+'_se':se,k+'_lo':x-critical*se,k+'_hi':x+critical*se}
def desc(m):
 if not m.any():return dict(n=0)
 b=np.bincount((p[m]/10).astype(int),weights=w[m],minlength=11)
 q=np.searchsorted(b.cumsum(),np.array([.25,.5,.75])*b.sum())*10
 return dict(n=m.sum(),p25=q[0],median=q[1],p75=q[2],**ci('peer',*stat(p,m)),**ci('current',*stat(c,m)),**ci('gap',*stat(p-c,m)))
def num(i):return pd.to_numeric(a['Q'+str(i)],errors='coerce').to_numpy(float)
def yes(k):
 x=a[k].to_numpy(float)
 assert np.isin(x[np.isfinite(x)],[1,2]).all()
 return (2-x)*100
def model(m,status,extra):
 cols={'constant':np.ones(len(a)),'female':sex==2}
 for j in range(7,13):cols['grade'+str(j)]=g==j
 for j in range(1,4):cols[names[j]]=status==j
 for j in range(1,4):cols['female_x_'+names[j]]=(sex==2)&(status==j)
 if extra:
  z=a['Q'+hh].astype(str)
  m=m&z.isin(['1','','.']).to_numpy()
  cols['household_same_product']=z=='1'
  if y==2021:
   m=m&(school|home)
   cols['home']=home
 X=np.column_stack(list(cols.values())).astype(float)
 A=np.linalg.inv((X.T*(w*m))@X)
 beta=A@(X.T@np.nan_to_num(w*m*p))
 U=(X@A)*(w*m*np.nan_to_num(p-X@beta))[:,None]
 V=np.column_stack([var(u) for u in U.T])
 I=V[:,11:14]
 F=beta[11:14]@np.linalg.pinv(I.T@I)@beta[11:14]/3
 for j,k in enumerate(cols):
  save('models',basis=basis,extended=extra,n=m.sum(),term=k,**ci('coef',beta[j],U[:,j]),p_value=2*t.sf(abs(beta[j])/np.linalg.norm(V[:,j]),df),joint_interaction_p=f.sf(F,3,df))
names=['neither','vape_only','smoke_only','both']
for y in range(2015,2026):
 a=pd.read_pickle('../raw/%d.pkl'%y)
 g=num(3)+5
 valid=(g>=6)&(g<=12)
 sex=num(2)
 age=num(1)+8
 w=a['FINWGT' if y<=2022 else 'WT_ANALYSIS'].to_numpy(float)
 H=pd.factorize(a['V_STRATUM' if y<=2022 else 'STRATUM'])[0]
 unit,index=pd.factorize(pd.MultiIndex.from_arrays([H,a.PSU]))
 h=np.array([i[0] for i in index]);nh=np.bincount(h)
 assert nh.min()>1 and np.all(w>0) and H.min()>=0 and not a.PSU.isna().any()
 df=len(h)-len(nh);critical=t.ppf(.975,df)
 log=pd.read_csv('logs/%d.tsv'%y,sep='\t',header=None,index_col=0)
 days=[int(k[1:]) for k,v in log[1].dropna().items() if 'how many days did you' in v and ('did you smoke' in v or 'did you use' in v) and 'any tobacco' not in v]
 D=np.column_stack([num(i) for i in days])
 extreme=(D==(7 if y<2019 else 30)).all(axis=1)
 invalid=(D>(7 if y<2019 else 30)).any(axis=1)
 ageflag=((age<=10)&(g>=11)&valid)|((age>=18)&(g==6))
 ve,vd,ce,cd=[(28,32,6,12),(26,31,7,13),(28,31,7,11),(28,31,7,11),(34,37,6,9),(6,9,22,25),(6,9,35,38),(6,9,35,38),(6,9,36,39),(6,9,36,39),(5,8,34,37)][y-2015]
 assert vd in days and cd in days
 contradiction=((num(ve)==2)&(num(vd)>int(y<2019)))|((num(ce)==2)&(num(cd)>int(y<2019)))
 flag=extreme|ageflag|contradiction|invalid
 v,s,ev,es=map(yes,['CELCIGT','CCIGT','EELCIGT','ECIGT'])
 if y==2021:
  home=a.LOCATION.str.startswith('At home').to_numpy(bool)
  school=a.LOCATION.str.startswith('In a school').to_numpy(bool)
 for prod,c,e,d in [('vape',v,ev,vd),('smoke',s,es,cd)]:
  i=int(prod=='smoke')
  r=num(d)
  fr=np.where(c==0,0,np.where((c==100)&(r<=(7 if y<2019 else 30))&(r>int(y<2019)),100.*(r>=(6 if y<2019 else 20)),np.nan))
  item=[(78,None),(71,70),(None,None),(None,None),(None,None),(97,96),(126,125),(126,125),(120,119),(120,119),(121,120)][y-2015][i]
  save('design',N=len(a),graded=valid.sum(),psus=len(h),strata=len(nh),df=df,peer_item=item,day_item=d,all_days=' '.join(map(str,days)),age_flag=ageflag.sum(),all_daily=extreme.sum(),impossible=invalid.sum(),contradiction=contradiction.sum(),union=flag.sum(),female_raw=np.mean(sex[valid]==2)*100,female_w=stat(100.*(sex==2),valid)[0],hs_raw=np.mean(g[valid]>=9)*100,hs_w=stat(100.*(g>=9),valid)[0])
  full=valid&np.isfinite(c)
  for group,m in [('all',valid),('middle',valid&(g<=8)),('high',valid&(g>=9))]+[(str(j),g==j) for j in range(6,13)]:
   row={}
   for k,x in [('current',c),('ever',e),('frequent',fr)]:
    z=m&np.isfinite(x)
    row.update(ci(k,*stat(x,z)));row[k+'_n']=z.sum()
   save('self',group=group,**row)
  if not item:continue
  assert 'every 10' in log.loc['Q'+str(item),1]
  p=(num(item)-1)*10
  assert set(p[np.isfinite(p)])==set(range(0,101,10))
  base=full&np.isfinite(p)
  extensions.annual(y,prod,a,log,w,g,sex,c,p,base,full,flag,save,stat,ci,desc,unit,h,nh)
  print(y,prod,base.sum(),desc(base)['peer'],desc(base)['current'],flush=True)
  pred=np.zeros(len(a)); refs={}
  for j in range(6,13):
   z=base&(g==j)
   refs[j]=stat(c,z)
   pred[z]=refs[j][0]
  for group,m in [('all',base),('middle',base&(g<=8)),('high',base&(g>=9))]+[(str(j),base&(g==j)) for j in range(6,13)]:
   row=desc(m)
   for k,x in [('ever',e),('frequent',fr)]:
    z=m&np.isfinite(x)
    row.update(ci(k,*stat(x,z)));row.update(ci('peer_minus_'+k,*stat(p-x,z)));row[k+'_n']=z.sum()
   save('paired',group=group,**row)
  for j in range(0,101,10):
   m=base&(p==j)
   save('distribution',level=j,percent=w[m].sum()/w[base].sum()*100,**desc(m))
  for cutoff in range(110,-1,-10):
   z=base&(p<cutoff)
   save('trim',exclude_ge=cutoff,retained=100*w[z].sum()/w[base].sum(),**desc(z))
  for k,x in [('age',ageflag),('daily',extreme),('contradiction',contradiction),('invalid',invalid),('union',flag)]:
   z=base&~x
   save('screen',rule=k,removed=(base&x).sum(),self_all=stat(c,full&~x)[0],**desc(z))
  save('missing',self_valid=full.sum(),peer_valid=(valid&np.isfinite(p)).sum(),peer_available=stat(p,valid&np.isfinite(p))[0],self_no_peer=stat(c,full&~base)[0],missing_pct=100*w[full&~base].sum()/w[full].sum(),**desc(base))
  for k,z in [('male',sex==1),('female',sex==2),('user',c==100),('nonuser',c==0)]+([('home',home),('school',school)] if y==2021 else []):
   save('domains',domain=k,**desc(base&z))
  for basis,status in [('current',(v+2*s)/100),('ever',(ev+2*es)/100)]:
   usable=base&np.isfinite(status)
   model(usable&np.isfinite(sex),status,False)
   if y>=2020:
    hh=[('114D','114A'),('153A','153B'),('153A','153B'),('136A','136B'),('136A','136B'),('141A','141B')][y-2020][i]
    model(usable&np.isfinite(sex),status,True)
   for j,name in enumerate(names):
    for label,z in [('all',usable),('male',sex==1),('female',sex==2)]:
     m=usable&(status==j)&z
     # Benchmark the subgroup against all same-grade students, accounting for estimation of the benchmark.
     avg,u=stat(p-pred,m)
     for grade,(_,influence) in refs.items():u-=w[m&(g==grade)].sum()/w[m].sum()*influence
     save('subgroups',basis=basis,status=name,sex=label,small=m.sum()<50,n=m.sum(),benchmark=stat(pred,m)[0],**ci('peer',*stat(p,m)),**ci('matched_gap',avg,u))
extensions.trends()
# Endpoint comparisons and four-point log-linear annual percent change
a=pd.DataFrame(out['paired'])
for prod in ['vape','smoke']:
 b=a[(a.year>=2022)&(a.group=='all')&(a['product']==prod)].sort_values('year')
 for k in ['peer','current','ever','gap']:
  x=b[k].values;se=b[k+'_se'].values
  slope=np.arange(4)-1.5;slope/=5
  beta=slope@np.log(x);sd=np.linalg.norm(slope*se/x)
  diff=x[-1]-x[0];ds=np.hypot(se[0],se[-1])
  save('change',measure=k,change=diff,low=diff-1.96*ds,high=diff+1.96*ds,apc=100*np.expm1(beta),apc_lo=100*np.expm1(beta-1.96*sd),apc_hi=100*np.expm1(beta+1.96*sd))
for key,rows in out.items():pd.DataFrame(rows).to_csv('results/'+key+'.csv',index=False,float_format='%.6f')
