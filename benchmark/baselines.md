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
| The 13 graded labels | **3 / 13 = 23.1%** (AR Tau-5, Abeta42, AR Cys129 window) |
| Control, as originally specified (511 DisProt rows, duplicates in) | 120 / 511 = **23.5%** |
| **Control, deduplicated with positive proteins removed (358 rows, 192 proteins)** | 89 / 358 = **24.9%** |

Six of the thirteen labels have no qualifying disordered segment anywhere in their
AlphaFold model: p27Kip1-D2, alpha-synuclein, c-Myc C203, NUPR1, hIAPP and the MYC
Cys171 window. So the filter is not merely imprecise on this task; for nearly half
the labels it returns nothing to score. The two control arms are within 1.4
percentage points of the positive arm, which is the whole result: **this filter
does not distinguish a graded ligandable region from any experimentally evidenced
disorder region of the same length.**

The control arm is what makes the positive figure interpretable: a filter that
misses most labelled regions is only interesting if it does not miss everything.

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

Tau is dropped: at 758 residues its clean pool holds 7 regions. **n = 12 labels.**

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

Full numbers, per-label values and the integrity gates: `../descriptor-test/08-rerun-n13-results.md`.

## How to report a score against these

State the protocol, the point estimate and the interval, and the n. With 13
labels the intervals are wide; a method that beats a baseline by a few points has
not been shown to beat it. If your method is trained on anything, say what, and
say how the held-out target was kept out.
