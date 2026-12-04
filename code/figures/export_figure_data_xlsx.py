"""Export the data behind Figures 1, 3 and 4 to an Excel workbook with native, editable charts.

Usage: python export_figure_data_xlsx.py <final_dir> <output.xlsx> [png_dir]
  final_dir : folder with l2_clean.pkl (written by code/level2/03_dedup_and_years.py)
  png_dir   : optional folder with the published PNGs; if given, each sheet also shows the published figure.

Counts are written as values; totals and percentages are Excel formulas.
Figure 3 is a dot plot in the paper; Excel has no equivalent chart, so the workbook draws the same
numbers as clustered horizontal bars. Figure 4 is drawn as a table with a colour scale.
"""
import os, sys
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.image import Image as XLImage
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

final_dir, out = sys.argv[1], sys.argv[2]
png_dir = sys.argv[3] if len(sys.argv) > 3 else None
d = pd.read_pickle(os.path.join(final_dir, 'l2_clean.pkl'))

FONT = 'Arial'
F = Font(name=FONT, size=10); FB = Font(name=FONT, size=10, bold=True)
FT = Font(name=FONT, size=12, bold=True); FN = Font(name=FONT, size=9, italic=True, color='666666')
HEAD = PatternFill('solid', fgColor='F2F2F2')
TYPES = [('Extrinsic', '257DE0'), ('Hybrid', '008A17'), ('Intrinsic', 'F2A600'), ('Unclassified', '9E9E9E')]
PER = ['2011–2015', '2016–2020', '2021–2026']; PERC = ['9894E0', '6457BA', '352972']

# Same rules as code/figures/fig3_parameter_lifecycle.py
P = {'Tags and attribute consistency': r'tag (?:count|richness|completeness|consistenc)|number of tags|tag',
     'Number of versions / edits': r'number of (?:versions|edits|revisions)|version count|version number|edit count',
     'Feature age / last edit / currency': r'last edit|\bage\b|recency|up.to.date|timestamp|currency|freshness',
     'Contributor experience': r'experien|mapping days|active days|expertise|seniority',
     'Semantic similarity / ontology': r'semantic similar|ontolog|embedding|word2vec|semantic',
     'Geometry and shape': r'compact|sinuos|shape|vertex|vertices|angle|perimeter',
     'Number of contributors (Linus)': r'number of (?:contributors|users|mappers|editors)|contributor count|unique (?:users|contributors)|linus',
     'Trust and reputation': r'trust|reputation|pagerank|ewpr',
     'Rollbacks and vandalism': r'rollback|revert|vandal|deletion',
     'Saturation / logistic curves': r'saturat|logistic|sigmoid|growth curve|cumulative'}
M = {'Machine learning': r'random forest|svm|support vector|xgboost|catboost|gradient boost|machine learning|classifier|k-means|clustering',
     'Deep learning': r'deep learning|cnn|convolutional|u-net|unet|neural network|gan\b',
     'Spatial regression': r'gwr|geographically weighted|spatial regression|spatial lag|spatial error',
     'Large language models': r'large language|llm|gpt|generative ai|transformer'}


def style_header(ws, row, c0, c1):
    for c in range(c0, c1 + 1):
        cell = ws.cell(row=row, column=c); cell.font = FB; cell.fill = HEAD
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)


def tidy_chart(ch):
    ch.roundedCorners = False
    if ch.legend is not None: ch.legend.overlay = False
    if ch.title is not None: ch.title.overlay = False
    ch.x_axis.delete = False; ch.y_axis.delete = False
    for ax in (ch.x_axis, ch.y_axis):
        if ax.title is not None: ax.title.overlay = False


def add_png(ws, name, anchor, width_px):
    if not png_dir: return
    p = os.path.join(png_dir, name)
    if os.path.exists(p):
        img = XLImage(p); r = width_px / img.width; img.width = width_px; img.height = int(img.height * r)
        ws.add_image(img, anchor)


wb = Workbook()

