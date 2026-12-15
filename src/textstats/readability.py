"""Readability statistics."""

from .tokenize import sentences, words

_VOWELS = "aeiouy"


def syllables(word: str) -> int:
    """Estimate the number of syllables in ``word``."""
    word = word.lower()
    count = 0
    previous_was_vowel = False
    for char in word:
        is_vowel = char in _VOWELS
        if is_vowel and not previous_was_vowel:
            count += 1
        previous_was_vowel = is_vowel
    if word.endswith("e") and count > 1:
        count -= 1
    return max(count, 1)


def average_word_length(text: str) -> float:
    """Return the mean number of letters per word."""
    tokens = words(text)
    return sum(len(token) for token in tokens) / len(tokens) if tokens else 0.0


def average_sentence_length(text: str) -> float:
    """Return the mean number of words per sentence."""
    parts = sentences(text)
    return len(words(text)) / len(parts) if parts else 0.0


def flesch_reading_ease(text: str) -> float:
    """Return the Flesch reading-ease score (higher is easier)."""
    tokens = words(text)
    if not tokens:
        return 0.0
    syllables_per_word = sum(syllables(token) for token in tokens) / len(tokens)
    return 206.835 - 1.015 * average_sentence_length(text) - 84.6 * syllables_per_word
