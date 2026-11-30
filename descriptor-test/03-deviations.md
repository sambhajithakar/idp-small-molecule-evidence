# Deviations from the pre-specified plan

1. **Group-level statistic.** The plan named a Mann–Whitney U of the 10
   positives against pooled background windows, with a cluster permutation.
   Because each positive region has its own length and is therefore compared to
   its own length-matched background pool, the pooled U is not well defined
   across positives. Implemented instead: each positive's **percentile** within
   its own length-matched background pool, then a two-sided permutation test of
   whether the 10 percentiles depart from Uniform(0,1) in mean (20,000
   permutations), plus a 10,000-resample bootstrap CI of the mean percentile
   over the positives. The mean percentile equals the per-positive AUC averaged
   over positives, so the reported effect size is on the planned scale.
   Decided and written **before any statistic was computed**.
2. **Background size.** 420 proteins were requested; 405 returned a model and
   a first pass left some files truncated by concurrent fetching. Those were
   re-fetched at lower concurrency. The count of proteins and of residues
   actually used is printed by `analyse.py` and recorded in the report, and the
   failures are listed in the dataset under `bg_errors`.
3. Nothing else. No descriptor was added, dropped or redefined after the first
   result was seen.
4. **Tau is excluded from one comparison.** No protein in the 405-protein
   background sample carries a disordered segment of 758 residues, so the
   758-residue length class has no disorder-matched window and Tau drops out of
   that comparison (n = 9 there, n = 10 elsewhere). Noted when the window
   counts were computed, before any test statistic.
5. **A third background was tried and abandoned.** "Anchor matching" — windows
   containing at least one residue below pLDDT 50, applied identically to
   positives and background — was written to remove the circularity in
   comparison (ii). It was dropped because four of the ten positives contain no
   residue below pLDDT 50 at all and would have been excluded by their own
   anchor criterion. That fact is a result (§1 of the report), not a nuisance,
   so it is reported instead.
6. **A control arm was added: DisProt.** 511 experimentally evidenced human
   disorder regions, as the non-circular comparison group the plan lacked. It
   was added because comparison (ii) is circular by construction, and it
   changed the conclusion: the folded-adjacency and pLDDT effects that
   comparison (ii) showed vanish against DisProt. The plan's own comparisons are
   reported unchanged alongside it.
