# Field-level screen: what does mutagenesis at a mapped IDR small-molecule site actually read out?

**Frozen 2 December 2026, before any record was harvested or read.** Nothing in
this file was edited after the first record was screened; deviations are
recorded in `03-deviations.md`, not by editing this protocol.

## 1. The question, and why it is worth asking

Our own curation found that where site-directed mutagenesis exists at a mapped
small-molecule site on a disordered region, **its readout is repeatedly not
binding** — it is cellular level, aggregation, enzymatic inhibition or function
(`idp-tier-a-ceiling-is-the-fields-dec01`). That observation rests on 52
hand-graded pairs from a curation that deliberately over-samples well-studied
targets, so it is a statement about *our collection*, and a reviewer is right to
say so.

This screen asks the same question of a sampling frame we did not curate:

> **Primary outcome.** Among published records that (a) report a small molecule
> engaging an intrinsically disordered protein or region and (b) report
> site-directed mutagenesis at or around the implicated site, what proportion
> report a **binding or labelling readout for that mutant on purified protein**,
> as opposed to a cellular, functional, aggregation or activity readout?

**Pre-specified expectation, recorded so it can be wrong:** we expect the
binding-readout proportion to be **below 50%**. If it comes out at or above 50%,
the field-level claim is refuted and §3.x must say so; the paper would then
report that our collection is unrepresentative. Either result is reportable.

**Secondary outcomes**, each pre-specified:
- S1. Among records with a residue-level map, the proportion reporting a **pH
  control** for that map.
- S2. Among records measuring an affinity *and* a map, the proportion where the
  two are measured at **different pH**.
- S3. Among covalent records, the proportion reporting a **reactivity-matched
  negative control**.
- S4. The proportion of records whose only binding evidence is cellular or
  computational (i.e. Tier C under our rule).

## 2. Sampling frame

PubMed, via the PubMed MCP tool (eutils is blocked from this container; see
`idp-audit-automation`). The query set is fixed here and is the whole frame; no
query may be added after harvesting begins.

```
Q1  intrinsically disordered protein small molecule binding mutagenesis
Q2  disordered region ligand chemical shift perturbation mutant
Q3  intrinsically disordered protein inhibitor NMR titration binding site
Q4  disordered protein covalent ligand cysteine site identification
Q5  intrinsically disordered region druggability small molecule
Q6  IDP small molecule binding site mutation affinity
Q7  disordered transcription factor small molecule inhibitor binding
Q8  intrinsically disordered protein fragment screening NMR
```

Date range: unrestricted (the practice being measured is long-standing).
Target harvest: **≥400 records** before de-duplication.

## 3. Inclusion and exclusion, fixed

**Include** a record if its abstract or full text claims a small molecule (not a
peptide, protein, nucleic acid, cofactor or substrate) interacts with a protein
or protein region the record itself describes as intrinsically disordered,
disordered, unstructured or an IDR/IDP.

**Exclude**: reviews, methods papers with no new measurement, records where the
disordered protein is only a background mention, records about aggregation
inhibition with no claim of site engagement, and records whose only ligand is a
peptide or biologic.

**Screenable for the primary outcome** only if the full text is readable in
PubMed Central. **No publisher bot check is attempted**, consistent with every
earlier round of this project. Records excluded for unreadability are counted
and reported as a coverage limit, never silently dropped.

## 4. Screening procedure

1. **Rule triage** (`triage.py`, no model): de-duplicate, drop records lacking
   both a disorder term and a small-molecule-interaction term, flag records
   carrying mutagenesis language, and record which have a PMC id.
2. **Blinded extraction.** Screening agents receive the full text, the field
   definitions below, and nothing else: no access to this protocol's
   expectation, to the manuscript, to project memory, or to each other's
   answers. Each record yields one JSON object.
3. **Verbatim verification.** Every quote is checked against the stored full
   text by script (`verify.py`); a record whose decisive quote cannot be matched
   is counted as a screen failure and excluded from the numerator and
   denominator, and the count is reported.

## 5. Extraction fields

```json
{
  "pmcid": "...",
  "idp_claim": true/false,
  "idp_protein": "name or empty",
  "small_molecule": "name or empty",
  "binding_evidence": "biophysical | cellular-only | computational-only | none",
  "residue_map": true/false,
  "map_method": "CSP/HSQC | PRE | MS-covalent | crystal | other | none",
  "mutagenesis_present": true/false,
  "mutagenesis_at_mapped_site": true/false,
  "mutagenesis_readout": "binding | labelling | cellular | aggregation | enzymatic-activity | function | none",
  "ph_control": "reported | not reported | not applicable",
  "map_pH": "... or not printed",
  "affinity_pH": "... or not printed",
  "covalent": true/false,
  "reactivity_matched_control": "reported | not reported | not applicable",
  "decisive_quote": "verbatim sentence for mutagenesis_readout",
  "notes": "..."
}
```

`mutagenesis_readout` is the field the primary outcome turns on. "binding" means
a measured binding quantity on purified protein (Kd, KD, Ki from a binding
assay, CSP titration, SPR/ITC/MST/FP). "labelling" means covalent adduct
formation measured on purified protein. Everything measured in cells, on
aggregation kinetics, or as enzyme turnover is **not** binding, however the
paper's own prose describes it.

## 6. Analysis, fixed

- Primary: proportion with `mutagenesis_readout ∈ {binding, labelling}` among
  records with `mutagenesis_at_mapped_site = true`, with a Wilson 95% interval.
- Report the denominator at every stage (harvested → included → PMC-readable →
  mutagenesis at mapped site), as a PRISMA-style flow.
- Overlap with our own 52 pairs is **reported separately and excluded from the
  primary estimate**, so the field number is not inflated by our own curation.
- No subgroup is analysed that is not listed here.

## 7. What this screen cannot establish

It measures **reporting practice**, not biology. A paper that did a binding
assay on its mutant and did not print it is counted as not reporting one. It is
also bounded by PMC open access, which over-represents some publishers. Both
limits go in the manuscript text, not only here.
