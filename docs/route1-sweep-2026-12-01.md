# Route 1, round 2 — a declared sweep of 33 proteins outside Table 1, and what it returned

**Run 1 December 2026** through the Claude built-in browser against the Europe PMC REST API
(`europepmc.org` origin; the container cannot reach the EBI hosts directly). 33 of 33 queries
completed, **0 errors**. Query spacing 3 s after the rate-limit incident of 30 November.

## The query, stated so that the result can be judged

One query shape per protein, the same for all 33:

```
("<protein>") AND ("small molecule" OR ligand OR inhibitor OR compound)
             AND (NMR OR ITC OR SPR OR "isothermal titration" OR "chemical shift"
                  OR Kd OR "fluorescence polarization")
             AND (disorder* OR "intrinsically disordered" OR IDP OR IDR)
```

`resultType=core`, `pageSize=20`, default (relevance) ordering. **So this is a shallow pass:
only the top 20 relevance-ranked records per protein were seen**, and for STAT3 (6,364 hits),
c-Jun (4,427), PTEN (4,046), HMGB1 (1,904), SOX2 (1,879), CFTR (1,706), osteopontin (1,412) and
ATF4 (1,384) that is a small fraction of the hit list. The result below is therefore a statement
about a first pass, not about the literature.

Each record was scored mechanically: +3 for an affinity readout, +2 for residue-level or
mutagenesis language, +2 for a disorder term, +1 for a small-molecule term, −2 for "review".
Records scoring ≥ 6 were kept, at most four per protein. **18 records were shortlisted.**

## Hit counts per protein

prion 602 · PGC-1α 0 · TDP-43 34 · FUS 144 · hnRNPA1 585 · huntingtin 13 · HIF-1α 135 ·
nucleophosmin 148 · SARS-CoV-2 N 326 · measles NTAIL 0 · HPV16 E7 75 · HIV-1 Tat 468 ·
STAT3 6,364 · NF-κB p65 5 · osteopontin 1,412 · SOX2 1,879 · OCT4 38 · ataxin-1 151 ·
ataxin-3 281 · MeCP2 801 · G3BP1 543 · nucleolin 844 · TAF15 220 · securin 8 · p21 102 ·
Nrf2 54 · c-Jun 4,427 · ATF4 1,384 · c-Myb 363 · PTEN 4,046 · HMGB1 1,904 · CFTR 1,706 ·
FMRP 14

## What the 18 shortlisted records are, and why none of them is a graded pair

| # | Protein queried | Record | Why it is not a new graded pair |
|---|---|---|---|
| 0 | SARS-CoV-2 N | N protein–heparin NMR, J Mol Biol 2025 (PMID 40945576) | the ligand is **heparan sulfate / heparin, a biopolymer, not a small molecule** — the same exclusion that removed the designed TDP-43 binders in §3.1 |
| 1 | SARS-CoV-2 N | disordered N-terminus critical in **DNA aptamer** binding (PMID 42511729) | ligand is an oligonucleotide, not a small molecule |
| 2 | SARS-CoV-2 N | **suramin** binding to the N protein **C-terminal domain** (PMID 41074591) | suramin is a small molecule, but the site is the **folded** CTD; no disordered region is the binding site |
| 3, 11 | HIV-1 Tat, c-Myb | helical **peptide** inhibitor of the c-Myb–KIX interaction (PMID 35058484) | the ligand is a peptide |
| 4 | osteopontin | role of disordered regions in multidomain proteins (PMID 36139141) | no small-molecule binding measurement |
| 5, 14 | SOX2, PTEN | autoinhibition of DNA binding by structural disorder in full-length PPARγ (PMID 42802156) | protein–DNA, no ligand |
| 6 | ataxin-1 | ginsenosides targeting **14-3-3ζ** in brain tissue (PMID 34295206) | the target is a folded protein and is not the protein queried |
| 7 | MeCP2 | MeCP2 reads histone methylation via an aromatic cage (PMID 41475550) | the ligand is a modified histone peptide |
| 8 | nucleolin | histone mimicry by the small hepatitis delta antigen (PMID 42285512) | protein–protein; the queried protein is incidental |
| 9 | c-Jun | alternative splicing alters a folding-upon-binding trajectory (PMID 42361232) | protein–protein |
| 10 | ATF4 | minimal kinase domain of heme-regulated inhibitor | folded domain, no ligand constant for a disordered region |
| 12 | c-Myb | mutational scan of binding energetics in an IDP complex (PMID 36714997) | protein–protein |
| 13 | c-Myb | **peptide** design against KIX–MLL (PMID 37072438) | the ligand is a peptide |
| 15 | HMGB1 | charges in a dynamic disordered complex between an IDP and a folded domain (PMID 40185744) | protein–protein |
| 16 | HMGB1 | **apomorphine** inhibits necroptosis by targeting **MLKL** (PMID 41083456) | apomorphine is a small molecule, but the target is MLKL, not a protein on the candidate list; HMGB1 appears only as a released marker |
| 17 | CFTR | siRNA against bacterial 16S rRNA plus a CFTR modulator (PMID 42302461) | no binding measurement on a disordered region |

## The honest result

**This round added no graded pair.** The 33-protein sweep surfaced 18 plausible records and
every one fails on a stated ground — the ligand is not a small molecule (7 records), the site is
a folded domain (2), or the protein matched incidentally and the measurement is not about it (7),
with 2 carrying no binding measurement at all. The one pair route 1 did add came from the
**targeted** PRNP read of `01-prnp-zn-bnpyp.md`, not from this sweep.

Two things follow, and the second is the more useful.

1. **The bound on this result is the query, and it is a loose bound.** Top-20-by-relevance of one
   query shape, with eight proteins returning over a thousand hits, cannot support "there is
   nothing there". What it supports is that nothing is *near the top* of an affinity-and-disorder
   query for these 33 proteins — which is itself consistent with §3.1's finding that the limiting
   step is reading, not finding.
2. **The ligand-class exclusions are doing most of the work.** Seven of the eighteen were removed
   because the binding partner is a peptide, an oligonucleotide or a polysaccharide. That is the
   same boundary the curation has drawn from the start, and it is worth saying out loud that the
   disordered-region binding literature is substantially a *macromolecular* ligand literature:
   the small-molecule subset this paper grades is a minority of it.

No publisher bot check was attempted at any point. Every record above was read at
title-and-abstract level only; none was taken past that, because none reached the grading queue.
