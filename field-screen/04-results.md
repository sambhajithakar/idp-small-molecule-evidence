# Field screen — results

Protocol: `00-protocol-frozen.md`, frozen before harvesting. Analysis as its §6 specifies; no unlisted subgroup.

## Flow

- records harvested (9 queries, de-duplicated): **623**
- sampled, seed 20261202: **240**
- with a PMCID: see `harvest/01c-pmcids.json`; full texts stored: **132**
- passed rule triage into blinded screening: **82**
- screened records returned: **82**
- screen failures, quote not verbatim: **0** 
- unreadable outputs: **0**
- overlap with our own curated papers, excluded from the estimates below: **7** ['PMC10104497.txt', 'PMC11888305.txt', 'PMC13088183.txt', 'PMC13396667.txt', 'PMC2777681.txt', 'PMC8658733.txt', 'PMC9093188.txt']
- **included** (paper calls the target disordered AND the ligand is a drug-like small molecule): **36**

## Primary outcome

> Among records with site-directed mutagenesis at the mapped site, what
> proportion report a **binding or labelling** readout for that mutant
> on purified protein?

**—**

Pre-specified expectation was below 50%. Readout census among those records:

| mutagenesis readout | n |
|---|---|

## Secondary outcomes

- S1, pH control reported, among records with a residue-level map: **3/10 (30%; 95% CI 11%–60%)**
- S2, map and affinity measured at different pH, among records printing both: **3** of 10 mapped records (both pH values printed in only some)
- S3, reactivity-matched negative control, among covalent records: **0/3 (0%; 95% CI 0%–56%)**
- S4, binding evidence cellular- or computational-only (Tier C under our rule): **17/36 (47%; 95% CI 32%–63%)**

Of the 36 included records, **19** carry a biophysical measurement on purified protein and **10** a residue-level map.

## Map methods

| map method | n |
|---|---|
| CSP/HSQC | 8 |
| crystal | 2 |

## Limits, from §7 of the protocol

This measures **reporting practice**, not biology: a paper that measured
binding on its mutant and did not print it counts as not reporting one. The
frame is PMC open access, which over-represents some publishers, and 40% of
the sampled records had no PMCID at all and could not be screened.

## What the sample actually measures (see D3 in `03-deviations.md`)

The pre-specified primary outcome is **unanswerable at this sample size**: the
denominator it needs — records with mutagenesis at a residue-level small-molecule
map — is **zero** once our own work is removed. That is a null for the planned
estimate, and it is reported as a null. The pre-specified expectation was neither
confirmed nor refuted, because it was not tested.

What the same data do support, labelled as the post-hoc reframing it is:

**In a seeded random sample of 240 records drawn from 623 retrieved by nine
PubMed queries on small molecules and disordered proteins, with 132 full texts
read and 82 screened blind, not one record outside our own curation combines
(i) a drug-like small molecule, (ii) a residue-level map of where it engages a
disordered region, and (iii) mutagenesis at those mapped residues.** The single
record in the sample with all three is the bioRxiv preprint of a paper already in
Table 1, found by reading rather than by the DOI filter (D4).

So the combination our Tier A definition requires is **0 of 36** included records
(95% CI 0–10%). Our own collection, which contains five such targets, was built
by hand-searching reference lists over months; a random sweep of the indexed
literature returns none. That is a measurement of scarcity in the field, and it
is the sense in which the Tier A ceiling is the field's reporting practice rather
than our rubric.

The secondary outcomes carry usable denominators and are the more quotable part:

- **47% of records (17/36, CI 32–63%) that claim a small molecule acts on a
  disordered protein report no biophysical binding measurement at all** — only
  cells, only simulation, or nothing. Under our rule every one of those is
  Tier C.
- **Only 10 of 36 (28%) report a residue-level map**, and of those **3 (30%,
  CI 11–60%) report a pH control** for it. Three of the ten measure the map and
  the affinity at different pH.
- Among the 9 included records with any mutagenesis of the target protein, **2
  read out binding** — the rest read out cells, function or nothing.

## Honest reading

This is a null on the question asked and a measured scarcity on the question the
data can answer. It does not reach the "strong novelty" bar on its own: the
decisive denominator is zero, which bounds how much can be claimed, and the
41% of sampled records with no open full text is a real coverage limit. What it
does do is convert a statement about our 52 pairs into a statement about a random
sample of the indexed literature, with every denominator printed.
