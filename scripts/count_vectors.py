import time
import pandas as pd
from Bio import Entrez
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results" / "vector_counts.csv"
OUT.parent.mkdir(exist_ok=True)

Entrez.email = "your@email.com"

vectors = {
    "Adenovirus": '(adenovirus[tiab] OR adenoviral[tiab])',
    "AAV": '("adeno-associated"[tiab] OR AAV[tiab])',
    "MVA": '("modified vaccinia Ankara"[tiab] OR MVA[tiab])',
    "VSV": '("vesicular stomatitis virus"[tiab] OR VSV[tiab])',
    "Lentivirus": '(lentivirus[tiab] OR lentiviral[tiab])',
}

years = range(2010, 2027)
rows = []

def get_count(q, tries=5):
    for attempt in range(tries):
        try:
            r = Entrez.read(Entrez.esearch(db="pubmed", term=q, retmax=0))
            return int(r["Count"])
        except Exception as e:
            print("  retry", attempt + 1, "-", type(e).__name__)
            time.sleep(3 * (attempt + 1))
    raise RuntimeError("Failed after several tries: " + q)


for name, term in vectors.items():
    for year in years:
        q = f'{term} AND vector*[tiab] AND vaccin*[tiab] AND {year}[dp]'
        count = get_count(q)
        rows.append({"vector": name, "year": year, "count": count})
        print(name, year, count)
        time.sleep(0.5)
    pd.DataFrame(rows).to_csv(OUT, index=False)
print("Done.")