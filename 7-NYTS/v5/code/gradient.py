"""Survey contrasts comparing 10/10 with 0/10 perceived use, separately by year."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
def get(k):return pd.read_csv('results/'+k+'.csv')
ref=get('distribution')
res=[]
for row in get('design').dropna(subset=['peer_item']).itertuples():
    y,pr=row.year,row.product
    a=pd.read_pickle('../raw/%d.pkl'%y)
    w=a['FINWGT' if y<=2022 else 'WT_ANALYSIS'].to_numpy(float)
    grade=pd.to_numeric(a.Q3,errors='coerce').to_numpy(float)+5
    p=pd.to_numeric(a['Q%d'%row.peer_item],errors='coerce').to_numpy(float)-1
    use=100*(2-a['CELCIGT' if pr=='vape' else 'CCIGT'].to_numpy(float))
    m=np.isfinite(p+use)&(grade>=6)&(grade<=12)
    strata=a['V_STRATUM' if y<=2022 else 'STRATUM']
    idx=pd.MultiIndex.from_arrays([strata,a.PSU])
    def se(u):
        cluster=pd.Series(u,index=idx).groupby(level=[0,1]).sum().groupby(level=0)
        return np.sqrt((cluster.var()*cluster.size()).sum())
    crit=t.ppf(.975,row.df)
    means=[];influences=[]
    bins=ref[(ref.year==y)&(ref['product']==pr)].sort_values('level')
    for j in range(11):
        take=m&(p==j)
        v=np.average(use[take],weights=w[take])
        u=np.where(take,w*(use-v)/w[take].sum(),0)
        assert abs(v-bins.iloc[j].current)<.000001
        assert abs(se(u)-bins.iloc[j].current_se)<.000001
        means.append(v);influences.append(u)
    lo,hi=means[0],means[-1]
    assert lo>0 and hi>0
    ratio=hi/lo
    band=crit*se(influences[-1]/hi-influences[0]/lo)
    diff=hi-lo
    delta=crit*se(influences[-1]-influences[0])
    # Saturated peer response indicators plus additive grade fixed effects.
    X=np.column_stack([np.ones(len(a))]+[p==j for j in range(1,11)]+[grade==j for j in range(7,13)])
    B=np.linalg.inv((X.T*(w*m))@X)
    beta=B@(X.T@(w*m*np.nan_to_num(use)))
    u=np.where(m,w*(use-X@beta)*(X@B[:,10]),0)
    radius=crit*se(u)
    res.append([y,pr,m.sum(),row.df,lo,hi,sum(np.diff(means)>0),ratio,ratio*np.exp(-band),ratio*np.exp(band),
                diff,diff-delta,diff+delta,beta[10],beta[10]-radius,beta[10]+radius])
out=pd.DataFrame(res,columns='year product n df zero_pct ten_pct rising_steps ratio ratio_lo ratio_hi diff_pp diff_lo diff_hi grade_adjusted_pp adj_lo adj_hi'.split())
out.to_csv('results/gradient.csv',index=False,float_format='%.8f')
print('Verified all 165 direct bin means and standard errors against distribution.csv.')
print(out.round(4).to_string(index=False))
assert len(out)==15 and out.query('year==2025 and product=="vape"').rising_steps.item()==10
for pr in ['vape','smoke']:
    r=get('missing_reasons_2025').query('product==@pr').set_index('type')
    ip=get('ipw').query('product==@pr and year==2025').set_index('completion')
    assert r.n.sum()==ip.target_n.iloc[0] and r.loc['observed','n']==ip.observed_n.iloc[0]
    mid=get('decomposition').query('product==@pr and year==2025').paired_mid.item()
    loss=100*(1-ip.kish[True]/ip.kish[False])
    share=100*r.loc['Z','n']/(r.loc['N','n']+r.loc['Z','n'])
    high=100-get('ceilings').query('product==@pr and year==2025 and max_allowed==40').retained.item()
    assert abs(high-get('norms').query('product==@pr and year==2025 and benchmark=="paired"').ge50.item())<.000002
    print(pr, 'not displayed share',share,'Kish loss',loss,'midpoint',mid,'at least half',high)
