import sys, re, unicodedata, json
import pandas as pd, numpy as np
src, outdir = sys.argv[1], sys.argv[2]
df = pd.read_excel(src, sheet_name='Table 1')
refs = pd.read_excel(src, sheet_name='Referências de fontes')
df.columns = ['title','date','authors','affiliation','type','intrinsic_params','method','iso','area','finding','source_id']
def norm(s):
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
df['title_key'] = df.title.map(norm)
df['year'] = df.date.astype(str).str.extract(r'((?:19|20)\d\d)')[0].astype(int)
df['n_filled'] = df.notna().sum(axis=1) - df.astype(str).apply(lambda c: c.str.contains('Not in source',case=False)).sum(axis=1)
# dedupe: keep the most complete row per title
df = df.sort_values(['title_key','n_filled'], ascending=[True,False])
dups = df[df.title_key.duplicated(keep=False)][['title','year','source_id','type']]
dfu = df.drop_duplicates('title_key', keep='first').copy()
print('rows',len(df),'-> unique titles',len(dfu),'| duplicate rows removed',len(df)-len(dfu))
dfu['type'] = dfu['type'].fillna('Unclassified').str.strip()
print(dfu.type.value_counts().to_string())
# periods (provisional, data-agnostic 4 bins aligned with notebook)
def period(y):
    return '2008–2010' if y<=2010 else '2011–2015' if y<=2015 else '2016–2020' if y<=2020 else '2021–2026'
dfu['period'] = dfu.year.map(period)
# ---------- ISO 19157 dimensions (from 'iso' column, LLM-extracted) ----------
ISO = {
 'Completeness': r'complete|omission|commission|coverage',
 'Positional accuracy': r'positional|geometric accura|spatial accura|position accura|relative precision|absolute accura',
 'Thematic / attribute accuracy': r'thematic|attribute|classification|semantic',
 'Logical consistency': r'logical|topolog|consisten',
 'Temporal quality': r'temporal|up.to.date|currency|timeliness|recency',
 'Usability / fitness for purpose': r'usabil|fitness|purpose',
 'Lineage': r'lineage|provenance',
}
for k,p in ISO.items():
    dfu['iso_'+k] = dfu.iso.astype(str).str.contains(p, case=False, regex=True) & ~dfu.iso.astype(str).str.contains('^Not in source$|^None$',case=False)
# ---------- Intrinsic parameter families (from 'intrinsic_params', LLM-extracted) ----------
FAM = {
 'Contributor / user profile': r'contributor|user|mapper|expertise|experien|reputation|trust|editor software|josm|mapping days|active days',
 'Edit & version history': r'version|edit|revision|changeset|rollback|revert|modif|history|lineage|creation',
 'Temporal currency': r'last edit|\bage\b|feature age|object age|recency|up.to.date|timestamp|update frequency|frequency of update|freshness|date of (creation|last)|currency|decay',
 'Feature density & growth': r'density|count of|number of (features|nodes|ways|buildings|objects|pois)|cumulative|growth|saturation|logistic|length|feature count|amount',
 'Tags & semantics': r'tag|attribute|key|semantic|name|toponym|label',
 'Geometry & morphology': r'geometr|shape|vertex|vertices|node distance|compact|sinuos|polygon area|area.to.perimeter|perimeter|angle|morpholog|footprint',
 'Topology & logical rules': r'topolog|connect|overlap|intersect|consisten|rule',
}
ip = dfu.intrinsic_params.fillna('').astype(str)
valid_ip = ~ip.str.fullmatch(r'(?i)\s*(|nan|none|not in source\.?|n/?a)\s*')
dfu['has_intrinsic_params'] = valid_ip
for k,p in FAM.items():
    dfu['fam_'+k] = valid_ip & ip.str.contains(p.replace('(','(?:'), case=False, regex=True)
# ---------- Study area -> countries ----------
import pycountry
names = {}
for c in pycountry.countries:
    disp = getattr(c,'common_name',None) or c.name
    for n in {c.name, getattr(c,'official_name',c.name), getattr(c,'common_name',c.name)}:
        names[n.lower()] = (disp, c.alpha_3)
