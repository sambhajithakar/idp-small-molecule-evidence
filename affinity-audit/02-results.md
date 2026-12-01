# Affinity admissibility audit — result

Constants audited: **39**. Criteria: A1_direct, A2_site_confirmed, A3_above_floor, A4_benign, A5_reversible.

- A1_direct: pass 35, fail 4, unknown 0, not applicable 0
- A2_site_confirmed: pass 8, fail 26, unknown 0, not applicable 5
- A3_above_floor: pass 16, fail 2, unknown 21, not applicable 0
- A4_benign: pass 16, fail 5, unknown 18, not applicable 0
- A5_reversible: pass 39, fail 0, unknown 0, not applicable 0  <- uninformative: constant across the set

**strict (unknown and n/a count as not passed)**  Spearman rho = +0.390, permutation p = 0.0135 (20,000 draws, two-sided), bootstrap 95% CI +0.041 to +0.666
**lenient (score as a fraction of the criteria that could be judged)**  Spearman rho = +0.291, permutation p = 0.0755 (20,000 draws, two-sided), bootstrap 95% CI +0.012 to +0.539

## The record sorted by score

| score | n | weakest Kd | strongest Kd | strongest constant in the band |
|---|---|---|---|---|
| 5/5 | 2 | 4.8 ± 1.3 mM | 2.2 ± 0.3 mM | SJ403 on p27Kip1 |
| 4/5 | 5 | 392 ± 128 µM (CSP) | 3.9 ± 1.3 µM | 34RH on Myc bHLHZip monomer |
| 3/5 | 21 | 3.5 mM | 5 ± 1 pM apparent | AM-7209 on MDM2 N-terminal lid |
| 2/5 | 10 | about 280 µM | 0.3 nM apparent (MST) | BU3-12 on AR transactivation domain 101-485 |
| 1/5 | 1 | 0.9 ± 0.3 µM | 0.9 ± 0.3 µM | 10050-C10 on c-Myc bHLHZip site 366-375 |

Constants at or below 1 µM: **7**; the highest score any of them reaches is **3/5**.
Constants passing all five: **2**; the strongest is **2.2 ± 0.3 mM** (SJ403, p27Kip1).
Constants scoring 4 or 5: **7**; the strongest is **3.9 ± 1.3 µM** (34RH, Myc bHLHZip monomer).

Constants whose assay resolution floor cannot be checked: **21 of 39** — 20 because the protein concentration is not reported, and 1 because the concentration series is in Supporting Information we could not obtain.

## The confound check, and what it does to the headline

Assay class could explain both the score and the achievable constant: an NMR titration
cannot report a nanomolar constant and an MST experiment is rarely run at millimolar
ligand. So the score vector was permuted **within assay class**, 20,000 draws, same seed,
holding class fixed.

| Test | rho | p |
|---|---|---|
| unstratified, strict score | +0.390 | 0.0135 |
| unstratified, lenient score | +0.291 | 0.0755 |
| stratified within assay class, strict score | +0.390 | 0.1702 |
| stratified within assay class, lenient score | +0.291 | 0.3079 |

| Assay class | n | rho within class (strict score) |
|---|---|---|
| MST | 7 | +0.577 |
| ITC | 6 | score constant, no rho |
| NMR titration | 6 | +0.478 |
| fluorescence quenching | 6 | -0.617 |
| FP competition | 4 | +0.775 |
| fluorescence polarisation | 4 | score constant, no rho |
| SPR | 3 | +0.866 |
| 19F relaxation global fit | 1 | score constant, no rho |
| DMR | 1 | score constant, no rho |
| induced-CD titration | 1 | score constant, no rho |
**The association does not survive holding assay class fixed.** Four of the five classes
large enough to look at go in the predicted direction and one goes the other way, and at
these counts that is not separable from class. So the claim "reported affinity tracks the
stringency of the measurement" is **not established here**, and this audit does not make it.
It is recorded as a direction with an unstratified p of 0.014 and a stratified p of 0.17,
which is what the data support and no more. **The lenient score has now crossed 0.05 in the
unstratified test as well**: it moved 0.21 (n = 36) to 0.35 (n = 37) stratified, and
0.033 (n = 37) to **0.076** (n = 39) unstratified, when the two c-Myc peptide constants of
Follis 2008 were added on 1 December 2026. Both scores' stratified tests remain
non-significant, and the lenient score's unstratified test no longer reaches 0.05 either.
That is the fourth enlargement of this record and the fourth time the association weakened.

## What the audit does establish

These four statements are descriptive, do not depend on the correlation, and each is
checkable from `02-scored.csv`:

1. **Every constant at or below 1 µM in the entire record scores 3 of 5 or worse** — seven
   constants, highest score 3. The three sub-nanomolar MST constants, the picomolar ITC
   constant and the PTP1B two-site ITC constant are among them.
2. **The two constants that pass all five criteria are both millimolar** (SJ403 2.2 mM and
   SJ710 4.8 mM on p27Kip1). The strongest constant that scores 4 or better is **3.9 ± 1.3 µM**
   (34RH on the Myc bHLHZip monomer), which is the same number §3.4 gives as the
   mutagenesis-confirmed ceiling, reached here by a different and mechanical route. Adding the
   two c-Myc site-peptide constants did not change it: at 13 µM and 4.4 µM they score 3 of 5,
   because the isolated-site construct makes A2 inapplicable and no concentration is published
   for the direct titrations.
3. **21 of 39 constants cannot be checked against their own assay's resolution floor** —
   twenty because the protein concentration is not reported, and one because the
   concentration series is in Supporting Information we could not obtain. This is the single
   most common reporting gap in the record and it is cheap to close. Reading the originating
   paper did not close it for the two c-Myc rows that cited it: Follis 2008 states only that
   the inhibitor was titrated against an equimolar protein component and gives no
   concentration in its main text.
4. **A5 is uninformative within this set**: every row passes it, because no covalent entry
   reports an equilibrium constant at all. Dropping A5 does not change any rank, so it does
   not change rho. The working rubric is therefore four criteria, not five.

## Limits, stated rather than left for a referee

- The flags are assigned by one reader from the recorded evidence, exactly as tier
  assignment is (§2.2), and they **await the second author's confirmation**.
- The rubric is ours. Another defensible rubric would move rows; the flags and their basis
  are published row by row so that a reader can re-score them.
- n = 39 constants over 10 assay classes. The stratified test is the honest one and it is
  not significant, and as of n = 39 neither is the lenient unstratified test.
- The audit covers only constants we could read. Constants in the papers whose Supporting
  Information we never obtained may be better reported than the main text shows.
- The per-class rho values in the confound table are recomputed by `audit.py` on every run;
  from 1 December 2026 this whole file is the script's own output plus this prose, so the
  numbers above cannot drift from the flags again.
- Two rows, t3-24 and t3-28, were re-based on 1 December 2026 after their originating paper
  was read in full. Neither flag changed; what changed is the stated reason. A2 fails there
  because the published mutagenesis is qualitative and was run at a different pH, not
  because no mutagenesis exists, and the constants belong to the whole 85-residue domain
  rather than to the deduced site.
