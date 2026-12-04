import sys, warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import geopandas as gpd
out = sys.argv[1]
d = pd.read_pickle(out+'/l2_clean.pkl')
plt.rcParams.update({'font.family':'Liberation Sans','font.size':8,'axes.edgecolor':'#9c9c9c','axes.linewidth':0.6,
    'xtick.color':'#666666','ytick.color':'#666666','axes.labelcolor':'#333333','pdf.fonttype':42,'svg.fonttype':'none'})
TXT, TXT2, GRID = '#191919', '#666666', '#e6e6e6'
CM = 1/2.54; W = 17*CM; WC = 8.2*CM  # ICA: full width 170 mm, column 82 mm
TYPES = [('Extrinsic','#257de0'),('Hybrid','#008a17'),('Intrinsic','#f2a600'),('Unclassified','#9e9e9e')]
def save(fig, name):
    fig.savefig(f'{out}/{name}.png', dpi=300, bbox_inches='tight', facecolor='white')
    fig.savefig(f'{out}/{name}.pdf', bbox_inches='tight', facecolor='white')
    plt.close(fig)

# ---------------- Fig 1: studies per year by approach ----------------
years = list(range(2008, 2027))
ct = pd.crosstab(d.year, d.type).reindex(years, fill_value=0)
fig, ax = plt.subplots(figsize=(WC, 6.0*CM))
bottom = np.zeros(len(years))
for t, c in TYPES:
    v = ct.get(t, pd.Series(0, index=years)).values
    ax.bar(years, v, bottom=bottom, color=c, width=0.75, edgecolor='white', linewidth=0.5, label=f'{t} (n = {int(v.sum())})', zorder=3)
    bottom += v
for x, tot in zip(years, bottom):
    ax.text(x, tot+0.3, f'{int(tot)}', ha='center', va='bottom', fontsize=5.5, color=TXT2)
ax.set_xticks(years); ax.set_xticklabels([str(y) if y!=2026 else '2026*' for y in years], rotation=90, fontsize=6)
ax.set_ylabel('Studies (n)'); ax.set_ylim(0, bottom.max()*1.15)
ax.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0); ax.set_axisbelow(True)
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.legend(frameon=False, ncol=2, loc='upper left', bbox_to_anchor=(0,1.22), fontsize=6.5, handlelength=1, columnspacing=1.0)
ax.text(1.0, -0.27, '* Partial year (corpus closed in 2026).', transform=ax.transAxes, ha='right', fontsize=5.5, color=TXT2)
ax.set_ylabel('Studies (n)', fontsize=7); ax.tick_params(axis='y', labelsize=6.5)
save(fig, 'fig1_studies_per_year_by_approach')

# ---------------- Fig 2: world map (Equal Earth) ----------------
w = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
w = w[w.name!='Antarctica']
cc = d.countries_iso3.str.split(';').explode(); cc = cc[cc!=''].value_counts()
w['n'] = w.iso_a3.map(cc).fillna(0).astype(int)
bins = [(1,1,'1'),(2,3,'2–3'),(4,7,'4–7'),(8,15,'8–15'),(16,999,'≥ 16')]
ramp = ['#cce3fd','#84b9f3','#338ced','#1b64be','#0e3d7e']
def cls(n):
    for (lo,hi,_),c in zip(bins,ramp):
        if lo<=n<=hi: return c
    return '#ececec'
w['col'] = w.n.map(cls)
ww = w.to_crs('EPSG:8857')
fig, ax = plt.subplots(figsize=(W, 8.2*CM))
from shapely.geometry import Polygon
import pyproj
# outline of the projected world (sphere)
lon = np.r_[np.full(181,-180), np.linspace(-180,180,361), np.full(181,180), np.linspace(180,-180,361)]
lat = np.r_[np.linspace(-90,90,181), np.full(361,90), np.linspace(90,-90,181), np.full(361,-90)]
sphere = gpd.GeoSeries([Polygon(zip(lon,lat))], crs='EPSG:4326').to_crs('EPSG:8857')
sphere.plot(ax=ax, facecolor='#fafafa', edgecolor='#bdbdbd', linewidth=0.5, zorder=0)
ww.plot(ax=ax, color=ww.col, edgecolor='white', linewidth=0.25, zorder=1)
# small countries missing at 1:110m: draw as points
pts = {'SGP':(103.82,1.35),'HKG':(114.17,22.32),'DMA':(-61.37,15.41)}
tr = pyproj.Transformer.from_crs('EPSG:4326','EPSG:8857',always_xy=True)
for iso,(lo,la) in pts.items():
    n = int(cc.get(iso,0))
    if n:
        x,y = tr.transform(lo,la); ax.plot(x,y,'o',ms=3.2,color=cls(n),mec='#191919',mew=0.4,zorder=3)
ax.set_axis_off()
handles = [Patch(facecolor=c, edgecolor='#bdbdbd', linewidth=0.3, label=l) for (_,_,l),c in zip(bins,ramp)] + [Patch(facecolor='#ececec', edgecolor='#bdbdbd', linewidth=0.3, label='0')]
leg = ax.legend(handles=handles, title='Studies naming the country', loc='lower left', bbox_to_anchor=(0.0,0.02), frameon=False, fontsize=6.5, title_fontsize=7, ncol=1, handlelength=1.2)
leg._legend_box.align = 'left'
n_glob = int(((d.area_scope=='Global') & (d.countries_iso3=='')).sum()); n_other = int(d.area_scope.isin(['Not reported / not applicable','Regional (Europe)','Unresolved']).sum())
ax.text(0.5, -0.04, f'Not mapped: {n_glob} global-scale studies without a named focus country and {n_other} regional, unreported or not-applicable studies. Points mark countries too small at 1:110m.\nProjection: Equal Earth (EPSG:8857). Boundaries: Natural Earth 1:110m (public domain). n = {len(d)} unique studies (Level 2).',
        transform=ax.transAxes, ha='center', va='top', fontsize=5.8, color=TXT2)
