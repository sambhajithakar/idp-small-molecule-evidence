# Baselines

Filled from the re-run of 30 November 2026 (`../descriptor-test/07-rerun-n13-log.md`
records the re-run and the silent-failure bug that invalidated an earlier pass).
Numbers appear here only after the integrity gates in that log pass.

Both baselines are apo-side: they see an AlphaFold model and a sequence, nothing
about any ligand. They are the tools a group would reach for today, which is why
they are the bar.

## Baseline 1 — the standard pLDDT disorder filter

A residue counts as disordered below pLDDT 50; maximal runs of at least 30 such
residues are the candidate regions; a labelled region counts as retrieved when a
candidate covers at least 50% of it.

| Arm | Retrieved at >= 0.5 |
|---|---|
| The 13 graded labels (30 Nov 2026) | 3 / 13 = 23.1% (AR Tau-5, Abeta42, AR Cys129 window) |
| **The 18 graded labels (1 Dec 2026, current set)** | **3 / 18 = 16.7%** - the same three |
| **The five site labels added on 1 Dec** | **0 / 5. Coverage is exactly zero for all five.** |
| Control, as originally specified (511 DisProt rows, duplicates in) | 120 / 511 = **23.5%** |
| **Control, deduplicated with positive proteins removed (358 rows, 192 proteins)** | 89 / 358 = **24.9%** |

Twelve of the twenty labels have no qualifying disordered segment anywhere in
their AlphaFold model: p27Kip1-D2, alpha-synuclein (all three windows), c-Myc C203,
NUPR1, hIAPP, the MYC Cys171 window, the three MYC site labels added on 1 December
2026, and the PrP octapeptide-repeat label added the same day. Those six are the only
labels in the set mapped to the residue by the primary source, so the filter misses
every residue-level site in the record. **Fourteen of the twenty have coverage of
exactly zero**, which is the larger count because a label can have zero coverage while
its chain carries a qualifying segment elsewhere.

The prion-protein label is worth stating on its own, because it is the sharpest case
the set contains. The AlphaFold v6 model of P04156 has **98 of 253 residues below
pLDDT 50**, and its **longest run of them is 29 residues** — one short of the
thirty-residue minimum. So the standard filter returns **no disordered region at all**
for the prion protein, whose N-terminal tail is among the most studied disordered
segments in biology, and it misses it by one residue. The label rate, 16.7%, is
numerically below the 24.9% control rate, but the difference is not resolvable at
this size (Fisher exact, two-sided, p = 0.58): the claim is *no better than*
annotated disorder, not worse. So the filter is not merely imprecise on this task; for nearly half
the labels it returns nothing to score. The two control arms are within 1.4
percentage points of the positive arm, which is the whole result: **this filter
does not distinguish a graded ligandable region from any experimentally evidenced
disorder region of the same length.**

## Baseline 2 — fourteen apo-side descriptors, each as a ranking score

mean pLDDT, minimum pLDDT, fraction of residues below pLDDT 50, distance in
residues to the nearest residue at pLDDT >= 70, net charge per residue, fraction
of charged residues, and the fractions of aromatic, hydrophobic, proline, glycine
and polar residues, Shannon entropy, the maximum hydrophobic fraction in a
12-residue window, and mean hydrophobic run length.

Each labelled region is scored by its percentile within a pool of control regions
matched to within +/- 50% of its length (pools of fewer than 10 are dropped),
then the percentiles are tested against Uniform(0,1) by a 20,000-draw two-sided
permutation test, with a 10,000-resample bootstrap interval on the mean
percentile and Benjamini-Hochberg across the fourteen.

Tau is dropped: at 758 residues its clean pool holds 7 regions.

### As published, n = 12 labels (30 November 2026)

| Descriptor | mean percentile | 95% CI | p | q (BH) |
|---|---|---|---|---|
| mean hydrophobic run length | 0.724 | 0.528-0.878 | 0.0051 | 0.072 |
| fraction of charged residues | 0.295 | 0.196-0.403 | 0.0134 | 0.094 |
| fraction hydrophobic | 0.655 | 0.469-0.819 | 0.061 | 0.286 |
| fraction aromatic | 0.636 | 0.498-0.766 | 0.103 | 0.359 |
| max hydrophobic fraction, 12-mer | 0.618 | 0.441-0.779 | 0.160 | 0.382 |
| fraction proline | 0.616 | 0.437-0.774 | 0.164 | 0.382 |
| fraction glycine | 0.595 | 0.430-0.746 | 0.262 | 0.525 |
| Shannon entropy | 0.566 | 0.418-0.705 | 0.430 | 0.753 |
| fraction below pLDDT 50 | 0.454 | 0.283-0.631 | 0.581 | 0.796 |
| distance to nearest pLDDT >= 70 | 0.460 | 0.338-0.603 | 0.646 | 0.796 |
| mean pLDDT | 0.538 | 0.366-0.703 | 0.654 | 0.796 |
| minimum pLDDT | 0.535 | 0.387-0.678 | 0.682 | 0.796 |
| fraction polar | 0.482 | 0.300-0.665 | 0.827 | 0.872 |
| net charge per residue | 0.486 | 0.356-0.624 | 0.872 | 0.872 |

