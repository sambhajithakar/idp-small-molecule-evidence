# Re-run of the descriptor test at n = 13, and a silent-failure bug found in the process

Date: 30 November 2026, afternoon. This file is the running record; the numbers
go in `08-rerun-n13-results.md` only once the data pass the integrity checks below.

## Why re-run at all

§3.6 reports the 14-descriptor percentile test at **n = 10** while the retrieval
result was extended to **n = 13** in `06-extension-n13.md`. The manuscript says so
explicitly, so the two numbers are not read as one run. Closing that gap means
re-deriving both arms, because **the morning run's raw data was never saved** —
only its summary statistics. That is itself the finding worth recording: a result
whose raw data is gone cannot be checked, and this one could not be.

## What was re-fetched

- **Positives:** the 10 of `analyse.py` plus the 3 of `06-extension-n13.md`
  (hIAPP P10997 34-70, MYC Cys171 window P01106 161-181, AR Cys129 window
  P10275 119-139) = 13 regions.
- **Background:** reviewed human proteome list from UniProtKB
  (`organism_id:9606 AND reviewed:true`, 20,429 accessions), shuffled with
  mulberry32 seeded 20261130, first 420 taken, targets plus EWSR1 and MAX excluded.
- **DisProt control:** `release=current`, human, page_size 600 -> 600 entries,
  1,482 candidate regions over 577 accessions; kept where
  `term_namespace == 'Structural state'`, `term_name == 'disorder'`, the evidence
  name does not match /prediction|computational|sequence similarity|author
  statement|curator inference/i, and length >= 12. Accessions shuffled with the
  same seed, first 200 kept -> 556 candidate regions.

Note `release=current` is **not a pinned release**, so this query is not
reproducible across releases. That is a defect in the original design, inherited
here; the fix is to record the release string and the region list, which this run
does.

## The bug, and why it matters more than the numbers

The first pass reported 612 models retrieved from 622 accessions, and produced a
full set of statistics. On inspection **512 of those 612 models were empty**:
`plddt.length == 0`, `first == undefined`. AlphaFold DB rate-limited the run at
concurrency 4 and returned error bodies; the fetcher checked only that
`pdbUrl` existed, so a body with no `ATOM ... CA` lines yielded an empty model
rather than an error. The downstream guard was
`if (!contiguous || s < 0 || e > plddt.length)`, and with `first == undefined`
both `s` and `e` are `NaN`, so **every comparison is false and the guard passes**.
252 of 511 control regions therefore carried `NaN` descriptors, and because
`NaN < x` and `NaN === x` are both false, those rows silently shrank each
length-matched pool instead of raising an error.

Consequence: **every statistic from the first pass was discarded, including a
3/13 retrieval figure that appeared to confirm the published number and a
control figure of 11.5% that appeared to contradict it.** Neither was reported.

Three checks are now mandatory before any number from this run is used:
1. no model with `plddt.length == 0` and no non-finite `first`;
2. no non-finite value in any descriptor cell, positives or control;
3. no control region with computed length <= 0.

The re-fetch uses `__getAF2`: `response.ok` checked on both requests, a 404
distinguished from a transient failure, four tries with linear backoff,
concurrency 2, and a hard requirement of at least one parsed CA atom and a finite
first residue number before a model is accepted.

## Lesson for the project

Two of this project's standing rules were not enough here. "Never fill a number
from recall" does not catch a number a script computed from corrupt input, and
"back up before editing" does not catch input that was never saved. The rule this
adds: **a silent zero is a failure, not a datum** — any fetch-and-parse step must
assert a non-empty parse, and any statistical step must assert that no cell is
non-finite before it computes anything.
