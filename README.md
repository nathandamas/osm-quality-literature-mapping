# Quality assessment in collaborative mapping: literature-mapping data and code

Data, code and validation material for the paper

> Antonio, N.D. and Camboim, S.P. *What collaborative mapping can teach about the quality of geospatial big data in the era of artificial intelligence*. Full paper submitted to the 33rd International Cartographic Conference (ICC 2027), Warsaw, Poland.

Graduate Program in Geodetic Sciences (PPGCG), Federal University of Paraná (UFPR), Curitiba, Brazil.

## What the study does

The study maps two decades (2008–2026) of research on the quality of OpenStreetMap (OSM) and volunteered geographic information (VGI) in two levels.

- **Level 1 (bibliographic screening):** 482 records exported from Zotero were cleaned and screened in Python. A priority score selected 278 records (166 high, 112 medium priority) for full-text reading.
- **Level 2 (full-text characterisation):** the full texts were loaded as 291 sources into Google Gemini Notebook (formerly NotebookLM). For each study, the notebook extracted the assessment approach, intrinsic parameters, analytical methods, ISO 19157 quality elements, study area and main finding (302 rows). After removing duplicates, 281 unique studies remain. The extracted text was then coded with transparent keyword rules into parameter families, ISO 19157-1 quality elements, periods and countries.
- **Validation:** a stratified random sample of 30 studies (27 with full text) was checked by two further language models (GPT-6.2 in ChatGPT and Gemini 4 Neon). Each model first extracted the fields without seeing the coding (stage A) and then judged the coding, quoting passage and page (stage B). Every quote was matched automatically against the PDFs.

## Repository structure

| Folder | Content |
|---|---|
| `data/level1/` | `zotero_metadata.csv`: bibliographic metadata of the 482 records (no abstracts). `level1_screening.csv`: Level 1 output with detected categories, scores and priority (abstract-derived text columns removed). |
| `data/level2/` | `notebook_extraction.xlsx`: raw Gemini Notebook extraction (302 rows; sheet `Referências de fontes` lists the source files). `coded_studies.csv` and `OSM_quality_L2_coded.xlsx`: the 281 coded studies, removed duplicates, codebook and Level 1 screening. `codebook.csv`: keyword rules. |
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

`run_all.sh` rebuilds the Level 2 coding from the raw extraction, writes every number reported in the paper to `outputs/paper_numbers.txt` (and the same numbers restricted to the 268 studies prioritised at Level 1 to `outputs/paper_numbers_strict.txt`), redraws Figures 1, 3 and 4 in `outputs/final/` and rebuilds the QGIS layer in `qgis/dados/`. Expected headline numbers: 281 studies, of which 120 were coded as intrinsic, 69 as extrinsic, 62 as hybrid and 30 as unclassified.

The Level 1 script needs the full Zotero export, including abstracts, which is not redistributed (see below). Its output is provided in `data/level1/level1_screening.csv`.

Figure 2 was finalised by the authors in QGIS from `qgis/dados/mapa_fig2.gpkg`, which is built from the final 281 studies. An earlier build of this layer, made before the last three duplicates were removed, differed in two counts (Canada 15 instead of 14, Portugal 7 instead of 6); neither changes the map class of the country.

## Validation material

| File | Content |
|---|---|
| `validation_sample.csv` | The 30 sampled studies and the coding that was checked. |
| `prompt_validation_ChatGPT_Gemini.md` | Guide and prompts given to the two models (in Portuguese and English). |
| `llm_outputs_raw/` | Answers as returned by each model; `file_index.json` says which files are GPT and which are Gemini. |
| `llm_outputs_parsed/` | Stage A and stage B tables of each model. |
| `quote_check.csv` | Result of matching each quoted passage against the full text. 225 of 241 quotes were found verbatim. |
| `agreement_summary.csv` | Agreement of each model with the coding, by field, and Cohen's κ between the models. |
| `validation_consolidated.xlsx` | All of the above in one workbook, including the studies on which the two models disagree. |
| `claude_independent_classification.csv` | A third classification of the assessment approach, made by Claude (Anthropic) from the same full texts. It is not independent of the coding pipeline, which was also written with Claude, and it was not used in the paper's figures. |

`code/validation/verify_quotes.py` needs the text of the 27 PDFs, which is not redistributed.

## What is not included, and why

- **Full texts (PDFs) and their extracted text:** copyright of the publishers.
- **Abstracts:** many are copyrighted. Records can be retrieved through the DOIs and titles in `data/level1/zotero_metadata.csv`.
- **Personal file paths:** removed from all files.

## Use of AI tools

Google Gemini Notebook (formerly NotebookLM) extracted the study characteristics. GPT-6.2 (ChatGPT) and Gemini 4 Neon checked the validation sample. Claude (Anthropic, Claude Opus 5.5) was used for code, data analysis, figures, reference checking, drafting and language editing. Model-extracted fields can contain errors; see the validation material and the limitations section of the paper.

## Licence

Code: MIT (see `LICENSE`). Data and documentation: Creative Commons Attribution 4.0 International (CC BY 4.0).

## Citation

See `CITATION.cff`. Please cite the paper when using this material.

## Funding

This study was financed in part by the Coordenação de Aperfeiçoamento de Pessoal de Nível Superior – Brasil (CAPES) – Finance Code 001.
