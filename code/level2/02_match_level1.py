"""Match Level 2 rows to Level 1 (Zotero) records by normalised title.
Usage: python 02_match_level1.py <zotero_metadata.csv> <step1_dir>"""
import pandas as pd, re, unicodedata, difflib, sys
zot_csv, wd = sys.argv[1], sys.argv[2]
z=pd.read_csv(zot_csv)
d=pd.read_pickle(wd+'/l2_clean.pkl').reset_index(drop=True)
def key(t):
    t=unicodedata.normalize('NFKD',str(t)).encode('ascii','ignore').decode().lower()
    t=re.sub(r'\[.*?\]','',t); t=re.sub(r'[^a-z0-9 ]',' ',t); return re.sub(r'\s+',' ',t).strip()
z['k']=z['Title'].map(key); d['k']=d['title'].map(key)
zk=dict(zip(z.k,z.index))
res=[]
for i,r in d.iterrows():
    if r.k in zk: res.append((i,zk[r.k],1.0,'exact')); continue
    best=difflib.get_close_matches(r.k,z.k.tolist(),n=1,cutoff=0.0)
    s=difflib.SequenceMatcher(None,r.k,best[0]).ratio() if best else 0
    # also prefix containment (subtitle dropped)
    cont=[j for j,kk in zip(z.index,z.k) if len(r.k)>25 and (r.k in kk or kk in r.k)]
    if cont: res.append((i,cont[0],max(s,0.95),'contain'))
    else: res.append((i,zk[best[0]],s,'fuzzy'))
m=pd.DataFrame(res,columns=['l2','z','score','how'])
m['l2_title']=d.loc[m.l2,'title'].values; m['z_title']=z.loc[m.z,'Title'].values
m['l2_year']=d.loc[m.l2,'year'].values; m['z_year']=z.loc[m.z,'Publication Year'].values
m['z_key']=z.loc[m.z,'Key'].values; m['z_type']=z.loc[m.z,'Item Type'].values
m.to_pickle(wd+'/l2_zotero_match.pkl')
print(m.how.value_counts().to_string())
print((m.score>=0.9).sum(), 'with score>=0.9')
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',70)
print(m[m.score<0.9].sort_values('score',ascending=False)[['score','l2_title','z_title','l2_year','z_year']].to_string())
