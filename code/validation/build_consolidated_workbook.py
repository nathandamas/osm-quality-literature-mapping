import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
gA=pd.read_pickle('gA.pkl').set_index('n'); gB=pd.read_pickle('gB.pkl').set_index('n')
mA=pd.read_pickle('mA.pkl').set_index('n'); mB=pd.read_pickle('mB.pkl').set_index('n')
VS=pd.read_excel('validation/validation_workbook.xlsx',sheet_name='validation_sample').set_index('n')
exec(open('code/validation/claude_evidence.py').read())
S=pd.read_pickle('summary.pkl'); QC=pd.read_pickle('quote_check.pkl')
N=sorted(gB.index); F=['type','families','iso','area']
nm=lambda x:{'y':'Y','partial':'partial','n':'N'}.get(str(x).strip().lower(),str(x))
rows=[]
for n in N:
    r=dict(n=n,title=VS.loc[n,'title'],year=VS.loc[n,'year'],coded_type=VS.loc[n,'type'],coded_families=VS.loc[n,'families_coded'],coded_iso=VS.loc[n,'iso_elements_coded'],coded_countries=VS.loc[n,'countries_iso3'],
           GPT_is_QA=gA.loc[n,'A_is_quality_assessment'],Gem_is_QA=mA.loc[n,'A_is_quality_assessment'])
    disp=[]
    for f in F:
        g=nm(gB.loc[n,f'{f}_ok']); m=nm(mB.loc[n,f'{f}_ok'])
        r[f'GPT_{f}_ok']=g; r[f'Gem_{f}_ok']=m
        r[f'GPT_correct_{f}']=gB.loc[n,f'correct_{f}']; r[f'Gem_correct_{f}']=mB.loc[n,f'correct_{f}']
        r[f'consenso_{f}']='coding OK (both)' if g=='Y' and m=='Y' else ('coding wrong (both)' if g!='Y' and m!='Y' else 'DISPUTED')
        if r[f'consenso_{f}']=='DISPUTED': disp.append(f)
    r['campos_em_disputa']='; '.join(disp)
    r['GPT_justification']=gB.loc[n,'B_justification']; r['Gem_justification']=mB.loc[n,'B_justification']
    r['Claude_type']=E[n]['cls']['type']
    rows.append(r)
P=pd.DataFrame(rows)
# type disputes for adjudication
D=[]
for n in N:
    gt=gB.loc[n,'correct_type'] or VS.loc[n,'type']; mt=mB.loc[n,'correct_type'] or VS.loc[n,'type']
    if gt==mt and not (n in [2,6,9,12,13,22,25]): continue
    D.append(dict(n=n,title=VS.loc[n,'title'],coded_type=VS.loc[n,'type'],
      GPT_type=gB.loc[n,'correct_type'] or VS.loc[n,'type'],Gemini_type=mB.loc[n,'correct_type'] or VS.loc[n,'type'],
      status='DISPUTA (decidir)' if gt!=mt else 'ambos: não é avaliação de qualidade (conferir)',
      GPT_quote=f"{gA.loc[n,'A_type_quote']} (p{str(gA.loc[n,'A_type_page']).lstrip('p')})",Gemini_quote=f"{mA.loc[n,'A_type_quote']} (p{str(mA.loc[n,'A_type_page']).lstrip('p')})",
      GPT_notes=gA.loc[n,'A_notes'],Gemini_notes=mA.loc[n,'A_notes'],pdf=VS.loc[n,'pdf_local'],decisao_Nathan='',comentario=''))
D=pd.DataFrame(D).sort_values(['status','n'])
summ=S.rename(columns={'field':'campo','n':'estudos','GPT_Y':'GPT: coding OK','Gem_Y':'Gemini: coding OK','both_Y':'ambos: coding OK','either_Y':'pelo menos 1: OK',
   'both_Y_pct':'% ambos OK','GPT_Y_pct':'% GPT OK','Gem_Y_pct':'% Gemini OK','both_YorPartial':'ambos OK ou parcial','models_agree_pct':'% concordância GPT×Gemini','kappa':'kappa de Cohen (GPT×Gemini)'})
qsum=QC.groupby(['model','status']).size().unstack(fill_value=0).reset_index()
out='validation/validation_consolidated.xlsx'
with pd.ExcelWriter(out,engine='openpyxl') as w:
    summ.to_excel(w,sheet_name='resumo',index=False)
    D.to_excel(w,sheet_name='adjudicar_tipo',index=False)
    P.to_excel(w,sheet_name='por_estudo',index=False)
    QC[['model','n','field','status','cov','reported_page','best_page','page_ok','q']].to_excel(w,sheet_name='citacoes_verificadas',index=False)
    qsum.to_excel(w,sheet_name='citacoes_resumo',index=False)
    for nmx,d in [('GPT_stageA',gA),('GPT_stageB',gB),('Gemini_stageA',mA),('Gemini_stageB',mB)]:
        d.reset_index().drop(columns=['src_file'],errors='ignore').to_excel(w,sheet_name=nmx,index=False)
wb=load_workbook(out)
for ws in wb:
    for c in ws[1]: c.font=Font(bold=True)
    for col in range(1,ws.max_column+1):
        ws.column_dimensions[get_column_letter(col)].width=18
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
ws=wb['adjudicar_tipo']; hdr={c.value:c.column for c in ws[1]}
for k in ['GPT_quote','Gemini_quote','GPT_notes','Gemini_notes','title']: ws.column_dimensions[get_column_letter(hdr[k])].width=50
yel=PatternFill('solid',fgColor='FFF2CC')
for k in ['decisao_Nathan','comentario']:
    L=get_column_letter(hdr[k]); ws.column_dimensions[L].width=22
    for r in range(1,ws.max_row+1): ws[f'{L}{r}'].fill=yel
dv=DataValidation(type='list',formula1='"Extrinsic,Intrinsic,Hybrid,Unclassified"',allow_blank=True); ws.add_data_validation(dv)
dv.add(f"{get_column_letter(hdr['decisao_Nathan'])}2:{get_column_letter(hdr['decisao_Nathan'])}{ws.max_row}")
s=wb['resumo']; s['A7']='"coding OK" = o modelo marcou Y para a codificação do NotebookLM+regras naquele campo. Base: 27 estudos com texto completo (n=1, 11, 30 sem PDF).'
s['A8']='Aba adjudicar_tipo: 6 disputas de abordagem (decidir) + 7 estudos que os dois modelos consideram "não é avaliação de qualidade" (só conferir).'
wb.save(out); print(D[['n','status','coded_type','GPT_type','Gemini_type']].to_string())
