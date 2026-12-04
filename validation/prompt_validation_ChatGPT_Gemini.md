# Conferência da amostra de 30 estudos com ChatGPT e Gemini — guia e prompts

Gerado em 03/12/2026. Arquivos que acompanham este guia: `codificacao_para_conferir_30.csv` (codificação a conferir) e a pasta the folder with the 27 PDFs (PDFs).

## 1. O que é e o que não é

- **O que é:** cada modelo (ChatGPT e Gemini) faz duas coisas em cada lote: (A) classifica os estudos **às cegas**, sem ver a codificação do NotebookLM; depois (B) confere essa codificação (Y/partial/N). As duas etapas vão em **mensagens separadas**, para que a classificação da etapa A não seja influenciada pela codificação existente.
- **O que não é:** não substitui a sua conferência. Na seção 3.3 do artigo, a validação continua sendo sua; os modelos servem como codificadores independentes para apontar discordâncias. Se o resultado deles entrar no artigo, isso precisa ser declarado nos métodos e na declaração de IA (eu redijo).
- **Não envie** a planilha `OSM_quality_L2_coded_v2_validacao.xlsx` aos modelos: ela tem as minhas evidências (colunas azuis) e a minha classificação (aba oculta). Mandá-la contaminaria a comparação. Envie só os PDFs e, na etapa B, as linhas prontas deste guia.

## 2. Antes de começar (uma vez por ferramenta)

1. **Modelo:** use o modelo de raciocínio mais forte disponível no seu plano, em cada ferramenta. **Anote o nome exato do modelo e a data**; o artigo vai precisar disso.
2. **Privacidade e direitos autorais:** vários PDFs são de editoras com acesso restrito. Antes de enviar, desative nas configurações o uso das conversas para treinar modelos (no ChatGPT, algo como "Melhorar o modelo para todos"; no Gemini, a atividade de apps). Os nomes dessas opções mudam com frequência: confira nas configurações atuais. Na dúvida, consulte a política da UFPR ou da editora.
3. **Sem memória entre lotes:** abra uma **conversa nova para cada lote** (de preferência um chat temporário, sem memória ou instruções personalizadas). Isso evita que um lote influencie o outro e reduz a perda de contexto.
4. **Limites de upload:** não sei com certeza os limites atuais de arquivos por mensagem em cada ferramenta. Por isso os lotes têm no máximo 5 PDFs. Se a ferramenta recusar, divida o lote; o prompt funciona com qualquer número de arquivos (troque o número na primeira linha).
5. **Não use o NotebookLM** para esta conferência: ele foi a ferramenta que gerou a extração original.

## 3. Passo a passo para cada lote (repita nas duas ferramentas)

1. Abra uma conversa nova.
2. Anexe os PDFs do lote (lista na seção 5).
3. Cole a **Mensagem 1** (seção 4.1), trocando `{K}` pelo número de PDFs anexados, e envie.
4. Confira a resposta com a lista da seção 6. Se algo estiver errado, use as frases de correção da seção 6.
5. Copie a tabela da etapa A para um arquivo de texto: `chatgpt_lote1_A.tsv`, `gemini_lote1_A.tsv` etc.
6. Cole a **Mensagem 2** **do mesmo lote** (seção 5; ela já tem as linhas da codificação) e envie.
7. Copie a tabela da etapa B: `chatgpt_lote1_B.tsv`, `gemini_lote1_B.tsv` etc.
8. Ao final, me mande todos os `.tsv` (ou cole as tabelas aqui no chat), junto com o nome e a data de cada modelo. Eu consolido na planilha e calculo a concordância de cada modelo com a codificação, entre os modelos e com a sua conferência, listando as discordâncias para você decidir.

Tempo estimado: 7 lotes × 2 ferramentas = 14 conversas. Conte uns 10–20 min por conversa, incluindo os uploads (estimativa).

## 4. Prompts

### 4.1 Mensagem 1 (etapa A — classificação às cegas). Cole igual em todos os lotes, trocando {K}.

