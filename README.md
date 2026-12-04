# Quality assessment in collaborative mapping: literature-mapping data and code

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24846429.svg)](https://doi.org/10.5281/zenodo.24846429) 

Archived on Zenodo:  https://doi.org/10.5281/zenodo.24846429 (version 1.0.0; later versions are listed on the record page). Current version: 1.1.0 (see [`CHANGELOG.md`](CHANGELOG.md)).

Data, code and validation material for the paper

> Antonio, N.D. and Camboim, S.P. *Geospatial data quality in the age of artificial intelligence: lessons from collaborative mapping*. Full paper submitted to the 33rd International Cartographic Conference (ICC 2027), Warsaw, Poland.

Graduate Program in Geodetic Sciences (PPGCG), Federal University of Paraná (UFPR), Curitiba, Brazil.

## Contents

- [What the study does](#what-the-study-does)
- [Repository structure](#repository-structure)
- [Reproducing the results](#reproducing-the-results)
- [Validation material](#validation-material)
- [What is not included, and why](#what-is-not-included-and-why)
- [Declaration of AI use](#declaration-of-ai-use)
- [Licence](#licence)
- [Citation](#citation)
- [Funding](#funding)

## What the study does

The study maps two decades (2008–2026) of research on the quality of OpenStreetMap (OSM) and volunteered geographic information (VGI) in two levels.

- **Level 1 (bibliographic screening):** 482 records (2008–2026) were consolidated in Zotero from Scopus, Web of Science, Google Scholar, LeapSpace, ResearchRabbit, citation chasing and targeted screening of OSM Science proceedings (search cut-off: 30 September 2026), then cleaned and screened in Python. A priority score selected 278 records (166 high, 112 medium priority) for full-text reading.
- **Level 2 (full-text characterisation):** NotebookLM supported the structured extraction of information from 291 full-text sources. For each study, the extraction recorded the assessment approach, intrinsic indicators, analytical methods, ISO 19157 quality elements, study area and main finding (302 rows). After removing duplicates, 281 unique studies remain. The extracted text was then coded with transparent keyword rules into indicator families, ISO 19157-1 quality elements, periods and countries.
- **Terminology:** the paper calls the measures derived from the data themselves *intrinsic indicators*. Column names, file names and code use the earlier term *parameter* (for example `intrinsic_params`, `fam_*`); both refer to the same thing.
- **Validation:** a stratified random sample of 30 studies (27 with full text) was checked by two further language models (GPT-6.2 in ChatGPT and Gemini 4 Neon). Each model first extracted the fields without seeing the coding (stage A) and then judged the coding, quoting passage and page (stage B). Every quote was matched automatically against the PDFs.

## Repository structure

| Folder or file | Content |
|---|---|
| Root | `run_all.sh` (reproduces the results), `requirements.txt`, `CITATION.cff`, `CHANGELOG.md`, `LICENSE` (code, MIT) and `LICENSE-DATA` (data, figures and documentation, CC BY 4.0). |
| `data/level1/` | `zotero_metadata.csv`: bibliographic metadata of the 482 records (no abstracts). `level1_screening.csv`: Level 1 output with detected categories, scores and priority (abstract-derived text columns removed). |
| `data/level2/` | `notebook_extraction.xlsx`: raw NotebookLM extraction (302 rows; sheet `Referências de fontes` lists the source files). `coded_studies.csv` and `OSM_quality_L2_coded.xlsx`: the 281 coded studies, removed duplicates, codebook and Level 1 screening. `codebook.csv`: keyword rules. |
| `code/level1/` | `level1_screening.py`: headless export of the Level 1 notebook. |
| `code/level2/` | Cleaning and keyword coding (01), matching to Level 1 (02), duplicate removal and publication years (03), every number reported in the paper (04). |
| `code/figures/` | Figures 1, 3 and 4, a draft world map, the data layer for the QGIS map (Figure 2), and `export_figure_data_xlsx.py`, which writes the data behind Figures 1, 3 and 4 to an Excel workbook. |
| `code/validation/` | Sample draw (seed 2026), parsing of the model outputs, quote verification, agreement statistics and consolidated workbook. |
| `validation/` | Sample and coding checked, prompt given to the models, raw and parsed model outputs, quote check, agreement summary, consolidated workbook and an additional classification by Claude (see below). |
| `figures/` | Figures as submitted. `figure_data_and_charts.xlsx` holds the data behind Figures 1, 3 and 4 with editable Excel charts (counts as values; totals and percentages as formulas). Figure 3 is a dot plot in the paper and is drawn as horizontal bars in Excel. |
| `qgis/` | QGIS project for Figure 2 (`fig2_map.qgz`) and its data (`dados/`). |

## Reproducing the results

```bash
pip install -r requirements.txt
bash run_all.sh
```

`run_all.sh` rebuilds the Level 2 coding from the raw extraction, writes every number reported in the paper to `outputs/paper_numbers.txt` (and the same numbers restricted to the 268 studies prioritised at Level 1 to `outputs/paper_numbers_strict.txt`), redraws Figures 1, 3 and 4 in `outputs/final/` (the file names of Figures 3 and 4 keep the word "parameter" from earlier drafts) and rebuilds the QGIS layer in `qgis/dados/`. Expected headline numbers: 281 studies, of which 120 were coded as intrinsic, 69 as extrinsic, 62 as hybrid and 30 as unclassified.

The Level 1 script needs the full Zotero export, including abstracts, which is not redistributed (see below). Its output is provided in `data/level1/level1_screening.csv`.

Figure 2 was finalised by the authors in QGIS from `qgis/dados/mapa_fig2.gpkg`, which is built from the final 281 studies. An earlier build of this layer, made before the last three duplicates were removed, differed in two counts (Canada 15 instead of 14, Portugal 7 instead of 6); neither changes the map class of the country.

## Validation material

| File | Content |
|---|---|
| `validation_sample.csv` | The 30 sampled studies and the coding that was checked. |
| `coding_to_check_30.csv` | The coding of the 30 sampled studies in the form given to the models. |
| `validation_workbook.xlsx` | Working workbook of the validation (sample, coded studies, codebook, Level 1 screening and the separate Claude classification); read by `code/validation/`. |
| `prompt_validation_ChatGPT_Gemini.md` | Guide and prompts given to the two models (in Portuguese and English). |
| `llm_outputs_raw/` | Answers as returned by each model; `file_index.json` says which files are GPT and which are Gemini. |
| `llm_outputs_parsed/` | Stage A and stage B tables of each model. |
| `quote_check.csv` | Result of matching each quoted passage against the full text. 225 of 241 quotes were found verbatim. |
| `approach_comparison.csv` | Assessment approach of each sampled study: as coded, by each model in stages A and B, and by Claude. |
| `agreement_summary.csv` | Agreement of each model with the coding, by field, and Cohen's κ between the models. |
| `validation_consolidated.xlsx` | All of the above in one workbook, including the studies on which the two models disagree. |
| `claude_independent_classification.csv` | A third classification of the assessment approach, made by Claude (Anthropic) from the same full texts. It is not independent of the coding pipeline, which was also written with Claude, and it was not used in the paper's figures. |

`code/validation/verify_quotes.py` needs the text of the 27 PDFs, which is not redistributed.

## What is not included, and why

- **Full texts (PDFs) and their extracted text:** copyright of the publishers.
- **Abstracts:** many are copyrighted. Records can be retrieved through the DOIs and titles in `data/level1/zotero_metadata.csv`.
- **Personal file paths:** removed from all files.

## Declaration of AI use

NotebookLM supported structured information extraction from the selected full texts and supplementary reference discovery. ChatGPT (GPT-6.2) and Gemini (Gemini 4 Neon) supported the sample audit; Claude (Claude Opus 5.5) supported code, formatting and language revision. The authors formulated the questions, interpreted the literature and are responsible for the manuscript and its conclusions.

Model-extracted fields can contain errors; see the validation material and the limitations section of the paper.

## Licence

| Material | Licence |
|---|---|
| Code (`code/`, `run_all.sh`) | MIT, see [`LICENSE`](LICENSE) |
| Data, validation material, figures, QGIS project and documentation (`data/`, `validation/`, `figures/`, `qgis/`, this README) | Creative Commons Attribution 4.0 International (CC BY 4.0), see [`LICENSE-DATA`](LICENSE-DATA) |

The licences cover only the authors' own contributions. They do not cover:

- the bibliographic metadata (titles, author names, venues, DOIs) of the studies analysed, which describe third-party works;
- the short passages quoted from those studies in `validation/` (at most 31 words each, some followed by an English translation), included only to verify the coding; copyright remains with the rights holders;
- the country boundaries in `qgis/dados/mapa_fig2.gpkg`, which come from Natural Earth (public domain; Made with Natural Earth, naturalearthdata.com).

## Citation

If you use this material, please cite the paper and the repository.

**Paper**

> Antonio, N.D. and Camboim, S.P. (submitted). Geospatial data quality in the age of artificial intelligence: lessons from collaborative mapping. Full paper submitted to the 33rd International Cartographic Conference (ICC 2027), Warsaw, Poland.

**Repository (data and code)**

> Antonio, N.D. and Camboim, S.P., 2026. Quality assessment in collaborative mapping: literature-mapping data and code. Version 1.1.0 [data set and code]. Zenodo. https://doi.org/10.5281/zenodo.24835874

BibTeX:

```bibtex
@unpublished{antonio_camboim_icc2027,
  author = {Antonio, Nathan Damas and Camboim, Silvana Philippi},
  title  = {Geospatial data quality in the age of artificial intelligence: lessons from collaborative mapping},
  note   = {Full paper submitted to the 33rd International Cartographic Conference (ICC 2027), Warsaw, Poland},
  year   = {2026}
}

@misc{antonio_camboim_2026_repository,
  author       = {Antonio, Nathan Damas and Camboim, Silvana Philippi},
  title        = {Quality assessment in collaborative mapping: literature-mapping data and code},
  version      = {1.1.0},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24835874},
  url          = {https://doi.org/10.5281/zenodo.24835874}
}
```

The source code is developed at https://github.com/nathandamas/osm-quality-literature-mapping; all versions are archived on Zenodo, starting at https://doi.org/10.5281/zenodo.24835874. The same information is in [`CITATION.cff`](CITATION.cff), which GitHub shows as "Cite this repository". These references will be updated with the proceedings reference once the paper is published.

## Funding

This study was financed in part by the Coordenação de Aperfeiçoamento de Pessoal de Nível Superior – Brasil (CAPES) – Finance Code 001.
