"""Word frequency counts."""

from collections import Counter

from .tokenize import words

STOPWORDS = frozenset(
    "a an and are as at be by for from in is it of on or that the to was with".split()
)


def word_counts(text: str, skip_stopwords: bool = False) -> Counter[str]:
    """Count each word in ``text``, optionally skipping common stopwords."""
    tokens = words(text)
    if skip_stopwords:
        tokens = [token for token in tokens if token not in STOPWORDS]
    return Counter(tokens)


def top_words(text: str, n: int = 10) -> list[tuple[str, int]]:
    """Return the ``n`` most common non-stopword words and their counts."""
    return word_counts(text, skip_stopwords=True).most_common(n)
