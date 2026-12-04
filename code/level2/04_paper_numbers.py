"""Print every number reported in the paper. Usage: python 04_paper_numbers.py <final_dir> [strict]
(strict = only studies rated high/medium priority at Level 1)"""
import pandas as pd, sys, re, os
LIFE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','figures','fig3_parameter_lifecycle.py')
exec(open(LIFE).read().split("A=A.sort_values")[0].split("plt.rcParams")[0].replace("out=sys.argv[1]; d=pd.read_pickle(out+'/l2_clean.pkl')",""), globals()) if False else None
d=pd.read_pickle(sys.argv[1]+'/l2_clean.pkl')
if len(sys.argv)>2 and sys.argv[2]=='strict': d=d[d.level1_priority.isin(['high','medium'])]
src=open(LIFE).read()
P=eval(re.search(r"P=(\{.*?\})\nM=",src,re.S).group(1)); M=eval(re.search(r"M=(\{.*?\})\ns=",src,re.S).group(1))
per=['2008–2010','2011–2015','2016–2020','2021–2026']
N=len(d); print('N',N)
tc=d.type.value_counts(); print({k:(int(v),round(100*v/N)) for k,v in tc.items()})
ct=pd.crosstab(d.period,d.type); sh=ct.div(ct.sum(1),axis=0)*100
print(ct.to_string()); print(sh.round(0).to_string())
print('ext 11-15 / 21-26', round(sh.loc['2011–2015','Extrinsic']), round(sh.loc['2021–2026','Extrinsic']))
print('int+hyb', round(sh.loc['2011–2015',['Intrinsic','Hybrid']].sum()), round(sh.loc['2021–2026',['Intrinsic','Hybrid']].sum()))
print('periods', d.period.value_counts().sort_index().to_dict())
s=d[d.has_intrinsic_params]; print('with intrinsic params', len(s))
print({c[4:]:int(s[c].sum()) for c in d.columns if c.startswith('fam_')})
A=pd.DataFrame({p:[100*s.loc[s.period==p,'intrinsic_params'].fillna('').str.contains(rx,case=False,regex=True).mean() for rx in P.values()] for p in per[1:]},index=list(P))
B=pd.DataFrame({p:[100*d.loc[d.period==p,'method'].fillna('').astype(str).str.contains(rx,case=False,regex=True).mean() for rx in M.values()] for p in per[1:]},index=list(M))
print(A.round(1).to_string()); print(B.round(1).to_string())
print('LLM studies', int(d.method.fillna('').astype(str).str.contains(M['Large language models'],case=False).sum()))
print({c[4:]:int(d[c].sum()) for c in d.columns if c.startswith('iso_')})
# geography
iso=d.countries_iso3.fillna('')
cnt=pd.Series([c for x in iso for c in x.split(';') if c]).value_counts()
print('countries', cnt.size, cnt.head(8).to_dict())
AFR={'DZA','AGO','BEN','BWA','BFA','BDI','CMR','CPV','CAF','TCD','COM','COD','COG','CIV','DJI','EGY','GNQ','ERI','SWZ','ETH','GAB','GMB','GHA','GIN','GNB','KEN','LSO','LBR','LBY','MDG','MWI','MLI','MRT','MUS','MAR','MOZ','NAM','NER','NGA','RWA','STP','SEN','SYC','SLE','SOM','ZAF','SSD','SDN','TZA','TGO','TUN','UGA','ZMB','ZWE'}
LAT={'ARG','BOL','BRA','CHL','COL','ECU','GUY','PRY','PER','SUR','URY','VEN','MEX','GTM','BLZ','HND','SLV','NIC','CRI','PAN','CUB','DOM','HTI','JAM','TTO','BHS','BRB','DMA','GRD','LCA','VCT','ATG','KNA','PRI'}
sets=iso.str.split(';')
print('africa', int(sets.map(lambda x: bool(set(x)&AFR)).sum()), 'latam', int(sets.map(lambda x: bool(set(x)&LAT)).sum()))
print('global', int((d.area_scope=='Global').sum()), 'global no country', int(((d.area_scope=='Global')&(iso=='')).sum()),
      'other not mapped', int(d.area_scope.isin(['Not reported / not applicable','Regional (Europe)','Unresolved']).sum()))
