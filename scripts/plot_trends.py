from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec


ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "results" / "vector_counts.csv")

# تبدیل جدول بلند به جدولی که هر ناقل یک ستون دارد
pivot = df.pivot(index="year", columns="vector", values="count")

fig = plt.figure(figsize=(18, 9))
gs = gridspec.GridSpec(3, 4, figure=fig)

# سمت چپ: نمودار میله‌ای کلی
ax_bar = fig.add_subplot(gs[:, 0:2])
pivot.plot(kind="bar", ax=ax_bar, width=0.85)
ax_bar.set_title("All vectors, 2010-2026")
ax_bar.set_xlabel("Year (2026 is incomplete)")
ax_bar.set_ylabel("Number of articles")
ax_bar.legend(title="Vector")

# سمت راست: یک نمودار خطی برای هر ناقل
for i, vector in enumerate(pivot.columns):
    ax = fig.add_subplot(gs[i // 2, 2 + i % 2])
    ax.plot(pivot.index, pivot[vector], marker="o", color=f"C{i}")
    ax.set_title(vector)
    ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(ROOT / "results" / "vector_trends.png", dpi=200)
print("Saved results/vector_trends.png")