manual = {
 'usa':('United States','USA'),'united states':('United States','USA'),'u.s.':('United States','USA'),'alaska':('United States','USA'),
 'uk':('United Kingdom','GBR'),'united kingdom':('United Kingdom','GBR'),'england':('United Kingdom','GBR'),'london':('United Kingdom','GBR'),'scotland':('United Kingdom','GBR'),'southampton':('United Kingdom','GBR'),
 'iran':('Iran','IRN'),'tehran':('Iran','IRN'),'russia':('Russia','RUS'),'south korea':('South Korea','KOR'),'korea':('South Korea','KOR'),
 'tanzania':('Tanzania','TZA'),'dar es salaam':('Tanzania','TZA'),'czech republic':('Czechia','CZE'),'czechia':('Czechia','CZE'),'brno':('Czechia','CZE'),
 'turkey':('Türkiye','TUR'),'vietnam':('Viet Nam','VNM'),'taiwan':('Taiwan','TWN'),'taipei':('Taiwan','TWN'),'greenland':('Greenland','GRL'),
 'brazil':('Brazil','BRA'),'brasil':('Brazil','BRA'),'curitiba':('Brazil','BRA'),'salvador (ba':('Brazil','BRA'),'brumadinho':('Brazil','BRA'),
 'germany':('Germany','DEU'),'heidelberg':('Germany','DEU'),'berlin':('Germany','DEU'),'munich':('Germany','DEU'),'karlsruhe':('Germany','DEU'),'baden':('Germany','DEU'),
 'china':('China','CHN'),'beijing':('China','CHN'),'wuhan':('China','CHN'),'hubei':('China','CHN'),'shanghai':('China','CHN'),
 'paris':('France','FRA'),'athens':('Greece','GRC'),'vienna':('Austria','AUT'),'utrecht':('Netherlands','NLD'),'zurich':('Switzerland','CHE'),
 'jakarta':('Indonesia','IDN'),'dhaka':('Bangladesh','BGD'),'karachi':('Pakistan','PAK'),'baghdad':('Iraq','IRQ'),'nairobi':('Kenya','KEN'),
 'kathmandu':('Nepal','NPL'),'accra':('Ghana','GHA'),'madrid':('Spain','ESP'),'milan':('Italy','ITA'),'lombardy':('Italy','ITA'),'trentino':('Italy','ITA'),
 'great britain':('United Kingdom','GBR'),'birmingham':('United Kingdom','GBR'),'drc':('DR Congo','COD'),'democratic republic of the congo':('DR Congo','COD'),
 'seattle':('United States','USA'),'new york':('United States','USA'),'boston':('United States','USA'),'los angeles':('United States','USA'),'houston':('United States','USA'),'dallas':('United States','USA'),'chicago':('United States','USA'),'albuquerque':('United States','USA'),'gainesville':('United States','USA'),'washington d.c':('United States','USA'),'goleta':('United States','USA'),
 'toronto':('Canada','CAN'),'vancouver':('Canada','CAN'),'buenos aires':('Argentina','ARG'),'cairo':('Egypt','EGY'),'istanbul':('Türkiye','TUR'),'johannesburg':('South Africa','ZAF'),'moscow':('Russia','RUS'),'osaka':('Japan','JPN'),'kyoto':('Japan','JPN'),'seoul':('South Korea','KOR'),
 'sydney':('Australia','AUS'),'melbourne':('Australia','AUS'),'cairns':('Australia','AUS'),'frankfurt':('Germany','DEU'),'hamburg':('Germany','DEU'),'hanover':('Germany','DEU'),'dresden':('Germany','DEU'),'rotterdam':('Netherlands','NLD'),'beirut':('Lebanon','LBN'),
 'sao paulo':('Brazil','BRA'),'são paulo':('Brazil','BRA'),'rio de janeiro':('Brazil','BRA'),'qingdao':('China','CHN'),'salzburg':('Austria','AUT'),'linz':('Austria','AUT'),'budapest':('Hungary','HUN'),'stockholm':('Sweden','SWE'),'rome':('Italy','ITA'),'bucharest':('Romania','ROU'),
 'lagos':('Nigeria','NGA'),'ouagadougou':('Burkina Faso','BFA'),'girona':('Spain','ESP'),'praha':('Czechia','CZE'),'prague':('Czechia','CZE'),
 'tokyo':('Japan','JPN'),'hyogo':('Japan','JPN'),'ibadan':('Nigeria','NGA'),'punjab':('India','IND'),'patiala':('India','IND'),
}
lookup = {**{k:v for k,v in names.items() if len(k)>3}, **manual}
pat = re.compile(r'(?<![a-z])(' + '|'.join(sorted(map(re.escape,lookup),key=len,reverse=True)) + r')(?![a-z])')
EU = ['European Union','EU28']
def countries(a):
    a0 = str(a)
    if re.search(r'not in source|^nan$|simulat|synthetic|abstract', a0, re.I): return [], 'Not reported / not applicable'
    found = sorted({lookup[m][1] for m in pat.findall(a0.lower())})
    glob = bool(re.search(r'\bglobal\b|worldwide|\bworld\b|countries|continents|200\+|168', a0, re.I))
    if glob:
        return found, 'Global'
    if not found:
        if re.search(r'europ', a0, re.I): return [], 'Regional (Europe)'
        return [], 'Unresolved'
    return found, ('Single country' if len(found)==1 else 'Multi-country')
res = dfu.area.map(countries)
dfu['countries_iso3'] = res.map(lambda r: ';'.join(r[0]))
dfu['area_scope'] = res.map(lambda r: r[1])
print('\nScope:\n', dfu.area_scope.value_counts().to_string())
print('\nUnresolved areas (for manual mapping):')
for a in dfu.loc[dfu.area_scope=='Unresolved','area'].astype(str).str[:90].tolist(): print('  -',a)
# country counts
cc = dfu.countries_iso3.str.split(';').explode()
cc = cc[cc!=''].value_counts()
dfu.loc[dfu.countries_iso3.str.contains('ATA'),'countries_iso3']=dfu.countries_iso3.str.replace('ATA','').str.strip(';')
print('\nTop countries:\n', cc.head(25).to_string())
dfu.to_pickle(outdir+'/l2_clean.pkl')
dups.to_csv(outdir+'/l2_duplicates_removed.csv', index=False)
