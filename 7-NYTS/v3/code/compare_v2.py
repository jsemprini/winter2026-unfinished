"""Optional. Supply the audited ZIP path to compare its reviewed functions only."""
import hashlib,zipfile,sys,ast
from pathlib import Path
import numpy as np,pandas as pd
file=Path(sys.argv[1])
digest=hashlib.sha256(file.read_bytes()).hexdigest()
assert digest=='a734b45825960345d0b050bfb3d174957c16f754530e60a13f7ab1ec115c29d1'
z=zipfile.ZipFile(file)
print(digest,z.namelist())
tree=ast.parse(z.read('02_nyts_v2_microdata_pipeline.py'))
keep=['weighted_mean','compute_full_11_decile_trimming','compute_agaku_and_parklee_metrics','decode_peer_item']
tree.body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in keep]
scope=dict(pd=pd,np=np)
exec(compile(tree,'v2-reviewed-functions','exec'),scope)
d=pd.read_csv('results/design.csv')
c=pd.read_csv('results/ceilings.csv')
norm=pd.read_csv('results/norms.csv')
for r in d.dropna(subset=['peer_item']).itertuples():
    a=pd.read_pickle('../raw/%d.pkl'%r.year)
    x=pd.DataFrame(dict(g=pd.to_numeric(a.Q3,errors='coerce'),w=a['FINWGT' if r.year<=2022 else 'WT_ANALYSIS'],
         p=scope['decode_peer_item'](a['Q'+str(int(r.peer_item))]),s=2-a['CCIGT' if r.product=='smoke' else 'CELCIGT']))
    x=x[x.g.between(1,7)]
    ans=scope['compute_full_11_decile_trimming'](x,'p','s','w')
    ref=c[(c.year==r.year)&(c['product']==r.product)]
    assert np.allclose(ans.values,ref[['max_allowed','n','retained','peer','current']].values,atol=.00501,rtol=0)
    check=scope['compute_agaku_and_parklee_metrics'](x,'p','s','g','w')
    ref2=norm[(norm.year==r.year)&(norm['product']==r.product)&(norm.benchmark=='paired')].iloc[0]
    assert np.allclose(list(check.values()),ref2[['above','above5','ge50']].values.astype(float),atol=.00501,rtol=0)
    print(r.year,r.product,'PASS',len(ans),check)
