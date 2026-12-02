# A control that needed no embedding: region length

2 December 2026, **corrected the same day** — the first version of this file
reported a separation twice as large as the data supports, from a method defect.
What was wrong, and how it was found, is in `03-correction.md`; this file now
carries only figures another party reproduces from the archived files.

All numbers below are on the same 378 regions as the embedding arm — 20 graded
labels, 358 controls, 205 proteins — with the feature scored as itself, label
positive, ties at half. 2000 bootstrap resamples over proteins, 2000 label
permutations, two-sided.

| arm | AUROC | 95% CI | permutation p | separation from chance |
|---|---|---|---|---|
| region length, 1 parameter | 0.381 | 0.226–0.580 | 0.078 | 0.119 |
| aromatic fraction (F/W/Y), 1 parameter | 0.658 | 0.485–0.781 | 0.0140 | 0.158 |
| aromatic fraction, length-residualised | 0.661 | 0.508–0.778 | 0.0145 | 0.161 |

Oriented so that *shorter means label*, the length figure is 0.619. Median region
length is **24 residues for the labels against 38 for the controls**, but **mean
length is 74.2 against 74.7** — the control distribution is right-skewed, and
that gap between the medians and the means is the whole story of the correction.
The literature thread's independent recomputation gives 0.381 on all twenty and
0.296 on the seventeen non-degenerate labels; both are in
`headtohead-dec02/05-length-confound-recomputed.md` and this file does not
compete with them.

## What stands

**1. The direction of the confound is real and reproduces on every framing:
graded labels are shorter.** That is what the construction predicts — a graded
label is a mapped site, as short as the mutagenesis that confirmed it, while a
control is a whole predicted disordered segment — and it belongs in the released
benchmark's documentation so no later user mistakes it for signal.

**2. It is not the strongest discriminator, which is what the first version of
this file claimed.** At a separation of 0.119 with a two-sided permutation p of
0.078, length **does not reach significance** on this set, and it separates
*less* than the one-parameter aromatic baseline. The earlier claim that it
separated twice as strongly was an artefact.

**3. The aromatic finding is not the length confound in disguise.** Residualising
on length moves it from 0.658 to 0.661 — if anything up — with the permutation p
unchanged at 0.014. The control that would most plausibly have explained the
composition result away leaves it where it was. This replaces the 0.671 → 0.667
pair reported earlier, which came from the same defective machinery; the
conclusion is identical and the figures are not.

**4. No label protein contributes a control region** — zero of the twenty share
an accession with any control, confirmed independently here and by the
literature thread. So every label-versus-control comparison on this set is
across proteins, a within-protein framing of this confound cannot be computed,
and leave-one-protein-out grouping cannot prevent class leakage here because
there is none to prevent. That is a property of the benchmark worth printing, and
it is why `score.py` now standardises globally and carries a direction-stability
check.

## What this still does not say

It does not say the labels are correct, that aromatic content causes
ligandability, or that 20 positives support a predictor.
