from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "results" / "vector_counts.csv")

# تبدیل جدول بلند به جدولی که هر ناقل یک ستون دارد
pivot = df.pivot(index="year", columns="vector", values="count")

fig, ax = plt.subplots(figsize=(10, 6))
pivot.plot(ax=ax, marker="o")
ax.set_title("PubMed publications on viral-vector vaccines, 2010-2026")
ax.set_xlabel("Year (2026 is incomplete)")
ax.set_ylabel("Number of articles")
ax.grid(alpha=0.3)
ax.legend(title="Vector")
fig.tight_layout()
fig.savefig(ROOT / "results" / "vector_trends.png", dpi=200)
print("Saved results/vector_trends.png")