**Nothing survives Benjamini-Hochberg, and every pLDDT-derived descriptor sits
within 0.05 of the null.** The two leading descriptors are compositional, not
order-predicting: the graded regions carry longer uninterrupted hydrophobic runs
and fewer charged residues than length-matched evidenced disorder. Treat that as a
registered direction, not a usable score - at this effect size the rank-1 BH
threshold is first cleared at n = 14, two labels above what exists. An effect that
turns on two labels is an effect to distrust until those labels are in.

Two labels contradict both descriptors, and they are the two least IDR-like ones:
the TREX1 alpha7-alpha8 loop (hydrophobic-run percentile 0.014, no hydrophobic run
at all) and p27Kip1-D2 (0.174). A method that beats this baseline should say
whether it beats it on the long disordered segments, on the short structured ones,
or on both.

### Re-run at n = 17 labels (1 December 2026)

Five labels added, same control arm, same definitions, permutation seed 20261201.
AlphaFold DB model version 6 for all 203 models, 0 fetch errors, control list
FNV-1a `93e1b130` matching the released file byte for byte.

| Descriptor | mean percentile | 95% CI | p | q (BH) |
|---|---|---|---|---|
| mean hydrophobic run length | 0.686 | 0.534-0.825 | 0.0074 | 0.104 |
| minimum pLDDT | 0.647 | 0.509-0.775 | 0.0334 | 0.173 |
| mean pLDDT | 0.639 | 0.484-0.778 | 0.0446 | 0.173 |
| fraction below pLDDT 50 | 0.364 | 0.234-0.512 | 0.0496 | 0.173 |
| fraction hydrophobic | 0.615 | 0.459-0.768 | 0.102 | 0.286 |
| fraction aromatic | 0.588 | 0.461-0.712 | 0.209 | 0.456 |
| max hydrophobic fraction, 12-mer | 0.584 | 0.438-0.732 | 0.228 | 0.456 |
| fraction of charged residues | 0.429 | 0.303-0.561 | 0.311 | 0.544 |
| fraction proline | 0.558 | 0.403-0.703 | 0.409 | 0.636 |
| distance to nearest pLDDT >= 70 | 0.456 | 0.352-0.577 | 0.530 | 0.657 |
| fraction polar | 0.457 | 0.318-0.603 | 0.540 | 0.657 |
| net charge per residue | 0.537 | 0.406-0.664 | 0.610 | 0.657 |
| Shannon entropy | 0.464 | 0.331-0.594 | 0.610 | 0.657 |
| fraction glycine | 0.518 | 0.374-0.657 | 0.806 | 0.806 |

**Nothing survives correction at n = 17 either, and the two statements the n = 12
table made about itself both fail.**

1. The projection that the rank-1 threshold would clear at n = 14 is refuted. Five
   labels were added and the leading descriptor **weakened**: 0.686 against 0.724,
   with q rising to 0.104 (0.085 on this run's own twelve-label arm, so the
   comparison is not a seed artefact; the mean percentile reproduces to four
   decimals).
2. The charge direction collapses: fraction charged moves from 0.295 to 0.429, q
   from 0.094 to 0.544. **It is withdrawn.**

The pLDDT descriptors do move off the null here, in the direction that the graded
regions are modelled *more* confidently than length-matched evidenced disorder
(minimum pLDDT 0.647, raw p = 0.033). Three arms say why that is not reportable as
a result:

| Arm | n | leading descriptor | mean percentile | q |
|---|---|---|---|---|
| the twelve published labels | 12 | mean hydrophobic run length | 0.724 | 0.085 |
| the five new sites alone | 5 | minimum pLDDT | 0.916 | 0.003 |
| **one label per protein** | 10 | fraction of charged residues | 0.390 | 0.757 |

