import sys, warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
out=sys.argv[1]; d=pd.read_pickle(out+'/l2_clean.pkl')
plt.rcParams.update({'font.family':'Liberation Sans','font.size':7,'axes.edgecolor':'#9c9c9c','axes.linewidth':0.6,'xtick.color':'#666666','ytick.color':'#333333','pdf.fonttype':42})
CM=1/2.54; per=['2011–2015','2016–2020','2021–2026']; pc=['#9894e0','#6457ba','#352972']; mk=['o','s','D']
P={'Tags and attribute consistency':r'tag (?:count|richness|completeness|consistenc)|number of tags|tag',
 'Number of versions / edits':r'number of (?:versions|edits|revisions)|version count|version number|edit count',
 'Feature age / last edit / currency':r'last edit|\bage\b|recency|up.to.date|timestamp|currency|freshness',
 'Contributor experience':r'experien|mapping days|active days|expertise|seniority',
 'Semantic similarity / ontology':r'semantic similar|ontolog|embedding|word2vec|semantic',
 'Geometry and shape':r'compact|sinuos|shape|vertex|vertices|angle|perimeter',
 'Number of contributors (Linus)':r'number of (?:contributors|users|mappers|editors)|contributor count|unique (?:users|contributors)|linus',
 'Trust and reputation':r'trust|reputation|pagerank|ewpr',
 'Rollbacks and vandalism':r'rollback|revert|vandal|deletion',
 'Saturation / logistic curves':r'saturat|logistic|sigmoid|growth curve|cumulative'}
M={'Machine learning':r'random forest|svm|support vector|xgboost|catboost|gradient boost|machine learning|classifier|k-means|clustering',
 'Deep learning':r'deep learning|cnn|convolutional|u-net|unet|neural network|gan\b',
 'Spatial regression':r'gwr|geographically weighted|spatial regression|spatial lag|spatial error',
 'Large language models':r'large language|llm|gpt|generative ai|transformer'}
s=d[d.has_intrinsic_params]; ns={p:int((s.period==p).sum()) for p in per}; na={p:int((d.period==p).sum()) for p in per}
A=pd.DataFrame({p:[100*s.loc[s.period==p,'intrinsic_params'].fillna('').str.contains(rx,case=False,regex=True).mean() for rx in P.values()] for p in per},index=list(P))
B=pd.DataFrame({p:[100*d.loc[d.period==p,'method'].fillna('').astype(str).str.contains(rx,case=False,regex=True).mean() for rx in M.values()] for p in per},index=list(M))
A=A.sort_values('2021–2026'); B=B.sort_values('2021–2026')
fig,(a1,a2)=plt.subplots(1,2,figsize=(17*CM,7.6*CM),gridspec_kw={'width_ratios':[1.25,1],'wspace':0.55})
def panel(ax,T,title,xmax):
    for i,(nm,row) in enumerate(T.iterrows()):
        ax.plot([row.min(),row.max()],[i,i],color='#cfcfcf',lw=1.2,zorder=1)
        for p,c,m in zip(per,pc,mk): ax.plot(row[p],i,m,ms=4.6,color=c,mec='white',mew=0.7,zorder=3)
    ax.set_yticks(range(len(T))); ax.set_yticklabels(T.index,fontsize=6.5); ax.tick_params(axis='y',length=0)
    ax.set_xlim(0,xmax); ax.xaxis.grid(True,color='#e6e6e6',lw=0.6); ax.set_axisbelow(True)
    for sp in ['top','right','left']: ax.spines[sp].set_visible(False)
    ax.set_title(title,fontsize=7,loc='left',color='#191919',pad=4); ax.tick_params(axis='x',labelsize=6.5)
panel(a1,A,'(a) Intrinsic indicators, % of studies reporting them',50)
panel(a2,B,'(b) Analytical methods, % of all studies',30)

h=[Line2D([],[],marker=m,ls='',color=c,mec='white',ms=5,label=f'{p} (a: n = {ns[p]}; b: n = {na[p]})') for p,c,m in zip(per,pc,mk)]
fig.legend(handles=h,loc='lower center',ncol=3,frameon=False,fontsize=6.3,bbox_to_anchor=(0.5,-0.08),columnspacing=1.2,handletextpad=0.2)
fig.savefig(out+'/fig3_parameter_lifecycle.png',dpi=300,bbox_inches='tight',facecolor='white'); fig.savefig(out+'/fig3_parameter_lifecycle.pdf',bbox_inches='tight')
print(A.round(1).to_string()); print(B.round(1).to_string()); print(ns,na)
