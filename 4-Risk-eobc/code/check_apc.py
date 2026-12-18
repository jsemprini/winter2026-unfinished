"""Run with the original risk workbook and the all-site CSV as arguments."""
import sys
import pandas as pd

risk = pd.read_excel(sys.argv[1], sheet_name='APC')
site = pd.read_csv(sys.argv[2]).rename(columns={'Lower':'Lower CI','Upper':'Upper CI','Site':'Risk'})
data = pd.concat([risk,site[site.Risk=='All Sites']], ignore_index=True)
assert not data.duplicated(['Risk','Sex','State']).any()
out = []
for category in ['All Sites','Phys-Ob','Alcohol','Tobacco','HPV','Nitrate']:
    for sex in ['Both','Female','Male']:
        g = data.loc[(data.Risk==category)&(data.Sex==sex)].dropna(subset=['APC'])
        assert not g[['Lower CI','Upper CI']].isna().any().any()
        up = (g['Lower CI']>0).sum()
        down = (g['Upper CI']<0).sum()
        out.append([category,sex,len(g),round(g.APC.mean(),4),up,down,len(g)-up-down])
assert out[0][2:]==[50,0.282,26,3,21]
pd.DataFrame(out,columns=['Group','Sex','N','Mean_APC','Increasing','Decreasing','Includes_zero']).to_csv(sys.stdout,index=False)
