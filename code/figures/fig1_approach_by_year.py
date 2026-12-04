import sys, warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
out=sys.argv[1]; d=pd.read_pickle(out+'/l2_clean.pkl')
plt.rcParams.update({'font.family':'Liberation Sans','font.size':8,'axes.edgecolor':'#9c9c9c','axes.linewidth':0.6,'xtick.color':'#666666','ytick.color':'#666666','axes.labelcolor':'#333333','pdf.fonttype':42})
CM=1/2.54; years=list(range(2008,2027))
TYPES=[('Extrinsic','#257de0'),('Hybrid','#008a17'),('Intrinsic','#f2a600'),('Unclassified','#9e9e9e')]  # no orange: orange is reserved for the sequential ramp (Figs 2 and 4)
ct=pd.crosstab(d.year,d.type).reindex(years,fill_value=0)
fig,ax=plt.subplots(figsize=(17*CM,8.9*CM))
bottom=np.zeros(len(years))
for t,c in TYPES:
    v=ct.get(t,pd.Series(0,index=years)).values
    ax.bar(years,v,bottom=bottom,color=c,width=0.72,edgecolor='white',linewidth=0.8,label=f'{t} (n = {int(v.sum())})',zorder=3); bottom+=v
for x,tot in zip(years,bottom): ax.text(x,tot+0.4,f'{int(tot)}',ha='center',va='bottom',fontsize=7,color='#666666')
ax.set_xticks(years); ax.set_xticklabels([str(y) if y!=2026 else '2026*' for y in years],fontsize=7.5)
ax.set_xlim(2007.4,2026.6)
ax.set_ylabel('Studies (n)'); ax.set_ylim(0,bottom.max()*1.15)
ax.yaxis.grid(True,color='#e6e6e6',linewidth=0.6,zorder=0); ax.set_axisbelow(True)
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.legend(frameon=False,ncol=4,loc='upper left',bbox_to_anchor=(0,1.12),fontsize=7.5,handlelength=1,columnspacing=1.4)
ax.text(1.0,-0.14,'* Partial year (corpus closed in 2026).',transform=ax.transAxes,ha='right',fontsize=6.5,color='#666666')
for ext in ['png','pdf']: fig.savefig(f'{out}/fig1_studies_per_year_by_approach_fullwidth.{ext}',dpi=300 if ext=='png' else None,bbox_inches='tight',facecolor='white')
print('ok')
