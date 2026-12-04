"""Level 1 screening and priority score.
Headless export of the Level 1 Colab notebook (cells run in order; plotly/folium calls are mocked).
Usage: python level1_screening.py <full_zotero_export.csv>  -> writes ./outputs/
The full export includes abstracts and is not redistributed here; data/level1/level1_screening.csv is its output
with abstract-derived text columns removed."""

from unittest.mock import MagicMock
import matplotlib; matplotlib.use("Agg")
px=MagicMock(); go=MagicMock(); folium=MagicMock()
import pycountry
def display(*a,**k): pass
def Markdown(x): return x
import sys
CSV_PATH=sys.argv[1] if len(sys.argv)>1 else "zotero_export_full.csv"  # full Zotero CSV export, including abstracts (not redistributed)

# ---- cell 4
print("== cell 4")
# 0.1 Imports and folder setup

import os
import re
import math
import unicodedata
from pathlib import Path
from collections import Counter

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

try:
    pass
except Exception:
    display = print

OUTPUT_DIR = Path("outputs")
FIGURES_DIR = OUTPUT_DIR / "figures"
TABLES_DIR = OUTPUT_DIR / "tables"

OUTPUT_DIR.mkdir(exist_ok=True)
FIGURES_DIR.mkdir(exist_ok=True)
TABLES_DIR.mkdir(exist_ok=True)

pd.set_option("display.max_columns", 120)
pd.set_option("display.max_colwidth", 180)

print("Folders ready:")
print("-", OUTPUT_DIR)
print("-", FIGURES_DIR)
print("-", TABLES_DIR)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 7
print("== cell 7")
# 1.2 Robust CSV reader

def read_bibliographic_csv(path):
    encodings = ["utf-8-sig", "utf-8", "latin1", "cp1252"]
    separators = [",", ";", "\t"]

    for enc in encodings:
        for sep in separators:
            try:
                df_test = pd.read_csv(path, encoding=enc, sep=sep)
                if df_test.shape[1] > 3:
                    print(f"CSV read with encoding='{enc}' and separator='{sep}'")
                    return df_test
            except Exception:
                pass

    raise ValueError("Could not read the CSV file with the tested encodings and separators.")


df_raw = read_bibliographic_csv(CSV_PATH)

print(f"Raw records: {df_raw.shape[0]}")
print(f"Raw columns: {df_raw.shape[1]}")
display(df_raw.head())

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 8
print("== cell 8")
# 1.3 Clean column names

def clean_column_name(col):
    col = str(col).strip().lower()
    col = re.sub(r"[^a-z0-9]+", "_", col)
    col = re.sub(r"_+", "_", col)
    return col.strip("_")


df = df_raw.copy()
original_columns = list(df.columns)
df.columns = [clean_column_name(c) for c in df.columns]

column_mapping = pd.DataFrame({
    "original_column": original_columns,
    "clean_column": df.columns
})

display(column_mapping)
column_mapping.to_csv(TABLES_DIR / "column_mapping.csv", index=False)

print(f"Working dataframe created: {df.shape[0]} records, {df.shape[1]} columns")
print(df.columns.tolist()[:30])

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 9
print("== cell 9")
# 1.4 Basic validation

required_or_expected = {
    "key": ["key"],
    "item_type": ["item_type", "document_type", "type"],
    "year": ["publication_year", "year", "date"],
    "author": ["author", "creators"],
    "title": ["title"],
    "venue": ["publication_title", "conference_name", "book_title", "publisher"],
    "doi": ["doi"],
    "abstract": ["abstract_note", "abstract"],
    "manual_tags": ["manual_tags"],
    "automatic_tags": ["automatic_tags"]
}

rows = []
for field, candidates in required_or_expected.items():
    found = [c for c in candidates if c in df.columns]
    rows.append({
        "field": field,
        "candidate_columns": ", ".join(candidates),
        "found_columns": ", ".join(found),
        "present": len(found) > 0
    })

