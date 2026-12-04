# OSM data quality — systematic literature mapping validation

## Execution metadata

- **Model:** GPT-6.2 (ChatGPT).
- **Thinking effort:** Not available for independent verification in this conversation; the exact setting used for Stage A and Stage B cannot be confirmed.
- **Date:** 2026-12-03.
- **Studies:** 28 and 29.
- **Evidence base:** Attached PDFs only; no web browsing.
- **Record:** The two responses below are reproduced without changes to their classifications, quotations, page numbers or justifications. Stage A was the blind classification; Stage B was the verification of the existing NotebookLM and keyword-rule coding.
- **Page convention:** Page 1 is the first page of each PDF file, rather than the printed journal page number.

## Source files

- `28_Neis_Zielstra_2014_VGI_research_trends_OSM.pdf`
- `29_Khellaf_et_al_2023_Spot_natural_language_OSM.pdf`

## Stage A — Blind classification

```tsv
n	A_is_quality_assessment	A_type	A_type_quote	A_type_page	A_families	A_families_quote	A_families_page	A_iso	A_iso_quote	A_iso_page	A_area_iso3	A_area_quote	A_area_page	A_confidence	A_notes
28	no	Unclassified	Section 3 provides an overview and summarizes the findings of previously conducted OSM research.	2	Edit & version history; Contributor / user profile	Additionally, Figure 2 illustrates the significant difference between the number of “one-time-only” contributors [7] who created only one changeset and contributors who performed several edits in the OSM database.	12	NONE	NOT FOUND	NOT FOUND	Global	When analyzing all created changesets of the OSM project, the increase in monthly volunteer numbers over the past few years and the consistencies in data contributions	13	high	Review article supplemented by original worldwide contributor analyses (pp. 12–15; Figures 2–4). Families retained because changeset history and contributor activity are actually analysed, although not operationalised as quality indicators. Global refers exclusively to these original analyses. Section 3.1 (pp. 7–11) reviews quality assessments conducted by other studies. No original OSM quality outcome is measured. Conclusions on p. 21 distinguish the literature review from the original contributor analysis.
29	no	Unclassified	Evaluation criteria of the model output are the validity of the format and the semantic accuracy of the extracted information.	3	Tags & semantics	list of tags that tend to appear in combination with the current bundle frequently, as extracted from the OSM database.	2	NONE	NOT FOUND	NOT FOUND	NONE	NOT FOUND	NOT FOUND	high	Peer-reviewed conference extended abstract describing a natural language query interface. Tags are grouped and frequent tag combinations are extracted from OSM to generate artificial training queries (p. 2); retained as an actually computed intrinsic parameter family, not as a quality indicator. Semantic accuracy refers to model output rather than OSM data. Benchmarking is explicitly future work (p. 3). Ouagadougou appears only in an illustrative artificial query (Figure 1, p. 3), not as an empirical study area.
```

## Stage B — Verification of existing coding

```tsv
n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification
28	Y		N	Edit & version history; Contributor / user profile	N	NONE	Y		Original contributor analysis uses “all created changesets of the OSM project” (p. 13). Section 3.1 reviews previous quality assessments (pp. 7–11); original quality outcomes: NOT FOUND. Figure 4 presents worldwide contributor distributions “for each country” (p. 14). Both intrinsic families are missing from the existing coding. Stage A unchanged.
29	Y		N	Tags & semantics	N	NONE	N	NONE	Tag combinations are “extracted from the OSM database” (p. 2). Semantic accuracy concerns “the model output” (p. 3), not OSM data quality. Benchmarking is future work (p. 3). Ouagadougou appears only in an illustrative artificial query (Figure 1, p. 3). Empirical study area and OSM quality outcomes: NOT FOUND. Stage A unchanged.
```
