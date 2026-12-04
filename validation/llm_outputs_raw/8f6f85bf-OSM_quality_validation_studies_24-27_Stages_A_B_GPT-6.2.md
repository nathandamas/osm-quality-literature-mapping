# OSM Data Quality — Systematic Literature Mapping Validation

## Model and execution metadata

| Field | Record |
|---|---|
| Model | OpenAI GPT-6.2 |
| Reasoning effort — Stage A | Not available for verification |
| Reasoning effort — Stage B | Not available for verification |
| Studies | 24, 25, 26, 27 |
| Stage A | Independent blind classification |
| Stage B | Validation of existing NotebookLM and keyword-rule coding |
| Requested evidence source | The four attached PDFs only |
| Record date | 2026-12-03 |

**Record note:** The two tables below reproduce the previously delivered responses without changes to their classifications, quotations or justifications. This export does not constitute a new verification of the PDFs or their quotations. The exact reasoning-effort settings of the original responses are not exposed to the assistant and therefore cannot be reliably reported.

## Stage A — Blind classification

```tsv
n	A_is_quality_assessment	A_type	A_type_quote	A_type_page	A_families	A_families_quote	A_families_page	A_iso	A_iso_quote	A_iso_page	A_area_iso3	A_area_quote	A_area_page	A_confidence	A_notes
24	yes	Hybrid	we aim to use a random forest classifier to reconstruct an extrinsic metric capturing the spatial shape accuracy of objects, using intrinsic indicators of the object as inputs.	p2	Geometry & morphology	ragl (right-angle) is the number of right angles in the polygon (with a small tolerance).	p3	Positional accuracy	we compute radial distances between homologous buildings to measure the similarity of their shapes.	p6	FRA	The first study area is a rectangular zone in the Val-de-Marne department in France, represented on Figure 1.	p4	high	Random forest trained and validated against authoritative BDTOPO building footprints. Intrinsic parameters include rectangularity, edge lengths, compactness, convexity, elongation, perimeter, orientation, vertices and granularity (p3). Both study areas, Val-de-Marne and Gers, are in France (p4). Positional accuracy is restricted to shape accuracy under the supplied codebook; absolute positional accuracy is proposed as future work (p6). Editing history and contributor indicators are also future work, not implemented.
25	no	Unclassified	All building footprints were created by the authors beforehand.	p7	NONE	NOT FOUND	NOT FOUND	NONE	NOT FOUND	NOT FOUND	NONE	We could have opted to use real-life OSM and governmental building footprints.	p10	high	Controlled micro-tasking experiment using simulated building footprints digitized from Bing imagery at locations in Norway (p7). No actual OSM dataset was assessed. The measured outcomes concern participant performance, task completion time and correct choices (pp7–10). Participant experience is not an intrinsic OSM contributor parameter. The term hybrid describes the proposed import workflow, not a hybrid OSM quality assessment. Attribute-selection analysis was explicitly excluded (p6). Norway is the geographical setting of the simulated data, not an actual OSM study area.
26	yes	Hybrid	Second, we investigated the relationship between Keßler and de Groot’s five trust indicators and the public NM data.	p4	Edit & version history; Tags & semantics; Contributor / user profile	On the other hand, the four indicators of versions, users, tag revisions, and rollbacks were statistically significant at 1% level in all three categories for thematic accuracy.	p7	Positional accuracy; Thematic / attribute accuracy	The relationship between the five trust indicators and positional and thematic accuracy was examined using multiple regression analyses for all 6903 OSM-NM data in six instances	p7	JPN	In our study, we used OSM data of names for mountain peaks in Japan to evaluate these five indicators.	p4	high	All five intrinsic indicators were tested: versions, users, confirmations, tag corrections and rollbacks (pp4–5; Table 3, p7). Confirmations count nearby edits since the focal feature's last edit, rather than directly measuring temporal currency. External GSI place-name and control-point datasets were used for assessment and validation (pp4–5). Positional accuracy was measured through Euclidean distances and thematic accuracy through name agreement (pp4–6). Unnamed peaks were counted and excluded during preprocessing (p4), not assessed as a completeness outcome. No explicit fitness-for-purpose evaluation was conducted.
27	no	Unclassified	As the article is constructed from an analysis of the outputs of a survey and two workshops involving members of NMAs	p2	NONE	NOT FOUND	NOT FOUND	NONE	NOT FOUND	NOT FOUND	NONE	The discussion below is based on the responses from these 23 organizations which arose from 19 countries (Table 1).	p2	high	Organizational survey and workshops concerning European national mapping agencies, including Greenland (pp2–3). The OSM positional accuracy estimate was derived from previously published studies rather than original OSM measurements (p4). Examples of OSM use and agency quality-control practices are reported, not independently evaluated by this study (pp7–10). Participating countries constitute the survey's geographical scope, not an analysed OSM dataset. Conclusions address institutional practices, opportunities and barriers (p14).
```

## Stage B — Check of existing coding

```tsv
n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification
24	Y		partial	Geometry & morphology	partial	Positional accuracy	Y		"The intrinsic indicators we considered were all related to individual buildings" (p6). Individual geometric descriptors are computed (p3), not feature density or growth. Authors "compute radial distances between homologous buildings to measure the similarity of their shapes" (p6), supporting positional accuracy under the codebook. Logical consistency: NOT FOUND. Both French study areas are confirmed (p4).
25	N	Unclassified	N	NONE	N	NONE	N	NONE	"All building footprints were created by the authors beforehand" (p7). The experiment measures participant performance rather than actual OSM data quality (pp8–10). Contributor experience concerns experimental participants, not intrinsic OSM indicators. Completeness and positional accuracy as OSM quality outcomes: NOT FOUND. Norway contains the simulated footprints (p7), but no actual OSM study area exists.
26	Y		Y		Y		Y		"Multiple regression analyses were performed using the five trust indicators as independent variables" (p5). Versions, users, confirmations, tag corrections and rollbacks support all three coded families (pp4–5,7). External GSI data establish positional and thematic accuracy (pp4–6). The study explicitly analyses "OSM data of names for mountain peaks in Japan" (p4). All classifications are supported.
27	Y		Y		N	NONE	N	NONE	The study analyses "the outputs of a survey and two workshops involving members of NMAs" (p2). Regarding the OSM accuracy estimate, "This latter estimate was inferred from studies on geometrical accuracy" (p4). Original OSM quality assessment: NOT FOUND. European countries and Greenland constitute the institutional survey's geographical scope, not an analysed OSM dataset (pp2–3).
```
