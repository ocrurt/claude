"""textstats: small text-analysis utilities."""

from .frequency import top_words, word_counts
from .readability import flesch_reading_ease, syllables
from .report import Report, build_report
from .tokenize import sentences, words

__all__ = [
    "Report",
    "build_report",
    "flesch_reading_ease",
    "sentences",
    "syllables",
    "top_words",
    "word_counts",
    "words",
]
