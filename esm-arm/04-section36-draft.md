# Draft §3.6 text for the ESM-2 arm

**Status, stated first because it governs what may be printed:** every number in
this draft is the Remote Control session's, reported through the coordinator.
**The frozen scorer in `esm-arm/score.py` has not been run on any of them**: no
embedding file was pushed to any branch and none reached `/mnt/project-files/`,
and that session has since hit its usage limit, so none is coming today. These
figures therefore rest on that run's own analysis, not on the pre-registered
scorer, and §3.6 must say so in as many words unless the embeddings arrive and
the scorer is run. If they do arrive — `embeddings-650M.csv` in the layout
`00-protocol-frozen.md` §3 specifies, or whatever layout that run produced plus
its manifest — the scorer runs unmodified and whatever it returns replaces this.

**The layer-24 p is interim**, computed on 413 of 1,000 permutation draws, with
the rest unfinished. It is labelled interim wherever it appears here and must be
in the manuscript too, or be replaced by the completed value.

---

## The paragraph

**The Section 3.6 negative extends from hand-built descriptors to a learned
representation, and the extension is a bounded null rather than an equivalence.**
We embedded all 378 regions with ESM-2 650M, mean-pooling the final transformer
layer over each region's residues, and scored label against control with
protein-grouped cross-validation over 1,000 protein-level permutations. The
pooled embedding reaches an area under the curve of 0.495 raw (p = 0.96), 0.567
after residualising on region length (p = 0.53) and 0.519 after residualising on
amino-acid composition (p = 0.85); a prototype-cosine variant gives 0.495 and
per-protein weighting 0.503 and 0.561. An intermediate layer was then tested on
the same regions: layer 24 reaches 0.6353 length-matched against a permutation
null of 0.4927 ± 0.0989 (p = 0.191, **interim**, 413 of 1,000 draws) and 0.6341
unmatched (p = 0.188). **The bound belongs in the same sentence
as the null: at twenty labels drawn from thirteen proteins, only an area under
the curve of about 0.69 or above would have reached p < 0.05 two-sided at
protein level, so what this arm excludes is a strong pooled-embedding signal and
not a weak one. The largest effect any arm produced, layer 24's 0.635, sits
below that floor — and below the one-sided 0.664 as well, so the claim does not
turn on the convention: these data are underpowered rather than flat, and what
would settle the question is more graded pairs, not a different
representation.**

The floor was reproduced independently in this thread from the archived files,
on the real group structure — twenty labels in thirteen proteins with sizes
5/3/2 and ten singletons, 358 controls in 192 proteins, no accession shared —
with one exchangeable score per protein and label status permuted at protein
level, 20,000 draws: median 0.499, standard deviation 0.0990, and the 90th,
95th, 97.5th and 99th percentiles at 0.628, 0.664, 0.691 and 0.724. The figure
first circulated as 0.698 is the two-sided 97.5th quantile, and quoting it as a
one-sided floor beside two-sided p-values would have been a mismatch of exactly
the kind that cost this section three figures earlier the same day. The
residualised figure sitting above the raw one is the length confound reported
above acting in the direction that labels are shorter, so removing length removes
a feature that works against the label direction rather than for it.

**The within-protein arm is the more informative one, and it points at what the
embedding direction actually encodes.** Scored against same-protein windows,
graded labels sit at the 49th percentile of their own protein — chance, with a
confidence interval of 0.373 to 0.664 and p = 0.92 — while unselected evidenced
disorder sits at the 67th, *above* the labels rather than below them
(p = 0.082 with regions clustered by protein, which is the figure we report; the
seventeen regions involved come from ten proteins and are not independent). The
reading we will defend is mechanical: **a direction built from the graded labels
is largely a disorder-likeness direction, not a ligandability direction**, which
is also the most economical explanation of the pLDDT retrieval result in Section
3.6 — a disorder filter recovers two of ten graded sites because it is measuring
the same thing the embedding is.

**Three limits travel with it.** ESM-2 is pretrained on UniRef, so every sequence
here is inside its pretraining distribution; that is not label leakage, since the
graded labels exist nowhere in public data in this form, but it means this arm
cannot be read as a held-out test of the representation. Mean pooling discards
position, so the result bounds *pooled* embeddings and not ESM-2 as such — a
representation carrying the signal only in per-residue structure would be scored
as null here. And thirteen proteins is the effective sample size for every
grouped figure above, which is why the detectable-effect bound is as loose as it
is.

---

## Two things I would not print

- **The unclustered p of 0.030.** Treating seventeen regions from ten proteins as
  independent is the same error class that produced three wrong figures in this
  section already today. Print the clustered 0.082 and name the clustering;
  printing both invites the reader to prefer the smaller one.
- **Any wording that reads as equivalence.** "ESM-2 does not distinguish
  ligandable IDRs" is not what 0.495 with a 0.698 detection floor supports, and
  it is not what layer 24's 0.635 supports either.
- **A floor whose tail convention is not stated.** "0.698" bare reads as
  one-sided; print "about 0.69, protein-level, two-sided".
- **Any sentence implying this thread verified the figures.** It did not. Either
  the text credits the run's own analysis, or the embeddings arrive and the
  frozen scorer speaks.

## What this closes, and what it does not

It closes the "the descriptors were too crude" objection, which is the strongest
objection §3.6 faced: the negative now covers a learned representation at two
depths, with composition and length controls, and with the detection floor
printed. It does not close the question itself — at thirteen proteins nothing
here could have.
