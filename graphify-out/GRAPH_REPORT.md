# Graph Report - claude  (2026-12-15)

## Corpus Check
- 10 files · ~805 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 63 nodes · 115 edges · 6 communities (5 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6bd89e29`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- report.py
- readability.py
- __init__.py
- words
- claude

## God Nodes (most connected - your core abstractions)
1. `build_report()` - 13 edges
2. `words()` - 13 edges
3. `flesch_reading_ease()` - 9 edges
4. `sentences()` - 9 edges
5. `word_counts()` - 8 edges
6. `average_sentence_length()` - 8 edges
7. `top_words()` - 7 edges
8. `syllables()` - 5 edges
9. `average_word_length()` - 5 edges
10. `ReadabilityTests` - 5 edges

## Surprising Connections (you probably didn't know these)
- `word_counts()` --calls--> `words()`  [EXTRACTED]
  src/textstats/frequency.py → src/textstats/tokenize.py
- `build_report()` --calls--> `top_words()`  [EXTRACTED]
  src/textstats/report.py → src/textstats/frequency.py
- `average_word_length()` --calls--> `words()`  [EXTRACTED]
  src/textstats/readability.py → src/textstats/tokenize.py
- `average_sentence_length()` --calls--> `sentences()`  [EXTRACTED]
  src/textstats/readability.py → src/textstats/tokenize.py
- `average_sentence_length()` --calls--> `words()`  [EXTRACTED]
  src/textstats/readability.py → src/textstats/tokenize.py

## Import Cycles
- None detected.

## Communities (6 total, 1 thin omitted)

### Community 0 - "report.py"
Cohesion: 0.18
Nodes (4): main(), average_word_length(), build_report(), Report

### Community 1 - "readability.py"
Cohesion: 0.20
Nodes (4): average_sentence_length(), flesch_reading_ease(), syllables(), ReadabilityTests

### Community 2 - "__init__.py"
Cohesion: 0.24
Nodes (3): top_words(), word_counts(), FrequencyTests

### Community 4 - "words"
Cohesion: 0.32
Nodes (3): sentences(), words(), TokenizeTests

### Community 5 - "claude"
Cohesion: 0.33
Nodes (5): claude, Features, Layout, Tests, Usage

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `build_report()` connect `report.py` to `readability.py`, `__init__.py`, `words`?**
  _High betweenness centrality (0.144) - this node is a cross-community bridge._
- **Why does `words()` connect `words` to `report.py`, `readability.py`, `__init__.py`, `frequency.py`?**
  _High betweenness centrality (0.140) - this node is a cross-community bridge._
- **Why does `word_counts()` connect `__init__.py` to `frequency.py`, `words`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._