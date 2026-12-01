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
