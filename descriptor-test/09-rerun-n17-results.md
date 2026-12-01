# Descriptor test re-run at n = 17, with five newly mapped sites added

**Run 1 December 2026** in the Claude built-in browser on the alphafold.ebi.ac.uk origin
(the container cannot reach that host). Seed 20261201 for this run; the control list, the
descriptor definitions and the test are unchanged from `00-prespecified-plan.md`.

## Integrity gates

| Gate | Result |
|---|---|
| AlphaFold DB model version | **6** for all 203 models |
| Models fetched / empty / errors | 203 / 0 / 0 |
| Control regions | 358 over 192 proteins |
| Control list identity | FNV-1a `93e1b130` in the browser **matches** the local file byte for byte (sha256 `163a6d7d…a569d`) |
| Labels | 18; **17** enter the percentile test (Tau-full dropped: its clean pool at ±50% of 758 residues holds 0 regions) |

## What was added

Five labels, all from full texts read on 30 November and 1 December 2026, all with
residue-level evidence:

| Label | Protein | Range | Evidence |
|---|---|---|---|
| MYC-site1 | P01106 | 402–409 | FP competition + CD on the isolated peptide c-Myc402–412 |
| MYC-site2 | P01106 | 366–375 | displacement of 10074-G5 + CD on c-Myc363–381 |
| MYC-site3 | P01106 | 375–385 | truncation series + intermolecular NOEs to Leu377, Ile381, Leu384 |
| aSyn-Cterm | P37840 | 119–137 | CSP map, tricyclic antidepressants |
| aSyn-Nterm-PcTS | P37840 | 1–40 | ¹⁵N R₂ enhancement confined to the N-terminal 40 residues |

## 1. Retrieval by the standard pLDDT disorder filter

| Arm | Retrieved at ≥ 0.5 coverage |
|---|---|
| **18 graded labels** | **3 / 18 = 16.7%** — AR-Tau5 (0.992), Aβ42 (0.619), AR-C129 (1.000) |
| **the five newly mapped sites** | **0 / 5. Coverage is exactly zero for every one of them.** |
| Control, deduplicated, positives removed | 89 / 358 = **24.9%** |

The control rate reproduces the 30 November run exactly (89/358). The label rate falls from
23.1% at n = 13 to 16.7% at n = 18 because the five additions are all missed. **The difference
between 16.7% and 24.9% is not significant** (Fisher exact, two-sided, p = 0.58), so the
honest statement is that the filter does no better on the graded labels than on experimentally
evidenced disorder generally — not that it does worse. What is assumption-free is the zero:
the five sites in this record that are mapped to the residue carry **no qualifying
low-confidence segment at all**.

## 2. The fourteen descriptors at n = 17

Per-label percentile within a control pool matched to ±50% of its length (pools under 10
dropped, controls on the same protein excluded), two-sided 20,000-draw permutation test of
the mean percentile against Uniform(0,1), 10,000-resample bootstrap, Benjamini–Hochberg
across fourteen.

| Descriptor | mean percentile | 95% CI | p | q (BH) |
|---|---|---|---|---|
| mean hydrophobic run length | 0.686 | 0.534–0.825 | 0.0074 | 0.104 |
| min pLDDT | 0.647 | 0.509–0.775 | 0.0334 | 0.173 |
| mean pLDDT | 0.639 | 0.484–0.778 | 0.0446 | 0.173 |
| fraction below pLDDT 50 | 0.364 | 0.234–0.512 | 0.0496 | 0.173 |
| fraction hydrophobic | 0.615 | 0.459–0.768 | 0.102 | 0.286 |
| fraction aromatic | 0.588 | 0.461–0.712 | 0.209 | 0.456 |
| max hydrophobic in a 12-mer window | 0.584 | 0.438–0.732 | 0.228 | 0.456 |
| fraction charged residues | 0.429 | 0.303–0.561 | 0.311 | 0.544 |
| fraction proline | 0.558 | 0.403–0.703 | 0.409 | 0.636 |
| distance to nearest pLDDT ≥ 70 | 0.456 | 0.352–0.577 | 0.530 | 0.657 |
| fraction polar | 0.457 | 0.318–0.603 | 0.540 | 0.657 |
| net charge per residue | 0.537 | 0.406–0.664 | 0.610 | 0.657 |
| sequence entropy | 0.464 | 0.331–0.594 | 0.610 | 0.657 |
| fraction glycine | 0.518 | 0.374–0.657 | 0.806 | 0.806 |

**No descriptor survives correction. The null holds, and holds on 40% more labels.** The
leading descriptor's effect is slightly *weaker* than at n = 12 (0.686 against 0.724) and its
q rises from 0.085 to 0.104, so the added labels do not strengthen it.

## 3. Three arms, because the pooled number hides the interesting part

| Arm | n | leading descriptor | mean percentile | q |
|---|---|---|---|---|
| the twelve published labels | 12 | mean hydrophobic run length | 0.724 | 0.085 |
| **the five new sites alone** | 5 | **min pLDDT** | **0.916** | **0.003** |
| | | mean pLDDT | 0.881 | 0.006 |
| | | fraction below pLDDT 50 | 0.147 | 0.014 |
| **one label per protein** | 10 | fraction charged residues | 0.390 | 0.757 |

The twelve-label arm reproduces the published run (0.724, p = 0.0061). The new sites are
**much more confidently modelled than length-matched experimentally evidenced disorder** — the
minimum pLDDT inside them sits at the 92nd percentile of their control pool. That is the
folded-adjacency observation of §3.3 and §4, now measured on sites rather than on whole
regions, and it is the reason the pooled pLDDT descriptors move off the null at n = 17 when
they were at it at n = 12.

**It cannot be reported as a result, and here is why.** Of the five, three are sites in one
protein's single domain (the Myc bHLHZip) and two are in one protein (α-synuclein), so the arm
holds two independent proteins, not five observations. The length-matched pool controls for
length but not for the label's own neighbourhood. And the decisive check is the last row:
**restrict the whole set to one label per protein, n = 10, and nothing survives at all** — the
best q is 0.757. So the ordered-site observation is a hypothesis with n = 2 proteins behind it,
stated as such, and the honest headline of this section remains the null.

## 4. What this changes in the paper

- §3.6's sentence that *every confidence-derived descriptor sits within 0.05 of the null* was
  true of the twelve-label arm and is **not true at n = 17** (mean pLDDT percentile 0.639,
  raw p = 0.045). It is corrected to name the arm it describes.
- The retrieval figure in §3.6 and `benchmark/baselines.md` becomes **3 of 18 = 16.7%**, with
  the five-zero result stated beside it.
- The benchmark label set goes from 13 to **18**, which is the first increase since release.
