import pandas as pd, numpy as np
gA=pd.read_pickle('gA.pkl').set_index('n'); gB=pd.read_pickle('gB.pkl').set_index('n')
mA=pd.read_pickle('mA.pkl').set_index('n'); mB=pd.read_pickle('mB.pkl').set_index('n')
VS=pd.read_excel('validation/validation_workbook.xlsx',sheet_name='validation_sample').set_index('n')
exec(open('code/validation/claude_evidence.py').read())
N=sorted(gB.index)
F=['type','families','iso','area']
def norm(x): 
    x=str(x).strip().lower(); return {'y':'Y','partial':'partial','n':'N'}.get(x,x)
rows=[]
for f in F:
    g=gB.loc[N,f'{f}_ok'].map(norm); m=mB.loc[N,f'{f}_ok'].map(norm)
    both=((g=='Y')&(m=='Y')).sum(); any1=((g=='Y')|(m=='Y')).sum()
    yp_both=((g!='N')&(m!='N')).sum()
    agree=(g==m).mean()
    # Cohen kappa
    cats=sorted(set(g)|set(m)); po=agree
    pe=sum((g==c).mean()*(m==c).mean() for c in cats); k=(po-pe)/(1-pe) if pe<1 else np.nan
    rows.append(dict(field=f,n=len(N),GPT_Y=(g=='Y').sum(),Gem_Y=(m=='Y').sum(),both_Y=both,either_Y=any1,
                     both_Y_pct=round(100*both/len(N)),GPT_Y_pct=round(100*(g=='Y').mean()),Gem_Y_pct=round(100*(m=='Y').mean()),
                     both_YorPartial=yp_both,models_agree_pct=round(100*agree),kappa=round(k,2)))
S=pd.DataFrame(rows); print(S.to_string())
# Stage A type agreement (blind) GPT vs Gemini vs Claude
ta=pd.DataFrame({'coded':VS.loc[N,'type'],'GPT_A':gA.loc[N,'A_type'],'Gem_A':mA.loc[N,'A_type'],'Claude':[E[n]['cls']['type'] for n in N],
                 'GPT_B':[gB.loc[n,'correct_type'] or VS.loc[n,'type'] for n in N],'Gem_B':[mB.loc[n,'correct_type'] or VS.loc[n,'type'] for n in N],
                 'GPT_QA':gA.loc[N,'A_is_quality_assessment'],'Gem_QA':mA.loc[N,'A_is_quality_assessment']})
print(ta.to_string())
for a,b in [('GPT_A','Gem_A'),('GPT_A','Claude'),('Gem_A','Claude'),('GPT_B','Gem_B')]:
    print(a,b,'agree',(ta[a]==ta[b]).sum(),'/',len(N))
ta.to_pickle('types.pkl'); S.to_pickle('summary.pkl')
