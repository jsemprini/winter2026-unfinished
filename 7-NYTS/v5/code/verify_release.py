"""Check primary outputs and optional PDF proofs against the frozen release."""
import hashlib,sys
from pathlib import Path
import pandas as pd,numpy as np
lines=Path('code/baseline.sha256').read_text().splitlines()
assert len(lines)==25
for line in lines:
    expected,path=line.split()
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==expected,path
print('D1 All 25 baseline CSVs identical to the reference release.')
def csv(k):return pd.read_csv('results/'+k+'.csv')
dist=csv('distribution').query('year==2025')
r=csv('gradient').query('year==2025')
for product in ['vape','smoke']:
    q=dist[dist['product']==product].sort_values('level')
    assert len(q)==11
    row=r[r['product']==product].iloc[0]
    assert (np.diff(q.current)>0).sum()==row.rising_steps
    assert abs(row.ratio-q.current.iloc[-1]/q.current.iloc[0])<.00005
    print('D2',product,int(row.rising_steps),'strict increases, endpoint ratio',row.ratio)
    a=csv('missing_reasons_2025').query('product==@product').set_index('type')
    b=csv('ipw').query('year==2025 and product==@product').set_index('completion')
    assert a.n.sum()==b.target_n.iloc[0]
    assert np.isclose(np.average(a.current,weights=a.pct),b.target_current.iloc[0])
    print('D3',product,'weighted current reconstructed',np.average(a.current,weights=a.pct))
    z=csv('quality').query('year==2025 and product==@product').set_index('rule')
    assert z.loc['narrow','flagged_pairs']==24 and z.loc['narrow_or_multi','flagged_pairs']==(96 if product=='vape' else 99)
    print('D4',product,'narrow and expanded counts verified')
t=csv('poisson')
assert len(t)==6 and (t.df==351).all()
assert np.allclose(100*np.expm1(t.beta),t.apc)
assert ((t.lo<0)&(t.hi>0)).equals(t['product']=='smoke')
print('D5 All 6 APC transformations and confidence limits relative to zero checked.')
for x in csv('paired').query('year==2025 and group=="all"').itertuples():
    midpoint=(x.peer+x.current)/2
    print('D6',x.product,round(midpoint,6),format(midpoint,'.2f'),format(100*x.current/midpoint,'.2f'))
refs=pd.read_csv('Study_inventory.csv')
assert len(refs)==refs.doi_or_url.nunique()==9
assert all(str(url) in Path('Analysis.md').read_text() for url in refs.doi_or_url)
print('D7 Nine unique study identifiers present in the analysis.')
m=csv('benchmarks')
assert len(m)==10 and ((m.nyts_self-m.mtf).abs()<(m.nyts_peer-m.mtf).abs()).all()
print('D8 Self-report closer to MTF in all 10 year-product cells.')
if '--pdf' in sys.argv:
    import fitz
    for name,n in [('Analysis',10),('Executive_Summary',2),('Audit_Log',3)]:
        doc=fitz.open('NYTS_'+name+'_v5.pdf')
        assert len(doc)==n and all(len(p.get_text())>400 for p in doc)
        text=' '.join(p.get_text() for p in doc)
        if name!='Audit_Log':
            assert all(s in text for s in ['5.20%', '1.39%', '9.12','10.91%', '64.1%'])
        print(name,n,'pages verified')
