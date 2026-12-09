# Viral-Vector Vaccine Trends on PubMed (2010-2026)

How has research interest in viral vectors for vaccines changed over the last 15 years?
This project counts PubMed articles per year for five vector platforms and visualizes the trends.

![Overview of vector trends](results/vector_trends.png)

## Key findings

- **Adenovirus** is the most-studied vector throughout the period (about 105-160 articles per year before 2020).
- Adenovirus publications jumped from 132 (2020) to 380 (2021) and peaked at 507 in 2022, a pattern consistent with the COVID-19 vaccine era, then declined to 343 in 2023 and 259 in 2024.
- **AAV, MVA, VSV and lentivirus** stayed comparatively flat, at roughly 10-60 articles per year.

## Method

For each vector and year, the number of PubMed records was retrieved with Biopython's Entrez module (`esearch`, count only). Query structure:

```
<vector terms>[tiab] AND vector*[tiab] AND vaccin*[tiab] AND <year>[dp]
```

- `[tiab]`: title or abstract
- `[dp]`: date of publication
- Vector terms: adenovirus/adenoviral; adeno-associated/AAV; modified vaccinia Ankara/MVA; vesicular stomatitis virus/VSV; lentivirus/lentiviral

Data were retrieved in December 2026.

## Repository structure

```
scripts/count_vectors.py   # queries PubMed, writes results/vector_counts.csv
scripts/plot_trends.py     # builds results/vector_trends.png
scripts/test_pubmed.py     # quick connection test for the PubMed API
notebooks/explore_trends.ipynb   # step-by-step exploration
results/                   # CSV and figures
requirements.txt
```

## How to run

```
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python scripts/count_vectors.py
python scripts/plot_trends.py
```

Set your own e-mail in `Entrez.email` inside `count_vectors.py` (NCBI asks for this).

## Limitations

- 2026 is incomplete.
- Abbreviations such as MVA and VSV are ambiguous and may include some unrelated articles.
- Searching by publication year may count articles with separate online and print dates differently.
- Counts show publication volume, not research quality or impact.