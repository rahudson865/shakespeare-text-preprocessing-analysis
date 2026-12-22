"""Reproduce and extend the Shakespeare text preprocessing experiment."""
import argparse
import csv
import hashlib
import json
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from preprocess import clean_text, summarize, frequency_rows, jaccard_similarity

PLAYS = {
    "macbeth": ("Macbeth", "shakespeare-macbeth.txt"),
    "hamlet": ("Hamlet", "shakespeare-hamlet.txt"),
    "julius_caesar": ("Julius Caesar", "shakespeare-caesar.txt"),
}


def write_csv(path, rows):
    if not rows:
        raise ValueError(f"No rows for {path}")
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def dashboard(rows, title, path):
    from wordcloud import WordCloud
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.6),
                                   gridspec_kw={"width_ratios": [1, 1.35]})
    top = rows[:20][::-1]
    ax1.barh([r["token"] for r in top], [r["count"] for r in top], color="#244c72")
    ax1.set(xlabel="Occurrences", title="20 most frequent tokens")
    ax1.spines[["top", "right"]].set_visible(False)
    ax2.imshow(WordCloud(width=900, height=600, background_color="white",
                        random_state=42, colormap="cividis", collocations=False)
               .generate_from_frequencies({r["token"]:r["count"] for r in rows}),
               interpolation="bilinear")
    ax2.set_title("Frequency-weighted word cloud")
    ax2.axis("off")
    fig.suptitle(title, fontsize=16, fontweight="bold")
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def comparison(summary, path):
    fig, ax = plt.subplots(figsize=(9, 4.7))
    x = np.arange(len(PLAYS))
    for offset, method, label, color in [(-.18,"stem","Porter stemming","#244c72"),
                                          (.18,"lemma","WordNet lemmatization","#894055")]:
        values = [next(r["final_vocabulary"] for r in summary
                       if r["play"] == play and r["method"] == method) for play in PLAYS]
        bars = ax.bar(x + offset, values, width=.36, label=label, color=color)
        ax.bar_label(bars, padding=3, fmt="%d")
    ax.set(xticks=x, xticklabels=[v[0] for v in PLAYS.values()],
           ylabel="Unique retained tokens", title="Morphological normalization · vocabulary size")
    ax.legend(frameon=False)
    ax.spines[["top","right"]].set_visible(False)
    ax.margins(y=.15)
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results/live"))
    parser.add_argument("--punctuation", choices=("delete","space"), default="delete",
                        help="Original method deletes ASCII punctuation; space preserves boundaries.")
    parser.add_argument("--offline", action="store_true", help="Use already cached NLTK corpora only.")
    args = parser.parse_args()

    import nltk
    from nltk.corpus import gutenberg, stopwords, wordnet
    from nltk.stem import PorterStemmer, WordNetLemmatizer

    if not args.offline:
        for resource in ("gutenberg", "stopwords", "wordnet"):
            if not nltk.download(resource, quiet=True, raise_on_error=True):
                raise SystemExit(f"NLTK data download failed: {resource}")
    try:
        stops = set(stopwords.words("english"))
        wordnet.ensure_loaded()
        texts = {key: gutenberg.raw(fileid) for key, (_, fileid) in PLAYS.items()}
    except LookupError as exc:
        raise SystemExit("Required NLTK data is missing. Run without --offline.") from exc

    target = args.output
    if target.exists() and any(target.iterdir()):
        parser.error("output directory is not empty; choose another --output")
    target.mkdir(parents=True, exist_ok=True)
    summary = []
    tokens_by_method = {}
    reducers = {"stem": PorterStemmer().stem, "lemma": WordNetLemmatizer().lemmatize}
    for key, (title, _) in PLAYS.items():
        raw = texts[key]
        clean = clean_text(raw, stops, punctuation=args.punctuation)
        for method, reduce in reducers.items():
            tokens = [reduce(word) for word in clean]
            tokens_by_method[(key, method)] = tokens
            row = {"play": key, "method": method, **summarize(raw, clean, tokens)}
            summary.append(row)
            freq = frequency_rows(tokens)
            write_csv(target / f"{key}_{method}_frequencies.csv", freq)
            dashboard(freq, f"{title} · {'Porter stemming' if method == 'stem' else 'WordNet lemmatization'}",
                      target / f"{key}_{method}_dashboard.png")
            print(f"{title} {method}: {row['final_tokens']:,} tokens, "
                  f"{row['final_vocabulary']:,} unique terms", flush=True)

    write_csv(target / "preprocessing_summary.csv", summary)
    comparison(summary, target / "vocabulary_comparison.png")
    overlaps = []
    for method in reducers:
        for a, b in combinations(PLAYS, 2):
            overlaps.append({"method": method, "play_a": a, "play_b": b,
                             "jaccard_similarity": jaccard_similarity(
                                 tokens_by_method[(a, method)], tokens_by_method[(b, method)])})
    write_csv(target / "vocabulary_overlap.csv", overlaps)
    metadata = {"nltk_version": nltk.__version__, "punctuation": args.punctuation,
                "lemma_pos": "n (default)", "stemmer": "PorterStemmer (default)",
                "stopword_count": len(stops),
                "stopword_sha256": hashlib.sha256("\n".join(sorted(stops)).encode()).hexdigest(),
                "source_text_sha256": {k: hashlib.sha256(v.encode()).hexdigest() for k,v in texts.items()}}
    (target / "run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Results saved to {target.resolve()}")


if __name__ == "__main__":
    main()
