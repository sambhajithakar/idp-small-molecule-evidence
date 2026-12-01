# Descriptor test re-run at n = 13: results

All integrity gates of `07-rerun-n13-log.md` pass: 622 accessions queued, **0
models empty**, 0 non-finite descriptor cells, 0 control regions of length <= 0.
10 accessions have no AlphaFold model (API 404; titin and similar). AlphaFold DB
model version **6** for every model used. Raw control region list, byte-verified
against the browser copy by FNV-1a and SHA-256, in
`data-rerun/control-regions-clean.txt` (358 rows, sha256
`163a6d7d0262d897a26ce12e7430b47f795d2a11118db87cb6a4e3eced0a569d`).

## 1. Two defects in the control arm, found by re-running

The control arm as originally specified draws DisProt human disorder regions and
keeps them if the evidence code is experimental and the region is at least 12
residues. Re-running it exposed two problems that the published n = 10 run shares:

- **Duplicate regions.** 511 retained rows contain **129 duplicates**; there are
  only **382 distinct** regions. DisProt reports the same region once per
  curated statement, so a well-studied region enters the pool several times and
  is weighted accordingly. Nine of the duplicates are alpha-synuclein 1-140.
- **The positives are inside the control.** 44 rows lie on a protein that is also
  a positive, and **10 rows are byte-identical to a positive label** — p27Kip1
  58-105 twice and alpha-synuclein 1-140 eight times. Each affected positive was
  therefore being compared against itself.

Both are fixed here by deduplicating on (accession, start, end) and dropping every
region on a positive protein: **358 distinct control regions over 192 proteins**.
Results are reported on both arms so the effect of the fix is visible.

## 2. Retrieval by the standard pLDDT disorder filter

Residue disordered below pLDDT 50; maximal runs of >= 30 residues are candidate
regions; retrieved at >= 50% coverage.

| Arm | Retrieved | Zero coverage |
|---|---|---|
| **13 graded labels** | **3 / 13** — AR Tau-5, Abeta42, AR Cys129 window | 8 |
| Control, as originally specified (511 rows, duplicates in) | 120 / 511 = **23.5%** | 318 |
| **Control, deduplicated and positives removed (358)** | 89 / 358 = **24.9%** | 229 |

**The published control figure reproduces.** §3.6 states 23.3% (119/511); this run
gives 23.5% (120/511) on the same specification, a one-region difference
attributable to DisProt having moved (the API query uses `release=current` and
returns no release identifier, so the draw cannot be pinned). Cleaning the control
moves it to 24.9%, which does not change any statement in the paper.

Six labels have **no qualifying disordered segment anywhere** in their model:
p27Kip1-D2, alpha-synuclein, c-Myc C203, NUPR1, hIAPP and the MYC Cys171 window.

## 3. The fourteen descriptors, now at n = 13

Per-label percentile within a pool of control regions matched to +/- 50% of its
length (pools under 10 dropped), two-sided 20,000-draw permutation test of the
mean percentile against Uniform(0,1), 10,000-resample bootstrap interval,
Benjamini-Hochberg across fourteen. Tau is dropped: at 758 residues its clean pool
holds 7 regions. **n = 12 labels.**

| Descriptor | mean percentile | 95% CI | p | q (BH) |
|---|---|---|---|---|
| **mean hydrophobic run length** | **0.724** | 0.528–0.878 | 0.0051 | **0.072** |
| **fraction of charged residues** | **0.295** | 0.196–0.403 | 0.0134 | **0.094** |
| fraction hydrophobic | 0.655 | 0.469–0.819 | 0.061 | 0.286 |
| fraction aromatic | 0.636 | 0.498–0.766 | 0.103 | 0.359 |
| max hydrophobic fraction, 12-mer | 0.618 | 0.441–0.779 | 0.160 | 0.382 |
| fraction proline | 0.616 | 0.437–0.774 | 0.164 | 0.382 |
| fraction glycine | 0.595 | 0.430–0.746 | 0.262 | 0.525 |
| Shannon entropy | 0.566 | 0.418–0.705 | 0.430 | 0.753 |
| fraction below pLDDT 50 | 0.454 | 0.283–0.631 | 0.581 | 0.796 |
| distance to nearest pLDDT >= 70 | 0.460 | 0.338–0.603 | 0.646 | 0.796 |
| mean pLDDT | 0.538 | 0.366–0.703 | 0.654 | 0.796 |
| minimum pLDDT | 0.535 | 0.387–0.678 | 0.682 | 0.796 |
| fraction polar | 0.482 | 0.300–0.665 | 0.827 | 0.872 |
| net charge per residue | 0.486 | 0.356–0.624 | 0.872 | 0.872 |