```
You are acting as an independent, careful research assistant helping to VALIDATE a systematic literature mapping on OpenStreetMap (OSM) data quality. I am attaching {K} PDF file(s). Each file name starts with the study number n (e.g., "07_..." is n=7). Work ONLY from the attached PDFs.

## Your task in THIS message (Stage A — blind classification)
For each attached study, read the paper (at minimum: abstract, data/study area, methods, results and conclusions; do NOT stop at the abstract or title) and classify it on four fields: (1) assessment approach, (2) intrinsic parameter families actually used, (3) quality elements actually assessed, (4) study area. You have NOT been shown how anyone else coded these papers, and you must not try to guess it. In a later message I will show you an existing coding to check (Stage B). Do Stage A only now.

## Hard rules (read carefully; violations make the output unusable)
1. Use ONLY the attached PDFs. Do not browse the web. Do not use your memory of these papers or of other papers by the same authors.
2. Every classification must be supported by a VERBATIM quote copied from the PDF (max. 30 words per quote) and the PDF page number, where page 1 = the first page of the PDF file (not the journal's printed page number). If you are not sure of the page, write "p?". Never paraphrase inside the quote field. Never invent a quote.
3. If you cannot find evidence for something, write NOT FOUND. Do not infer from the title, the keywords or the literature review.
4. Count only what the study ITSELF does in its own methods and results. Ignore what it says about other studies (literature review), about what could be done, and about future work. A quality element that is only defined, mentioned or recommended is NOT "assessed".
5. If a PDF cannot be read, is truncated, is a different paper than the file name suggests, or its text is garbled (e.g., two-column layout mixed up), say so explicitly in A_notes for that study and lower A_confidence.
6. One paper is in German (n=7). Quote the original German and add an English translation in [square brackets] after the quote.
7. Be concise. Do not add introductions or summaries outside the requested table.

## Codebook (apply exactly these definitions)

### Field 1 — A_type (assessment approach): choose exactly one
- **Extrinsic**: the study assesses OSM data by comparing them with an external dataset used as reference (official/authoritative, commercial, field survey, imagery-based digitisation, or another dataset explicitly designated as the reference).
- **Intrinsic**: the study assesses (or estimates) OSM data quality using only OSM's own data: edit history, versions, contributors, tags, geometry, topology, growth curves, timestamps. No external reference is used to measure quality.
- **Hybrid**: the study does both, e.g., computes intrinsic indicators AND compares with a reference; or trains/validates/correlates intrinsic indicators against a reference dataset.
- **Unclassified**: the study does NOT assess the quality of OSM data, or its approach cannot be identified from the text. Examples: community/participation studies, governance or vandalism case studies, tools or interfaces, literature reviews, surveys of organisations, data products that use OSM as input where only the derived product is evaluated, database theory with an illustrative OSM example.
- Also report A_is_quality_assessment: yes / no / unclear — does the study assess OSM data quality at all?

### Field 2 — A_families (intrinsic parameter families ACTUALLY USED, i.e., computed, modelled or tested by the study). List zero or more, separated by "; ". If none, write NONE.
- **Edit & version history**: versions, edits, revisions, changesets, rollbacks, deletions, modification history, persistence.
- **Tags & semantics**: tags/keys/values, attributes, names/toponyms, attribute completeness, semantic similarity, ontologies, classification of features by tags.
- **Contributor / user profile**: number of contributors (Linus's law), contributor experience, mapping days, reputation/trust of users, editor software, user behaviour.
- **Feature density & growth**: feature counts or density, cumulative growth, saturation/logistic curves, lengths/areas accumulated over time.
- **Geometry & morphology**: shape, vertices, node distance, compactness, elongation, sinuosity, perimeter, orientation of individual features.
- **Topology & logical rules**: topological relations, connectivity, overlaps, intersections, consistency rules between features.
- **Temporal currency**: last edit date, feature age, recency, timestamps, update frequency, up-to-dateness indicators.
Note: list a family only if it is used as an intrinsic parameter of OSM data. External data (official maps, socioeconomic variables, imagery) are NOT intrinsic parameters.

### Field 3 — A_iso (quality elements ACTUALLY ASSESSED, i.e., measured or estimated as an outcome). List zero or more, separated by "; ". If none, write NONE.
- **Completeness** (omission/commission, coverage; attribute completeness also counts here — say so in A_notes if it is attribute completeness only)
- **Positional accuracy** (absolute/relative positional or geometric accuracy, shape similarity to a reference)
- **Thematic / attribute accuracy** (correctness of classification, attributes, names, semantic accuracy)
- **Logical consistency** (topological/logical consistency, rule violations)
- **Temporal quality** (temporal accuracy, up-to-dateness, currency, timeliness)
- **Usability / fitness for purpose** (explicit fitness-for-use evaluation)
- **Lineage** (provenance/sources of the data, e.g., imports, as an assessed quality aspect)

### Field 4 — A_area_iso3
- ISO 3166-1 alpha-3 code(s) of the country/countries where the analysed OSM data are located, separated by "; " (e.g., DEU; FRA).
- "Global" if the analysis is worldwide; a region name (e.g., "EU") only if no country list is given.
- "NONE" if there is no real study area (simulation, tool, theory, review).
- Careful: "London, Ontario" is in Canada (CAN), not the United Kingdom.

## Output format for Stage A (mandatory)
Return ONE table in a single code block, tab-separated (TSV), with exactly this header line and one row per study, no line breaks inside cells:

n	A_is_quality_assessment	A_type	A_type_quote	A_type_page	A_families	A_families_quote	A_families_page	A_iso	A_iso_quote	A_iso_page	A_area_iso3	A_area_quote	A_area_page	A_confidence	A_notes

- A_confidence: high / medium / low.
- If a field needs several quotes, put the single most decisive quote in the quote column and mention other pages in A_notes.
- After the table, write nothing else except, if needed, one line starting with "PROBLEMS:" listing unreadable or mismatched files.
```

