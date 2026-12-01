# Deviations from the pre-specified rubric

**1. A stratified permutation test was added after the primary result was computed.**
The rubric declared one test: Spearman rho with an unstratified permutation p. On seeing
rho = +0.402 (p = 0.019) it was obvious that assay class could produce the same pattern, so
a within-class permutation was added as a confound check. It was added **before any
manuscript text was written from the result**, and it is reported alongside the primary
test rather than in place of it. The stratified p (0.17) is the number the conclusion rests
on, not the unstratified one.

**2. A5 turned out to be constant across the audited set.** The rubric did not anticipate
that no covalent entry reports an equilibrium constant, so A5 passes for every row. It is
retained in the published scores for transparency, and the results file states that it
carries no information and does not affect any rank.

**3. Three rows carry `na` for A2** (EGCG and YX-A-1 on hIAPP, 34RH on the isolated 11-mer)
because there is no mapped site to mutate. The rubric's strict score counts `na` as not
passed, which penalises them; the lenient score does not. Both are reported.

**4. Nothing was re-scored after the statistics were seen.** `01-flags.csv` was written in
one pass from the recorded evidence and the basis column was filled at the same time.

## Deviation 4 — a resolution floor declared for an assay class that arrived after scoring (1 December 2026)

The route-1 curation round added a seventeenth target (human PrP^C^, Zn(II)-BnPyP) whose
tighter constant comes from **dynamic mass redistribution**, a class the rubric's floor table
did not contain, because no row in the record used it when the floors were declared. The floor
adopted is **the lowest ligand concentration in the titration series**, by the same reasoning
the rubric gives for SPR and BLI: the protein is immobilised, the solution-phase species is the
compound, and nothing below the series is observed. This floor was written **after** the first
34 rows were scored, which is a departure from the plan and is logged here for that reason. It
changes nothing in practice: the concentration series for that assay is reported only in
Supporting Information figures we could not obtain, so the row is flagged **unknown** on A3
under any floor definition.

Two consequences of the two added rows are recorded so that the earlier numbers are not read as
still current. The record is now **36 constants over 10 assay classes**, not 34 over 9. The
unstratified association strengthened slightly (strict rho +0.402 → +0.418, p 0.0187 → 0.0110;
lenient rho +0.332 → +0.364, p 0.0541 → 0.0304) and the stratified test still does not reach
significance (strict p 0.1697 → 0.1570; lenient p 0.4161 → 0.2118), so the conclusion of the
confound check is unchanged and the correlation is still not claimed. Neither new constant is at
or below 1 µM, so the finding about the sub-micromolar band is untouched.