validation_fields = pd.DataFrame(rows)
display(validation_fields)
validation_fields.to_csv(TABLES_DIR / "initial_validation_fields.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 10
print("== cell 10")
# 1.5 General missing-value diagnostics

def is_non_empty(value):
    if pd.isna(value):
        return False
    return str(value).strip() != ""

important_columns = [
    "key", "item_type", "publication_year", "author", "title", "publication_title",
    "conference_name", "book_title", "publisher", "doi", "abstract_note", "manual_tags", "automatic_tags", "url"
]

missing_rows = []
for col in important_columns:
    if col in df.columns:
        n_missing = int((~df[col].apply(is_non_empty)).sum())
        missing_rows.append({
            "column": col,
            "present": True,
            "missing_count": n_missing,
            "missing_percent": round(100 * n_missing / len(df), 2)
        })
    else:
        missing_rows.append({
            "column": col,
            "present": False,
            "missing_count": None,
            "missing_percent": None
        })

missing_report = pd.DataFrame(missing_rows)
display(missing_report)
missing_report.to_csv(TABLES_DIR / "initial_missing_report.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 12
print("== cell 12")
# 2.1 Text cleaning utilities

def normalise_whitespace(text):
    if pd.isna(text):
        return ""
    text = str(text)
    text = text.replace("\n", " ").replace("\r", " ").replace("\t", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def remove_bibtex_braces(text):
    text = normalise_whitespace(text)
    return text.replace("{", "").replace("}", "")


def strip_accents(text):
    if pd.isna(text):
        return ""
    text = str(text)
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def normalise_for_matching(text):
    text = remove_bibtex_braces(text).lower()
    text = strip_accents(text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def normalise_doi(doi):
    doi = normalise_whitespace(doi).lower()
    doi = doi.replace("https://doi.org/", "")
    doi = doi.replace("http://doi.org/", "")
    doi = doi.replace("doi:", "")
    doi = doi.strip().rstrip(".")
    return doi


def safe_column(df_in, col, default=""):
    if col in df_in.columns:
        return df_in[col].fillna(default)
    return pd.Series([default] * len(df_in), index=df_in.index)


def first_existing_column(df_in, candidates):
    for col in candidates:
        if col in df_in.columns:
            return col
    return None


def first_non_empty(*values):
    for value in values:
        value = normalise_whitespace(value)
        if value:
            return value
    return ""

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 13
print("== cell 13")
# 2.2 Create cleaned dataframe and core fields

df_clean = df.copy()

title_col = first_existing_column(df_clean, ["title"])
doi_col = first_existing_column(df_clean, ["doi"])
abstract_col = first_existing_column(df_clean, ["abstract_note", "abstract"])
year_col = first_existing_column(df_clean, ["publication_year", "year"])
date_col = first_existing_column(df_clean, ["date", "publication_date"])
author_col = first_existing_column(df_clean, ["author", "creators"])

if title_col is None:
    raise ValueError("No title column was found.")

df_clean["title_original"] = safe_column(df_clean, title_col).apply(normalise_whitespace)
df_clean["title_clean"] = df_clean["title_original"].apply(remove_bibtex_braces)
df_clean["title_match_key"] = df_clean["title_clean"].apply(normalise_for_matching)

if doi_col:
    df_clean["doi_original"] = safe_column(df_clean, doi_col).apply(normalise_whitespace)
    df_clean["doi_clean"] = df_clean["doi_original"].apply(normalise_doi)
else:
    df_clean["doi_original"] = ""
    df_clean["doi_clean"] = ""

if abstract_col:
    df_clean["abstract_clean"] = safe_column(df_clean, abstract_col).apply(remove_bibtex_braces)
else:
    df_clean["abstract_clean"] = ""

if year_col:
    df_clean["year_clean"] = pd.to_numeric(df_clean[year_col], errors="coerce").astype("Int64")
else:
    df_clean["year_clean"] = pd.Series([pd.NA] * len(df_clean), dtype="Int64")

# If publication year is missing, try extracting year from date.
if date_col:
    year_from_date = pd.to_numeric(
        safe_column(df_clean, date_col).astype(str).str.extract(r"(\d{4})")[0],
        errors="coerce"
    ).astype("Int64")
    df_clean["year_clean"] = df_clean["year_clean"].fillna(year_from_date)

if author_col:
    df_clean["author_clean"] = safe_column(df_clean, author_col).apply(remove_bibtex_braces)
else:
    df_clean["author_clean"] = ""

print("Core fields created.")
display(df_clean[["title_clean", "author_clean", "year_clean", "doi_clean", "abstract_clean"]].head())

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 14
print("== cell 14")
# 2.3 Standardise document types, including Zotero camelCase values

def standardise_document_type(item_type):
    if pd.isna(item_type):
        return "unknown"

    original = str(item_type).strip()

    zotero_mapping = {
        "journalArticle": "journal_article",
        "conferencePaper": "conference_paper",
        "bookSection": "book_chapter",
        "book": "book",
        "thesis": "thesis",
        "report": "report",
        "webpage": "webpage",
        "preprint": "preprint",
        "dataset": "dataset",
        "document": "document",
        "manuscript": "manuscript",
        "presentation": "presentation",
        "magazineArticle": "magazine_article",
        "newspaperArticle": "newspaper_article"
    }

    if original in zotero_mapping:
        return zotero_mapping[original]

    norm = normalise_for_matching(original)
    mapping = {
        "journal article": "journal_article",
        "journalarticle": "journal_article",
        "article": "journal_article",
        "conference paper": "conference_paper",
        "conferencepaper": "conference_paper",
        "proceedings paper": "conference_paper",
        "book section": "book_chapter",
        "booksection": "book_chapter",
        "book chapter": "book_chapter",
        "chapter": "book_chapter",
        "book": "book",
        "thesis": "thesis",
        "dissertation": "thesis",
        "master thesis": "thesis",
        "phd thesis": "thesis",
        "report": "report",
        "technical report": "report",
        "web page": "webpage",
        "webpage": "webpage",
        "preprint": "preprint",
        "dataset": "dataset"
    }
    return mapping.get(norm, norm.replace(" ", "_") if norm else "unknown")


type_col = first_existing_column(df_clean, ["item_type", "document_type", "type", "reference_type", "publication_type"])
if type_col is None:
    raise ValueError("No document type column was found.")

df_clean["document_type_original"] = safe_column(df_clean, type_col).astype(str).str.strip()
df_clean["document_type_clean"] = df_clean["document_type_original"].apply(standardise_document_type)

doc_type_table = (
    df_clean.groupby(["document_type_original", "document_type_clean"])
    .size()
    .reset_index(name="count")
    .sort_values("count", ascending=False)
)

display(doc_type_table)
doc_type_table.to_csv(TABLES_DIR / "document_type_mapping.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 15
print("== cell 15")
# 2.4 Standardise venues

for col in ["publication_title", "conference_name", "book_title", "publisher"]:
    if col in df_clean.columns:
        df_clean[f"{col}_clean"] = df_clean[col].apply(remove_bibtex_braces)
    else:
        df_clean[f"{col}_clean"] = ""


df_clean["venue_clean"] = df_clean.apply(
    lambda row: first_non_empty(
        row.get("publication_title_clean", ""),
        row.get("conference_name_clean", ""),
        row.get("book_title_clean", ""),
        row.get("publisher_clean", "")
    ),
    axis=1
)

df_clean["venue_match_key"] = df_clean["venue_clean"].apply(normalise_for_matching)

venue_summary = (
    df_clean[df_clean["venue_clean"] != ""]
    .groupby("venue_clean")
    .size()
    .reset_index(name="count")
    .sort_values("count", ascending=False)
)

display(venue_summary.head(30))
venue_summary.to_csv(TABLES_DIR / "venue_summary.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 16
print("== cell 16")
# 2.5 Authors and tags

def split_authors(author_field):
    author_field = remove_bibtex_braces(author_field)
    if not author_field:
        return []
    return [a.strip() for a in author_field.split(";") if a.strip()]


def split_tags(tag_field):
    tag_field = remove_bibtex_braces(tag_field)
    if not tag_field:
        return []
    tags = re.split(r";|\||,", tag_field)
    tags = [normalise_whitespace(t).lower() for t in tags if normalise_whitespace(t)]
    return sorted(set(tags))


df_clean["author_list"] = df_clean["author_clean"].apply(split_authors)
df_clean["first_author"] = df_clean["author_list"].apply(lambda x: x[0] if len(x) > 0 else "")
df_clean["number_of_authors"] = df_clean["author_list"].apply(len)

for col in ["manual_tags", "automatic_tags"]:
    if col in df_clean.columns:
        df_clean[f"{col}_clean"] = df_clean[col].apply(remove_bibtex_braces)
        df_clean[f"{col}_list"] = df_clean[f"{col}_clean"].apply(split_tags)
    else:
        df_clean[f"{col}_clean"] = ""
        df_clean[f"{col}_list"] = [[] for _ in range(len(df_clean))]


df_clean["all_tag_list"] = df_clean.apply(
    lambda row: sorted(set(row["manual_tags_list"] + row["automatic_tags_list"])),
    axis=1
)
df_clean["all_tags_clean"] = df_clean["all_tag_list"].apply(lambda tags: "; ".join(tags))

print("Author and tag fields created.")
display(df_clean[["title_clean", "first_author", "number_of_authors", "all_tags_clean"]].head())

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 17
print("== cell 17")
# 2.6 Historical periods and combined text field

def assign_period(year):
    if pd.isna(year):
        return "unknown"
    year = int(year)
    if year <= 2010:
        return "2004-2010 | Early OSM/VGI quality assessment"
    elif year <= 2015:
        return "2011-2015 | Consolidation of quality indicators"
    elif year <= 2020:
        return "2016-2020 | Intrinsic indicators and OSM history"
    elif year <= 2026:
        return "2021-2026 | AI, ML, remote sensing and fitness-for-purpose"
    else:
        return "after 2026 | check year"


def build_text_for_analysis(row):
    fields = [
        row.get("title_clean", ""),
        row.get("abstract_clean", ""),
        row.get("all_tags_clean", ""),
        row.get("venue_clean", "")
    ]
    return " ".join([normalise_whitespace(f) for f in fields if normalise_whitespace(f)])


df_clean["historical_period"] = df_clean["year_clean"].apply(assign_period)
df_clean["text_for_analysis"] = df_clean.apply(build_text_for_analysis, axis=1)
df_clean["text_for_analysis_lower"] = df_clean["text_for_analysis"].str.lower()

df_clean["has_abstract"] = df_clean["abstract_clean"].apply(is_non_empty)
df_clean["has_doi"] = df_clean["doi_clean"].apply(is_non_empty)
df_clean["has_tags"] = df_clean["all_tag_list"].apply(lambda x: len(x) > 0)
df_clean["has_venue"] = df_clean["venue_clean"].apply(is_non_empty)

df_clean["text_length_characters"] = df_clean["text_for_analysis"].apply(len)

period_summary = df_clean.groupby("historical_period").size().reset_index(name="count")
display(period_summary)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 18
print("== cell 18")
# 2.7 Metadata completeness and duplicate flags

def metadata_completeness_score(row):
    score = 0
    if is_non_empty(row.get("title_clean", "")): score += 1
    if not pd.isna(row.get("year_clean", pd.NA)): score += 1
    if is_non_empty(row.get("author_clean", "")): score += 1
    if is_non_empty(row.get("venue_clean", "")): score += 1
    if is_non_empty(row.get("doi_clean", "")): score += 1
    if is_non_empty(row.get("abstract_clean", "")): score += 2
    if len(row.get("all_tag_list", [])) > 0: score += 1
    return score


df_clean["metadata_completeness_score"] = df_clean.apply(metadata_completeness_score, axis=1)
df_clean["metadata_status"] = pd.cut(
    df_clean["metadata_completeness_score"],
    bins=[-1, 3, 5, 8],
    labels=["weak_metadata", "moderate_metadata", "strong_metadata"]
)

df_clean["possible_duplicate_doi"] = False
df_clean.loc[
    (df_clean["doi_clean"] != "") & df_clean["doi_clean"].duplicated(keep=False),
    "possible_duplicate_doi"
] = True

df_clean["possible_duplicate_title"] = False
df_clean.loc[
    (df_clean["title_match_key"] != "") & df_clean["title_match_key"].duplicated(keep=False),
    "possible_duplicate_title"
] = True

metadata_summary = df_clean["metadata_status"].value_counts(dropna=False).reset_index()
metadata_summary.columns = ["metadata_status", "count"]
display(metadata_summary)

possible_duplicates = df_clean[df_clean["possible_duplicate_doi"] | df_clean["possible_duplicate_title"]]
print(f"Possible duplicate records: {len(possible_duplicates)}")
display(possible_duplicates[["title_clean", "year_clean", "doi_clean", "possible_duplicate_doi", "possible_duplicate_title"]].head(50))

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 19
print("== cell 19")
# 2.8 Export cleaned corpus

clean_path = OUTPUT_DIR / "corpus_step2_cleaned_metadata.csv"
df_clean.to_csv(clean_path, index=False)

compact_cols = [
    "key", "document_type_original", "document_type_clean", "title_clean", "author_clean", "first_author",
    "number_of_authors", "year_clean", "historical_period", "venue_clean", "doi_clean", "url",
    "abstract_clean", "all_tags_clean", "has_abstract", "has_doi", "has_tags", "has_venue",
    "metadata_completeness_score", "metadata_status", "possible_duplicate_doi", "possible_duplicate_title",
    "text_for_analysis"
]
compact_cols = [c for c in compact_cols if c in df_clean.columns]
compact_path = OUTPUT_DIR / "corpus_step2_cleaned_metadata_compact.csv"
df_clean[compact_cols].to_csv(compact_path, index=False)

print(f"Saved: {clean_path}")
print(f"Saved: {compact_path}")

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 21
print("== cell 21")
# 3.1 Publications per year and cumulative growth

year_counts = (
    df_clean.dropna(subset=["year_clean"])
    .groupby("year_clean")
    .size()
    .reset_index(name="publications")
    .sort_values("year_clean")
)
year_counts["cumulative_publications"] = year_counts["publications"].cumsum()

display(year_counts.tail(20))
year_counts.to_csv(TABLES_DIR / "publications_per_year.csv", index=False)

plt.figure(figsize=(10, 5))
plt.bar(year_counts["year_clean"].astype(int), year_counts["publications"])
plt.xlabel("Publication year")
plt.ylabel("Number of publications")
plt.title("OSM/VGI data quality literature by year")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_publications_per_year.png", dpi=300)
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(year_counts["year_clean"].astype(int), year_counts["cumulative_publications"], marker="o")
plt.xlabel("Publication year")
plt.ylabel("Cumulative number of publications")
plt.title("Cumulative growth of the corpus")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_cumulative_growth.png", dpi=300)
plt.show()

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 23
print("== cell 23")
# 3.2 Document types and venues

doc_type_counts = (
    df_clean.groupby("document_type_clean")
    .size()
    .reset_index(name="count")
    .sort_values("count", ascending=False)
)
display(doc_type_counts)
doc_type_counts.to_csv(TABLES_DIR / "document_type_counts.csv", index=False)

plt.figure(figsize=(9, 5))
plt.bar(doc_type_counts["document_type_clean"], doc_type_counts["count"])
plt.xlabel("Document type")
plt.ylabel("Number of records")
plt.title("Document types in the corpus")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_document_types.png", dpi=300)
plt.show()

venue_counts = (
    df_clean[df_clean["venue_clean"] != ""]
    .groupby("venue_clean")
    .size()
    .reset_index(name="count")
    .sort_values("count", ascending=False)
)
display(venue_counts.head(30))
venue_counts.to_csv(TABLES_DIR / "top_venues.csv", index=False)


# Interactive document-type chart
fig = px.bar(
    doc_type_counts,
    x="document_type_clean",
    y="count",
    title="Document types in the corpus",
    labels={
        "document_type_clean": "Document type",
        "count": "Number of records"
    }
)
fig.update_layout(template="plotly_white")
fig.show()
fig.write_html(FIGURES_DIR / "document_types_interactive.html")

# Interactive top venues (top 25)
venue_top25 = venue_counts.head(25).sort_values("count", ascending=True)
fig = px.bar(
    venue_top25,
    x="count",
    y="venue_clean",
    orientation="h",
    title="Top publication venues",
    labels={
        "venue_clean": "Venue",
        "count": "Number of records"
    }
)
fig.update_layout(template="plotly_white", height=700)
fig.show()
fig.write_html(FIGURES_DIR / "top_venues_interactive.html")

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 24
print("== cell 24")
# 3.3 Author occurrence table

author_rows = []
for idx, row in df_clean.iterrows():
    for author in row.get("author_list", []):
        author_rows.append({
            "record_index": idx,
            "author": author,
            "year_clean": row.get("year_clean", pd.NA),
            "title_clean": row.get("title_clean", "")
        })

authors_long = pd.DataFrame(author_rows)

if len(authors_long) > 0:
    top_authors = (
        authors_long.groupby("author")
        .size()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
    )
    display(top_authors.head(30))
    top_authors.to_csv(TABLES_DIR / "top_authors.csv", index=False)
else:
    print("No author information found.")

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 26
print("== cell 26")
# 4.1 Basic tokenisation

STOPWORDS = set(
    "a an and are as at be been by for from has have in into is it its of on or that the their this to using used use with within without based data information geographic geographical geography geospatial spatial osm openstreetmap vgi volunteered quality assessment analysis study paper research approach method methods results result map mapping maps gis".split()
)

# Include common non-informative terms from bibliographic abstracts.
STOPWORDS.update(["also", "can", "may", "however", "different", "several", "proposed", "provide", "provides", "show", "shows"])


def tokenize(text):
    text = normalise_for_matching(text)
    tokens = text.split()
    tokens = [t for t in tokens if len(t) >= 3 and t not in STOPWORDS]
    return tokens


df_clean["tokens"] = df_clean["text_for_analysis"].apply(tokenize)

all_tokens = [t for tokens in df_clean["tokens"] for t in tokens]
token_counts = pd.DataFrame(Counter(all_tokens).most_common(100), columns=["term", "count"])
display(token_counts.head(50))
token_counts.to_csv(TABLES_DIR / "top_terms_overall.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 27
print("== cell 27")
# 4.2 Selected terms over time

SELECTED_TERMS = {
    "completeness": ["completeness", "complete", "coverage"],
    "positional accuracy": ["positional accuracy", "geometric accuracy", "spatial accuracy", "position accuracy", "rmse"],
    "semantic accuracy": ["semantic accuracy", "semantics", "semantic", "ontology", "tagging", "tags"],
    "logical consistency": ["logical consistency", "topological consistency", "topology", "topological"],
    "temporal quality": ["temporal", "up to date", "up-to-date", "up-to-dateness", "currency", "history"],
    "intrinsic quality": ["intrinsic", "contributor", "contributors", "edit history", "changeset", "versions", "oshdb", "ohsome"],
    "machine learning": ["machine learning", "deep learning", "artificial intelligence", "neural network", "random forest", "classification", "prediction"],
    "remote sensing": ["remote sensing", "satellite imagery", "aerial imagery", "orthophoto", "image classification"]
}


def phrase_in_text(text, phrase):
    """Match a normalised phrase using word boundaries.

    This is especially important for short terms such as 'AI', which must not
    accidentally match words such as 'quality' or 'available'.
    """
    text_norm = normalise_for_matching(text)
    phrase_norm = normalise_for_matching(phrase)

    if not phrase_norm:
        return False

    pattern = r"(?<!\w)" + re.escape(phrase_norm) + r"(?!\w)"
    return re.search(pattern, text_norm) is not None


def contains_any_phrase(text, phrases):
    return any(phrase_in_text(text, phrase) for phrase in phrases)


def complete_year_category_grid(long_df, category_col, year_col="year_clean", count_col="count"):
    """Fill missing category/year combinations with zero for temporal plots."""
    if long_df.empty:
        return long_df.copy()

    years = sorted(long_df[year_col].dropna().astype(int).unique())
    categories = sorted(long_df[category_col].dropna().unique())

    grid = pd.MultiIndex.from_product(
        [years, categories],
        names=[year_col, category_col]
    ).to_frame(index=False)

    out = grid.merge(long_df, on=[year_col, category_col], how="left")
    out[count_col] = out[count_col].fillna(0).astype(int)
    return out.sort_values([category_col, year_col])


term_time_rows = []
for label, phrases in SELECTED_TERMS.items():
    flag = df_clean["text_for_analysis"].apply(lambda x: contains_any_phrase(x, phrases))
    temp = (
        df_clean.loc[flag & df_clean["year_clean"].notna()]
        .groupby("year_clean")
        .size()
        .reset_index(name="count")
    )
    for _, r in temp.iterrows():
        term_time_rows.append({
            "term_group": label,
            "year_clean": int(r["year_clean"]),
            "count": int(r["count"])
        })

term_time = pd.DataFrame(term_time_rows)
term_time = complete_year_category_grid(term_time, "term_group")
term_time.to_csv(TABLES_DIR / "selected_terms_over_time.csv", index=False)
display(term_time.head())

# Static figure for manuscript/export
plt.figure(figsize=(11, 6))
for label in SELECTED_TERMS.keys():
    s = term_time[term_time["term_group"] == label].sort_values("year_clean")
    if len(s) > 0:
        plt.plot(s["year_clean"], s["count"], marker="o", label=label)
plt.xlabel("Publication year")
plt.ylabel("Number of records mentioning term group")
plt.title("Selected terms over time")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_selected_terms_over_time.png", dpi=300)
plt.show()

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 30
print("== cell 30")
# 5.1 Dictionaries for quality dimensions

QUALITY_DIMENSIONS = {
    "positional_accuracy": [
        "positional accuracy", "spatial accuracy", "geometric accuracy", "position accuracy",
        "horizontal accuracy", "location accuracy", "rmse", "offset", "displacement", "geometric deviation"
    ],
    "completeness": [
        "completeness", "complete", "coverage", "missing", "omission", "commission", "road length",
        "feature count", "building completeness", "coverage completeness"
    ],
    "thematic_accuracy": [
        "thematic accuracy", "classification accuracy", "class accuracy", "attribute accuracy",
        "attribute correctness", "attribute quality", "tag accuracy", "tag correctness"
    ],
    "semantic_accuracy": [
        "semantic accuracy", "semantic quality", "semantics", "ontology", "ontological", "tagging", "tag", "tags",
        "classification scheme", "attribute matching", "semantic matching"
    ],
    "logical_consistency": [
        "logical consistency", "topological consistency", "topology", "topological", "connectivity", "network consistency",
        "overlap", "intersection", "self-intersection"
    ],
    "temporal_quality": [
        "temporal quality", "temporal accuracy", "up-to-date", "up to date", "up-to-dateness", "currency", "timeliness",
        "update", "history", "historical data", "freshness"
    ],
    "lineage": [
        "lineage", "source", "provenance", "data source", "origin", "traceability"
    ],
    "usability_fitness_for_purpose": [
        "usability", "fitness for purpose", "fitness-for-purpose", "fit for purpose", "suitability", "usefulness", "fitness"
    ],
    "uncertainty_trust_credibility": [
        "uncertainty", "trust", "trustworthiness", "credibility", "reliability", "reputation", "confidence"
    ]
}


def detect_dictionary_terms(text, dictionary):
    found = []
    for label, phrases in dictionary.items():
        if any(phrase_in_text(text, phrase) for phrase in phrases):
            found.append(label)
    return sorted(set(found))


def matched_terms_for_label(text, phrases):
    found = [phrase for phrase in phrases if phrase_in_text(text, phrase)]
    return sorted(set(found))


df_classified = df_clean.copy()
df_classified["quality_dimensions_detected"] = df_classified["text_for_analysis"].apply(
    lambda x: detect_dictionary_terms(x, QUALITY_DIMENSIONS)
)
df_classified["n_quality_dimensions_detected"] = df_classified["quality_dimensions_detected"].apply(len)

for label, phrases in QUALITY_DIMENSIONS.items():
    df_classified[f"qd_{label}"] = df_classified["text_for_analysis"].apply(lambda x: contains_any_phrase(x, phrases))
    df_classified[f"terms_qd_{label}"] = df_classified["text_for_analysis"].apply(lambda x: "; ".join(matched_terms_for_label(x, phrases)))

quality_counts = []
for label in QUALITY_DIMENSIONS.keys():
    quality_counts.append({"quality_dimension": label, "count": int(df_classified[f"qd_{label}"].sum())})
quality_counts = pd.DataFrame(quality_counts).sort_values("count", ascending=False)

display(quality_counts)
quality_counts.to_csv(TABLES_DIR / "quality_dimension_counts.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 31
print("== cell 31")
# 5.2 Quality dimensions over time

quality_time_rows = []

for label in QUALITY_DIMENSIONS.keys():
    temp = df_classified[
        df_classified[f"qd_{label}"] & df_classified["year_clean"].notna()
    ]
    counts = temp.groupby("year_clean").size().reset_index(name="count")

    for _, r in counts.iterrows():
        quality_time_rows.append({
            "quality_dimension": label,
            "year_clean": int(r["year_clean"]),
            "count": int(r["count"])
        })

quality_time = pd.DataFrame(quality_time_rows)
quality_time = complete_year_category_grid(quality_time, "quality_dimension")
quality_time.to_csv(TABLES_DIR / "quality_dimensions_over_time.csv", index=False)

# Static version
plt.figure(figsize=(11, 6))
for label in QUALITY_DIMENSIONS.keys():
    s = quality_time[
        quality_time["quality_dimension"] == label
    ].sort_values("year_clean")
    if len(s) > 0:
        plt.plot(s["year_clean"], s["count"], marker="o", label=label)

plt.xlabel("Publication year")
plt.ylabel("Number of records")
plt.title("Quality dimensions detected over time")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_quality_dimensions_over_time.png", dpi=300)
plt.show()

# Interactive version: click legend items to show/hide dimensions
fig = px.line(
    quality_time,
    x="year_clean",
    y="count",
    color="quality_dimension",
    markers=True,
    title="Quality dimensions evaluated over time",
    labels={
        "year_clean": "Year",
        "count": "Number of publications",
        "quality_dimension": "Quality dimension"
    }
)

fig.update_layout(
    hovermode="x unified",
    template="plotly_white",
    legend_title_text="Click to show/hide"
)

fig.show()
fig.write_html(FIGURES_DIR / "quality_dimensions_over_time_interactive.html")

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 33
print("== cell 33")
# 6.1 Assessment approach dictionaries

EXTRINSIC_TERMS = [
    "reference data", "reference dataset", "authoritative data", "official data", "ground truth", "benchmark",
    "comparison with", "compare with", "compared with", "national mapping", "nma", "ordnance survey",
    "tomtom", "navteq", "here maps", "cadastral", "orthophoto", "aerial imagery", "satellite imagery",
    "remote sensing", "gps tracks", "survey data", "field survey", "government data", "proprietary data"
]

INTRINSIC_TERMS = [
    "intrinsic", "history", "historical data", "edit history", "osm history", "oshdb", "ohsome",
    "changeset", "changesets", "version", "versions", "contributor", "contributors", "mapper", "mappers",
    "number of edits", "edit count", "user reputation", "reputation", "trust", "credibility", "metadata",
    "tag completeness", "tagging", "local knowledge", "crowd", "collective", "consensus"
]


def classify_assessment_approach(text):
    has_extrinsic = contains_any_phrase(text, EXTRINSIC_TERMS)
    has_intrinsic = contains_any_phrase(text, INTRINSIC_TERMS)

    if has_extrinsic and has_intrinsic:
        return "hybrid"
    if has_intrinsic:
        return "intrinsic"
    if has_extrinsic:
        return "extrinsic"
    return "unclear"


df_classified["has_extrinsic_terms"] = df_classified["text_for_analysis"].apply(lambda x: contains_any_phrase(x, EXTRINSIC_TERMS))
df_classified["has_intrinsic_terms"] = df_classified["text_for_analysis"].apply(lambda x: contains_any_phrase(x, INTRINSIC_TERMS))
df_classified["assessment_approach_auto"] = df_classified["text_for_analysis"].apply(classify_assessment_approach)

approach_counts = df_classified["assessment_approach_auto"].value_counts().reset_index()
approach_counts.columns = ["assessment_approach_auto", "count"]
display(approach_counts)
approach_counts.to_csv(TABLES_DIR / "assessment_approach_counts.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 34
print("== cell 34")
# 6.2 Assessment approach over time

approach_time = (
    df_classified.dropna(subset=["year_clean"])
    .groupby(["year_clean", "assessment_approach_auto"])
    .size()
    .reset_index(name="count")
)

approach_time["year_clean"] = approach_time["year_clean"].astype(int)
approach_time = complete_year_category_grid(
    approach_time,
    "assessment_approach_auto"
)

approach_time.to_csv(
    TABLES_DIR / "assessment_approach_over_time.csv",
    index=False
)

display(approach_time.head())

# Static version
pivot = approach_time.pivot(
    index="year_clean",
    columns="assessment_approach_auto",
    values="count"
).fillna(0)

plt.figure(figsize=(11, 6))
for col in pivot.columns:
    plt.plot(pivot.index.astype(int), pivot[col], marker="o", label=col)

plt.xlabel("Publication year")
plt.ylabel("Number of records")
plt.title("Extrinsic, intrinsic and hybrid assessment over time")
plt.legend()
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_assessment_approach_over_time.png", dpi=300)
plt.show()

# Interactive stacked bars
fig = px.bar(
    approach_time,
    x="year_clean",
    y="count",
    color="assessment_approach_auto",
    title="Extrinsic, intrinsic and hybrid assessment approaches over time",
    labels={
        "year_clean": "Year",
        "count": "Number of publications",
        "assessment_approach_auto": "Assessment approach"
    }
)

fig.update_layout(
    barmode="stack",
    template="plotly_white",
    legend_title_text="Click to show/hide"
)

fig.show()
fig.write_html(FIGURES_DIR / "assessment_approach_over_time_interactive.html")

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 36
print("== cell 36")
# 7.1 Intrinsic indicator dictionaries

INTRINSIC_INDICATORS = {
    "contributor_based": [
        "contributor", "contributors", "mapper", "mappers", "user", "users", "volunteer", "volunteers",
        "local knowledge", "experience", "reputation", "trust", "credibility"
    ],
    "edit_history_based": [
        "edit history", "history", "historical data", "osm history", "changeset", "changesets",
        "number of edits", "edit count", "edited", "version", "versions", "temporal evolution"
    ],
    "feature_history_based": [
        "feature history", "object history", "object version", "feature version", "lifetime", "age of feature",
        "feature age", "last edit", "last update"
    ],
    "tag_attribute_based": [
        "tag", "tags", "tagging", "attribute completeness", "attribute accuracy", "metadata", "key value", "key-value",
        "missing tags", "tag completeness"
    ],
    "spatial_context_based": [
        "spatial context", "neighbourhood", "density", "urban", "rural", "population density", "road density",
        "building density", "land use", "poi density"
    ],
    "consensus_agreement_based": [
        "consensus", "agreement", "disagreement", "conflict", "multiple contributors", "collective", "crowd wisdom"
    ],
    "platform_history_tools": [
        "ohsome", "oshdb", "osm history", "full history", "history dump", "planet history"
    ]
}


df_classified["intrinsic_indicators_detected"] = df_classified["text_for_analysis"].apply(
    lambda x: detect_dictionary_terms(x, INTRINSIC_INDICATORS)
)
df_classified["n_intrinsic_indicators_detected"] = df_classified["intrinsic_indicators_detected"].apply(len)

for label, phrases in INTRINSIC_INDICATORS.items():
    df_classified[f"ii_{label}"] = df_classified["text_for_analysis"].apply(lambda x: contains_any_phrase(x, phrases))
    df_classified[f"terms_ii_{label}"] = df_classified["text_for_analysis"].apply(lambda x: "; ".join(matched_terms_for_label(x, phrases)))

intrinsic_indicator_counts = []
for label in INTRINSIC_INDICATORS.keys():
    intrinsic_indicator_counts.append({"intrinsic_indicator_family": label, "count": int(df_classified[f"ii_{label}"].sum())})
intrinsic_indicator_counts = pd.DataFrame(intrinsic_indicator_counts).sort_values("count", ascending=False)

display(intrinsic_indicator_counts)
intrinsic_indicator_counts.to_csv(TABLES_DIR / "intrinsic_indicator_counts.csv", index=False)


# Intrinsic indicator families over time
intrinsic_time_rows = []

for label in INTRINSIC_INDICATORS.keys():
    temp = df_classified[
        df_classified[f"ii_{label}"] & df_classified["year_clean"].notna()
    ]
    counts = temp.groupby("year_clean").size().reset_index(name="count")

    for _, r in counts.iterrows():
        intrinsic_time_rows.append({
            "intrinsic_indicator_family": label,
            "year_clean": int(r["year_clean"]),
            "count": int(r["count"])
        })

intrinsic_time = pd.DataFrame(intrinsic_time_rows)
intrinsic_time = complete_year_category_grid(
    intrinsic_time,
    "intrinsic_indicator_family"
)
intrinsic_time.to_csv(
    TABLES_DIR / "intrinsic_indicators_over_time.csv",
    index=False
)

fig = px.line(
    intrinsic_time,
    x="year_clean",
    y="count",
    color="intrinsic_indicator_family",
    markers=True,
    title="Intrinsic quality indicator families over time",
    labels={
        "year_clean": "Year",
        "count": "Number of publications",
        "intrinsic_indicator_family": "Intrinsic indicator family"
    }
)

fig.update_layout(
    hovermode="x unified",
    template="plotly_white",
    legend_title_text="Click to show/hide"
)

fig.show()
fig.write_html(FIGURES_DIR / "intrinsic_indicators_over_time_interactive.html")

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 38
print("== cell 38")
# 8.1 AI/ML dictionaries and role classification

AI_ML_TERMS = {
    "machine_learning": ["machine learning", "random forest", "support vector", "svm", "xgboost", "classification model", "prediction model"],
    "deep_learning": ["deep learning", "cnn", "convolutional", "neural network", "u-net", "unet", "transformer"],
    "computer_vision": ["computer vision", "image segmentation", "object detection", "feature extraction"],
    "remote_sensing": ["remote sensing", "satellite imagery", "aerial imagery", "orthophoto", "landsat", "sentinel", "imagery"],
    "artificial_intelligence": ["artificial intelligence", "ai", "generative ai", "large language model", "llm"],
    "data_enrichment_validation": ["enrichment", "validation", "automatic validation", "quality prediction", "quality assessment", "data improvement"]
}


df_classified["ai_ml_categories_detected"] = df_classified["text_for_analysis"].apply(
    lambda x: detect_dictionary_terms(x, AI_ML_TERMS)
)
df_classified["n_ai_ml_categories_detected"] = df_classified["ai_ml_categories_detected"].apply(len)
df_classified["ai_ml_related_auto"] = df_classified["n_ai_ml_categories_detected"] > 0

for label, phrases in AI_ML_TERMS.items():
    df_classified[f"ai_{label}"] = df_classified["text_for_analysis"].apply(lambda x: contains_any_phrase(x, phrases))

ai_counts = []
for label in AI_ML_TERMS.keys():
    ai_counts.append({"ai_ml_category": label, "count": int(df_classified[f"ai_{label}"].sum())})
ai_counts = pd.DataFrame(ai_counts).sort_values("count", ascending=False)

display(ai_counts)
ai_counts.to_csv(TABLES_DIR / "ai_ml_category_counts.csv", index=False)

ai_related_papers = df_classified[df_classified["ai_ml_related_auto"]][[
    "key", "title_clean", "author_clean", "year_clean", "venue_clean", "ai_ml_categories_detected", "quality_dimensions_detected", "assessment_approach_auto", "abstract_clean"
]].sort_values("year_clean")
display(ai_related_papers.tail(30))
ai_related_papers.to_csv(TABLES_DIR / "ai_ml_related_papers.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 39
print("== cell 39")
# 8.2 AI/ML over time

ai_time = (
    df_classified[df_classified["ai_ml_related_auto"] & df_classified["year_clean"].notna()]
    .groupby("year_clean")
    .size()
    .reset_index(name="ai_ml_related_records")
)
ai_time.to_csv(TABLES_DIR / "ai_ml_over_time.csv", index=False)

display(ai_time.tail(20))

plt.figure(figsize=(10, 5))
plt.bar(ai_time["year_clean"].astype(int), ai_time["ai_ml_related_records"])
plt.xlabel("Publication year")
plt.ylabel("AI/ML-related records")
plt.title("AI/ML-related OSM/VGI quality literature over time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FIGURES_DIR / "fig_ai_ml_over_time.png", dpi=300)
plt.show()

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 42
print("== cell 42")
# 9.1 Build text used for study-area detection

df_classified["study_area_text"] = (
    df_classified["title_clean"].fillna("") + " " +
    df_classified["abstract_clean"].fillna("") + " " +
    df_classified["all_tags_clean"].fillna("")
).str.lower()

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 43
print("== cell 43")
# 9.2 Country dictionary and display-name harmonisation

COUNTRY_NAME_NORMALISATION = {
    "Iran, Islamic Republic of": "Iran",
    "Iran, Islamic Republic": "Iran",
    "Islamic Republic of Iran": "Iran",
    "Iran (Islamic Republic of)": "Iran",
    "Taiwan, Province of China": "Taiwan",
    "Taiwan, Province Of China": "Taiwan",
    "Taiwan (Province of China)": "Taiwan",
    "Taiwan": "Taiwan",
    "Korea, Republic of": "South Korea",
    "Korea, Democratic People's Republic of": "North Korea",
    "Russian Federation": "Russia",
    "United States of America": "United States",
    "United Kingdom of Great Britain and Northern Ireland": "United Kingdom",
    "Viet Nam": "Vietnam",
    "Bolivia, Plurinational State of": "Bolivia",
    "Venezuela, Bolivarian Republic of": "Venezuela",
    "Moldova, Republic of": "Moldova",
    "Tanzania, United Republic of": "Tanzania",
    "Syrian Arab Republic": "Syria",
    "Lao People's Democratic Republic": "Laos",
    "Czechia": "Czech Republic"
}


def normalise_country_name(country):
    if pd.isna(country):
        return ""
    country = str(country).strip()
    return COUNTRY_NAME_NORMALISATION.get(country, country)


country_terms = {}

for country in pycountry.countries:
    display_name = normalise_country_name(country.name)

    names = {country.name.lower()}

    if hasattr(country, "official_name"):
        names.add(country.official_name.lower())

    if hasattr(country, "common_name"):
        names.add(country.common_name.lower())

    country_terms.setdefault(display_name, [])
    country_terms[display_name] = sorted(
        set(country_terms[display_name] + list(names))
    )


manual_country_variants = {
    "Iran": ["iran", "islamic republic of iran"],
    "Taiwan": ["taiwan"],
    "United States": ["united states", "united states of america", "usa", "u.s.", "u.s.a."],
    "United Kingdom": ["united kingdom", "uk", "u.k.", "great britain", "britain", "england", "scotland", "wales"],
    "Brazil": ["brazil", "brasil"],
    "China": ["china", "chinese", "beijing", "shanghai"],
    "Germany": ["germany", "german", "deutschland"],
    "Netherlands": ["netherlands", "the netherlands", "dutch"],
    "Czech Republic": ["czech republic", "czechia"],
    "Russia": ["russia", "russian federation"],
    "South Korea": ["south korea", "republic of korea"]
}

for country, variants in manual_country_variants.items():
    country_terms.setdefault(country, [])
    country_terms[country] = sorted(
        set(country_terms[country] + variants)
    )

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 44
print("== cell 44")
# 9.3 Detect countries and broad regions

def find_country_mentions(text, dictionary):
    text = "" if pd.isna(text) else str(text).lower()
    found = []

    for country, terms in dictionary.items():
        for term in terms:
            term = term.lower().strip()

            # Avoid highly ambiguous two-letter abbreviations.
            if len(term) <= 2:
                continue

            pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"

            if re.search(pattern, text):
                found.append(country)
                break

    return sorted(set(found))


global_terms = [
    "global",
    "worldwide",
    "world-wide",
    "world scale",
    "planetary scale",
    "across the world"
]

region_terms = {
    "Europe": ["europe", "european"],
    "Africa": ["africa", "african"],
    "Asia": ["asia", "asian"],
    "Latin America": ["latin america", "south america", "central america"],
    "North America": ["north america"],
    "Oceania": ["oceania"],
    "Middle East": ["middle east"],
    "Global South": ["global south"]
}


def find_terms(text, dictionary):
    text = "" if pd.isna(text) else str(text).lower()
    found = []

    for label, terms in dictionary.items():
        for term in terms:
            pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"
            if re.search(pattern, text):
                found.append(label)
                break

    return sorted(set(found))


df_classified["study_countries_detected"] = df_classified["study_area_text"].apply(
    lambda x: find_country_mentions(x, country_terms)
)

df_classified["n_study_countries_detected"] = df_classified[
    "study_countries_detected"
].apply(len)

df_classified["has_study_country_detected"] = (
    df_classified["n_study_countries_detected"] > 0
)

df_classified["global_study_detected"] = df_classified[
    "study_area_text"
].apply(
    lambda text: any(
        re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text)
        for term in global_terms
    )
)

df_classified["study_regions_detected"] = df_classified[
    "study_area_text"
].apply(
    lambda x: find_terms(x, region_terms)
)


def classify_study_area(row):
    if row["global_study_detected"]:
        return "global"
    if row["n_study_countries_detected"] > 1:
        return "multi-country"
    if row["n_study_countries_detected"] == 1:
        return "country"
    if len(row["study_regions_detected"]) > 0:
        return "region"
    return "not detected"


df_classified["study_area_category"] = df_classified.apply(
    classify_study_area,
    axis=1
)

study_area_summary = (
    df_classified["study_area_category"]
    .value_counts()
    .reset_index()
)
study_area_summary.columns = ["study_area_category", "count"]
display(study_area_summary)
study_area_summary.to_csv(
    TABLES_DIR / "study_area_detection_summary.csv",
    index=False
)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 45
print("== cell 45")
# 9.4 Aggregate detected study countries

country_rows = []

for _, row in df_classified.iterrows():
    for country in row["study_countries_detected"]:
        country_rows.append({
            "key": row.get("key", ""),
            "title_clean": row.get("title_clean", ""),
            "year_clean": row.get("year_clean", pd.NA),
            "country": country,
            "assessment_approach": row.get("assessment_approach_auto", ""),
            "quality_dimensions_detected": row.get("quality_dimensions_detected", []),
            "ai_ml_detected": row.get("ai_ml_related_auto", False)
        })

study_country_long = pd.DataFrame(country_rows)

if study_country_long.empty:
    country_counts = pd.DataFrame(
        columns=["country", "n_publications", "first_year", "last_year"]
    )
else:
    country_counts = (
        study_country_long
        .groupby("country")
        .agg(
            n_publications=("title_clean", "count"),
            first_year=("year_clean", "min"),
            last_year=("year_clean", "max")
        )
        .reset_index()
        .sort_values("n_publications", ascending=False)
    )

display(country_counts.head(40))
study_country_long.to_csv(
    TABLES_DIR / "study_country_mentions_long.csv",
    index=False
)
country_counts.to_csv(
    TABLES_DIR / "study_country_counts.csv",
    index=False
)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 50
print("== cell 50")
# 10.1 Candidate scoring

# Citation columns may exist if the CSV was enriched earlier. If not, the score will not use citations.
possible_citation_cols = ["final_citation_count", "openalex_cited_by_count", "citation_count", "citations"]
citation_col = first_existing_column(df_classified, possible_citation_cols)

if citation_col:
    df_classified["citation_count_for_score"] = pd.to_numeric(df_classified[citation_col], errors="coerce")
    # Robust percentile rank; missing citations receive 0.
    df_classified["citation_percentile"] = df_classified["citation_count_for_score"].rank(pct=True).fillna(0)
else:
    df_classified["citation_count_for_score"] = pd.NA
    df_classified["citation_percentile"] = 0

# Core scores
# Intrinsic candidates should be prominent because the manuscript aims to refine intrinsic quality parameters.
df_classified["score_intrinsic"] = (
    (df_classified["assessment_approach_auto"].isin(["intrinsic", "hybrid"]).astype(int) * 2) +
    df_classified["n_intrinsic_indicators_detected"].clip(upper=4)
)

df_classified["score_quality_dimensions"] = df_classified["n_quality_dimensions_detected"].clip(upper=4)
df_classified["score_ai_ml"] = df_classified["n_ai_ml_categories_detected"].clip(upper=3)
df_classified["score_citations"] = (df_classified["citation_percentile"] * 2).round(2)

# Foundational papers before or around 2015 can be important even if they are not AI-related.
df_classified["score_foundational"] = np.where(df_classified["year_clean"].notna() & (df_classified["year_clean"] <= 2015), 1, 0)

# Final prioritisation score.
df_classified["level2_priority_score"] = (
    df_classified["score_intrinsic"] * 2 +
    df_classified["score_quality_dimensions"] +
    df_classified["score_ai_ml"] +
    df_classified["score_citations"] +
    df_classified["score_foundational"]
)


def assign_level2_priority(score):
    if score >= 9:
        return "high"
    if score >= 6:
        return "medium"
    return "low"


def build_level2_reason(row):
    reasons = []
    if row["assessment_approach_auto"] in ["intrinsic", "hybrid"]:
        reasons.append(f"assessment approach: {row['assessment_approach_auto']}")
    if len(row["intrinsic_indicators_detected"]) > 0:
        reasons.append("intrinsic indicators: " + ", ".join(row["intrinsic_indicators_detected"]))
    if len(row["quality_dimensions_detected"]) > 0:
        reasons.append("quality dimensions: " + ", ".join(row["quality_dimensions_detected"]))
    if len(row["ai_ml_categories_detected"]) > 0:
        reasons.append("AI/ML: " + ", ".join(row["ai_ml_categories_detected"]))
    if row.get("score_foundational", 0) == 1:
        reasons.append("foundational/early-period paper")
    return "; ".join(reasons)


df_classified["level2_priority"] = df_classified["level2_priority_score"].apply(assign_level2_priority)
df_classified["level2_reason"] = df_classified.apply(build_level2_reason, axis=1)

level2_candidates = df_classified[[
    "key", "title_clean", "author_clean", "year_clean", "venue_clean", "document_type_clean", "doi_clean", "url",
    "quality_dimensions_detected", "assessment_approach_auto", "intrinsic_indicators_detected", "ai_ml_categories_detected",
    "level2_priority_score", "level2_priority", "level2_reason", "abstract_clean"
]].sort_values(["level2_priority_score", "year_clean"], ascending=[False, True])

display(level2_candidates.head(80))
level2_candidates.to_csv(TABLES_DIR / "subset_level2_candidates.csv", index=False)

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 51
print("== cell 51")
# 10.2 Analytical candidate subsets A, B and C

subset_A_intrinsic = level2_candidates[
    level2_candidates["assessment_approach_auto"].isin(["intrinsic", "hybrid"])
].copy()

subset_B_extrinsic_classics = level2_candidates[
    (level2_candidates["assessment_approach_auto"] == "extrinsic") &
    (level2_candidates["year_clean"].notna()) &
    (level2_candidates["year_clean"] <= 2015)
].copy()

subset_C_ai_ml = level2_candidates[
    level2_candidates["ai_ml_categories_detected"].apply(lambda x: len(x) > 0)
].copy()

subset_A_intrinsic.to_csv(TABLES_DIR / "subset_A_intrinsic_quality_candidates.csv", index=False)
subset_B_extrinsic_classics.to_csv(TABLES_DIR / "subset_B_extrinsic_classic_candidates.csv", index=False)
subset_C_ai_ml.to_csv(TABLES_DIR / "subset_C_ai_ml_candidates.csv", index=False)

print("Subset A — intrinsic/hybrid candidates:", len(subset_A_intrinsic))
print("Subset B — extrinsic classic candidates:", len(subset_B_extrinsic_classics))
print("Subset C — AI/ML candidates:", len(subset_C_ai_ml))

display(subset_A_intrinsic.head(30))

import matplotlib.pyplot as _p; _p.close("all")

# ---- cell 52
print("== cell 52")
# 10.3 Export Level 2 corpus candidates with Zotero metadata and attachment paths preserved

# These exports retain ALL columns in df_classified, including the original
# Zotero fields (e.g. file_attachments) when they were present in the input CSV.
level2_full = df_classified.sort_values(
    ["level2_priority_score", "year_clean"],
    ascending=[False, True]
).copy()

# Add blank columns for the manual/full-text phase.
for col in [
    "level2_manual_decision",
    "level2_manual_notes",
    "pdf_available",
    "full_text_reviewed",
    "intrinsic_indicators_confirmed",
    "quality_dimensions_confirmed",
    "assessment_approach_confirmed",
    "ai_ml_role_confirmed"
]:
    if col not in level2_full.columns:
        level2_full[col] = ""

level2_high = level2_full[
    level2_full["level2_priority"] == "high"
].copy()

level2_high_medium = level2_full[
    level2_full["level2_priority"].isin(["high", "medium"])
].copy()

level2_all_path = OUTPUT_DIR / "corpus_level2_candidates_all.csv"
level2_high_path = OUTPUT_DIR / "corpus_level2_candidates_high.csv"
level2_high_medium_path = OUTPUT_DIR / "corpus_level2_candidates_high_medium.csv"

level2_full.to_csv(level2_all_path, index=False, encoding="utf-8-sig")
level2_high.to_csv(level2_high_path, index=False, encoding="utf-8-sig")
level2_high_medium.to_csv(
    level2_high_medium_path,
    index=False,
    encoding="utf-8-sig"
)

print("Level 2 exports:")
print(f"- All scored records: {len(level2_full)} -> {level2_all_path}")
print(f"- High priority: {len(level2_high)} -> {level2_high_path}")
print(
    f"- High + medium priority: {len(level2_high_medium)} "
    f"-> {level2_high_medium_path}"
)

# Check whether attachment paths were preserved.
attachment_col = first_existing_column(
    level2_full,
    ["file_attachments", "attachments"]
)

if attachment_col:
    print(f"Attachment-path column preserved: {attachment_col}")
    print(
        "High-priority records with attachment information:",
        level2_high[attachment_col].notna().sum(),
        "of",
        len(level2_high)
    )
else:
    print(
        "WARNING: no attachment-path column was found. "
        "If needed, merge these exports with the original Zotero CSV using key/DOI/title."
    )

import matplotlib.pyplot as _p; _p.close("all")