### 4.2 Mensagem 2 (etapa B — conferência). Use a versão pronta de cada lote na seção 5 (ela já traz as linhas certas).

## 5. Lotes

Os três estudos sem PDF (n=1, 11, 30) ficam de fora. Se você conseguir esses textos depois, faça um lote extra com eles.

### Lote 1 — 5 PDF(s)

Anexar:
- **n=2** — `02_Grinberger_Minghini_2024_Rate_limiting_OSM_vandalism.pdf` (validacao_amostra30)
- **n=3** — `03_Jokar_Arsanjani_et_al_2015_Contribution_index_OSM_Stuttgart.pdf` (validacao_amostra30)
- **n=4** — `04_Zhou_Tian_2019_OSM_buildings_China_completeness.pdf` (validacao_amostra30)
- **n=5** — `05_Ghasemi_Nejad_et_al_2023_Contributor_reliability_VGI_Iran.pdf` (validacao_amostra30)
- **n=6** — `06_Anderson_et_al_2019_Corporate_editors_OSM.pdf` (validacao_amostra30)

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
2	What happens when VGI is threatened? An analysis of the events behind the introduction of rate limiting in OpenStreetMap	Intrinsic	Contributor / user profile; Edit & version history	Usability / fitness for purpose	Israel, Tel Aviv, Gaza Strip, Lebanon, Turkey, Cyprus, Greece, Egypt	CYP;EGY;GRC;ISR;LBN;TUR
3	An Exploration of Future Patterns of the Contributions to OpenStreetMap and Development of a Contribution Index	Intrinsic	Contributor / user profile; Edit & version history; Tags & semantics		Stuttgart, Germany	DEU
4	Spatial-temporal Evolution and Completeness Analysis of OpenStreetMap Building Data in China from 2012 to 2017	Intrinsic	Feature density & growth	Completeness	China	CHN
5	ASSESSING THE RELIABILITY OF CONTRIBUTORS IN VGI USING IMPLICIT FACTORS	Intrinsic	Edit & version history	Usability / fitness for purpose	Tehran, Tabriz, Zahedan (and 7 other cities), Iran	IRN
6	Corporate Editors in the Evolving Landscape of OpenStreetMap	Intrinsic	Edit & version history	Completeness	Global (with focus areas in North America, Southeast Asia, Thailand, Europe, Australia)	AUS;THA
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

### Lote 2 — 5 PDF(s)

