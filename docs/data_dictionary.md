# Data dictionary

## Source

Three Shakespeare texts from the NLTK Gutenberg corpus. Each play is loaded as raw text. The original study uses lowercase normalization, ASCII punctuation deletion, whitespace splitting, NLTK English stopwords, and one alternative morphological-reduction method at a time.

## Recorded counts

`results/original_token_counts.csv` contains one row per play from the original lemmatization experiments:

| Field | Definition |
|---|---|
| play | Human-readable title |
| original_words | Raw whitespace-separated count |
| retained_tokens | Count remaining after the original cleaning and reduction stages |
| reported_reduction_pct | Original notebook's percentage reduction rounded to two decimal places |

## New preprocessing summary

`results/live/preprocessing_summary.csv` contains one row per play and normalization method.

| Field | Definition |
|---|---|
| play | Stable identifier: macbeth, hamlet, or julius_caesar |
| method | stem (Porter) or lemma (WordNet, noun default) |
| original_words | Raw whitespace-separated count |
| cleaned_tokens | Tokens after lowercase normalization, punctuation processing, whitespace splitting, and stopword removal |
| final_tokens | Count after stemming or lemmatization |
| token_reduction_pct | 100 × (original words − final tokens) / original words |
| cleaned_vocabulary | Distinct cleaned tokens before morphological reduction |
| final_vocabulary | Distinct tokens after morphological reduction |
| vocabulary_reduction_pct | 100 × (cleaned vocabulary − final vocabulary) / cleaned vocabulary |
| type_token_ratio | Distinct final tokens divided by total final tokens |

Ratios and reduction percentages return zero for an empty denominator.

## Frequency tables

| Field | Definition |
|---|---|
| rank | Frequency rank, with alphabetical tie-breaking |
| token | Stemmed or lemmatized term |
| count | Occurrences of token in the processed text |
| per_1000 | Count divided by total retained tokens, multiplied by 1,000 |

## Vocabulary overlap

`vocabulary_overlap.csv` reports normalization method, first play identifier, second play identifier, and Jaccard similarity, defined as the number of distinct shared terms divided by the number of distinct terms in the union of the two vocabularies. Empty unions return zero. Similarity is descriptive, with larger values reflecting more shared vocabulary.

## Run metadata

`run_metadata.json` records the NLTK version, punctuation mode, stemming and lemmatization settings, English stopword count, stopword list hash, and hashes of raw source texts. These identify the data used in each run without redistributing the full source files.
