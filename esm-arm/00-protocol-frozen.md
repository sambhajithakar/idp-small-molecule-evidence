# Protein language model arm — protocol, frozen before any embedding was computed

2 December 2026. Nothing below was changed after an embedding existed. Any
departure goes in `03-deviations.md`, not into this file.

## 1. Why this arm exists

Section 3.6 of the manuscript reports a negative result: **public descriptors do
not identify the graded ligandable IDRs.** That null has been re-measured four
times and weakened each time, and its standing objection is that the descriptors
tested are all hand-built sequence or structure features. A protein language
model embedding is the first test of the same question with a *learned*
representation, so it is the arm that can either strengthen the null or refute it.

The companion arm in `headtohead-dec02/` established the comparator that matters:
a **one-parameter aromatic baseline (F/W/Y fraction)** separates the 20 graded
labels from the 358 control regions, while DIRseq's trained per-residue
amplitudes are null on the same regions. So the question here is not "does ESM
beat chance" but **"does a 480- or 1280-dimensional learned embedding beat one
hand-counted parameter?"**

## 2. Data, fixed

- `regions.csv` — 378 regions: **20 graded labels** (2 Tier A, 18 Tier B, by the
  corrected coordinates of `label-set-canonical-dec02.csv`) and **358 control
  IDRs** from 192 proteins. This is the same region set the aromatic and DIRseq
  arms were scored on, unchanged, so the three are directly comparable.
- `sequences.fasta` — 206 UniProt sequences. Every region was checked to fall
  inside its sequence before this file was frozen: 0 missing accessions, 0
  out-of-range regions.
- `seen` is **DIRseq's** validation flag, not a statement about ESM pretraining
  (see §6).

## 3. The representation

ESM-2, `esm2_t12_35M_UR50D` (480-d) and, if the machine allows it,
`esm2_t33_650M_UR50D` (1280-d). Per-residue representations from the final
layer, **mean-pooled over the region's residues only**. Pooling is the whole
feature construction; no fine-tuning, no supervised layer on top of the
transformer.

Long sequences: ESM-2 takes 1022 residues. A protein longer than that is
windowed to **the 1022 residues centred on the region**; 23 of 206 sequences
need this. One control region (c85, Q09472, residues 1–1045) is itself longer
than the cap, and for it the **first 1022 residues of the region** are pooled;
the output marks it `truncated`. Both rules are properties of the sequence and
the region, not of the label, so neither can leak the answer. Fixed before any
embedding was computed, after a self-test (`selftest.py`) checked that all 378
windows recover their region exactly.

## 4. The analysis, specified before the numbers

Primary outcome: **AUROC for label vs control, leave-one-protein-out.** The fold
unit is the UniProt accession, so no protein contributes to both the fit and the
evaluation.

The classifier is a **mean-difference projection**: on each training fold the
features are standardised, the difference of the label and control means gives a
direction, and a held-out region is scored by its projection onto that
direction. This is chosen over logistic regression as the primary because there
are 20 positives against 480 or 1280 dimensions, where a fitted linear model
would be dominated by its regularisation rather than by the data; it has no
hyperparameter to tune; and — the reason it is this and not a nearest-centroid
cosine — **for a single feature it reduces exactly to that feature's own value**,
so the one-parameter comparators are scored by the identical procedure rather
than a different one. A centroid cosine was written first and rejected on
synthetic data, before any real embedding existed, because normalising a
one-dimensional vector keeps only its sign and so pins every one-parameter arm
at AUROC 0.500; it is kept as a secondary for the embedding only. L2 logistic regression is
reported beside it as a secondary, with its regularisation fixed in advance
(C = 1.0 on standardised features).

**Amended 2 December 2026, before any embedding existed, as a correction and not
a refinement** (`03-correction.md`): standardisation is **global and
unsupervised**, never per fold, because no protein on this set carries both a
label and a control, so every held-out fold is single-class and pooling scores
scaled against 205 different fold statistics compares incomparable quantities.
The **one-parameter comparators are scored as plain AUROCs**, with no fit and no
folds, because a fitted direction on a single feature adds nothing and can only
destabilise — on region length, whose class means differ by half a residue, it
produced a separation twice the true one. The primary arm now reports a
**direction-stability diagnostic** beside its AUROC, and a low mean cosine or a
non-trivial count of opposed folds voids that AUROC rather than qualifying it.

95% CI by bootstrap over proteins (2000 resamples of the 206 accessions, the
AUROC recomputed from the out-of-fold scores of the resampled proteins). p by
**label permutation with the whole leave-one-protein-out procedure refitted**
(2000 permutations for the centroid arm and the one-parameter arms, which are
cheap; the logistic secondary carries a bootstrap CI only, and that is stated
rather than a permutation p being implied).

Secondary: the same AUROCs restricted to the DIRseq-unseen proteins.

Confound guard, pre-specified: the comparison is on **separation from chance**,
|AUROC − 0.5|, not on raw AUROC, because an arm at 0.17 separates exactly as
strongly as one at 0.83 and a raw-AUROC guard would miss it. If **region length
alone** separates within 0.05 of the embedding's separation, the embedding result
is reported as confounded by length rather than as a representation result.

## 5. The expectation, recorded so it can be refuted

Written before running: **ESM-2 mean-pooled embeddings will not beat the
one-parameter aromatic baseline**, and the embedding AUROC will fall below 0.70.
If that is wrong the paper gains a positive result and §3.6 must be narrowed
again; if it holds, the §3.6 null survives its first learned-representation test
and the aromatic baseline's standing improves.

## 6. Limits, written before the result

- ESM-2 is pretrained on UniRef, so **every sequence here is in its pretraining
  distribution.** That is not label leakage — the graded labels are ours and
  exist nowhere in public data in this form — but it does mean "unseen" in this
  file refers to DIRseq's split and cannot be read as unseen by ESM.
- Mean pooling over a region discards position. A representation that carries
  the signal only in per-residue structure would be scored as null here. This
  arm therefore bounds *pooled* embeddings, not ESM-2 as such.
- n = 20 positives. A confidence interval on an AUROC from 20 positives is wide
  whatever it reports, and the comparison between arms is better powered than
  any single arm's absolute value.
- The embeddings are computed on a different machine from the scorer, so the run
  log and the model checksum travel with the numbers.
