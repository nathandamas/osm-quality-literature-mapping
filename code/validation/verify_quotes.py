import json,re,unicodedata,pandas as pd
P={int(k):v for k,v in json.load(open('pages.json')).items()}
Q=json.load(open('quotes.json'))
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'-\s*\n\s*','',s); s=re.sub(r'[^a-z0-9]+',' ',s); return re.sub(r'\s+',' ',s).strip()
NP={n:[norm(p) for p in pages] for n,pages in P.items()}
def sh(s,k=4):
    w=s.split(); return [' '.join(w[i:i+k]) for i in range(max(1,len(w)-k+1))]
rows=[]
for q in Q:
    n=q['n']; qs=norm(q['q'])
    if n not in NP or len(qs.split())<4: rows.append({**q,'status':'skip','cov':None,'best_page':None}); continue
    shs=sh(qs); full=' '.join(NP[n])
    cov=sum(1 for s in shs if s in full)/len(shs)
    pages=[sum(1 for s in shs if s in p) for p in NP[n]]
    bp=pages.index(max(pages))+1 if max(pages)>0 else None
    m=re.search(r'\d+',str(q['page'])); rp=int(m.group()) if m else None
    status='found' if cov>=0.8 else 'partial' if cov>=0.4 else 'NOT_IN_PDF'
    pg_ok = None if rp is None or bp is None else (abs(rp-bp)<=1)
    rows.append({**q,'status':status,'cov':round(cov,2),'best_page':bp,'reported_page':rp,'page_ok':pg_ok})
R=pd.DataFrame(rows); R.to_pickle('quote_check.pkl')
print(R.groupby(['model','status']).size().unstack(fill_value=0))
A=R[R.field.str.startswith('A_')&R.status.isin(['found','partial'])]
print('page within ±1 (A quotes found):'); print(A.groupby('model').page_ok.apply(lambda s: f'{s.sum()}/{s.notna().sum()}'))
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',110)
print(R[R.status=='NOT_IN_PDF'][['model','n','field','cov','q']].to_string())
