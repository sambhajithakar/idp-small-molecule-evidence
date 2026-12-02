# Draft §3.6 text for the ESM-2 arm

**Status, stated first because it governs what may be printed:** the numbers in
this draft are the Remote Control session's, reported through the coordinator.
**The frozen scorer in `esm-arm/score.py` has not been run on them**, because no
embedding file was pushed to any branch of the repository and none has reached
`/mnt/project-files/`. Until it is, this text is a draft against reported
figures and not a result this thread has verified. What is needed is
`embeddings-650M.csv` with the layout `00-protocol-frozen.md` §3 specifies, or
whatever layout that run produced plus its manifest, and the scorer will be run
without modification.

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
per-protein weighting 0.503 and 0.561. **The bound belongs in the same sentence
as the null: at twenty labels drawn from thirteen proteins, only an area under
the curve of 0.698 or above would have reached p < 0.05, so what this arm
excludes is a strong pooled-embedding signal and not a weak one.** The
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
  ligandable IDRs" is not what 0.495 with a 0.698 detection floor supports.