# ---------------- README ----------------
ws = wb.active; ws.title = 'README'
lines = [
    ('Data behind Figures 1, 3 and 4', FT),
    ('Paper: Antonio, N.D. and Camboim, S.P. What collaborative mapping can teach about the quality of geospatial big data in the era of artificial intelligence. ICC 2027 (submitted).', F),
    (f'Source: the {len(d)} coded studies in data/level2/coded_studies.csv, computed with code/figures/export_figure_data_xlsx.py (same rules as the figure scripts).', F),
    ('Counts are values; totals and percentages are formulas.', F),
    ('', F),
    ('Fig1: studies per year by assessment approach (stacked columns).', F),
    ('Fig3a: intrinsic indicators, % of studies reporting intrinsic indicators in each period.', F),
    ('Fig3b: analytical methods, % of all studies in each period.', F),
    ('  Figure 3 is a dot plot in the paper; Excel has no equivalent chart, so the same numbers are drawn as horizontal bars.', F),
    ('Fig4: studies using each intrinsic indicator family (rows) to assess each ISO 19157-1 quality element (columns), drawn as a colour-scaled table.', F),
    ('  Row and column n count distinct studies, so they are not sums of the cells (a study can fall in several cells).', F),
    ('  * Usability and lineage are not quality elements in ISO 19157-1:2023.', F),
    ('', F),
    ('Colours: approaches blue #257DE0 (extrinsic), green #008A17 (hybrid), amber #F2A600 (intrinsic), grey #9E9E9E (unclassified);', F),
    ('periods and magnitudes on a single-hue violet scale (#9894E0, #6457BA, #352972; heat map #F2F2FD to #352972).', F),
]
for i, (t, f) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f
ws.column_dimensions['A'].width = 150

# ---------------- Fig1 ----------------
ws = wb.create_sheet('Fig1')
years = list(range(2008, 2027))
ct = pd.crosstab(d.year, d.type).reindex(years, fill_value=0)
ws['A1'] = 'Figure 1. Studies per year by assessment approach'; ws['A1'].font = FT
hdr = ['Year'] + [t for t, _ in TYPES] + ['Total']
for j, h in enumerate(hdr, 1): ws.cell(row=3, column=j, value=h)
style_header(ws, 3, 1, len(hdr))
for i, y in enumerate(years):
    r = 4 + i
    ws.cell(row=r, column=1, value=str(y) if y != 2026 else '2026*').font = F
    for j, (t, _) in enumerate(TYPES, 2):
        ws.cell(row=r, column=j, value=int(ct.get(t, pd.Series(0, index=years)).loc[y])).font = F
    ws.cell(row=r, column=6, value=f'=SUM(B{r}:E{r})').font = F
last = 3 + len(years); tr = last + 1
ws.cell(row=tr, column=1, value='Total').font = FB
for j in range(2, 7):
    col = get_column_letter(j); c = ws.cell(row=tr, column=j, value=f'=SUM({col}4:{col}{last})'); c.font = FB
ws.cell(row=tr + 1, column=1, value='* Partial year (corpus closed in 2026).').font = FN
for col, w in zip('ABCDEF', [9, 11, 11, 11, 13, 9]): ws.column_dimensions[col].width = w
ch = BarChart(); ch.type = 'col'; ch.grouping = 'stacked'; ch.overlap = 100; ch.gapWidth = 40
ch.title = 'Studies per year by assessment approach'; ch.y_axis.title = 'Studies (n)'
data = Reference(ws, min_col=2, max_col=5, min_row=3, max_row=last)
ch.add_data(data, titles_from_data=True); ch.set_categories(Reference(ws, min_col=1, min_row=4, max_row=last))
for s, (_, colr) in zip(ch.series, TYPES):
    s.graphicalProperties = GraphicalProperties(solidFill=colr); s.graphicalProperties.line.solidFill = 'FFFFFF'
