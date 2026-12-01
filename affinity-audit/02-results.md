# Affinity admissibility audit — result

Constants audited: **37**. Criteria: A1_direct, A2_site_confirmed, A3_above_floor, A4_benign, A5_reversible.

- A1_direct: pass 33, fail 4, unknown 0, not applicable 0
- A2_site_confirmed: pass 8, fail 26, unknown 0, not applicable 3
- A3_above_floor: pass 16, fail 2, unknown 19, not applicable 0
- A4_benign: pass 14, fail 5, unknown 18, not applicable 0
- A5_reversible: pass 37, fail 0, unknown 0, not applicable 0  <- uninformative: constant across the set

**strict (unknown and n/a count as not passed)**  Spearman rho = +0.402, permutation p = 0.0140 (20,000 draws, two-sided), bootstrap 95% CI +0.043 to +0.675
**lenient (score as a fraction of the criteria that could be judged)**  Spearman rho = +0.349, permutation p = 0.0334 (20,000 draws, two-sided), bootstrap 95% CI +0.059 to +0.589

## The record sorted by score

| score | n | weakest Kd | strongest Kd | strongest constant in the band |
|---|---|---|---|---|
| 5/5 | 2 | 4.8 ± 1.3 mM | 2.2 ± 0.3 mM | SJ403 on p27Kip1 |
| 4/5 | 5 | 392 ± 128 µM (CSP) | 3.9 ± 1.3 µM | 34RH on Myc bHLHZip monomer |
| 3/5 | 19 | 3.5 mM | 5 ± 1 pM apparent | AM-7209 on MDM2 N-terminal lid |
| 2/5 | 10 | about 280 µM | 0.3 nM apparent (MST) | BU3-12 on AR transactivation domain 101-485 |
| 1/5 | 1 | 0.9 ± 0.3 µM | 0.9 ± 0.3 µM | 10050-C10 on c-Myc bHLHZip site 366-375 |

Constants at or below 1 µM: **7**; the highest score any of them reaches is **3/5**.
Constants passing all five: **2**; the strongest is **2.2 ± 0.3 mM** (SJ403, p27Kip1).
Constants scoring 4 or 5: **7**; the strongest is **3.9 ± 1.3 µM** (34RH, Myc bHLHZip monomer).

Constants whose assay resolution floor cannot be checked: **19 of 37** — 18 because the protein concentration is not reported, and 1 because the concentration series is in Supporting Information we could not obtain.

## The confound check, and what it does to the headline

Assay class could explain both the score and the achievable constant: an NMR titration
cannot report a nanomolar constant and an MST experiment is rarely run at millimolar
ligand. So the score vector was permuted **within assay class**, 20,000 draws, same seed,
holding class fixed.

| Test | rho | p |
|---|---|---|
| unstratified, strict score | +0.402 | **0.0140** |
| unstratified, lenient score | +0.349 | 0.0334 |
| **stratified within assay class, strict score** | +0.402 | **0.1554** |
| stratified within assay class, lenient score | +0.349 | 0.3517 |

| Assay class | n | rho within class (strict score) |
|---|---|---|
| MST | 7 | +0.577 |
| NMR titration | 6 | +0.478 |
| fluorescence quenching | 6 | **-0.617** |
| ITC | 6 | score constant, no rho |
| FP competition | 4 | +0.775 |
| SPR | 3 | +0.866 |
| fluorescence polarisation | 2 | score constant, no rho |

**The association does not survive holding assay class fixed.** Four of the five classes
large enough to look at go in the predicted direction and one goes the other way, and at
these counts that is not separable from class. So the claim "reported affinity tracks the
stringency of the measurement" is **not established here**, and this audit does not make it.
It is recorded as a direction with an unstratified p of 0.014 and a stratified p of 0.16,
which is what the data support and no more. The lenient score's stratified p moved from
0.21 at n = 36 to **0.35** at n = 37 when the PTP1B row was added, which is a further reason
not to rest anything on it.

## What the audit does establish

These four statements are descriptive, do not depend on the correlation, and each is
checkable from `02-scored.csv`:

1. **Every constant at or below 1 µM in the entire record scores 3 of 5 or worse** — seven
   constants, highest score 3. The three sub-nanomolar MST constants, the picomolar ITC
   constant and the PTP1B two-site ITC constant are among them.
2. **The two constants that pass all five criteria are both millimolar** (SJ403 2.2 mM and
   SJ710 4.8 mM on p27Kip1). The strongest constant that scores 4 or better is **3.9 ± 1.3 µM**
   (34RH on the Myc bHLHZip monomer), which is the same number §3.4 gives as the
   mutagenesis-confirmed ceiling, reached here by a different and mechanical route.
3. **19 of 37 constants cannot be checked against their own assay's resolution floor** —
   eighteen because the protein concentration is not reported, and one because the
   concentration series is in Supporting Information we could not obtain. This is the single
   most common reporting gap in the record and it is cheap to close.
4. **A5 is uninformative within this set**: every row passes it, because no covalent entry
   reports an equilibrium constant at all. Dropping A5 does not change any rank, so it does
   not change rho. The working rubric is therefore four criteria, not five.

## Limits, stated rather than left for a referee

- The flags are assigned by one reader from the recorded evidence, exactly as tier
  assignment is (§2.2), and they **await the second author's confirmation**.
- The rubric is ours. Another defensible rubric would move rows; the flags and their basis
  are published row by row so that a reader can re-score them.
- n = 37 constants over 10 assay classes. The stratified test is the honest one and it is
  not significant.
- The audit covers only constants we could read. Constants in the three papers whose
  Supporting Information we never obtained may be better reported than the main text shows.
- The per-class rho values in the confound table were recomputed at n = 37 with `audit.py`'s
  own Spearman on the strict score; they differ in the third decimal from the n = 36 table
  this file replaces.
