"""Additional survey diagnostics. All individual-level arrays remain local."""
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import t
from collections import defaultdict
pool=defaultdict(list)
def solve(X,w,y,logit):
    # Newton updates for weighted logistic or Poisson score equations.
    beta=np.zeros(X.shape[1])
    for _ in range(100):
        eta=X@beta
        mu=expit(eta) if logit else np.exp(eta)
        derivative=mu*(1-mu) if logit else mu
        penalty=np.diag([0.]+[.5]*(X.shape[1]-1)) if logit else 0.*np.eye(X.shape[1])
        bread=np.linalg.inv((X.T*(w*derivative))@X+penalty)
        step=bread@(X.T@(w*(y-mu))-penalty@beta)
        if np.max(abs(step))<1e-9:return beta,mu,bread
        beta+=step
    raise ValueError('score equation did not converge')
def annual(y,prod,a,log,w,g,sex,c,p,base,full,flag,save,stat,ci,desc,unit,h,nh):
    harm=[k for k,v in log[1].dropna().items() if 'harm themselves' in v.lower()]
    H=a[harm].apply(pd.to_numeric,errors='coerce').to_numpy(float)
    assert np.isin(H[np.isfinite(H)],[1,2,3,4]).all()
    completion=np.isfinite(H).mean(axis=1)
    flat=(H.max(axis=1)==H.min(axis=1))
    opposite=(abs(np.diff(H,axis=1))==3).any(axis=1)
    cols=[k for k in a if k.startswith('C') and k.isalpha() and k!='CFLAVCIGTS']
    multi=(a[cols]==1).sum(axis=1).values>=6
    rules={'narrow':flag,'six_products':multi,'uniform_harm':flat,'opposite_adjacent':opposite,
           'low_completion':completion<.5,'narrow_or_multi':flag|multi,
           'any_diagnostic':flag|multi|flat|opposite|(completion<.5)}
    for rule,x in rules.items():
        save('quality',rule=rule,harm_items=' '.join(harm),product_items=' '.join(cols),
             flagged_wave=x.sum(),flagged_pairs=(base&x).sum(),pct_pairs=stat(100.*x,base)[0],
             all_self=stat(c,full&~x)[0],**desc(base&~x))
    # No outcome item in the completion predictor. Preserve unknown covariates.
    for extended in (False,True):
        dat=pd.DataFrame(dict(grade=g,sex=sex,race=a.RACE_M,use=c))
        x=pd.get_dummies(dat.loc[full].fillna(-1).astype(str),drop_first=True,dtype=float).values
        X=np.column_stack([np.ones(len(x)),x])
        if extended:X=np.column_stack([X,completion[full]])
        W=w[full]/w[full].mean();R=base[full].astype(float)
        beta,pr,B=solve(X,W,R,True)
        wt=W*R/np.maximum(pr,.05)
        row={}
        for label,z in [('peer',p),('current',c)]:
            value=np.nan_to_num(z[full])
            avg=np.average(value,weights=wt)
            u=wt*(value-avg)/wt.sum()
            # Stack response-model and ratio estimating equations, floor held fixed.
            grad=-X.T@(u*(1-pr)*(pr>.05))
            infl=np.zeros(len(w))
            infl[full]=u+W*(R-pr)*(X@(B@grad))
            row.update(ci(label,avg,infl))
        save('ipw',completion=extended,target_n=full.sum(),observed_n=base.sum(),min_prob=pr.min(),
             below_floor=(pr<.05).sum(),clipped_observed=((pr<.05)&(R==1)).sum(),kish=wt.sum()**2/(wt@wt),
             target_current=stat(c,full)[0],max_abs_balance=np.max(abs(np.average(X,weights=wt,axis=0)-np.average(X,weights=W,axis=0))),**row)
    # Apply two national grade benchmarks and retain the common-sample joint classification.
    for key,m in [('all_valid',full),('paired',base)]:
        reference=np.zeros(len(g))
        for j in range(6,13):reference[g==j]=stat(c,m&(g==j))[0]
        save('norms',benchmark=key,above=stat(100.*(p>reference),base)[0],
             above5=stat(100.*(p>reference+5),base)[0],**ci('ge50',*stat(100.*(p>=50),base)),
             ge50_peer_available=stat(100.*(p>=50),np.isfinite(p)&(g>=6)&(g<=12))[0])
        if prod=='vape':joint[key]=(base,p-reference)
        elif key in joint:
            vb,diff=joint[key];mask=vb&base
            for tol in (0,5):
                group=(diff>tol).astype(int)+2*(p>reference+tol)
                for j,name in enumerate(['neither','vape_only','smoke_only','both']):
                    save('joint',benchmark=key,tolerance=tol,above_for=name,n=mask.sum(),percent=stat(100.*(group==j),mask)[0])
    # Selection identity and thresholds, using unrounded quantities.
    S=stat(c,full)[0];P=stat(p,base)[0];s=stat(c,base)[0];other=stat(c,full&~base)[0]
    miss=w[full&~base].sum()/w[full].sum()
    assert abs(S-((1-miss)*s+miss*other))<1e-8
    save('decomposition',missing_pct=100*miss,ratio=other/s,selection_pp=S-s,
         mixed_mid=(S+P)/2,mixed_sensitivity=200*S/(S+P),paired_mid=(s+P)/2,paired_sensitivity=200*s/(s+P))
    if y>=2022:
        for k,z,m in [('peer',p,base),('current',c,base),('all_current',c,full)]:
            pool[prod,k].append((y,z,w,m,unit,h,nh))
joint={}
def trends():
    rows=[]
    for (prod,key),waves in pool.items():
        X=np.vstack([np.column_stack([np.ones(m.sum()),np.full(m.sum(),y-2022)]) for y,z,w,m,*_ in waves])
        Z=np.concatenate([z[m]/100 for y,z,w,m,*_ in waves])
        W=np.concatenate([w[m] for y,z,w,m,*_ in waves])
        beta,mu,B=solve(X,W,Z,False)
        inf=(X@B[:,1])*W*(Z-mu)
        start=0;df=0;variance=0
        for y,z,w,m,unit,h,nh in waves:
            end=start+m.sum()
            b=np.bincount(unit[m],weights=inf[start:end],minlength=len(h))
            centered=b-np.bincount(h,weights=b)[h]/nh[h]
            variance+=sum(centered**2*nh[h]/(nh[h]-1))
            df+=len(h)-len(nh);start=end
        assert start==len(Z) and len(waves)==4
        se=np.sqrt(variance);delta=t.ppf(.975,df)*se
        point,lo,hi=100*np.expm1(beta[1]+np.array([0,-delta,delta]))
        rows.append([prod,key,len(Z),df,beta[1],se,point,lo,hi])
    pd.DataFrame(rows,columns='product measure n df beta se apc lo hi'.split()).to_csv('results/poisson.csv',index=False)
