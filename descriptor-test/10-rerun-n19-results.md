# Descriptor test re-run at n = 19 labels, with the first label on a new protein

**Run 1 December 2026**, in the Claude built-in browser on a page that can reach
`alphafold.ebi.ac.uk` (the container cannot: CONNECT tunnel 403). Seed 20261201. The control
arm, the descriptor definitions and the test are unchanged. The browser code is archived as
`fetch_af_descriptors.js`; the statistics are run by the released Python
(`stats_from_percentiles.py`) on the percentile table `data-rerun/percentiles-n18.txt`, so the
test itself has one implementation and it is the one in the repository.

## Why this run exists

Section S14 reported a projection the data refuted: five labels added to proteins **already in
the set** weakened the effect instead of strengthening it. The reading of that failure is that
the set needs *new proteins*, not more sites. This run adds the first one — `P04156 60-67`, the
human PrP^C^ octapeptide-repeat region (Table 1, reference [105]) — and asks the question again.

## Integrity gates

| Gate | Result |
|---|---|
| AlphaFold DB model version | **6** for all 204 models |
| Models fetched / errors | 204 / **0** |
| Regions skipped because a model was shorter than the region | **0** |
| Control regions | 358 over 192 proteins, list unchanged (FNV-1a `93e1b130`) |
| Control regions withdrawn to admit the new label | **none** — P04156 carries no control region, checked against the list rather than assumed |
| Labels | 19; **18** enter the percentile test (Tau-full dropped: its pool at ±50% of 758 residues holds 7 regions, below the declared minimum of 10) |

## The run is verified against the previous one before anything is concluded from it

The browser code was rebuilt for this run, so it is checked by regression rather than trusted.
**Dropping the one new label reproduces the n = 17 run exactly**: `min_plddt` 0.647,
`mean_plddt` 0.639, `frac_plddt_lt50` 0.364 with q = 0.173 for all three, best q = 0.104
(`mean_hydro_run`, 0.686). The `old12` arm reproduces at best q = 0.085 and the `new5` arm at
`min_plddt` 0.916, q = 0.003. Those four agreements to three decimals are what licenses comparing
this run with the last.

## 1. The full arm, n = 18

| descriptor | mean percentile | 95% CI | raw p | q (BH/14) |
|---|---|---|---|---|
| mean_hydro_run | 0.665 | 0.514 to 0.800 | 0.0151 | **0.211** |
| min_plddt | 0.615 | 0.470 to 0.753 | 0.0903 | 0.387 |
| frac_plddt_lt50 | 0.399 | 0.257 to 0.554 | 0.1381 | 0.387 |
| mean_plddt | 0.603 | 0.445 to 0.754 | 0.1279 | 0.387 |
| frac_aromatic | 0.610 | 0.487 to 0.735 | 0.1041 | 0.387 |
| fcr | 0.408 | 0.286 to 0.537 | 0.1752 | 0.409 |
| frac_hydrophobic | 0.585 | 0.421 to 0.737 | 0.2153 | 0.431 |
| frac_pro | 0.574 | 0.422 to 0.714 | 0.2783 | 0.487 |
| entropy | 0.438 | 0.307 to 0.569 | 0.3634 | 0.565 |
| frac_polar | 0.448 | 0.315 to 0.588 | 0.4454 | 0.567 |
| max_hydro_w12 | 0.556 | 0.403 to 0.700 | 0.4121 | 0.567 |
| frac_gly | 0.545 | 0.402 to 0.689 | 0.5098 | 0.595 |
| ncpr | 0.537 | 0.408 to 0.658 | 0.5881 | 0.633 |
| dist_to_folded | 0.486 | 0.372 to 0.617 | 0.8364 | 0.836 |

**No descriptor survives correction, and the effect weakened again.** Best q goes 0.085 (n = 12)
→ 0.104 (n = 17) → **0.211** (n = 18). The three pLDDT descriptors that moved at n = 17 move back:
`min_plddt` 0.647 → 0.615, `mean_plddt` 0.639 → 0.603, `frac_plddt_lt50` 0.364 → 0.399, and their
q rises from 0.173 to 0.387. One label did that, which says how little the n = 17 movement was
carrying.

## 2. The decisive arm is still empty, and it is less stable than it looks

The one-label-per-protein arm is the arm that breaks the protein-identity confound. With the same
representatives the n = 17 run used — recovered by matching its published means, because the
selection was not archived: AR-C129 for P10275, aSyn-Cterm for P37840, MYC-site-375 for P01106 —
it goes from **n = 10, best q = 0.756** to **n = 11, best q = 0.758** with PrP added. Nothing.

**But the arm's answer depends on which label represents a multi-label protein, and that is worth
reporting rather than hiding.** Taking instead the *first* label listed for each protein
(AR-Tau5, aSyn-full, MYC-C203) gives n = 11 with `fcr` at mean percentile 0.260, q = **0.073**,
and `frac_aromatic` at 0.717, q = 0.076 — an order of magnitude apart from 0.758 on the same data
and the same test. Neither choice reaches 0.05, so neither licenses a claim; the spread is the
finding. At eleven labels over eleven proteins the arm cannot distinguish a real effect from the
choice of representative, and that is the honest statement of what the benchmark still lacks.
The representatives used for the headline figure are now recorded by name, so this cannot recur.

## 3. Retrieval by the standard pLDDT disorder filter

| Arm | Retrieved at ≥ 0.5 coverage |
|---|---|
| **19 graded labels** | **3 / 19 = 15.8%** — AR-Tau5 (0.992), Aβ42 (0.619), AR-C129 (1.000) |
| Control, deduplicated, positives removed | 89 / 358 = **24.9%** |
| Sites the primary sources map to the residue | **0 / 6. Coverage is exactly zero for every one.** |

The control rate reproduces the 30 November run exactly. 15.8% against 24.9% is **not**
significant (Fisher exact, two-sided, **p = 0.58**), so the filter does no better on the graded
labels than on experimentally evidenced disorder generally — not worse. **Fourteen of the
nineteen labels have exactly zero coverage** and **twelve carry no qualifying segment anywhere in
their chain**, the new PrP label among both.

The prion-protein label is the sharpest case in the set, and the numbers are worth printing. The
v6 model of P04156 has **98 of its 253 residues below pLDDT 50**, and the **longest run of them is
29 residues** — one short of the thirty-residue minimum the filter requires. The filter therefore
returns **no disordered region at all** for the prion protein, whose N-terminal tail is among the
most studied disordered segments in biology, and misses it by a single residue. That is a property
of the filter's run-length rule rather than of the model's confidence, and it is the cleanest
statement in this work of why a region-selection step built on that rule cannot open a triage
pipeline for disordered targets.

## 4. One descriptor value worth stating on its own

`dist_to_folded` puts the PrP OR region at percentile **1.000** of its pool — the most distant
from confidently folded structure of any label, about 58 residues of sequence from the first
residue at pLDDT ≥ 70. So the seventeenth target is *not* another folded-adjacent case in the
sequence sense, even though the same ligand also binds the folded domain of the same chain. The
folded-adjacency pattern of §3.3 is about which structure carries the ligand, not about sequence
distance, and this entry separates the two.
