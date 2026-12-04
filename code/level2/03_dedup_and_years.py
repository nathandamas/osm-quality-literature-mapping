"""Usage: python 03_dedup_and_years.py <step1_dir> <final_dir> <level1_screening.csv> <zotero_metadata.csv>
v3 of the Level 2 table: (1) drop 3 residual duplicates detected by matching to the Zotero
export (same record loaded twice in Gemini Notebook (formerly NotebookLM)), (2) take publication years from Zotero for
studies that match a Level 1 record, (3) record the link to the Level 1 key and screening priority."""
import pandas as pd, sys
src, dst, l1_csv, zot_csv = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
d = pd.read_pickle(src + '/l2_clean.pkl').reset_index(drop=True)
m = pd.read_pickle(src + '/l2_zotero_match.pkl')
s = pd.read_csv(l1_csv).set_index('key')
z = pd.read_csv(zot_csv).set_index('Key')
m = m.set_index('l2')
link = m[m.score >= 0.84].z_key.to_dict()
link[103] = '2D9TGI4M'   # German title in brackets in Zotero; checked by hand
d['zotero_key'] = d.index.map(link)
# duplicates: keep the row with more filled fields; tie -> lower source_id
d['_ord'] = list(zip(-d.n_filled, d.source_id.astype(int)))
keep = d[d.zotero_key.notna()].sort_values('_ord').drop_duplicates('zotero_key').index
dropped = d[d.zotero_key.notna() & ~d.index.isin(keep)]
d = d[d.zotero_key.isna() | d.index.isin(keep)].drop(columns='_ord')
yz = d.zotero_key.map(z['Publication Year'])
d['year_notebooklm'] = d.year
d['year_changed'] = yz.notna() & (yz != d.year)
d.loc[yz.notna(), 'year'] = yz[yz.notna()].astype(int)
# Zotero year wrong for Al-Bakri (GZML27XH): 2023 is the DOI registration date; Crossref 'issued' = 2015, J. Eng. 21(4)
d.loc[d.zotero_key=='GZML27XH','year'] = 2015
d['year_changed'] = d.year != d.year_notebooklm
def period(y):
    return '2008–2010' if y <= 2010 else '2011–2015' if y <= 2015 else '2016–2020' if y <= 2020 else '2021–2026'
d['period'] = d.year.map(period)
d['level1_priority'] = d.zotero_key.map(s['level2_priority']).fillna('not in Level 1 export')
d.to_pickle(dst + '/l2_clean.pkl')
dropped[['title','source_id','type','zotero_key']].to_csv(dst + '/l2_v3_duplicates_removed.csv', index=False)
print('rows', len(d), '| dropped', len(dropped), '| years changed', int(d.year_changed.sum()))
print(d.level1_priority.value_counts().to_string())
