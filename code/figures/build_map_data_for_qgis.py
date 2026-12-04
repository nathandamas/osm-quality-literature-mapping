import sys, warnings; warnings.filterwarnings('ignore')
import pandas as pd, geopandas as gpd, numpy as np
from shapely.geometry import Polygon, Point
out=sys.argv[1]; dst=sys.argv[2]
d=pd.read_pickle(out+'/l2_clean.pkl')
cc=d.countries_iso3.str.split(';').explode(); cc=cc[cc!=''].value_counts()
w=gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
w=w[w.name!='Antarctica'][['name','iso_a3','continent','geometry']].copy()
w['n_studies']=w.iso_a3.map(cc).fillna(0).astype(int)
def cls(n):
    return '0' if n==0 else '1' if n==1 else '2–3' if n<=3 else '4–7' if n<=7 else '8–15' if n<=15 else '≥ 16'
order={'0':0,'1':1,'2–3':2,'4–7':3,'8–15':4,'≥ 16':5}
w['class']=w.n_studies.map(cls); w['class_order']=w['class'].map(order)
w=w.to_crs(4326)
pts=pd.DataFrame([('Singapore','SGP',103.82,1.35),('Hong Kong','HKG',114.17,22.32),('Dominica','DMA',-61.37,15.41)],columns=['name','iso_a3','lon','lat'])
pts['n_studies']=pts.iso_a3.map(cc).fillna(0).astype(int); pts=pts[pts.n_studies>0]
pts['class']=pts.n_studies.map(cls); pts['class_order']=pts['class'].map(order)
pts=gpd.GeoDataFrame(pts,geometry=[Point(x,y) for x,y in zip(pts.lon,pts.lat)],crs=4326).drop(columns=['lon','lat'])
lon=np.r_[np.full(181,-180),np.linspace(-180,180,721),np.full(181,180),np.linspace(180,-180,721)]
lat=np.r_[np.linspace(-90,90,181),np.full(721,90),np.linspace(90,-90,181),np.full(721,-90)]
sphere=gpd.GeoDataFrame({'name':['world outline']},geometry=[Polygon(zip(lon,lat))],crs=4326)
def fix(g):
    for c in g.columns:
        if c!='geometry' and str(g[c].dtype) not in ('int64','float64','int32'): g[c]=g[c].astype(object)
    return g
w,pts,sphere=fix(w),fix(pts),fix(sphere)
gp=dst+'/mapa_fig2.gpkg'
w.to_file(gp,layer='paises_estudos',driver='GPKG')
pts.to_file(gp,layer='paises_pequenos',driver='GPKG')
sphere.to_file(gp,layer='contorno_mundo',driver='GPKG')
# tables
tab=cc.rename_axis('iso_a3').reset_index(name='n_studies')
names=dict(zip(w.iso_a3,w.name)); names.update({'SGP':'Singapore','HKG':'Hong Kong','DMA':'Dominica'})
tab['name']=tab.iso_a3.map(names)
tab.to_csv(dst+'/contagem_por_pais.csv',index=False)
st=d[['source_id','year','title','authors','type','area','area_scope','countries_iso3']].sort_values(['year','title'])
st.to_csv(dst+'/estudos_area.csv',index=False)
print('countries mapped',int((w.n_studies>0).sum()),'points',len(pts),'distinct',len(tab))
print('global w/o focus',int(((d.area_scope=='Global')&(d.countries_iso3=='')).sum()),'other',int(d.area_scope.isin(['Not reported / not applicable','Regional (Europe)','Unresolved']).sum()))
missing=set(tab.iso_a3)-set(w.iso_a3)-set(pts.iso_a3); print('codes without geometry:',missing)
