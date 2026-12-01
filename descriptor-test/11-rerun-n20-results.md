# Descriptor and retrieval test re-run at 20 labels — 1 December 2026 (second run of the day)

**What changed.** The reference-list hand-search added one label: `P18031 367-394`
(`PTP1B-a9prime`), the primary MSI-1436 site in the disordered C-terminal segment of PTP1B,
our eighteenth target and first phosphatase. Grading sheet:
`../../idp-research/handsearch-dec01/02-grading-sheet-ptp1b.md` (judged Tier B). No control
region lies on P18031, so the control arm is unchanged at 358 regions and nothing was
withdrawn from it.

**Provenance.** All 205 accessions returned AlphaFold DB **latestVersion 6**; no accession
errored and **no region was skipped** (the silent-truncation failure mode of the 30 November
run cannot have occurred here, and is checked rather than assumed). Models were fetched in
the browser because the container cannot reach alphafold.ebi.ac.uk; the fetch and descriptor
code is `fetch_af_descriptors.js`, the percentile step is `percentiles_in_page.js` (archived
with this run, closing the gap noted on 30 November), and the statistics are the released
Python, `stats_from_percentiles.py`.

**Regression check, run before anything was concluded.** The eighteen label columns that the
n = 18 run also contained reproduce `data-rerun/percentiles-n18.txt` for all 14 descriptors —
252 values, maximum absolute difference **4.9e-5**, which is the archived file's own rounding
to four decimals. The re-run is therefore comparable with the previous one.

## The percentile test, n = 19 labels entering

20 labels supplied; **19 enter**, `Tau-full` dropped because its clean pool holds 7 regions at
±50% of 758 residues — the same label dropped for the same reason at n = 18.

| descriptor | mean percentile | 95% CI | raw p | q (BH/14) |
|---|---|---|---|---|
| mean_hydro_run | 0.657 | 0.517 to 0.788 | 0.0165 | **0.232** |
| mean_plddt | 0.574 | 0.411 to 0.724 | 0.2662 | 0.452 |
| min_plddt | 0.590 | 0.446 to 0.728 | 0.1777 | 0.452 |
| frac_plddt_lt50 | 0.428 | 0.283 to 0.586 | 0.2805 | 0.452 |
| fcr | 0.404 | 0.284 to 0.529 | 0.1486 | 0.452 |
| frac_aromatic | 0.587 | 0.460 to 0.716 | 0.1909 | 0.452 |
| frac_hydrophobic | 0.592 | 0.439 to 0.738 | 0.1677 | 0.452 |
| frac_pro | 0.574 | 0.431 to 0.708 | 0.2638 | 0.452 |
| max_hydro_w12 | 0.570 | 0.425 to 0.711 | 0.2906 | 0.452 |
| frac_gly | 0.561 | 0.418 to 0.701 | 0.3566 | 0.499 |
| frac_polar | 0.449 | 0.323 to 0.578 | 0.4424 | 0.516 |
| entropy | 0.448 | 0.319 to 0.574 | 0.4289 | 0.516 |
| ncpr | 0.541 | 0.423 to 0.658 | 0.5392 | 0.581 |
| dist_to_folded | 0.508 | 0.393 to 0.637 | 0.9032 | 0.903 |

**The effect has now weakened at every enlargement, four times in a row:** best corrected
q = **0.085** (n = 12) → **0.104** (n = 17) → **0.211** (n = 18) → **0.232** (n = 19). No
descriptor is significant after correction, and none has been since n = 12.

**`dist_to_folded` is now flat.** Its mean percentile is 0.508 with p = 0.90 — the most null
result in the table. At n = 18 this descriptor carried the one striking single-label
observation (PrP at the 1.000 extreme); PTP1B's site sits 16 residues from the nearest
residue above pLDDT 70, in the middle of the control distribution, and the descriptor returns
to chance. The folded-adjacency observation in §3.6 therefore gains nothing from this label
and loses what little the previous run's extreme value suggested.

## The one-label-per-protein arm is less stable, not more

The arm that breaks the protein-identity confound keeps one label per protein, and *which*
label represents a multi-label protein is a free choice. At n = 12 labels in the arm:

| representatives | best q |
|---|---|
| the archived n = 17 choice: AR-C129, aSyn-Cterm, MYC-site-375 | **0.833** (fcr) |
| the first label per protein: AR-Tau5, aSyn-full, MYC-C203 | **0.062** (fcr) |

At n = 18 the same two choices gave 0.758 and 0.073. The spread has **widened**. Neither
number crosses the threshold, so neither licenses a claim, and the paper continues to report
the spread and name the representatives rather than either number.

## Retrieval by the standard pLDDT disorder filter

A residue is disordered below pLDDT 50; maximal runs of at least 30 such residues are
candidate regions; a label counts as retrieved at coverage ≥ 0.5.

|  | retrieved | rate |
|---|---|---|
| labels | **4 of 20** | 20.0% |
| control regions | 89 of 358 | 24.9% |

Fisher exact, two-sided: **p = 0.792** (it was p = 0.583 at 3 of 19). The retrieved labels are
`AR-Tau5` (0.992), `AR-C129` (1.000), `Abeta42` (0.619) and the new `PTP1B-a9prime` (1.000).
**14 of 20 labels have coverage of exactly zero.**

**The new label is retrieved, and that pushes the label rate towards the control rate rather
than away from it.** The honest reading is that the filter neither finds nor misses the graded
sites at a rate distinguishable from its rate on unselected DisProt regions, and the
enlargement has made that null cleaner, not weaker. None of the six sites mapped to the
residue by mutagenesis of binding is retrieved; PTP1B's site is mapped by truncation and
helix-breaking substitutions read out as inhibitory potency, so it is not one of the six.

## Files

- `data-rerun/percentiles-n19.txt` — the 14 × 19 percentile table, with label order, pool
  sizes and provenance in the header.
- `data-rerun/label-descriptors-n20.csv` — the 20 label regions' raw descriptors and coverage.
  The 358 control rows are not archived as a table; they are reproducible by re-running
  `fetch_af_descriptors.js` over `data-rerun/control-regions-clean.txt`, which is archived.
- `percentiles_in_page.js` — the pooling and percentile code as it ran in the page.
