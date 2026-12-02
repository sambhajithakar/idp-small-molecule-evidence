# Amendment 1 — census of the frozen frame, plus a separate enrichment arm

**Written 2 December 2026, before any additional record was converted, fetched
or read.** Nothing below changes `00-protocol-frozen.md`; that file stays as
frozen, and this amendment is the only place the extension is specified.

## Why

The pre-specified primary outcome came back with a denominator of **zero**
(`03-deviations.md`, D3): among 36 included records, none combined a drug-like
small molecule, a residue-level map of where it engages a disordered region, and
mutagenesis at those mapped residues. A null on n=36 gives a 95% CI of 0–10%,
which a reviewer can fairly call uninformative. Two things can fix that, and they
are different things:

- **a tighter bound on the rate** — more records from the same frame; and
- **any positive at all** — queries aimed at the conjunction, which the random
  frame is too thin to deliver.

They cannot be pooled, so they are run as two arms and reported separately.

## Arm A — census of the frozen frame (the rate)

The frame of `00-protocol-frozen.md` §2 is nine fixed queries yielding **623**
de-duplicated PMIDs. 240 were sampled under seed 20261202. Arm A screens the
**remaining 383**, making the frame a **complete census** rather than a sample.

- **No query is added.** The frame is exactly the one frozen on 2 Dec.
- Inclusion/exclusion (§3), triage (`triage.py`), the field definitions
  (`fields.md`) and the verbatim-quote verification are **unchanged and reused
  without edit**. Screening agents receive the full text and `fields.md` only.
- Because this is a census of the frame, sampling variance over the frame goes
  to zero. The remaining uncertainty is coverage (records with no open full
  text) and screening error, both of which are counted and printed.
- The 7 records overlapping our own curation stay excluded from the estimates,
  by the same rule as before, and any further overlap found in the 383 is
  excluded the same way and counted.

**Pre-specified analysis.** The primary outcome is recomputed on the census.
Report the denominator first. If it is still zero, report the null with its
Wilson CI on the *census* denominator of included records and say plainly that
the rate is bounded, not estimated. Every secondary outcome S1–S4 is recomputed
with its own denominator printed.

**Pre-specified expectation, recorded so it can be wrong:** the decisive
denominator stays at or very near zero, and the bound tightens to roughly
0–4% of included records. If instead the census returns several records with
mutagenesis at a mapped small-molecule site on a disordered region, then the
scarcity claim in `04-results.md` is **refuted** and §3.x must say the earlier
sample was simply too small. Either result is reportable, and I will not
re-describe a refutation as a refinement.

## Arm B — enrichment arm (any positive at all)

A deliberately biased search for the conjunction. Its purpose is to find
counter-examples, so it **cannot and must not** be used to estimate any rate,
and no number from Arm B goes into S1–S4 or the primary outcome.

New queries, fixed here before running:

```
E1  intrinsically disordered protein small molecule chemical shift perturbation mutant binding affinity
E2  disordered region ligand binding site mutation isothermal titration calorimetry
E3  IDP ligand NMR mapping alanine substitution dissociation constant
E4  disordered protein small molecule site-directed mutagenesis surface plasmon resonance
E5  unstructured region drug binding residue mutation fluorescence titration
```

Reported as: how many records retrieved, how many pass triage, how many are
read, and the **named list** of any record satisfying all three conditions, with
its verbatim quotes. A single qualifying record found here would be a genuine
finding — it would say the conjunction exists and that ranked search can reach
it — and it would also narrow the scarcity claim. If Arm B returns nothing, that
is a second, independent null, and it is the stronger version of the scarcity
statement because the search was built to succeed.

## What neither arm can do

Both arms measure **reporting practice in PMC open access**. A paper that
measured binding on its mutant and did not print it counts as not reporting one.
Neither arm can turn a reporting measurement into a biological one, and the
paper will not claim otherwise.
