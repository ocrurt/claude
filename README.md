# claude

A small Python text-analysis library, `textstats`, used as a playground repository.

## Features

- Tokenize text into words and sentences
- Count word frequencies and find the most common words
- Compute readability statistics (average word/sentence length, Flesch reading ease)
- Command-line interface: `python -m textstats FILE`

## Layout

| Path | Purpose |
| --- | --- |
| `src/textstats/tokenize.py` | Word and sentence tokenizers |
| `src/textstats/frequency.py` | Word counts and top-N words |
| `src/textstats/readability.py` | Syllable counting and readability scores |
| `src/textstats/report.py` | Builds a combined report from the modules above |
| `src/textstats/__main__.py` | CLI entry point |
| `tests/` | Unit tests (`unittest`) |

## Usage

```bash
PYTHONPATH=src python -m textstats README.md
```

## Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests
```
