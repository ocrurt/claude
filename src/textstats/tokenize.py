"""Split text into words and sentences."""

import re

_WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
_SENTENCE_END_RE = re.compile(r"(?<=[.!?])\s+")


def words(text: str) -> list[str]:
    """Return the lowercase words in ``text``."""
    return [match.group(0).lower() for match in _WORD_RE.finditer(text)]


def sentences(text: str) -> list[str]:
    """Return the non-empty sentences in ``text``."""
    parts = _SENTENCE_END_RE.split(text.strip())
    return [part.strip() for part in parts if part.strip()]
