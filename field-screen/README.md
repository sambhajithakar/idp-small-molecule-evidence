# field-screen-dec02 — what does mutagenesis at a mapped IDR small-molecule site read out?

A blinded screen of a random sample of the indexed literature, 2 December 2026.
Read `04-results.md` for the numbers and `03-deviations.md` before quoting any of
them — the pre-specified primary outcome came back **unanswerable**, and the
result that stands is a different one.

## Order of reading
1. `00-protocol-frozen.md` — frozen before harvesting; includes the expectation
   it recorded so that it could be wrong.
2. `03-deviations.md` — five departures, including the one that matters: the
   planned denominator was zero.
3. `04-results.md` — flow, the null, the scarcity measurement, the secondary
   outcomes with usable denominators.

## Reproduce
```
python3 triage.py fulltext/                 # rule triage, writes 02-triage.json
python3 analyse.py screened-json -o 04-results.md
```

## Files
- `harvest/01-pool.json` — the nine queries and the 623 unique PMIDs.
- `harvest/01b-sample.json` — the seeded sample of 240, with the call string.
- `harvest/01c-pmcids.json` — PMCID mapping; 97 records had none, 11 more
  returned an empty full text.
- `fulltext/` — 132 stored full texts (PMC only; no publisher site was accessed).
- `fields.md` — what each screening agent was asked; the only instruction they had.
- `screened-json/` — one blinded answer per paper, 82 records.
- `03-screened.json` — the same records after verbatim quote verification.

## Limits
Measures **reporting practice**, not biology. 41% of the sampled records have no
open full text. The included set is 36 records; the decisive denominator is zero.