Anexar:
- **n=7** — `07_Zoller_et_al_2023_Raumzeitliche_Analyse_OSM_Karlsruhe.pdf` (validacao_amostra30)
- **n=8** — `08_Ali_et_al_2017_Rule-guided_classification_VGI.pdf` (validacao_amostra30)
- **n=9** — `09_Razniewski_Nutt_2014_Completeness_spatial_databases.pdf` (validacao_amostra30)
- **n=10** — `10_Zacharopoulou_et_al_2021_OSM_consistency_European_cities.pdf` (validacao_amostra30)
- **n=12** — `12_Grinberger_et_al_2021_Large-scale_data_production_events_OSM.pdf` (validacao_amostra30)

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
7	RAUMZEITLICHE ANALYSE VON OPENSTREETMAP-DATEN	Intrinsic	Edit & version history; Temporal currency; Feature density & growth; Tags & semantics; Geometry & morphology	Completeness; Positional accuracy; Logical consistency	City and District of Karlsruhe, Germany	DEU
8	Rule-guided human classification of Volunteered Geographic Information	Intrinsic	Contributor / user profile; Edit & version history; Tags & semantics; Topology & logical rules	Thematic / attribute accuracy; Logical consistency	Germany (Berlin, Bremen, Cologne, Dortmund, Düsseldorf, Essen, Frankfurt, Hamburg, Munich, Stuttgart)	DEU
9	Adding Completeness Information to Query Answers over Spatial Databases	Intrinsic		Completeness	Abingdon, UK (case study)	GBR
10	Assessment and Visualization of OSM Consistency for European Cities	Intrinsic	Tags & semantics; Topology & logical rules	Completeness; Logical consistency	Athens, Berlin, Paris, Utrecht, Vienna, Zurich	AUT;CHE;DEU;FRA;GRC;NLD
12	An analysis of the spatial and temporal distribution of large-scale data production events in OpenStreetMap	Intrinsic	Contributor / user profile; Edit & version history; Tags & semantics; Geometry & morphology	Completeness	Global	
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

### Lote 3 — 5 PDF(s)

Anexar:
- **n=13** — `13_Jokar_Arsanjani_et_al_2013_Land-use_patterns_from_VGI_Vienna.pdf` (validacao_amostra30)
- **n=14** — `14_Li_et_al_2026_OSM_building_completeness_China.pdf` (validacao_amostra30)
- **n=15** — `Elias et al. - 2020 - The quality of OpenStreetMap in a large metropolis.pdf` (no Zotero: the folder with the 27 PDFs). **Esse nome não começa com o número.** Acrescente ao fim da Mensagem 1 a linha: `Note: the file "Elias et al. - 2020 - The quality of OpenStreetMap in a large metropolis.pdf" is study n=15.`
- **n=16** — `16_Kasik_2025_Extrinsic_quality_OSM_tags_Brno.pdf` (validacao_amostra30)
- **n=17** — `17_Eckle_Porto_de_Albuquerque_2015_Remote_mapping_quality_Kathmandu.pdf` (validacao_amostra30)

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
13	Toward mapping land-use patterns from volunteered geographic information	Extrinsic		Completeness; Positional accuracy; Thematic / attribute accuracy; Logical consistency	Vienna, Austria	AUT
14	Unveiling spatial heterogeneity and nonlinearity of OpenStreetMap building completeness in China: an assessment using authoritative benchmarks	Extrinsic		Completeness	China (320 cities)	CHN
15	The quality of OpenStreetMap in a large metropolis in northeast Brazil: Preliminary assessment of geospatial data for road axes	Extrinsic		Completeness; Positional accuracy; Thematic / attribute accuracy; Logical consistency	Salvador (BA), Brazil	BRA
16	When Metadata Isn’t Enough: Extrinsic Quality Assessment of OSM Tags Using Custom Reference Data	Extrinsic	Contributor / user profile; Edit & version history; Temporal currency; Tags & semantics	Thematic / attribute accuracy	Brno, Czech Republic	CZE
17	Quality Assessment of Remote Mapping in OpenStreetMap for Disaster Management Purposes	Extrinsic		Completeness; Positional accuracy	Kathmandu, Federal Democratic Republic of Nepal	NPL
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

### Lote 4 — 5 PDF(s)

