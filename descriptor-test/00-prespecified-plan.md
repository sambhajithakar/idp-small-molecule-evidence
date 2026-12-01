# Pre-specified analysis plan — descriptor-discrimination test
Written 30 Nov 2026, **before** any statistic was computed. Data acquisition
(AlphaFold DB v6 + UniProt REST) was complete for the target set and running for
the background set at the time of writing; no descriptor, test or p-value had
been evaluated.

## Question
Do cheap, public, apo-side descriptors — AlphaFold pLDDT, sequence composition,
and proximity to a confidently folded segment — distinguish the manuscript's
evidence-graded ligandable disordered regions (Table 1) from disordered regions
of the human proteome at large?

The manuscript already argues that cryptic-pocket machinery transferred from
folded proteins has no graded IDR benchmark to be tested on. This turns that
argument into a measurement: it uses our own grades as labels and asks whether
the public descriptors a triage pipeline would actually reach for carry any
signal at all.

A negative result is a result and will be reported as such.

## Positive set (10 regions, UniProt numbering)
Only graded entries whose region can be placed on a single-fragment AlphaFold
model. Each range is taken from the manuscript's Table 1 or from a UniProt
feature record; none is from recall.

| Target | Accession | Region | Source of the range | Tier | Mechanism class |
|---|---|---|---|---|---|
| MDM2 N-terminal lid | Q00987 | 12–25 | Table 1 (res 12–16 extended, 21–25 helical; mutated V14/T16/Q18/I19/E23) | A | pocket-like |
| p27Kip1 | P46527 | 58–105 | Table 1 (p27-D2 construct) | A | pocket-like + oligomer-stabilising |
| AR activation domain (Tau-5) | P10275 | 330–448 | Table 1 | B | oligomer-stabilising |
| alpha-synuclein | P37840 | 1–140 | Table 1 (full-length) | B | remodelling |
| c-Myc C203/D205 | P01106 | 193–213 | mapped covalent site +/- 10 residues (pre-specified rule) | A | covalent capture |
| p53 TAD1 | P04637 | 1–44 | UniProt region "Transcription activation (acidic)" | B | unresolved |
| NUPR1 | O60356 | 1–82 | Table 1 (full-length) | B | unresolved |
| Amyloid-beta 42 | P05067 | 672–713 | UniProt chain "Amyloid-beta protein 42" | B | remodelling (counter-example) |
| Tau | P10636 | 1–758 | Table 1 (full-length) | B | unresolved |
| TREX1 alpha7–alpha8 loop | Q91XB0 (mouse) | 167–178 | Table 1 | A | pocket-like |

**Excluded, with reasons:** NS5A-D2D3 (strain-specific JFH-1 construct, no
single-chain AlphaFold DB entry); EWS-FLI1 (Tier C, and a fusion with no
wild-type model); p53/FOXO4-DRI (already excluded from Table 1 as a peptide);
AR-NTD-AF1/K53 (same protein and overlapping range as Tau-5 — counted once).

## Background set
Seeded random sample of 420 reviewed human proteins (UniProtKB, organism 9606,
reviewed:true; universe 20,429; the 10 target accessions plus EWSR1 and MAX
removed). Sampling: seeded Fisher–Yates, mulberry32, seed **20261130**, first 420
of the shuffled pool. Each protein's AlphaFold DB v6 model is taken via the
public API, per-residue pLDDT from the CA B-factor column.

## Definitions (fixed in advance)
- **IDR segment**: maximal run of residues with pLDDT < 50 and length >= 30.
- **Background windows**: all non-overlapping windows of length L inside
  background IDR segments, where L is the length of the positive region being
  compared; plus, for comparison (i) below, all non-overlapping windows of
  length L anywhere in the background proteins.
- **Descriptors** (14): mean pLDDT; minimum pLDDT; fraction of residues with
  pLDDT < 50; sequence distance in residues to the nearest residue with
  pLDDT >= 70 (0 if the window contains one); net charge per residue (K,R = +1;
  D,E = -1); fraction charged (D,E,K,R); aromatic fraction (F,W,Y);
  hydrophobic fraction (A,V,L,I,M,F,W,C); proline fraction; glycine fraction;
  polar fraction (S,T,N,Q); Shannon entropy of amino-acid composition;
  maximum hydrophobic fraction over any 12-residue sub-window; mean
  hydrophobic-run length. Residue classes are stated explicitly rather than
  taken from a published scale, so that no constant comes from recall.
- **Comparisons**: (i) positive regions vs all same-length background windows;
  (ii) positive regions vs disorder-matched background windows (window mean
  pLDDT < 50).
- **Statistics**: per descriptor, Mann–Whitney U of the 10 positives against the
  background windows, AUC = U/(n1*n2) with 10,000-resample bootstrap CI over
  positives, and a protein-level permutation test (10,000 permutations) that
  resamples whole background proteins to respect clustering. Benjamini–Hochberg
  across the 14 descriptors, alpha = 0.05. Each positive region's percentile in
  the background distribution is reported individually.
- **Secondary, descriptive only (n per class is 1–3)**: distance-to-folded-domain
  by mechanism class, as a quantitative version of the manuscript's claim that
  resolved pocket-like cases abut folded structure.
- **Power**: with 10 positives, only large effects are detectable. Any null
  result will be reported with the detectable-effect bound, not as evidence of
  equivalence.

## Stopping rule
The analysis is run once, as specified above. If a descriptor is added or a
definition changed afterwards, the change and its reason are recorded in
`03-deviations.md` and the result is labelled post hoc.
