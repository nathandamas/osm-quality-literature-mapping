import re, glob, io, pandas as pd, json
U='validation/llm_outputs_raw/'
G=['be343326-OSM_quality_validation_stages_A_B.md','1a35a1f6-OSM_quality_validation_Stage_A_and_B.md','6aa7a304-OSM_quality_validation_Stage_A_B_ChatGPT.md','b7d10d7c-OSM_quality_validation_Stage_A_B.md','eef86f91-20_Zhang_2017_OSM_quality_Stage_A_B.md','8f6f85bf-OSM_quality_validation_studies_24-27_Stages_A_B_GPT-6.2.md','1eb28cee-OSM_quality_validation_studies_28_29_stages_A_B.md']
M=['e59c4ed3-gemini-code-1796333618316.md','0b7cafbd-gemini-code-1796334191393.md','2f8892e0-gemini-code-1796334566577.md','e8327fd6-gemini-code-1796334569938.txt','db36a0c5-gemini-code-1796335308408.md','76d052ba-gemini-code-1796335311105.txt','23f3cac1-gemini-code-1796335636276.md','0402c99a-gemini-code-1796335964508.md','176c4ed0-gemini-code-1796336198035.md']
def tables(path):
    t=open(U+path,encoding='utf-8').read()
    out=[]
    # every block of consecutive lines whose first line starts with 'n\t'
    lines=t.split('\n'); i=0
    while i<len(lines):
        if lines[i].startswith('n\t'):
            j=i+1
            while j<len(lines) and lines[j].strip() and not lines[j].startswith('```'): j+=1
            out.append('\n'.join(lines[i:j])); i=j
        else: i+=1
    return out
def load(files,model):
    A=[];B=[]
    for f in files:
        for tb in tables(f):
            df=pd.read_csv(io.StringIO(tb),sep='\t',dtype=str,keep_default_na=False,quoting=3)
            df['src_file']=f; df['model']=model
            (A if 'A_type' in df.columns else B).append(df)
    return pd.concat(A,ignore_index=True),pd.concat(B,ignore_index=True)
gA,gB=load(G,'GPT'); mA,mB=load(M,'Gemini')
def fixn(df):
    df['n']=df['n'].str.strip()
    for i,r in df.iterrows():
        if not r['n'].isdigit():
            blob=' '.join(map(str,r.values))
            if 'Elias' in blob or 'Salvador' in blob or 'SICAD' in blob: df.at[i,'n']='15'
            elif 'Estima' in blob or 'Portugal' in blob or 'Corine' in blob or 'CLC' in blob: df.at[i,'n']='19'
    df['n']=df['n'].astype(int); return df
for d in (gA,gB,mA,mB): fixn(d)
for name,d in [('gA',gA),('gB',gB),('mA',mA),('mB',mB)]:
    print(name,len(d),sorted(d.n.tolist()))
    d.to_pickle(f'{name}.pkl')
