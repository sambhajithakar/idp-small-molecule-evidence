# Field screen — results

Protocol: `00-protocol-frozen.md`, frozen before harvesting. Analysis as its §6 specifies; no unlisted subgroup.

## Flow

- records in the frozen frame (9 queries, de-duplicated): **623**
- already screened as the seeded sample of 240: reported in `04-results.md`; this file is the **remaining 383**, making the frame a complete census
- with a PMCID: see `harvest/01c-pmcids.json`; full texts stored: **195**
- passed rule triage into blinded screening: **116**
- screened records returned: **116**
- screen failures, quote not verbatim: **0** 
- unreadable outputs: **0**
- overlap with our own curated papers, excluded from the estimates below: **20** ['PMC10716049.txt', 'PMC10843765.txt', 'PMC11669093.txt', 'PMC11969434.txt', 'PMC12199303.txt', 'PMC12802895.txt', 'PMC12867982.txt', 'PMC12947862.txt', 'PMC13121470.txt', 'PMC13157644.txt', 'PMC13562789.txt', 'PMC13708652.txt', 'PMC4062594.txt', 'PMC5962290.txt', 'PMC7854864.txt', 'PMC8179352.txt', 'PMC8533202.txt', 'PMC8604960.txt', 'PMC9293343.txt', 'PMC9613762.txt']
- **included** (paper calls the target disordered AND the ligand is a drug-like small molecule): **26**

## Primary outcome

> Among records with site-directed mutagenesis at the mapped site, what
> proportion report a **binding or labelling** readout for that mutant
> on purified protein?

**2/4 (50%; 95% CI 15%–85%)**

Pre-specified expectation was below 50%. Readout census among those records:

| mutagenesis readout | n |
|---|---|
| labelling | 2 |
| cellular | 1 |
| enzymatic-activity | 1 |

## Secondary outcomes

- S1, pH control reported, among records with a residue-level map: **0/8 (0%; 95% CI 0%–32%)**
- S2, map and affinity measured at different pH, among records printing both: **2** of 8 mapped records (both pH values printed in only some)
- S3, reactivity-matched negative control, among covalent records: **1/5 (20%; 95% CI 4%–62%)**
- S4, binding evidence cellular- or computational-only (Tier C under our rule): **10/26 (38%; 95% CI 22%–57%)**

Of the 26 included records, **16** carry a biophysical measurement on purified protein and **8** a residue-level map.

## Map methods

| map method | n |
|---|---|
| crystal | 3 |
| CSP/HSQC | 3 |
| other | 1 |
| MS-covalent | 1 |

## Limits, from §7 of the protocol

This measures **reporting practice**, not biology: a paper that measured
binding on its mutant and did not print it counts as not reporting one. The
frame is PMC open access, which over-represents some publishers, and 40% of
the sampled records had no PMCID at all and could not be screened.
