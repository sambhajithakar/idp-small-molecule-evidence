# Correction: where the length separation of 0.332 came from

Raised 2 December 2026 by the local session and the coordinator independently,
within an hour of the figure being circulated, and confirmed here. The figure
did not reproduce; this file says why, in full, rather than quietly restating a
smaller number.

## What was reported, and what is true

Reported: region length separates the 20 graded labels from the 358 controls with
an AUROC of 0.168 — a separation of 0.332 from chance, twice the aromatic
baseline's — and was circulated to the literature thread and into a draft of
§3.6 as "the strongest single discriminator on these 378 regions".

True, as a per-region area under the curve on the archived files: **0.381**
(separation 0.119, two-sided permutation p 0.078). Length separates *less* than
the aromatic baseline and does not reach significance. Three parties now agree
on 0.381, with 0.296 on the seventeen non-degenerate labels and 0.349 excluding
tau.

## The defect, exactly

`score.py`'s primary arm scored each region out-of-fold by projecting it onto a
difference of class means refit on every held-out protein, with the features
standardised **inside each fold**. Two things make that invalid on this region
set, and together they produced the number:

1. **Mean region length is 74.2 residues for the labels and 74.7 for the
   controls** — a difference of half a residue. The medians differ, 24 against
   38, only because the control lengths are right-skewed. So the difference of
   class means that the projection fits is within noise of zero and **its sign is
   noise**: it points one way on 181 of 205 held-out proteins and the other way
   on 24. The pooled score measures that instability.
2. **No protein carries both a label and a control** (0 of 20 label accessions
   share one), so every held-out fold is single-class, and pooling scores that
   were centred and scaled against 205 different fold statistics compares
   quantities that are not on the same scale. Leave-one-protein-out was buying
   nothing here, because there was no within-protein leakage to prevent.

Reproducing it: the fixed scorer run on length still returns 0.169 through that
arm, with the stability diagnostic reading mean cosine 0.766 and 24 opposed
folds. The literature thread independently reconstructed it at 0.847, whose
complement 0.153 is within implementation noise of 0.168 — the same artefact
from the other orientation.

## What was changed

- `score.py`: standardisation is **global and unsupervised**, and the
  one-parameter arms are scored as **plain AUROCs** with no fit and no folds,
  because for a single feature a fitted direction adds nothing and can only
  destabilise. The fold structure is kept for the embedding arm, where all it is
  claimed to buy is that a region's own label never enters its direction.
- `score.py` now emits a **direction-stability diagnostic** — mean cosine of the
  per-fold directions to the pooled direction, and the number of opposed folds —
  and the results template states that a low cosine voids the pooled AUROC above
  it. This check would have caught the error before it was circulated.
- `00-protocol-frozen.md` §4 amended, before any embedding exists, and the
  amendment named as a correction rather than folded in silently.
- `01-length-control.md` rewritten. The aromatic residualisation pair is
  corrected too, from 0.671 → 0.667 to **0.658 → 0.661** (p 0.0140 → 0.0145),
  since it came from the same machinery; that conclusion is unchanged.
- §3.6 of the manuscript: the sentence citing the refitted framing is replaced by
  the artefact and its cause, and the residualisation figures are corrected.

## What the episode is worth keeping for

The error was circulated for about forty minutes and caught by recomputation
from archived files with matching hashes, which is the only reason it was caught
at all. Two general lessons, both now enforced in code: **a fitted direction on
one feature is never worth the instability**, and **a pooled out-of-fold score is
meaningless unless the per-fold direction is stable, so the stability must be
reported beside the score.**
