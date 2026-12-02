# Evidence-grader benchmark — scores

Gold = Table 1 tier of the manuscript (hand-graded, author-confirmed). Units = Table 1 rows whose every source paper is open in PubMed Central.

| Grader | n | Exact agreement | 95% CI (Wilson) | Cohen's κ | Over-graded | Under-graded | Verbatim quotes |
|---|---|---|---|---|---|---|---|
| MAJORITY (always B) | 22 | 14/22 (64%) | 43%–80% | 0.00 | 1 | 6 | — |
| RULES (keywords) | 22 | 15/22 (68%) | 47%–84% | 0.44 | 4 | 3 | — |
| llm-large | 22 | 16/22 (73%) | 52%–87% | 0.45 | 1 | 5 | 22/22 |
| crag | 22 | 17/22 (77%) | 57%–90% | 0.51 | 1 | 4 | 22/22 |

Over-graded = a higher tier than gold (A above B above C); the costly error, because it puts a weak pair into the labels.

## Per-tier recall and precision

| Grader | A recall | A precision | B recall | B precision | C recall | C precision | EXCLUDED recall | EXCLUDED precision |
|---|---|---|---|---|---|---|---|---|
| MAJORITY (always B) | 0% (n=6) | — | 100% (n=14) | 64% | 0% (n=1) | — | 0% (n=1) | — |
| RULES (keywords) | 50% (n=6) | 50% | 79% (n=14) | 92% | 0% (n=1) | 0% | 100% (n=1) | 100% |
| llm-large | 50% (n=6) | 100% | 86% (n=14) | 75% | 0% (n=1) | 0% | 100% (n=1) | 100% |
| crag | 50% (n=6) | 100% | 93% (n=14) | 76% | 0% (n=1) | 0% | 100% (n=1) | 100% |

## Per unit

| Unit | Gold | MAJORITY (always B) | RULES (keywords) | llm-large | crag |
|---|---|---|---|---|---|
| U01 | A | B ✗ | A | A | A |
| U02 | A | B ✗ | A | A | A |
| U04 | B | B | B | B | B |
| U06 | A | B ✗ | C ✗ | B ✗ | B ✗ |
| U07 | B | B | B | B | B |
| U08 | B | B | B | B | B |
| U10 | EXCLUDED | B ✗ | EXCLUDED | EXCLUDED | EXCLUDED |
| U11 | C | B ✗ | B ✗ | B ✗ | B ✗ |
| U14 | B | B | A ✗ | B | B |
| U15 | A | B ✗ | C ✗ | A | B ✗ |
| U17 | A | B ✗ | A | B ✗ | A |
| U18 | B | B | B | B | B |
| U19 | A | B ✗ | C ✗ | B ✗ | B ✗ |
| U20 | B | B | B | B | B |
| U21 | B | B | B | B | B |
| U22 | B | B | B | B | B |
| U31 | B | B | A ✗ | B | B |
| U32 | B | B | B | B | B |
| U33 | B | B | B | B | B |
| U34 | B | B | A ✗ | C ✗ | B |
| U35 | B | B | B | C ✗ | C ✗ |
| U36 | B | B | B | B | B |
