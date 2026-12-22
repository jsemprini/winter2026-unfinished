import pandas as pd,numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.lines import Line2D
def read(n):return pd.read_csv('results/'+n+'.csv')
b=read('paired')
s=read('self')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#bacbd3','text.color':'#183850','xtick.color':'#375069','ytick.color':'#375069','axes.titleweight':'bold','axes.titlelocation':'left','axes.axisbelow':True,'svg.fonttype':'none'})
products=['vape','smoke']
colors=['#b44c21','#006c72','#5667a2']
for kind in ['trend','threshold','grades']:
 fig,axes=plt.subplots(1,2,figsize=(10,3.6))
 for ax,pr,title in zip(axes,products,['E-cigarettes','Cigarettes']):
  ax.set_title(title,pad=12)
  ax.grid(axis='y',color='#DFE7EA')
  ax.tick_params(length=0,pad=6)
  ax.yaxis.set_major_formatter(PercentFormatter(100,0))
  if kind=='trend':
   # Break lines at instrument and administration changes.
   x=b.query('product==@pr and group=="all"')
   y=s.query('product==@pr and group=="all"')
   ax.axvspan(2018.5,2021.5,color='#edf1f5')
   for dat,k,col in [(x,'peer',colors[0]),(y,'current',colors[1]),(y,'ever',colors[2])]:
    for l,r in [(2015,2018),(2019,2021),(2022,2025)]:
     z=dat[dat.year.between(l,r)]
     ax.errorbar(z.year,z[k],yerr=z[k+'_hi']-z[k],color=col,marker='o',lw=1.7,ms=4,capsize=2)
   ax.set_xticks(range(2015,2026,2));ax.set_ylim(-1,52)
   names=['Peer mean (paired)','Current (all valid)','Ever (all valid)']
  if kind=='threshold':
   z=read('trim').query('product==@pr and year==2025 and exclude_ge>0')
   for k,col in zip(['peer','current'],colors):
    ax.plot(z.exclude_ge-10,z[k],color=col,marker='o',ms=4,lw=2)
   ax.set_xticks(range(100,-1,-20));ax.set_xlim(104,-4);ax.set_ylim(-1,43)
   ax.set_xlabel('Highest peer response retained (%)',labelpad=8)
   names=['Peer mean','Current in retained sample']
  if kind=='grades':
   z=b.query('product==@pr and year==2025 and group not in ["all","middle","high"]')
   for k,col in zip(['peer','current','ever'],colors):
    ax.errorbar(z.group,z[k],yerr=z[k+'_hi']-z[k],color=col,marker='o',lw=1.7,ms=4,capsize=2)
   ax.set_xlabel('Grade',labelpad=8);ax.set_ylim(-1,61)
   names=['Peer mean','Current','Ever']
 fig.legend([Line2D([0],[0],color=c,marker='o',ms=4) for c in colors[:len(names)]],names,ncol=len(names),frameon=False,loc='lower center')
 fig.tight_layout(rect=(0,.105,1,1))
 for ext in ['png','svg']:fig.savefig('figures/'+kind+'.'+ext,dpi=240)
 plt.close(fig)
# Exact response categories, not cumulative ceilings.
d=read('distribution').query('year==2025')
fig,ax=plt.subplots(figsize=(9.3,3.6))
for pr,label,col,shift in zip(products,['Vaping','Smoking'],colors,[-.08,.08]):
 z=d[d['product']==pr]
 ax.errorbar(z.level/10+shift,z.current,yerr=z.current_hi-z.current,marker='o',color=col,label=label,ms=5,capsize=3,lw=1.8)
ax.set_xticks(range(11));ax.set_xlim(-.33,10.35)
ax.set_ylim(0,15);ax.set_yticks(range(0,16,3));ax.yaxis.set_major_formatter(PercentFormatter(100,0))
ax.set_xlabel('Classmates out of ten believed to use the product',labelpad=6)
ax.set_title('Respondents reporting past-month use',pad=8)
ax.grid(axis='y',color='#d6e2e7');ax.tick_params(length=0,pad=5)
ax.legend(loc='upper left',ncol=2,frameon=False)
fig.tight_layout()
for ext in ['png','svg']:fig.savefig('figures/gradient.'+ext,dpi=220)
plt.close(fig)
