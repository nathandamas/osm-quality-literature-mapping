#!/usr/bin/env bash
# Reproduce the Level 2 coding, every number in the paper and Figures 1, 3 and 4 (plus the data for the QGIS map, Figure 2).
# Run from the repository root:  bash run_all.sh
set -euo pipefail
OUT=outputs
mkdir -p "$OUT/step1" "$OUT/final" qgis/dados
python code/level2/01_clean_and_code.py data/level2/notebook_extraction.xlsx "$OUT/step1"
python code/level2/02_match_level1.py data/level1/zotero_metadata.csv "$OUT/step1"
python code/level2/03_dedup_and_years.py "$OUT/step1" "$OUT/final" data/level1/level1_screening.csv data/level1/zotero_metadata.csv
python code/level2/04_paper_numbers.py "$OUT/final"            > "$OUT/paper_numbers.txt"
python code/level2/04_paper_numbers.py "$OUT/final" strict     > "$OUT/paper_numbers_strict.txt"
python code/figures/fig1_approach_by_year.py "$OUT/final"
python code/figures/fig3_parameter_lifecycle.py "$OUT/final"
python code/figures/fig4_heatmap_and_draft_map.py "$OUT/final"
python code/figures/build_map_data_for_qgis.py "$OUT/final" qgis/dados
python code/figures/export_figure_data_xlsx.py "$OUT/final" "$OUT/final/figure_data_and_charts.xlsx"
echo "Done. Numbers in $OUT/paper_numbers.txt; figures and their data workbook in $OUT/final; QGIS layer in qgis/dados."