Anexar:
- **n=18** — `18_Eshghi_Alesheikh_2015_Completeness_positional_accuracy_Tehran.pdf` (validacao_amostra30)
- **n=19** — `Estima e Painho - 2013 - Exploratory analysis of OpenStreetMap for land use.pdf` (no Zotero: the folder with the 27 PDFs). **Esse nome não começa com o número.** Acrescente ao fim da Mensagem 1 a linha: `Note: the file "Estima e Painho - 2013 - Exploratory analysis of OpenStreetMap for land use.pdf" is study n=19.`
- **n=21** — `21_Schultz_et_al_2025_OSMlanduse_EU_dataset.pdf` (validacao_amostra30)
- **n=22** — `22_Juhasz_Hochmair_2018_OSM_import_community_Miami.pdf` (validacao_amostra30)
- **n=23** — `23_Scholz_et_al_2024_OSM_early_warning_Sudan.pdf` (validacao_amostra30)

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
18	Assessment of completeness and positional accuracy of linear features in Volunteered Geographic Information (VGI)	Extrinsic		Completeness; Positional accuracy	Tehran, Iran	IRN
19	Exploratory analysis of OpenStreetMap for land use classification	Extrinsic		Completeness; Thematic / attribute accuracy	Continental Portugal	PRT
21	OSMlanduse: A Dataset of European Union Land Use at 10 m Resolution Derived from OpenStreetMap and Sentinel-2	Hybrid	Tags & semantics	Thematic / attribute accuracy	European Union (EU28)	
22	OSM Data Import as an Outreach Tool to Trigger Community Growth? A Case Study in Miami	Hybrid		Completeness	Miami-Dade County, Florida, USA	USA
23	Off the grid: utilizing OpenStreetMap for early warning and early action in conflict settings in Sudan	Hybrid	Contributor / user profile; Edit & version history; Tags & semantics	Completeness; Positional accuracy; Temporal quality	Sudan (Khartoum, West Darfur, Kassala, Abyei)	SDN
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

### Lote 5 — 1 PDF(s)

Anexar:
- **n=20** — `20_Zhang_2017_Canadian_OSM_road_networks_thesis.pdf` (validacao_amostra30)

Observação: é uma tese de cerca de 95 páginas, por isso está sozinha num lote. Se a ferramenta não aceitar o arquivo inteiro, envie os capítulos de métodos e resultados.

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
20	Quality Assessment of the Canadian OpenStreetMap Road Networks	Hybrid	Edit & version history	Completeness; Positional accuracy; Thematic / attribute accuracy; Lineage	Canada (National scale) and London, Ontario (Local scale)	CAN;GBR
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

### Lote 6 — 4 PDF(s)

Anexar:
- **n=24** — `24_Maidaneh_Abdi_et_al_2023_Spatial_precision_OSM_buildings.pdf` (validacao_amostra30)
- **n=25** — `25_Sveen_et_al_2019_Micro-tasking_data_import_Norway.pdf` (validacao_amostra30)
- **n=26** — `26_Yamashita_et_al_2023_OSM_peak_names_Japan.pdf` (validacao_amostra30)
- **n=27** — `27_Olteanu-Raimond_et_al_2017_VGI_European_NMAs.pdf` (validacao_amostra30)

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
24	A CLASSIFICATION MODEL FOR THE INFERENCE OF SPATIAL PRECISION OF OPENSTREETMAP BUILDINGS WITH INTRINSIC INDICATORS	Hybrid	Feature density & growth; Geometry & morphology	Positional accuracy; Logical consistency	Val-de-Marne ('94') and Gers departments, France	FRA
25	Micro-tasking as a method for human assessment and quality control in a geospatial data import	Hybrid	Contributor / user profile	Completeness; Positional accuracy	Norway	NOR
26	Quality assessment of volunteered geographic information for outdoor activities: an analysis of OpenStreetMap data for names of peaks in Japan	Hybrid	Contributor / user profile; Edit & version history; Tags & semantics	Positional accuracy; Thematic / attribute accuracy	Japan	JPN
27	The Scale of VGI in Map Production: A Perspective on European National Mapping Agencies	Unclassified		Positional accuracy	Europe (19 countries and Greenland)	GRL
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

