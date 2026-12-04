import sys, pandas as pd, numpy as np
out=sys.argv[1]
d=pd.read_pickle(out+'/l2_clean.pkl')
fam=[c for c in d.columns if c.startswith('fam_')]; iso=[c for c in d.columns if c.startswith('iso_')]
cols=['source_id','year','period','title','authors','type','intrinsic_params','iso','area','area_scope','countries_iso3','method','finding']
X=d[cols].copy()
X['families_coded']=d[fam].apply(lambda r:'; '.join(c[4:] for c in fam if r[c]),axis=1)
X['iso_elements_coded']=d[iso].apply(lambda r:'; '.join(c[4:] for c in iso if r[c]),axis=1)
X=X.sort_values(['year','title'])
# stratified validation sample (30): proportional by type, fixed seed
rng=np.random.default_rng(2026)
alloc={'Intrinsic':12,'Extrinsic':7,'Hybrid':7,'Unclassified':4}
parts=[X[X.type==t].sample(n,random_state=2026) for t,n in alloc.items()]
V=pd.concat(parts)[['source_id','year','title','authors','type','families_coded','iso_elements_coded','area','countries_iso3']].copy()
for c in ['type_ok (Y/N)','families_ok (Y/N/partial)','iso_ok (Y/N/partial)','area_ok (Y/N)','correct_value_if_wrong','checked_by','notes']: V[c]=''
dup=pd.read_csv(out+'/l2_duplicates_removed.csv')
codebook=pd.DataFrame([
 ('Family','Edit & version history','versions, edits, revisions, changesets, rollbacks, modification history'),
 ('Family','Tags & semantics','tags/keys/values, attributes, names/toponyms, semantic similarity'),
 ('Family','Contributor / user profile','contributor counts, experience, mapping days, reputation/trust, editor software'),
 ('Family','Feature density & growth','feature counts/density, cumulative growth, saturation/logistic curves, lengths'),
 ('Family','Geometry & morphology','shape, vertices, node distance, compactness, sinuosity, perimeter, footprints'),
 ('Family','Topology & logical rules','topology, connectivity, overlaps, intersections, consistency rules'),
 ('Family','Temporal currency','last edit, feature age, recency, timestamps, update frequency, decay'),
 ('ISO element','Completeness','completeness, omission, commission, coverage'),
 ('ISO element','Positional accuracy','positional/geometric/spatial accuracy, relative precision'),
 ('ISO element','Thematic / attribute accuracy','thematic, attribute, classification, semantic accuracy'),
 ('ISO element','Logical consistency','logical/topological consistency'),
 ('ISO element','Temporal quality','temporal accuracy, up-to-dateness, currency, timeliness'),
 ('ISO element','Usability / fitness for purpose','usability, fitness for purpose'),
 ('ISO element','Lineage','lineage, provenance'),
 ('Note','Source of coded text','Columns type, intrinsic_params, iso and area were extracted from full texts by NotebookLM (LLM) and coded here by keyword rules. Both steps need human validation (see validation_sample).'),
],columns=['kind','label','rule (keywords matched in the extracted text)'])
p=out+'/OSM_quality_L2_coded_v1.xlsx'
with pd.ExcelWriter(p,engine='openpyxl') as w:
    X.to_excel(w,'coded_studies',index=False); V.to_excel(w,'validation_sample',index=False)
    dup.to_excel(w,'duplicates_removed',index=False); codebook.to_excel(w,'codebook',index=False)
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
wb=load_workbook(p)
for ws in wb.worksheets:
    ws.freeze_panes='A2'
    for c in ws[1]: c.font=Font(bold=True); c.fill=PatternFill('solid',fgColor='DDEBF7'); c.alignment=Alignment(wrap_text=True,vertical='top')
    for col in ws.columns:
        L=max(len(str(c.value or '')) for c in col[:60]); ws.column_dimensions[col[0].column_letter].width=min(max(10,L*0.9),60)
    ws.auto_filter.ref=ws.dimensions
wb.save(p); print('saved',p, len(X), len(V), len(dup))
