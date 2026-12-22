"""Regenerate the comparative chart using the recorded notebook counts."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent


def main():
    with (ROOT / "results/original_token_counts.csv").open() as f:
        rows = list(csv.DictReader(f))
    names = [r["play"] for r in rows]
    kept = [int(r["retained_tokens"]) for r in rows]
    raw = [int(r["original_words"]) for r in rows]
    removed = [a-b for a,b in zip(raw, kept)]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.barh(names, kept, color="#244c72", label="Retained tokens")
    ax.barh(names, removed, left=kept, color="#ba8394", label="Removed during preprocessing")
    for i,(k,r) in enumerate(zip(kept,raw)):
        ax.text(k/2,i,f"{k:,}\n{100*k/r:.1f}% retained",ha="center",va="center",color="white",fontsize=10)
        ax.text(k+(r-k)/2,i,f"{r-k:,}",ha="center",va="center",fontsize=10)
        ax.text(r+250,i,f"{r:,}",va="center",fontsize=10)
    ax.invert_yaxis()
    ax.set(xlabel="Whitespace-delimited word count",title="Shakespeare · preprocessing reduces token volume")
    ax.set_xlim(0,max(raw)*1.16)
    ax.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,-.27),ncol=2)
    ax.spines[["top","right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT/"figures"/"recorded_token_reduction.png",dpi=180)
    plt.close(fig)
    print("Recorded-results chart updated.")


if __name__ == "__main__":
    main()
