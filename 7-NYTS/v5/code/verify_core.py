"""Independent aggregate identities and publication tables. Run after checks.py."""
import numpy as np,pandas as pd
from scipy.optimize import brentq, minimize
from scipy.special import expit
from pathlib import Path
def read(name):return pd.read_csv('results/'+name+'.csv')
def write(data,key):data.to_csv('results/'+key+'.csv',index=False,float_format='%.6f')
t=read('trim').query('exclude_ge>0').copy()
t.insert(2,'max_allowed',t.exclude_ge-10)
assert len(t)==165 and (t.groupby(['year','product']).size()==11).all()
for (y,pr),d in read('distribution').groupby(['year','product']):
    u=t.query('year==@y and product==@pr').sort_values('max_allowed')
    assert np.allclose(d.percent.cumsum(),u.retained,atol=.00001)
    for k in ['peer','current']:
        assert np.allclose((d.percent*d[k]).cumsum()/d.percent.cumsum(),u[k],atol=.00002)
    assert (d.n.cumsum().values==u.n.values).all()
print('Verified 165 paired thresholds from exact-category frequency and outcome tables.')
write(t,'ceilings')
s=read('subgroups')
s['rse_pct']=100*s.peer_se/s.peer
s['suppress']=(s.n<30)|(s.rse_pct>30)|~np.isfinite(s.rse_pct)
s['caution']=(s.n<50)&~s.suppress
s.loc[s.suppress,[k for k in s if k.startswith(('peer','matched_gap','benchmark'))]]=np.nan
print('Publication cells, suppressed, caution',len(s),s.suppress.sum(),s.caution.sum())
write(s,'publication_subgroups')
assert np.allclose(read('joint').groupby(['year','tolerance','benchmark']).percent.sum(),100)
print('Four joint classifications sum to 100 for both grade benchmarks and tolerances.')
d=read('benchmarks')
d['self_abs']=(d.nyts_self-d.mtf).abs()
d['peer_abs']=(d.nyts_peer-d.mtf).abs()
assert (d.self_abs<d.peer_abs).all()
err=d.groupby('product')[['self_abs','peer_abs']].mean().reset_index()
err['ratio']=err.peer_abs/err.self_abs
print(err.to_string(index=False));write(err,'mtf_mae')
# Independently recover microdata slopes using the profile score and annual totals.
a=pd.read_pickle('../raw/2025.pkl')
extra=[]
for pr,code,q in [('vape','CELCIGT','Q121'),('smoke','CCIGT','Q120')]:
    g=pd.to_numeric(a.Q3,errors='coerce')
    use=2-a[code]
    ok=g.between(1,7)&use.notna()
    p=(pd.to_numeric(a[q],errors='coerce')-1)*10
    w=a.WT_ANALYSIS
    for state in ['N','Z','observed']:
        m=ok&((a[q]==state) if state!='observed' else p.notna())
        extra.append([pr,state,m.sum(),100*w[m].sum()/w[ok].sum(),100*np.average(use[m],weights=w[m])])
    print('Current users reporting zero perceived use',pr,((use==1)&ok&(p==0)).sum())
    # Unpenalized logistic using complete and incomplete prior harm-item counts.
    cov=pd.DataFrame({'grade':g,'sex':a.Q2,'race':a.RACE_M,'own':use})
    x=pd.get_dummies(cov[ok].astype(str),drop_first=True,dtype=float).values
    H=a[['Q110','Q111','Q113','Q116']].apply(pd.to_numeric,errors='coerce').notna().mean(axis=1)
    X=np.column_stack([np.ones(len(x)),x,H[ok]])
    W=w[ok].values/w[ok].mean();Y=p[ok].notna().to_numpy(float)
    def objective(beta):
        eta=X@beta
        return W@(np.logaddexp(0,eta)-Y*eta), X.T@(W*(expit(eta)-Y))
    fit=minimize(objective,np.zeros(X.shape[1]),jac=True,method='BFGS',tol=1e-6)
    assert np.max(abs(fit.jac))<.001
    weights=Y*W/np.maximum(.05,expit(X@fit.x))
    print('Unpenalized completion IPW',pr,'peer',np.average(p[ok].fillna(0),weights=weights),'own',100*np.average(use[ok],weights=weights))
write(pd.DataFrame(extra,columns='product type n pct current'.split()),'missing_reasons_2025')
for row in read('poisson').itertuples():
    totals=[]
    for y in range(2022,2026):
        frame=pd.read_pickle('../raw/%d.pkl'%y)
        item=read('design').query('year==@y and product==@row.product').iloc[0].peer_item
        c=2-frame['CELCIGT' if row.product=='vape' else 'CCIGT']
        p=(pd.to_numeric(frame['Q'+str(int(item))],errors='coerce')-1)/10
        m=pd.to_numeric(frame.Q3,errors='coerce').between(1,7)&c.notna()
        if row.measure!='all_current':m&=p.notna()
        w=frame['FINWGT' if y==2022 else 'WT_ANALYSIS'][m]
        totals.append([w.sum(),w@(p if row.measure=='peer' else c)[m]])
    wt,out=np.array(totals).T
    x=np.arange(4)
    b=brentq(lambda b:np.average(x,weights=wt*np.exp(b*x))-np.average(x,weights=out),-3,3)
    assert abs(row.beta-b)<1e-8
print('All six microdata slopes match independent annual sufficient-statistic solutions.')