ch.legend.position = 't'; ch.height = 9; ch.width = 22; tidy_chart(ch)
ws.add_chart(ch, 'H3')
ws.cell(row=22, column=8, value='Published figure:').font = FN
add_png(ws, 'fig1_studies_per_year_by_approach_fullwidth.png', 'H23', 820)


# ---------------- Fig3a / Fig3b ----------------
def lifecycle_sheet(name, title, base, column, rules, denom_label, panel_title):
    ws = wb.create_sheet(name)
    ws['A1'] = title; ws['A1'].font = FT
    n = {p: int((base.period == p).sum()) for p in PER}
    cnt = pd.DataFrame({p: [int(base.loc[base.period == p, column].fillna('').astype(str).str.contains(rx, case=False, regex=True).sum()) for rx in rules.values()] for p in PER}, index=list(rules))
    order = (cnt['2021–2026'] / n['2021–2026']).sort_values().index[::-1]  # same sort as the figure script (ties included), largest recent share first
    cnt = cnt.loc[order]
    ws.cell(row=3, column=1, value='Number of studies (counts)').font = FB
    for j, h in enumerate(['Item'] + PER, 1): ws.cell(row=4, column=j, value=h)
    style_header(ws, 4, 1, 4)
    for i, (item, row) in enumerate(cnt.iterrows()):
        ws.cell(row=5 + i, column=1, value=item).font = F
        for j, p in enumerate(PER, 2): ws.cell(row=5 + i, column=j, value=int(row[p])).font = F
    nr = 5 + len(cnt)
    ws.cell(row=nr, column=1, value=denom_label).font = FB
    for j, p in enumerate(PER, 2): c = ws.cell(row=nr, column=j, value=n[p]); c.font = FB
    p0 = nr + 2
    ws.cell(row=p0, column=1, value='Share of studies (%)').font = FB
    for j, h in enumerate(['Item'] + PER, 1): ws.cell(row=p0 + 1, column=j, value=h)
    style_header(ws, p0 + 1, 1, 4)
    for i in range(len(cnt)):
        r = p0 + 2 + i
        ws.cell(row=r, column=1, value=f'=A{5 + i}').font = F
        for j in range(2, 5):
            col = get_column_letter(j)
            c = ws.cell(row=r, column=j, value=f'=IF({col}${nr}=0,0,{col}{5 + i}/{col}${nr})'); c.number_format = '0.0%'; c.font = F
    plast = p0 + 1 + len(cnt)
    ws.column_dimensions['A'].width = 36
    for col in 'BCD': ws.column_dimensions[col].width = 12
    ch = BarChart(); ch.type = 'bar'; ch.grouping = 'clustered'; ch.gapWidth = 60
    ch.title = panel_title; ch.x_axis.title = None; ch.y_axis.title = 'Share of studies'; ch.y_axis.number_format = '0%'
    ch.add_data(Reference(ws, min_col=2, max_col=4, min_row=p0 + 1, max_row=plast), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=p0 + 2, max_row=plast))
    ch.x_axis.scaling.orientation = 'maxMin'  # first row on top, as in the figure
    ch.y_axis.crosses = 'max'  # keeps the percentage axis at the bottom once the categories are reversed
    for s, colr in zip(ch.series, PERC): s.graphicalProperties = GraphicalProperties(solidFill=colr)
    ch.legend.position = 'b'; ch.height = 10; ch.width = 18; tidy_chart(ch)
    ws.add_chart(ch, 'F3')
    return ws


s = d[d.has_intrinsic_params]
ws3a = lifecycle_sheet('Fig3a', 'Figure 3a. Intrinsic indicators by period', s, 'intrinsic_params', P,
                       'Studies reporting intrinsic indicators (n)', '(a) Intrinsic indicators, % of studies reporting them')
ws3b = lifecycle_sheet('Fig3b', 'Figure 3b. Analytical methods by period', d, 'method', M,
                       'All studies (n)', '(b) Analytical methods, % of all studies')
