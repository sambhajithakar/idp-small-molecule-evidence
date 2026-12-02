# Draft sentence for §Data availability — not applied to the manuscript

**Why it is not applied.** A sibling thread is editing `manuscript-v3-submission.md`, and two
threads writing the same file is last-write-wins. This is parked for whichever thread lands
last, and for Sambhaji to approve. It removes nothing from the paper.

## To add at the end of the existing Data availability paragraph

> The pre-registered query of the public bioactivity databases, its archived raw pulls with
> their query strings and access dates, the extraction code and the screened output are in the
> `database-resource/` directory of the same repository.

## The Zenodo question, deliberately left open

The repository release and the Zenodo concept DOI (10.5281/zenodo.23841802) currently point at
v1.0.0, which predates both the benchmark and this resource. A new Zenodo version should be cut
**once**, after the pending Class 1 coordinate fixes land, rather than twice. Until it is cut,
the sentence above is accurate about the repository and must not claim a DOI for this
directory. Cutting a Zenodo release is a public, irreversible act and is Sambhaji's to approve.

## What must not be written yet

Until the ChEMBL arm is complete, no sentence in the manuscript may give a total count for the
database query, because `out/counts.json` will still move. The arm's status is recorded in
`02-results.md` §8 and in `out/coverage.csv`.