**The conclusion does not change: no descriptor survives correction.** What changes
is the shape of the failure. At n = 10 the smallest q was 0.41 and the largest raw
effect was aromatic content at p = 0.040 — a flat null. At n = 13 on a clean
control the two leading descriptors sit at **q = 0.072 and 0.094**, they point in
directions that agree with each other physically, and they are not the pLDDT
descriptors at all:

> The graded ligandable regions carry **longer uninterrupted hydrophobic runs** and
> **fewer charged residues** than length-matched experimentally evidenced disorder.

Both are composition, not predicted order. Every pLDDT-derived descriptor —
including folded adjacency, which §3.3 had once hoped to use for triage — sits at a
mean percentile within 0.05 of 0.5.

Per-label values for the two leading descriptors (percentile in brackets):

| Label | Tier | charged fraction | hydrophobic run |
|---|---|---|---|
| hIAPP mature peptide | A | 0.054 (0.034) | 1.75 (0.933) |
| MDM2 N-terminal lid | A | 0.143 (0.128) | 1.33 (0.602) |
| c-Myc C203/D205 | A | 0.143 (0.137) | 2.00 (0.920) |
| AR Tau-5 | B | 0.118 (0.139) | 1.79 (0.931) |
| TREX1 alpha7-alpha8 loop | A | 0.167 (0.155) | 0.00 (0.014) |
| AR Cys129 window | B | 0.190 (0.236) | 2.00 (0.920) |
| Abeta42 | B | 0.214 (0.267) | 2.38 (0.987) |
| p53 TAD1 | B | 0.227 (0.295) | 1.50 (0.784) |
| MYC Cys171 window | A | 0.286 (0.484) | 1.67 (0.857) |
| alpha-synuclein | B | 0.279 (0.505) | 1.72 (0.939) |
| p27Kip1 (p27-D2) | A | 0.333 (0.574) | 1.09 (0.174) |
| NUPR1 | B | 0.305 (0.593) | 1.42 (0.630) |

The signal is not uniform, and the exceptions are informative. **TREX1 is the one
case that contradicts both descriptors** — percentile 0.014 on hydrophobic run,
with no hydrophobic run at all in a 12-residue loop — and it is the only
crystallographic label, a loop on a folded exonuclease rather than a long IDR.
**p27Kip1 also sits against the hydrophobic-run trend** (0.174). Those two are also
the two labels that most resemble ordered structure. Read that way the tendency is a
property of long disordered segments, not of every graded label, which is a
sharper hypothesis than the one the data were gathered to test.

## 4. What this licenses, and what it does not

- It does **not** license "a two-descriptor signature identifies ligandable IDRs".
  Neither descriptor survives correction for fourteen tests at n = 12.
- It **does** license a pre-registrable prediction with a direction, a metric and
  a stated n. Holding the effect size fixed at a mean percentile of 0.724 and
  re-running the same permutation test at larger n, the rank-1 Benjamini-Hochberg
  threshold of 0.05/14 = 0.00357 is first cleared at **n = 14** (p = 0.0034;
  n = 13 gives 0.0045 and n = 12 gives 0.0062). So **two more graded labels at the
  same effect size would make hydrophobic run length survive correction** — which
  is also a warning, because an effect that turns on two labels is an effect worth
  distrusting until the labels are in. The prediction to register is the direction,
  not the threshold crossing.
- The published statement that no apo-side descriptor is triage-usable
  (AUC >= 0.8) stands, and the bootstrap intervals (about +/- 0.17 on a mean
  percentile) are what bound it.
- The retrieval result, 3 of 13, is unchanged and now rests on a control arm whose
  region list is saved.