### Lote 7 — 2 PDF(s)

Anexar:
- **n=28** — `28_Neis_Zielstra_2014_VGI_research_trends_OSM.pdf` (validacao_amostra30)
- **n=29** — `29_Khellaf_et_al_2023_Spot_natural_language_OSM.pdf` (validacao_amostra30)

Mensagem 2 pronta para este lote:

````
## Stage B — check an existing coding
Below is an existing coding of the same studies, produced by another large language model (NotebookLM) plus keyword rules. Check it against the PDFs and against your Stage A evidence, using the SAME codebook. Do NOT rewrite your Stage A table.

Decision rules:
- type_ok: Y if the coded "type" matches the correct approach; otherwise N and give correct_type (Extrinsic / Intrinsic / Hybrid / Unclassified).
- families_ok: Y if every listed family is actually used AND no important family is missing (an empty coding for a study that uses no intrinsic parameter is also Y); partial if some are right and some are wrong or missing; N if none is right, or families are listed for a study that uses none. If partial or N, give correct_families.
- iso_ok: same logic for the quality elements actually assessed (Y / partial / N), with correct_iso when partial or N.
- area_ok: Y if the country (or "Global") is right; N otherwise, with correct_area (ISO3). Ignore extra detail such as city names if the country is right.
- If the coding and the paper are genuinely ambiguous, choose the most defensible answer and explain in B_justification.
- If Stage B makes you change your mind about something in Stage A, say so explicitly in B_justification (do not silently change).
- Same hard rules as before: PDFs only, verbatim evidence, page numbers, NOT FOUND when absent.

Existing coding (TSV):
```
n	title	type	families_coded	iso_elements_coded	area	countries_iso3
28	Recent Developments and Future Trends in Volunteered Geographic Information Research: The Case of OpenStreetMap	Unclassified		Completeness; Positional accuracy; Thematic / attribute accuracy; Logical consistency; Temporal quality	Global (with focus on Europe and North America)	
29	Spot: A Natural Language Interface for Geospatial Searches in OSM	Unclassified		Thematic / attribute accuracy	Global (flexible query areas, example: Ouagadougou)	BFA
```

## Output format for Stage B (mandatory)
Return ONE table in a single code block, tab-separated, with exactly this header and one row per study:

n	type_ok	correct_type	families_ok	correct_families	iso_ok	correct_iso	area_ok	correct_area	B_justification

- Leave correct_* empty when the corresponding *_ok is Y.
- B_justification: max. 60 words, citing page numbers.

````

## 6. Como conferir a resposta antes de passar para a etapa seguinte

Rejeite e peça correção se:
- **Faltar linha** de algum estudo, ou se a tabela não estiver em TSV com o cabeçalho exato. Correção: "Your table is missing study n=X / does not follow the exact header. Return the full table again in the required format, nothing else."
- **Houver citação sem página**, ou que você não acha no PDF (procure com Ctrl+F um trecho de 4–6 palavras). Correção: "The quote for n=X, field Y, is not in the PDF. Copy a verbatim quote from the PDF with its page number, or write NOT FOUND."
- **A justificativa vier da revisão de literatura** ou de trabalhos futuros. Correção: "For n=X you used a sentence about other studies/future work. Use only what this study itself does in its methods and results."
- **O modelo trocar de arquivo** (por exemplo, atribuir ao n=13 o conteúdo de outro PDF). Correção: "Check the file names: each file starts with its study number. Re-do n=X using only file NN_...pdf."
- **O modelo disser que não consegue ler o PDF.** Não insista: anote em `A_notes` e passe para o próximo.

Antes de me mandar, confira por amostragem pelo menos 2 citações por lote no PDF.

## 7. Como isso entra no artigo (proposta, a decidir com a Silvana)

Texto possível para a seção 3.3, depois dos resultados: "Two further large language models ([ChatGPT model, date] and [Gemini model, date]) independently re-classified the sample from the full texts, blind to the existing coding, and then checked it; their disagreements with the coding were adjudicated by the first author." A declaração de IA também precisa citar os dois. Os números que vão para o artigo continuam sendo os da sua conferência.