ws3a.cell(row=26, column=6, value='Published figure (panels a and b):').font = FN
add_png(ws3a, 'fig3_parameter_lifecycle.png', 'F27', 820)

# ---------------- Fig4 ----------------
ws = wb.create_sheet('Fig4')
ws['A1'] = 'Figure 4. Intrinsic indicator families by ISO 19157-1 quality element (studies)'; ws['A1'].font = FT
fam = [c for c in d.columns if c.startswith('fam_')]
iso = ['iso_Completeness', 'iso_Positional accuracy', 'iso_Thematic / attribute accuracy', 'iso_Logical consistency',
       'iso_Temporal quality', 'iso_Usability / fitness for purpose', 'iso_Lineage']
SHORT = {'Completeness': 'Completeness', 'Positional accuracy': 'Positional accuracy', 'Thematic / attribute accuracy': 'Thematic quality',
         'Logical consistency': 'Logical consistency', 'Temporal quality': 'Temporal quality',
         'Usability / fitness for purpose': 'Usability*', 'Lineage': 'Lineage*'}
Mx = pd.DataFrame({i[4:]: [int((s[f] & s[i]).sum()) for f in fam] for i in iso}, index=[f[4:] for f in fam])
rowtot = pd.Series([int(s[f].sum()) for f in fam], index=Mx.index)
Mx = Mx.loc[rowtot.sort_values(ascending=False).index]; rowtot = rowtot.loc[Mx.index]
coltot = [int(s[i].sum()) for i in iso]
ws.cell(row=3, column=1, value='Indicator family')
for j, i in enumerate(iso, 2): ws.cell(row=3, column=j, value=SHORT[i[4:]])
ws.cell(row=3, column=2 + len(iso), value='Studies with the family (n)')
style_header(ws, 3, 1, 2 + len(iso))
for r, (fname, row) in enumerate(Mx.iterrows(), 4):
    ws.cell(row=r, column=1, value=fname).font = F
    for j, v in enumerate(row.values, 2):
        c = ws.cell(row=r, column=j, value=int(v)); c.font = F; c.alignment = Alignment(horizontal='center')
    ws.cell(row=r, column=2 + len(iso), value=int(rowtot[fname])).font = F
lr = 3 + len(Mx)
ws.cell(row=lr + 1, column=1, value='Studies with the element (n)').font = FB
for j, t in enumerate(coltot, 2):
    c = ws.cell(row=lr + 1, column=j, value=t); c.font = FB; c.alignment = Alignment(horizontal='center')
rng = f'B4:{get_column_letter(1 + len(iso))}{lr}'
vmax = int(Mx.values.max())  # linear scale from 0 to the largest cell, as in the figure; mid colour = figure colour map at 0.5
ws.conditional_formatting.add(rng, ColorScaleRule(start_type='num', start_value=0, start_color='F2F2FD',
                                                  mid_type='num', mid_value=vmax / 2, mid_color='8178D2',
                                                  end_type='num', end_value=vmax, end_color='352972'))
thr = round(0.55 * int(Mx.values.max()), 2)
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'B4>{thr}'], font=Font(name=FONT, color='FFFFFF')))
notes = [f'n = {len(s)} studies reporting intrinsic indicators. Row and column n count distinct studies, so they are not sums of the cells.',
         '* Not a quality element in ISO 19157-1:2023.']
for k, t in enumerate(notes): ws.cell(row=lr + 3 + k, column=1, value=t).font = FN
ws.column_dimensions['A'].width = 30
for j in range(2, 3 + len(iso)): ws.column_dimensions[get_column_letter(j)].width = 14
ws.row_dimensions[3].height = 30
ws.cell(row=lr + 6, column=1, value='Published figure:').font = FN
add_png(ws, 'fig4_heatmap_families_iso.png', f'A{lr + 7}', 820)

for w in wb.worksheets:
    w.page_setup.orientation = 'landscape'; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0
    w.sheet_properties.pageSetUpPr.fitToPage = True
wb.save(out)
print('saved', out)
