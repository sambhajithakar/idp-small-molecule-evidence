# Arm B v2 — ran correctly, retrieved almost nothing, and still does not count as a null

2 December 2026, written immediately after the harvest and before the three
retrieved papers were screened.

## What the queries returned

F1–F5 were run verbatim as frozen in `06-armB-deviation-and-respec-dec02.md`,
`max_results=200`, no rewording and no additions.

| query | hits |
|---|---|
| F1 | 0 |
| F2 | 0 |
| F3 | 4 |
| F4 | 2 |
| F5 | 2 |

8 unique PMIDs, no cross-query duplicates. 4 were already inside the frozen
frame's 623 and were removed as overlap. Of the remaining 4, three had a PMCID
and all three full texts were stored; one (PMID 23318954) has none and could not
be screened.

Unlike v1, **these queries parsed and matched as written**: PubMed's returned
query translation honoured every `[tiab]`/`[ti]` tag, quoted the phrases, and
performed no MeSH re-expansion. So the low counts are not a parsing failure.

## The frozen criterion is applied as frozen

`06-...md` fixed, before the run: *"each of F1–F5 must return at least 25 hits
for its nil contribution to count."* **All five returned fewer than 25.**
Therefore, by my own pre-registered rule, **Arm B v2 contributes no null and no
scarcity statement**, and neither §3.11 nor `04-results.md` may cite it as one.

I am recording explicitly that I can see a reason to relax this and am not
relaxing it. The reason would be: v2's queries demonstrably executed as written,
so eight indexed records for a conjunction of disorder + small molecule + a
residue-level method + mutagenesis is arguably a measurement of how thin that
literature is. That may well be true. But the threshold was set before the data
were seen, precisely so that a disappointing return could not be reinterpreted
into a finding afterwards, and the whole value of setting it in advance is lost
if I move it once I know which side the number fell on. The honest statement is:
**Arm B v2 is uninformative about the rate, by a criterion I set in advance.**

## What Arm B can still do, and it is the only thing

Finding a counter-example does not need a denominator. The criterion bars the
nil from counting as a null; it does not bar a positive from counting as a
positive. The three retrieved full texts are therefore screened blind against
`fields.md`, by an agent given no protocol, no expectation and no other project
file. If one of them combines a drug-like small molecule, a residue-level map of
its site on a disordered region, and mutagenesis at those mapped residues, that
is a genuine find and it **narrows** the scarcity claim of `04-results.md` —
and it will be written that way, named, with its verbatim quotes.

Result of that screen: see `08-armB-v2-screen-dec02.md`.

## What this leaves carrying the weight

Arm A — the census of the frozen frame, 383 further records, no new query — is
now the only part of this amendment that can bound the rate. Its result stands
or falls on its own and is reported in `09-census-results-dec02.md`.
