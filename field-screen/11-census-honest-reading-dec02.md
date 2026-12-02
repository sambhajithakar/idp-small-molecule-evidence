# The census answered the question it was built for, and the answer does not support our expectation

2 December 2026. Mechanical output: `09-census-results-dec02.md`. Read this file
with it. Nothing here was written before the numbers were seen; the
pre-registration is `05-amendment-census-dec02.md` and it is quoted below
verbatim so it can be checked against what happened.

## Flow

| | |
|---|---|
| records in the frozen frame | 623 |
| screened in the seeded sample of 240 (earlier run) | 82 |
| **screened in this census of the remaining 383** | **116** |
| screen failures, quote not verbatim | 0 |
| unreadable outputs | 0 |
| overlap with our own cited sources, excluded | 20 |
| **included** (paper calls the target disordered **and** the ligand is a drug-like small molecule) | **26** |

The frame is now a complete census: every one of the 623 records has either been
screened or accounted for as having no open full text.

## The pre-specified primary outcome, which the sample could not answer

> Among records with site-directed mutagenesis at the mapped site, what
> proportion report a **binding or labelling** readout for that mutant on
> purified protein?

In the 240-record sample the denominator was **zero**. In the census it is
**not** zero. That is what the amendment was for, and it worked.

**Blind result, exactly as the screen returned it: 2 of 4 (50%; 95% CI
15%–85%).** Readouts among the four: labelling 2, cellular 1,
enzymatic-activity 1.

### The pre-specified expectation is not supported, and I am saying so

`00-protocol-frozen.md` §1 recorded, before any record was harvested:

> we expect the binding-readout proportion to be **below 50%**. If it comes out
> at or above 50%, the field-level claim is refuted and §3.x must say so; the
> paper would then report that our collection is unrepresentative.

50% is *at* the threshold. By the rule as written, **the field-level claim is
refuted on this frame**, and §3.11 must say so rather than reporting the
census as a confirmation. I am not rewriting the threshold now that the number
has landed on it.

What is equally true and must be printed in the same breath: **n = 4.** The
interval runs 15% to 85%, so this refutes our expectation in the sense the
protocol fixed, and it establishes nothing about the field's true rate. Both
halves of that sentence are load-bearing.

## A judged correction, declared because it moves the headline

Two of the four records are borderline, and on inspection I judge both out of
the denominator. The blinded screener flagged both rather than hiding them,
which is why they are inspectable at all.

- **PMC12444995** — 14-3-3 / client covalent molecular glues. The ternary
  crystal structures do map the glues onto disordered client residues, but the
  only site-directed mutant is an **engineered cysteine (C42) on 14-3-3**, the
  folded partner, used as a tethering handle. It is also an account of the
  authors' own programme, which §3 of the frozen protocol excludes as a review
  with no new measurement.
- **PMC12903857** — same series. The mutant **C38N is on the folded 14-3-3
  partner**, not on the disordered C-RAF loop, and its readout is NanoBRET and
  a Western blot in cells.

Neither is mutagenesis at a mapped site **on the disordered region**, which is
what the question asks. Removing both leaves:

**Judged result: 1 of 2 (50%).** The two records are PMC3525530 (glucokinase
activator; mapped by methyl-TROSY; mutants read out as steady-state kinetics —
*not* binding) and PMC9910435 (androgen receptor AF-1 with the covalent
SARICAs; mapped by MS; triple-cysteine mutant read out as **loss of labelling
on purified protein**).

So the figure is 50% either way, on a denominator of 2 or 4. The judged
correction changes the denominator and not the conclusion, and I report both
numbers because a reader is entitled to see that the headline did not depend on
my call.

## The other claim that has to change

`04-results.md` stated, of the sample:

> not one record outside our own curation combines (i) a drug-like small
> molecule, (ii) a residue-level map … and (iii) mutagenesis at those mapped
> residues … 0 of 36 included records.

**That is refuted.** The census found such records, and one of them —
PMC9910435 — meets our printed Tier A rule on this paper's own evidence,
including the covalent reactivity-matched-control clause that almost nobody in
our collection satisfies. The full verification is
`10-counterexample-found-dec02.md`. The claim that survives is a rate, not an
absence, and §3.11 must be rewritten to say so.

## Secondary outcomes, census, each with its own denominator

- **S1, pH control reported among records with a residue-level map: 0 of 8
  (0%; CI 0–32%).** Not one. This is the strongest number in the census and it
  is the one most directly about reporting practice.
- **S2:** 2 of those 8 measure the map and the affinity at different pH; the
  rest do not print both.
- **S3, reactivity-matched negative control among covalent records: 1 of 5
  (20%; CI 4–62%).** The one is PMC9910435.
- **S4, binding evidence cellular- or computational-only (Tier C under our
  rule): 10 of 26 (38%; CI 22–57%).** The sample gave 17 of 36 (47%); the two
  are consistent.
- Of the 26 included records, 16 carry a biophysical measurement on purified
  protein and 8 a residue-level map (3 crystal, 3 CSP/HSQC, 1 MS-covalent,
  1 other).

## Deviations in this run, all of them

1. **Overlap is keyed on PMCID, not DOI, and the rule is stricter than the
   sample's.** The census full texts carry no DOI header line, so the sample's
   DOI-keyed rule would have silently excluded nothing. Overlap is therefore
   matched on PMCID against **every one of the 113 DOIs cited anywhere in the
   manuscript**, where the sample used only the 19 open Table 1 rows. A stricter
   exclusion can only remove more records from our estimate, never fewer, so it
   is conservative against our own claim. 20 records were excluded.
2. **One DOI could not be converted** (10.1002/pro.70881; repeatable API error,
   confirmed by bisection and by two further attempts of my own). It is recorded
   as a conversion failure, not as an absence. I then closed the gap rather than
   leaving it: the paper is PMID 43069579, and that PMID is **not in the frozen
   frame at all**, so no 21st overlap is possible.
3. **`analyse_census.py` differs from `analyse.py`** only in the full-text
   directory, the overlap rule above, the three flow lines, and the output
   filenames. Everything that computes a number is unchanged.
4. **The two 14-3-3 exclusions above are a judged step**, made by me after
   seeing the blind output, and both figures are printed.
5. 159 of the 383 census records had no PMCID and 29 more returned an empty
   full text, so **coverage is the binding limit**: 195 of 383 readable. That
   is the same open-access ceiling as everywhere else in this project, and it
   is not fixable by effort from here.

## What the paper should now say

Not "no record in the literature does this". Rather: in a complete census of a
623-record frame, with 198 records screened blind across sample and census and
62 included, **the conjunction our Tier A rule requires appears in a handful of
records, the mutant readout is binding or labelling in about half of the few
that have one, and a pH control for a residue-level map appears in none of the
eight that have such a map.** The ceiling argument survives in the form that
mutagenesis-with-binding-readout and pH controls are rare; the absolute form
does not survive, and the rate form rests on single-digit denominators.
