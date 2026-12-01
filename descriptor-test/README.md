# Descriptor-discrimination test (30 November 2026)

Does the public, apo-side descriptor layer that computational triage of
disordered drug targets relies on carry any signal about where a small molecule
has actually been shown to engage a disordered region?

The test uses the evidence-graded entries of Table 1 of the manuscript as
labels — the reason it can be run at all — against two control sets: 405
randomly sampled reviewed human proteins and 511 experimentally evidenced
DisProt disorder regions.

Answer, in short: no. The standard AlphaFold pLDDT disorder filter retrieves 2
of the 10 graded regions and none of the four Tier A ones, and under a quarter
of the 511 control regions; none of 14 descriptors separates the graded regions
from length-matched annotated disorder after correction for multiple testing.
With 10 positives this excludes a descriptor accurate enough to triage with, not
a weak effect.

| File | What it is |
|---|---|
| `00-prespecified-plan.md` | the plan, fixed before any statistic was computed |
| `02-results.md` | the results, with every number and its control |
| `03-deviations.md` | every departure from the plan, and why |
| `04-verification.md` | numbering checks, hand-recomputed statistics, exact tests, and what is *not* verified |
| `05-manuscript-text-draft.md` | proposed manuscript text (not applied) |
| `fetch_af.py` | reference data acquisition (AlphaFold DB, UniProtKB, DisProt); seed 20261130 |
| `analyse.py` | reference implementation of the descriptor comparison |
| `retrieval.py` | reference implementation of the retrieval test |
| `fetch_af.js` | archive of the code that produced the reported numbers |

Data sources are public: AlphaFold DB model v6, UniProtKB, DisProt current
release. No experimental measurement was produced, and no number in the report
comes from anything but those sources, a count, or a statistic over them.

## Status

Applied to the manuscript on 30 November 2026 as **§3.6**, with the old §3.6 renumbered to
§3.7. The abstract, highlights, §4 limitations, §5 conclusions, §Data availability and the
cover letter carry the result; references [78]–[81] (AlphaFold DB, AlphaFold2, DisProt,
UniProt) were added with every field taken from the PubMed record of each paper. The §3.3
claim that folded adjacency is the cheapest triage question is explicitly narrowed there:
it describes the resolved cases and is not offered as a predictive feature.
