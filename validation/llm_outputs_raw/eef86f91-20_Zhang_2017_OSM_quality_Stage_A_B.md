# OSM Data Quality — Independent Validation

## Study identification and execution metadata

| Field | Value |
|---|---|
| Study number | 20 |
| Study | Zhang (2017), *Quality Assessment of the Canadian OpenStreetMap Road Networks* |
| Source PDF | `20_Zhang_2017_Canadian_OSM_road_networks_thesis.pdf` |
| Model | ChatGPT — GPT-6.2 (model family identified in this conversation) |
| Thinking effort — Stage A | Not available for verification (exact configured effort not exposed) |
| Thinking effort — Stage B | Not available for verification (exact configured effort not exposed) |
| Date | 2026-12-03 |
| Evidence scope | Attached PDF only; no web browsing |
| Page numbering | Physical PDF pages, starting at 1 |

**Reproducibility note:** The exact thinking-effort setting, model variant and token consumption for the earlier responses cannot be independently verified from this conversation. The tables below reproduce the original Stage A and Stage B responses without recoding or revising their content. The original classifications were made in two sequential stages, with Stage A preceding disclosure of the existing coding.

## Stage A — Blind classification

Independent classification of the assessment approach, intrinsic parameter families, quality elements and geographic study area.

```tsv
n	A_is_quality_assessment	A_type	A_type_quote	A_type_page	A_families	A_families_quote	A_families_page	A_iso	A_iso_quote	A_iso_page	A_area_iso3	A_area_quote	A_area_page	A_confidence	A_notes
20	yes	Hybrid	"The extrinsic quality results were then analyzed with intrinsic quality indicators to explore the possibility of using trust as proxies for OSM quality assessment"	p59	Edit & version history; Tags & semantics; Feature density & growth; Temporal currency	"Provenance attributes, including version and last modified date, were collected for the statistical analysis as the next step."	p48	Completeness; Positional accuracy; Thematic / attribute accuracy; Lineage	"This study evaluated the extrinsic quality of the Canadian OSM street networks in terms of completeness, positional accuracy, attribute accuracy and semantic accuracy."	p59	CAN	"The study area here is the Census Metropolitan Area (CMA) of London, Ontario, Canada"	p30	high	Both empirical chapters were considered. DMTI commercial road networks were used as reference (pp31,47). Intrinsic parameters included version counts and elapsed days since last edit (pp48,56), tag presence and source metadata (pp48,52–55), and OSM road lengths and densities (pp32,35–37,48–51). Feature density was computed for comparative completeness assessment rather than as an independent predictor. Lineage was explicitly assessed through the impact of GeoBase imports on attribute and semantic accuracy (pp55–56). Completeness includes both network coverage and attribute completeness. Intrinsic indicators were statistically tested against extrinsic quality measures using regression and spatial analysis, despite inconclusive relationships (pp56–59). Temporal currency was an indicator, not an assessed quality outcome. Temporal quality and logical consistency were explicitly not tested (p62). Contributor profiles, intrinsic morphology and topology were not assessed. Fitness for purpose was recommended rather than evaluated (pp61–63). Study areas comprise London, Ontario, and Canada nationally (pp30,47). Literature review excluded from classification.
```

## Stage B — Validation of existing coding

Comparison of the existing NotebookLM and keyword-rule coding against the PDF and the independent Stage A evidence.

```tsv
n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification
20	Y		partial	Edit & version history; Tags & semantics; Feature density & growth; Temporal currency	Y		N	CAN	Hybrid confirmed: “extrinsic quality results were then analyzed with intrinsic quality indicators” (p59). Missing families evidenced by “version and last modified date”, “tag presence” and “total road length and road density” (p48). Quality elements confirmed (pp48,59), including lineage: “impacts of data import” (p55). “London, Ontario, Canada” (p30) excludes GBR; national analysis (p47).
```
