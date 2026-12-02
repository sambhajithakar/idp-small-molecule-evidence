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
| region length, 1 parameter | 0.381 | 0.226–0.580 | 0.0715 | 0.119 |
| aromatic fraction (F/W/Y), 1 parameter | 0.658 | 0.485–0.781 | 0.014 | 0.158 |
| aromatic fraction, length-residualised | 0.661 | 0.508–0.778 | 0.014 | 0.161 |

Oriented so that *shorter means label*, the length figure is **0.619**, with a
two-sided permutation p of **0.0715** over 20,000 shuffles. The orientation is
stated because without it the figure and its complement are both quotable, and
that is how the retracted 0.332 travelled.

**The seventeen-label figure is higher for a reason that disqualifies it as the
headline.** On the non-degenerate seventeen it is 0.704 (p 0.0036), and on 17 vs
348 it is 0.696 (p 0.0055) — but the three labels that rule removes are
`asyn-full` (140 residues), `nupr1` (82) and `tau-full` (758), **three of the
four longest labels of the twenty**. The rule exists because a region spanning
its whole protein has exactly one length-matched window and so has no
within-protein percentile; for a *length* AUROC it is a filter correlated with
the feature under test, and it is what makes the result significant. The
reportable figure is therefore the all-twenty one, which does not reach
significance, with the subset figure printed beside it and its exclusion rule
named. Median region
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
0.0715, length **does not reach significance** on this set, and it separates
*less* than the one-parameter aromatic baseline. The earlier claim that it
separated twice as strongly was an artefact.

**3. The aromatic finding is not the length confound in disguise.** Residualising
on length moves it from 0.658 to 0.661 — if anything up — with the two-sided permutation p
unchanged at **0.014, and that figure is deliberately printed without a
direction**: this file's pair from 2000 permutations moved 0.0140 → 0.0145 and
the literature thread's from 20,000 moved 0.0147 → 0.0135, in opposite
directions, which is what Monte-Carlo error of 0.0026 and 0.0008 respectively
predicts. The two areas under the curve agree to three decimals and the
conclusion rests on them; the move in p is noise and is not reported as a shift. Two things separate this pair from the 0.671 → 0.667,
p 0.0085 → 0.0095 reported earlier: the plain AUROC in place of the refitted
projection, and a two-sided permutation where the first was one-sided. The
aromatic arm barely moved because its class means genuinely differ and its
direction was stable — which is why length, whose means differ by half a
residue, did not survive the same treatment. The control that would most plausibly have explained the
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