The five-site arm is extreme - minimum pLDDT at the 92nd percentile of its own
length-matched pools - but three of the five are sites in one domain of one protein
and the other two are in one protein, so it carries two independent proteins. And
restricting the whole set to one label per protein leaves **nothing at all**, best
q 0.757. The movement is reported, the confound is named, and no claim is made from
it. Treat it as a hypothesis with two proteins behind it: that the engaged *sites*
inside a ligandable disordered region are modelled more confidently than the region
containing them.

Full numbers, per-label values and the integrity gates: `../descriptor-test/08-rerun-n13-results.md`
for the n = 12 run and `../descriptor-test/09-rerun-n17-results.md` for this one.

## How to report a score against these

State the protocol, the point estimate and the interval, and the n. With 13
labels the intervals are wide; a method that beats a baseline by a few points has
not been shown to beat it. If your method is trained on anything, say what, and
say how the held-out target was kept out.

## Re-run at n = 19 labels (1 December 2026)

The label set gained `P04156 60-67`, the first label on a protein the set did not already
contain. Full log: `../descriptor-test/10-rerun-n19-results.md`.

| Arm | Value |
|---|---|
| Retrieval, 19 graded labels | **3 / 19 = 15.8%** (AR-Tau5 0.992, Aβ42 0.619, AR-C129 1.000) |
| Retrieval, 358 control regions | 89 / 358 = **24.9%**, reproducing the earlier run exactly |
| Fisher exact, two-sided | **p = 0.58** — the filter does no better on the labels than on evidenced disorder generally, and no worse |
| Labels with exactly zero coverage | **14 of 19**, the new one among them |
| Sites mapped to the residue | **0 of 6 retrieved** |
| 14 descriptors, n = 18 in the percentile test | nothing survives BH; best **q = 0.211** (mean hydrophobic run length, percentile 0.665) |
| One label per protein | n = 11, best **q = 0.758** — still nothing |

**Two things a user of this benchmark should take from the re-run.** The corrected q of the
leading descriptor has risen at every enlargement of the label set — 0.085 at n = 12, 0.104 at
n = 17, 0.211 at n = 18 — so the apo-side signal this analysis once seemed to have has not
survived growth. And the one-label-per-protein arm depends on **which** label represents a
protein that carries several: with the representatives used for the headline figure (AR-C129,
aSyn-Cterm, MYC-site-375) it gives q = 0.758, while taking the first label listed for each
protein (AR-Tau5, aSyn-full, MYC-C203) gives q = 0.073. Neither reaches the threshold. Scoring a
method on this arm therefore requires declaring the representatives in advance, and the two
choices above are given so that a user can do it either way and say which.

## Re-run at n = 20 labels (1 December 2026, second run of the day)

The label set gained `P18031 367-394` (`PTP1B-a9prime`), the second label on a protein the set
did not already contain, from the reference-list hand-search. Full log:
`../descriptor-test/11-rerun-n20-results.md`. The run was validated first: the 252 percentile
values shared with the n = 19 run reproduce to the archived table's four-decimal rounding.

| Arm | Value |
|---|---|
| Retrieval, 20 graded labels | **4 / 20 = 20.0%** (AR-Tau5 0.992, Aβ42 0.619, AR-C129 1.000, PTP1B-a9prime 1.000) |
| Retrieval, 358 control regions | 89 / 358 = **24.9%**, unchanged |
| Fisher exact, two-sided | **p = 0.792** (it was p = 0.583) — the label rate has moved *towards* the control rate |
| Labels with exactly zero coverage | **14 of 20** |
| Sites mapped to the residue by mutagenesis of binding | **0 of 6 retrieved** — PTP1B's site is mapped by truncation and helix-breaking substitutions read out as inhibition, so it is not one of the six |
| 14 descriptors, n = 19 in the percentile test | nothing survives BH; best **q = 0.232** (mean hydrophobic run length, percentile 0.657) |
| `dist_to_folded` | mean percentile **0.508**, p = 0.903 — the flattest descriptor in the table |
| One label per protein | n = 12; **q = 0.833** with the archived representatives, **q = 0.062** taking the first label per protein |

**What a user of this benchmark should take from this run.** The new label **is** retrieved by
the standard filter, so the filter's apparent miss rate on graded sites was partly an artefact
of which proteins happened to be in the set; at 20 labels the filter is indistinguishable from
its own behaviour on unselected evidenced disorder. The corrected q of the leading descriptor
has now risen at **four** consecutive enlargements — 0.085, 0.104, 0.211, 0.232 — and
`dist_to_folded`, which carried a striking single-label value in the previous run, is back at
chance. The one-label-per-protein arm's dependence on the choice of representative has widened
rather than narrowed, so that arm still cannot be scored without declaring representatives in
advance.
