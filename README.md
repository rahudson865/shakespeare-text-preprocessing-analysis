# Shakespeare — Text Preprocessing and Lexical Analysis

**Author:** Reese (Reezy) Hudson  
**Tools:** Python, NLTK, Porter Stemmer, WordNet, Matplotlib, WordCloud

## Project overview

This project examines how text preprocessing transforms unstructured documents into a representation suitable for natural language processing. Using three plays by William Shakespeare, the analysis compares the effects of case normalization, punctuation removal, stopword filtering, stemming, and lemmatization on the size and composition of the resulting token collections.

The original analysis was completed for undergraduate natural language programming coursework at the University of Tennessee, Knoxville. This repository preserves the original notebook, visualizations, and recorded results, while extending the workflow with reproducible comparative metrics, interpretable frequency tables, and configurable punctuation handling.

## Dataset

The analysis uses three texts from the [NLTK Gutenberg corpus](https://www.nltk.org/book/ch02.html):

| Play | NLTK file identifier | Original words |
|---|---|---:|
| Macbeth | shakespeare-macbeth.txt | 17,741 |
| Hamlet | shakespeare-hamlet.txt | 29,605 |
| Julius Caesar | shakespeare-caesar.txt | 20,459 |
| **Total** | | **67,805** |

The original word counts are transcribed from the notebook and use whitespace splitting, not linguistic word segmentation. Corpus files include text formatting and potentially other non-dialogue material. The NLTK corpus is downloaded at runtime; it is not bundled in this repository.

## Methodology

1. Convert the raw text to lowercase.
2. Delete ASCII punctuation and split the remaining text on whitespace.
3. Remove English stopwords using NLTK.
4. Compare two alternative morphological-normalization methods:
   - **Porter stemming:** reduce inflected words to algorithmic stems.
   - **WordNet lemmatization:** reduce words using WordNet's lexical information and its default noun setting.
5. Measure the number of retained tokens, unique terms, and normalized token frequencies.
6. Visualize high-frequency terms and compare vocabulary overlap across the three plays.

A separate comparison mode replaces punctuation with spaces rather than deleting it. This helps identify cases where punctuation deletion joins adjacent pieces of a word or neighboring tokens.

## Recorded results

### Token reduction

The original experiment produced the following results after cleaning and lemmatizing each play.

| Play | Original words | Retained tokens | Reduction |
|---|---:|---:|---:|
| Macbeth | 17,741 | 10,087 | 43.14% |
| Hamlet | 29,605 | 15,880 | 46.36% |
| Julius Caesar | 20,459 | 11,046 | 46.01% |
| **Combined** | **67,805** | **37,013** | **45.41%** |

![Recorded token reduction across the three plays](figures/recorded_token_reduction.png)

Overall, approximately 45% of whitespace-delimited terms were removed from the three texts. This reduction reflects the original pipeline's cleaning and filtering stages. Stemming and lemmatization transform individual tokens without eliminating them, so they can reduce the number of distinct terms even when the total number of retained tokens remains unchanged.

### Stemming versus lemmatization

The original notebook illustrates the distinction with four sample words:

| Original | Porter stem | WordNet lemma |
|---|---|---|
| running | run | running |
| jumps | jump | jump |
| easily | easili | easily |
| fairly | fairli | fairly |

Stemming is comparatively aggressive and may generate forms that are not standalone words. The original lemmatizer defaults to nouns, which explains why a verb form such as “running” may remain unchanged. A complete part-of-speech-aware lemmatization pipeline would require an additional tagging stage.

Both original Macbeth experiments retained 10,087 tokens. Their different token forms can nevertheless produce different frequency distributions and vocabulary sizes.

![Original Macbeth stemming dashboard](figures/original_macbeth_stem.png)

![Original Macbeth lemmatization dashboard](figures/original_macbeth_lemma.png)

### Comparing the plays

The archived dashboards show how the most common retained terms vary across texts. The word clouds provide a visual summary of token prominence, while the bar charts show the corresponding absolute frequencies.

![Original Hamlet dashboard](figures/original_hamlet_lemma.png)

![Original Julius Caesar dashboard](figures/original_julius_caesar_lemma.png)

High-frequency tokens can reflect character names, dramatic conventions, and repeated language; they do not independently establish a work's themes or literary meaning. Since the plays vary in length, the extended workflow reports per-1,000-token frequencies alongside raw counts.

## Reproducible analysis

Open the project directory, and create an isolated virtual environment if one is not already active:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

To regenerate the comparative chart using only the recorded original counts:

```bash
python report.py
```

To reproduce and extend the analysis on the three actual texts:

```bash
python analyze.py
```

NLTK automatically downloads the Gutenberg, WordNet, and English stopword resources. No model training or external API key is required. The live analysis writes all six play/method combinations to `results/live/`.

For an alternate punctuation policy:

```bash
python analyze.py --punctuation space --output results/boundary_comparison
```

To use previously cached NLTK data without downloading again:

```bash
python analyze.py --offline --output results/offline_run
```

Use a new output directory for each run to avoid mixing results.

### New outputs

- `preprocessing_summary.csv`: retained tokens, lexical diversity, and vocabulary consolidation.
- Six frequency tables: ranks, counts, and frequency per 1,000 retained tokens.
- Six frequency dashboards: comparable bar charts and deterministic word clouds.
- `vocabulary_comparison.png`: comparison of unique token counts under stemming and lemmatization.
- `vocabulary_overlap.csv`: pairwise Jaccard similarity between sets of retained terms.
- `run_metadata.json`: preprocessing options, library version, and SHA-256 hashes of the source texts and stopword list.

The original results are bundled. The extended NLTK corpus analysis requires a successful runtime download and is not presented as already executed.

### Tests

```bash
python -m unittest discover -s tests
```

Seven unit tests verify the preprocessing rules, token-versus-vocabulary reduction, deterministic frequency ordering, normalized frequencies, vocabulary overlap, and empty-input handling.

## Applications and limitations

The methods demonstrated here are foundational to search indexing, document classification, text mining, information retrieval, and other NLP applications. However, the original preprocessing is intentionally simple. Whitespace splitting, ASCII punctuation deletion, contemporary English stopwords, and noun-default lemmatization may handle Early Modern English imperfectly. Text headers and stage directions remain in the source, and names can dominate the frequency rankings. Word frequencies should therefore be interpreted as descriptive rather than definitive thematic evidence.

The aggregate original counts and four original dashboards are based on classroom outputs. Vocabulary comparisons and overlap measures are extensions supplied for new reproducible runs.

## Project structure

```text
.
├── docs/
│   └── data_dictionary.md
├── figures/
├── notebooks/original_preprocessing.ipynb
├── results/original_token_counts.csv
├── tests/test_preprocess.py
├── analyze.py
├── preprocess.py
├── report.py
├── requirements.txt
└── README.md
```

Original coursework: AI 102, Natural Language-based Programming Techniques, University of Tennessee, Knoxville, Spring 2026. Original instructor-defined lab objectives are retained in the notebook.

References: [NLTK Gutenberg corpus](https://www.nltk.org/book/ch02.html), [WordNet lemmatizer](https://www.nltk.org/api/nltk.stem.wordnet.html), and [Porter stemmer](https://www.nltk.org/api/nltk.stem.porter.html).
