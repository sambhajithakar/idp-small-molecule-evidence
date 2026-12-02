# A control that needed no embedding: region length

2 December 2026. Run while the ESM weights were still out of reach, on the same
378 regions and with the identical leave-one-protein-out procedure `score.py`
applies to the embedding arm (mean-difference projection, fold unit = UniProt
accession, 2000 bootstrap resamples over proteins, 2000 label permutations).

| arm | AUROC | 95% CI | permutation p | separation from chance |
|---|---|---|---|---|
| region length, 1 parameter | **0.168** | 0.078–0.273 | 0.984 | **0.332** |
| aromatic fraction (F/W/Y), 1 parameter | 0.671 | 0.507–0.787 | 0.0085 | 0.171 |
| aromatic fraction, length-residualised | 0.667 | 0.514–0.785 | 0.0095 | 0.167 |

Median region length is **24 residues for the 20 graded labels and 38 for the
358 controls**; median aromatic fraction 0.082 against 0.041.

## Two things follow, and they point in opposite directions

**1. The strongest single discriminator in this region set is region length, and
it is an artefact of how the two arms were built.** An AUROC of 0.168 is a
separation of 0.332 from chance — twice the aromatic baseline's — in the
direction that graded labels are *shorter*. That is what the construction
predicts: a graded label is a mapped binding site, as short as the mutagenesis
that confirmed it, while a control is a whole predicted disordered segment. Any
arm scored on these 378 regions can reach a respectable number by learning
length, so **length has to be reported beside every result on this set**, and
the embedding arm's protocol now guards on separation from chance rather than
raw AUROC because a raw-AUROC guard would have walked straight past 0.168.

**2. The aromatic finding is not the length confound in disguise.** Residualising
the aromatic fraction on length moves it from 0.671 to 0.667 and its permutation
p from 0.0085 to 0.0095 — no material change. The one-parameter aromatic
separation survives the control that would most plausibly have explained it
away. That strengthens the companion result in `headtohead-dec02/02-results.md`
rather than weakening it, and it is the control that result needed.

## What this does not say

It does not say the labels are correct, that aromatic content causes
ligandability, or that 20 positives support a predictor. It says that on this
benchmark one trivial feature is strongly informative for a reason that is
documented, and that the aromatic result is not reducible to it.
