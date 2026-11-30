# Verification of the computation

1. **Numbering.** For all ten target proteins the AlphaFold model sequence is
   byte-identical to the UniProtKB canonical sequence (Q00987 491, P46527 198,
   P10275 920, P37840 140, P01106 454, P04637 393, O60356 82, P05067 770,
   P10636 758, Q91XB0 314), and the model's residue numbers run contiguously
   1..n. The residue ranges in Table 1 therefore index the models directly.
   Independent spot check: residue 203 of P01106 is a cysteine, as the c-Myc
   entry requires.
2. **Arithmetic re-derived by hand** from the raw per-residue pLDDT values, in a
   second language and a second process, for three regions:
   - MDM2 12–25: pLDDT 40,39,43,41,35,41,38,42,38,41,41,48,52,69 → mean 43.4286,
     fraction below 50 = 12/14 = 0.857. Protein's IDR segments (pLDDT < 50, run
     >= 30) are residues 113–167 and 205–234, neither overlapping 12–25, so
     coverage 0.
   - TREX1 167–178: 85,76,68,58,53,58,73,85,90,96,97,98 → mean 78.0833, no
     residue below 50, region contains residues above 70 so distance to folded 0.
   - NUPR1 1–82: mean 71.0366, minimum 50, no residue below 50, no qualifying IDR
     segment anywhere in the chain.
   All three reproduce the reported values exactly.
3. **PRNG.** The Python port of mulberry32 in `fetch_af.py` reproduces the
   browser stream bit-for-bit, so the seeded samples are regenerable outside
   the browser.
4. **Fisher exact tests** (two-sided, computed from exact hypergeometric
   probabilities): graded set vs DisProt control, retrieval at pLDDT < 70 with
   no length minimum, 6/10 vs 391/511, p = 0.2592; at pLDDT < 50 with segments
   >= 30, 2/10 vs 119/511, p = 1.000; Tier A only, 0/4 vs 119/511, p = 0.5781.
5. **Known failure mode checked, not hidden.** The first background definition
   (windows lying entirely inside pLDDT < 50 segments) makes the pLDDT and
   folded-adjacency descriptors look strongly discriminative. That is circular:
   the background was constructed to exclude exactly the kind of window the
   positives are. The DisProt control arm was added for this reason and the
   effect disappears (§3 of the results). Both numbers are reported.

## What is not verified
- The descriptor computations for the 405-protein background and the 511
  DisProt regions were run once, in the browser implementation
  (`fetch_af.js` + the analysis code archived with it). `analyse.py` and
  `retrieval.py` are the reference implementations of the same definitions; they
  have not been run on the full dataset from this container because the three
  data hosts are blocked by this environment's network policy. Re-running
  `fetch_af.py` and then the two scripts on a machine with network access is the
  intended reproduction path, and any discrepancy should be treated as a defect
  in the browser run.
- No experimental quantity was computed, fitted or inferred here. Every number
  in the report is either a public AlphaFold pLDDT value, a count, or a
  statistic over those.
