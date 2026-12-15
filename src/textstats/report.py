"""Combine the statistics into one report."""

from dataclasses import dataclass

from .frequency import top_words
from .readability import average_sentence_length, average_word_length, flesch_reading_ease
from .tokenize import sentences, words


@dataclass(frozen=True)
class Report:
    word_count: int
    sentence_count: int
    average_word_length: float
    average_sentence_length: float
    reading_ease: float
    top_words: list[tuple[str, int]]

    def format(self) -> str:
        """Render the report as plain text."""
        lines = [
            f"Words:              {self.word_count}",
            f"Sentences:          {self.sentence_count}",
            f"Avg word length:    {self.average_word_length:.2f}",
            f"Avg sentence length:{self.average_sentence_length:6.2f}",
            f"Flesch reading ease:{self.reading_ease:6.1f}",
            "Top words:",
        ]
        lines += [f"  {word:<15} {count}" for word, count in self.top_words]
        return "\n".join(lines)


def build_report(text: str, n: int = 5) -> Report:
    """Analyse ``text`` and return a :class:`Report`."""
    return Report(
        word_count=len(words(text)),
        sentence_count=len(sentences(text)),
        average_word_length=average_word_length(text),
        average_sentence_length=average_sentence_length(text),
        reading_ease=flesch_reading_ease(text),
        top_words=top_words(text, n),
    )