save(fig, 'fig2_world_map_study_countries')

# ---------------- Fig 3: heatmap intrinsic families x ISO dimensions ----------------
fam = [c for c in d.columns if c.startswith('fam_')]
iso = ['iso_Completeness','iso_Positional accuracy','iso_Thematic / attribute accuracy','iso_Logical consistency','iso_Temporal quality','iso_Usability / fitness for purpose','iso_Lineage']
s = d[d.has_intrinsic_params]
M = pd.DataFrame({i[4:]: [int((s[f] & s[i]).sum()) for f in fam] for i in iso}, index=[f[4:] for f in fam])
M['__tot'] = [int(s[f].sum()) for f in fam]; M = M.sort_values('__tot', ascending=False)
rowtot = M.pop('__tot')
coltot = [int(s[i].sum()) for i in iso]
fig, ax = plt.subplots(figsize=(W, 8.3*CM))
from matplotlib.colors import LinearSegmentedColormap
cmap = LinearSegmentedColormap.from_list('b', ['#f2f2fd','#b9b7ed','#928ddc','#6f63c7','#5142a3','#352972'])
vmax = M.values.max()
im = ax.imshow(M.values, cmap=cmap, vmin=0, vmax=vmax, aspect='auto')
for (r,c),v in np.ndenumerate(M.values):
    ax.text(c, r, str(v), ha='center', va='center', fontsize=7, color='white' if v>vmax*0.55 else TXT)
ax.set_xticks(range(len(iso))); SHORT={'Completeness':'Completeness','Positional accuracy':'Positional\naccuracy','Thematic / attribute accuracy':'Thematic\nquality','Logical consistency':'Logical\nconsistency','Temporal quality':'Temporal\nquality','Usability / fitness for purpose':'Usability*','Lineage':'Lineage*'}
ax.set_xticklabels([f'{SHORT[i[4:]]}\n(n = {t})' for i,t in zip(iso,coltot)], fontsize=6.5)
ax.set_yticks(range(len(M))); ax.set_yticklabels([f'{r}  (n = {t})' for r,t in zip(M.index,rowtot)], fontsize=7)
ax.tick_params(length=0); ax.xaxis.tick_top()
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_xticks(np.arange(-.5,len(iso),1), minor=True); ax.set_yticks(np.arange(-.5,len(M),1), minor=True)
ax.grid(which='minor', color='white', linewidth=1.5); ax.tick_params(which='minor', length=0)
ax.text(0, -0.06, f'Cells: studies using an intrinsic parameter family (rows) to assess an ISO 19157-1 quality element (columns); *not a quality element in ISO 19157-1:2023. n = {len(s)} studies reporting intrinsic parameters; a study can fall in several cells.',
        transform=ax.transAxes, fontsize=5.8, color=TXT2, va='top', wrap=True)
save(fig, 'fig3_heatmap_families_iso')

# ---------------- Fig 4: share of studies per family by period ----------------
per = ['2011–2015','2016–2020','2021–2026']
pc = ['#84b9f3','#257de0','#0e3d7e']
sh = pd.DataFrame({p: [100*s.loc[s.period==p, f].mean() for f in fam] for p in per}, index=[f[4:] for f in fam])
nper = {p:int((s.period==p).sum()) for p in per}
sh = sh.loc[M.index[::-1]]
fig, ax = plt.subplots(figsize=(WC, 6.4*CM))
for i,(fname,row) in enumerate(sh.iterrows()):
    ax.plot([row.min(),row.max()],[i,i], color='#cfcfcf', lw=1.2, zorder=1)
    for p,c,mk in zip(per,pc,['o','s','D']):
        ax.plot(row[p], i, mk, ms=5, color=c, mec='white', mew=0.8, zorder=3)
ax.set_yticks(range(len(sh))); ax.set_yticklabels(sh.index, fontsize=6.5)
ax.set_xlabel('Share of studies with intrinsic parameters (%)', fontsize=6.5); ax.tick_params(axis='x', labelsize=6.5); ax.set_xlim(0, max(60, sh.values.max()*1.1))
ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
for sp in ['top','right','left']: ax.spines[sp].set_visible(False)
ax.tick_params(axis='y', length=0)
ax.legend(handles=[Line2D([],[],marker=m,ls='',color=c,mec='white',ms=5,label=f'{p} (n = {nper[p]})') for p,c,m in zip(per,pc,['o','s','D'])],
          frameon=False, ncol=2, loc='upper left', bbox_to_anchor=(-0.55,1.2), fontsize=6, columnspacing=0.8, handletextpad=0.2)
save(fig, 'fig4_families_by_period')
print(M.assign(total=rowtot).to_string()); print('col totals', dict(zip([i[4:] for i in iso],coltot)))
print(sh.round(1).to_string()); print(nper, 'pre-2011 with params:', int((s.period=='2008–2010').sum()))
