"""Pure-Python preprocessing and descriptive statistics."""
from collections import Counter
import string


def clean_text(text, stopwords, punctuation="delete"):
    """Replicate original punctuation deletion or use a boundary-preserving alternative."""
    if punctuation == "delete":
        table = str.maketrans("", "", string.punctuation)
    elif punctuation == "space":
        table = str.maketrans(string.punctuation, " " * len(string.punctuation))
    else:
        raise ValueError("punctuation must be 'delete' or 'space'")
    return [word for word in text.lower().translate(table).split() if word not in stopwords]


def summarize(raw_text, cleaned, reduced):
    """Distinguish token removal from morphological vocabulary consolidation."""
    raw_count = len(raw_text.split())
    clean_count, final_count = len(cleaned), len(reduced)
    clean_vocab, final_vocab = len(set(cleaned)), len(set(reduced))
    return {
        "original_words": raw_count,
        "cleaned_tokens": clean_count,
        "final_tokens": final_count,
        "token_reduction_pct": 100 * (raw_count - final_count) / raw_count if raw_count else 0.0,
        "cleaned_vocabulary": clean_vocab,
        "final_vocabulary": final_vocab,
        "vocabulary_reduction_pct": 100 * (clean_vocab - final_vocab) / clean_vocab if clean_vocab else 0.0,
        "type_token_ratio": final_vocab / final_count if final_count else 0.0,
    }


def frequency_rows(tokens):
    """Return deterministic ranked counts and frequencies per 1,000 tokens."""
    counts = Counter(tokens)
    return [
        {"rank": i, "token": token, "count": count, "per_1000": count / len(tokens) * 1000}
        for i, (token, count) in enumerate(sorted(counts.items(), key=lambda v: (-v[1], v[0])), 1)
    ]


def jaccard_similarity(tokens_a, tokens_b):
    a, b = set(tokens_a), set(tokens_b)
    return len(a & b) / len(a | b) if a or b else 0.0
