# Arm B, version 1, was unrunnable. Deviation, and a re-specified freeze.

2 December 2026, written after running Arm B v1 and before running v2.

## What happened

The five queries E1–E5 frozen in `05-amendment-census-dec02.md` returned, in
total, **one** record across all five:

| query | hits |
|---|---|
| E1 | 0 |
| E2 | 0 |
| E3 | 0 |
| E4 | 1 (PMID 21840989) |
| E5 | 0 |

That one record is already a key in `harvest/01-pool.json`, so Arm B v1 reached
**zero** records the frozen frame had not already reached.

## Why — my error, not the literature's

PubMed joins free-text terms with AND. Each of E1–E5 is a seven- to nine-term
conjunction, so every one of them is a near-degenerate query that essentially
nothing can satisfy. Term expansion made it worse: `region` maps onto
*geographic locations*[MeSH], `NMR` onto *magnetic resonance imaging*[MeSH],
`IDP` onto two journal titles, and `small` picks up *Small*[Journal].

**This is therefore not a null and will not be reported as one.** A search that
retrieved one record is evidence that the query was unrunnable, not evidence that
the conjunction is rare. The claim in §"Arm B" of the amendment that a nil return
would be "the stronger version of the scarcity statement because the search was
built to succeed" does not apply to v1, because v1 was not built to succeed — it
was built wrong. Arm B v1 contributes **nothing** to any statement in the paper,
in either direction, and `04-results.md` and §3.11 must not cite it.

Arm A, the census of the frozen frame, is unaffected: it adds no query and
re-uses the frame exactly as frozen.

## Arm B v2 — re-specified and frozen here, before running

Same purpose (find counter-examples; **never** estimate a rate), same reporting
rules, corrected mechanics: short conjunctions of OR-ed synonym groups, field
tags where a bare term mis-expands, and each query aimed at one leg of the
conjunction rather than all of it at once.

```
F1  ("intrinsically disordered"[tiab] OR "disordered region"[tiab] OR "unstructured region"[tiab])
    AND ("small molecule"[tiab] OR ligand[tiab] OR inhibitor[tiab])
    AND ("chemical shift perturbation"[tiab] OR "HSQC"[tiab] OR "NMR titration"[tiab])
    AND (mutant[tiab] OR mutagenesis[tiab] OR substitution[tiab])

F2  ("intrinsically disordered"[tiab] OR "disordered region"[tiab] OR IDR[tiab])
    AND ("small molecule"[tiab] OR ligand[tiab])
    AND ("binding site"[tiab] OR "binding pocket"[tiab] OR "interaction site"[tiab])
    AND ("site-directed mutagenesis"[tiab] OR "point mutation"[tiab] OR "alanine"[tiab])

F3  ("intrinsically disordered"[tiab] OR "disordered protein"[tiab])
    AND ("small molecule"[tiab] OR ligand[tiab] OR compound[tiab])
    AND (ITC[tiab] OR "isothermal titration"[tiab] OR SPR[tiab] OR "surface plasmon"[tiab]
         OR "microscale thermophoresis"[tiab])
    AND (mutant[tiab] OR variant[tiab])

F4  ("intrinsically disordered"[tiab] OR "disordered region"[tiab])
    AND ("covalent"[tiab] OR "cysteine"[tiab] OR "electrophile"[tiab])
    AND ("small molecule"[tiab] OR ligand[tiab] OR fragment[tiab])
    AND (mutant[tiab] OR "C-to-S"[tiab] OR "cysteine-to-serine"[tiab])

F5  ("intrinsically disordered"[tiab] OR "disordered"[ti])
    AND ("drug"[tiab] OR "small molecule"[tiab] OR "inhibitor"[tiab])
    AND ("dissociation constant"[tiab] OR "Kd"[tiab] OR "affinity"[tiab])
    AND ("residue"[tiab] OR "residues"[tiab])
    AND (mutant[tiab] OR mutagenesis[tiab])
```

**Pre-specified expectation, recorded so it can be wrong:** v2 will retrieve
records in the hundreds and, after triage and blinded reading, will return
**at most one or two** records combining a drug-like small molecule, a
residue-level map of its site on a disordered region, and mutagenesis at those
mapped residues — and plausibly none. If it returns several, the scarcity claim
of `04-results.md` and §3.11 is **refuted**, and that is what will be written.

**A nil return from v2 counts as a null only if the queries actually ran.** The
criterion fixed here in advance: each of F1–F5 must return **at least 25 hits**
for its nil contribution to count. Any query returning fewer than 25 is reported
as unrunnable, exactly as v1 is above, and excluded from the interpretation.

Arm B v2 output goes to `armB/02-harvest-v2.json`; v1's near-empty
`armB/01-harvest.json` is kept as the record of the deviation.
