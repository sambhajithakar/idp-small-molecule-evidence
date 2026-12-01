# Affinity admissibility audit — pre-specified rubric

**Written 1 December 2026, before any flag was assigned or any statistic computed.**
Nothing below was changed after the result was seen; deviations, if any, are logged in
`03-deviations.md`.

## The question

Every published affinity constant for a small molecule against a disordered region sits
somewhere on a scale of how mechanically trustworthy it is. The question this audit asks is
not "is this paper good" but: **does the reported affinity depend on how many mechanical
checks the measurement passes?**

The field's implicit premise is that affinity is a property of the target-compound pair.
If instead the reported affinity tracks the stringency of the measurement, then the
affinity landscape of this literature is partly an artefact gradient, and a method trained
on these numbers is being fitted to the gradient.

## Direction of the prediction, stated in advance

**Positive association between log10(Kd) and admissibility score**: the more checks a
constant passes, the weaker (numerically larger) it is. The null is no association.
The test is two-sided, so the opposite result is reportable.

## The five criteria

Each is binary and is judged only from what the source itself reports. Every assignment
carries the wording it rests on in `01-flags.csv`.

**A1 — Direct.** The constant comes from a titration of the compound against the protein,
fitted to a stated model. It fails if the constant is derived from competition against
another ligand (the fluorescent probe's own constant then enters the number), or if it
comes from a simulation.

**A2 — Site-confirmed.** Binding is abolished, or reduced by about an order of magnitude,
by mutating or deleting the residues the same paper maps. A natural substitution inside the
mapped segment counts. A deletion counts. Localisation of a covalent adduct by MS does not
count, because it shows where the compound ends up, not that the site is required.

**A3 — Above the assay's own resolution floor.** A fitted Kd below the concentration of
protein the assay must hold cannot be resolved by it. The floors are declared here, by
assay class, before use:

| Assay class | Floor | Why |
|---|---|---|
| MST, fluorescence polarisation, fluorescence quenching | the stated concentration of labelled or probe-bound protein | below it the bound fraction saturates and the fit is unconstrained |
| SPR, BLI (immobilised protein) | the lowest concentration in the stated titration series | a constant below the series' bottom is extrapolation |
| DMR (dynamic mass redistribution) | the lowest ligand concentration in the stated series | *added 1 December 2026, after the first 34 rows were scored — see `03-deviations.md`, deviation 4*: the protein is immobilised, so the solution-phase species is the compound |
| ITC | 10 nM | the technique needs protein in the micromolar range; a constant orders of magnitude below that exceeds its stoichiometric resolution (the c-value limit) |
| NMR titration (CSP or intensity fit) | the stated protein concentration | the same bound-fraction argument |
| simulation | no floor; A1 already fails |

A constant passes A3 when it is at or above its class floor and inside the titrated range.
It is marked **unknown** when the source does not report the protein concentration or the
titration range. Unknowns are scored both ways (see `02-results.md`).

**A4 — Benign solution conditions.** Co-solvent at or below 5% (or none), pH reported and
within 6.5-7.5, and the measurement does not require the compound above a solubility or
self-assembly threshold the same paper reports. It fails on 20% DMSO, on a site mapped at
pH 4.5, and on a constant that exists only above the compound's stated aggregation
threshold.

**A5 — Reversible equilibrium.** The number is an equilibrium dissociation constant for
non-covalent binding. It fails for covalent or time-dependent adducts, and for cellular
potencies (EC50, IC50) reported in place of a constant.

**Score** = number of criteria passed, 0 to 5.

## The statistic

Spearman rank correlation between log10(Kd in molar) and score, over every row that reports
a measured equilibrium constant. Significance by a **20,000-draw two-sided permutation test**
on the score vector, seeded 20261201, implemented in `audit.py` with no external
statistics package. Ties are handled by average ranks. A bootstrap over rows (10,000
resamples, same seed stream) gives the interval.

Rows excluded from the correlation, and why, listed row by row in `01-flags.csv`:
simulated constants (no measurement), rows reporting no constant at all, and the folded
comparator row.

## What would refute the finding

One constant at or below 1 µM that passes all five criteria, for a site lying wholly inside
a region with experimental evidence of disorder. That is a single well-controlled
measurement, and it is the experiment this audit asks for.
