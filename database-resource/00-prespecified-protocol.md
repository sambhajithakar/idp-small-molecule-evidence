# A public-database resource for small-molecule constants against disordered-region targets

## Pre-specified protocol and schema, written 2 December 2026 before any query was run

This file is the pre-registration. It is written before the first database call, and the
deviation log (`04-deviations.md`) records every departure from it. Nothing in this file was
filled from recall; identifiers are taken from the database records themselves, not asserted.

---

## 1. The question

For a declared set of proteins carrying a disordered region, **what do the public bioactivity
databases actually hold?** Three sub-questions, each answerable with a count:

- **Q1.** How many measured dissociation or inhibition constants do the databases return for
  these proteins?
- **Q2.** Of those, how many survive the frozen §3.9 admissibility screen for a site lying
  wholly inside a region with experimental evidence of disorder?
- **Q3.** For those that do not survive, **what is the distribution of reasons?** This is the
  question the resource exists to answer, because the reasons are a measured statement about
  the field's data infrastructure rather than about any one compound.

The 12 October 2026 ChEMBL sweep (`../chembl-sweep-results.md`) answered a version of Q1 and
Q3 for seven genes by hand and concluded that the route cannot distinguish monomer binding
from aggregate binding, functional activity, or binding to a folded domain. **That conclusion
is the hypothesis this resource tests at scale with a countable denominator.** BindingDB was
never queried; a supplementary promise about it was cut rather than fabricated.

## 2. The three honest outcomes, declared in advance

All three are reportable and no analysis choice below is allowed to steer toward one:

- **A.** One or more constants pass the screen → the graded record gains pairs and, if any is
  at or below 1 µM, §3.9's central descriptive claim is refuted.
- **B.** None passes, with a countable denominator → a bounded negative, stronger than the
  1 December literature negative, because a database query has a denominator the seeded
  literature sweep lacked.
- **C.** The databases systematically do not record the structural state of the site → a
  measured statement about data infrastructure, with the exclusion reasons quantified.

Outcome C does not require B to fail or succeed; B and C can both hold.

## 3. The target set, declared

**Arm 1 — the 18 proteins behind Table 1 of the manuscript**, by gene symbol or protein name
as the databases index them: SNCA (α-synuclein), MAPT (tau), IAPP (hIAPP/amylin), APP
(amyloid-β 42), MYC (c-Myc), MAX, CDKN1B (p27Kip1), MDM2, AR (androgen receptor), BRD4,
NUPR1, TP53 (p53 TAD), PRNP (prion protein), PTPN1 (PTP1B), TREX1, EWSR1-FLI1 (EWS-FLI1),
HCV NS5A, PTEN *(if returned; see Arm 2)*.

**Arm 2 — the 33 proteins declared for the 1 December Europe PMC sweep**, reused unchanged so
that the two arms are comparable: prion, PGC-1α, TDP-43, FUS, hnRNPA1, huntingtin, HIF-1α,
nucleophosmin, SARS-CoV-2 N, measles NTAIL, HPV16 E7, HIV-1 Tat, STAT3, NF-κB p65,
osteopontin, SOX2, OCT4, ataxin-1, ataxin-3, MeCP2, G3BP1, nucleolin, TAF15, securin, p21,
Nrf2, c-Jun, ATF4, c-Myb, PTEN, HMGB1, CFTR, FMRP.

Overlaps between the arms are resolved in favour of Arm 1 and reported once.

**UniProt accessions are read back from the database record, never supplied by us.** A
protein for which the database returns no target record is recorded as *no target record*,
which is a result, not a failure.

## 4. The databases, and the access route

| Database | Route | Why |
|---|---|---|
| ChEMBL | the project's ChEMBL connector, in-container | serves directly |
| BindingDB | the browser on the user's machine | `bindingdb.org` is refused by this container's egress proxy (verified 2 Dec 2026: HTTP code 000) |
| PDBbind | the browser | `pdbbind.org.cn` refused likewise |
| UniProt, DisProt, MobiDB | not used as a source of constants | refused in-container, and accessions come from the bioactivity record itself |

### 4a. The query shape, fixed before any result was seen

Three calls per target, in this order, and no others:

1. `target_search(gene_symbol=<symbol>, organism="Homo sapiens")`, falling back to
   `target_search(target_name=<name>)` where the gene symbol returns nothing. The returned
   `target_chembl_id`, `target_type` and component `accession` are read back and recorded; we
   supply none of them. A protein returning no target is recorded as `no_target_record`.
2. `get_bioactivity(target_chembl_id=<id>, limit=1000)` — **unfiltered. This is the
   denominator.**
3. `get_bioactivity(target_chembl_id=<id>, activity_type="Kd", limit=1000)` and the same with
   `activity_type="Ki"` — the only two kinds SI Table S13 admits.

Where a call reports more records than it returns, both numbers are recorded, and the
shortfall is a stated limit rather than a silent truncation. One addendum written at the same
time as this protocol: where a target has a non-`SINGLE PROTEIN` record as well (a complex, a
chimeric protein), that record is pulled too and kept, because the 12 October sweep found the
c-Myc/Max heterodimer record to be the informative one.

Every pull archives: the exact query string, the tool or URL used, the access date, and the
response verbatim. The archive is the resource's raw layer and is released unmodified.

## 5. The schema, fixed now

One row per **constant**, not per compound and not per paper:

| field | meaning |
|---|---|
| `row_id` | stable id, `<db>-<target_id>-<activity_id>` |
| `database`, `access_date`, `query_string` | provenance of the pull |
| `target_name_queried` | the string we sent |
| `db_target_id`, `db_target_type`, `uniprot` | as returned by the database |
| `compound_id`, `compound_name`, `smiles` | as returned |
| `constant_kind` | Kd, Ki, IC50, EC50, Potency, other — as returned |
| `value`, `units`, `value_molar` | as returned, plus a conversion we compute |
| `assay_description`, `assay_type`, `bao_label` | verbatim, because the exclusion turns on them |
| `primary_reference` | the database's own document record (DOI/PMID) where it has one; `MISSING` otherwise, never filled from recall |
| `screen_A1`…`screen_A4`, `site_wholly_disordered`, `tier` | **left empty by the code.** Judged. |
| `exclusion_reason` | one of the declared classes in §6, or empty |
| `exclusion_evidence` | the verbatim substring the exclusion rests on |

## 6. The exclusion classes, declared before any record is seen

Derived from the four categories the 12 October sweep found, plus three the schema makes
visible. A record may carry more than one; the first that applies is the primary.

1. `aggregate_or_fibril_readout` — the assay reports binding to an aggregated or fibrillar
   species (thioflavin-T/S, Congo red, dye displacement, fibril or oligomer substrate).
2. `cell_based_functional` — the readout is cellular or transcriptional activity, not binding.
3. `folded_domain_or_complex` — the measured species is a folded domain, a folded complex or a
   heterodimer rather than a disordered region.
4. `no_structural_state_recorded` — the record gives no information about which part of the
   protein was measured. **This is expected to be the largest class and is the point of the
   resource.**
5. `not_a_binding_constant` — IC50, EC50 or Potency where no Kd or Ki is reported.
6. `ligand_not_small_molecule` — peptide, oligonucleotide, antibody, polysaccharide, designed
   binder, PROTAC, molecular glue; the same exclusion the curation has applied throughout.
7. `no_target_record` / `no_activities` — the database holds nothing for that protein.

## 7. The screen, frozen

The §3.9 screen is applied **unchanged**: A1 direct, A2 site-confirmed by same-paper
mutagenesis, A3 above the assay's own resolution floor with the floors of SI Table S13, A4
benign conditions (co-solvent ≤5%, stated physiological pH, no reliance above a reported
solubility threshold), and the refutation threshold of 1 µM for a Kd or Ki. **No criterion is
relaxed because a database record is terser than a paper.** A field the record does not print
is `unknown`, exactly as for a paper, and `unknown` is not a pass.

**The code assigns no flag and no tier.** It routes and it counts. Every pass/fail is judged
by a reader on the primary source, as §2.2 of the manuscript requires.

## 8. Analyses declared in advance

- Counts per database, per arm, per exclusion class, with the denominator stated as *records
  returned*, not as *measurements that exist*.
- The number of constants at or below 1 µM, and the number of those that reach the judged
  screen at all.
- **One pre-specified descriptive comparison:** whether activity count per target is related
  to usability, i.e. whether the targets with the most records are the ones whose records are
  excluded. The 12 October sweep observed this anti-correlation on seven genes and called it a
  trap; here it is stated as a prediction that can fail.

## 9. Limits to be carried in the README, not left for a referee

- **A database query's denominator is the database's coverage, not the field's.** Absence in
  BindingDB or ChEMBL is not absence of a measurement.
- These databases index by target protein, not by the structural state of the measured
  species, so a disordered-region measurement and a folded-domain measurement arrive with the
  same metadata. The resource's value is in recording that, and its limit is that it cannot
  recover what the record never held.
- Curated-database records are themselves secondary. A constant that passes the screen on a
  database record must be confirmed against the primary paper before it enters Table 1 or
  Table 3.
- The judged half rests on one reader, as the tiers and the §3.9 flags do, and awaits the
  second author's confirmation.

---

## Addendum, written 2 December 2026 before any per-target result was inspected

Two things were learned from connectivity probes and are declared here rather than discovered
later:

1. **PDBbind is unreachable.** `pdbbind.org.cn` and `pdbbind-plus.org.cn` both fail to connect
   from the container *and* from the browser on the user's machine (verified 2 Dec 2026). The
   PDBbind arm is therefore `NOT READABLE`, not empty, and no claim is made about its content.
2. **A third arm is declared in its place, because it answers Q3 directly.** The RCSB PDB
   search API does answer from the browser. For each target accession the arm asks two
   mechanical questions: how many PDB entries exist for that protein, and how many of those
   contain a non-polymer small-molecule ligand. This is the "bound-but-disordered-when-free"
   route that the 12 October sweep listed as viable and never ran. It is a structural-coverage
   count, not a source of constants, and it enters the resource as its own table with its own
   denominator. Declared before any per-target query was issued.

**BindingDB's record shape, established by one probe on a protein outside this study (EGFR,
P00533) so that no study datum rests on it:** an affinity record carries exactly `query`,
`monomerid`, `smile`, `affinity_type`, `affinity`, `pmid`, `doi`. **There is no assay
description field at all.** That is recorded here, before the study targets were queried,
because it decides in advance what the BindingDB arm can and cannot contribute: it supplies a
constant and a primary reference, and it cannot supply the structural state of the measured
species for any target, ever. Exclusion class 4 of §6 therefore applies to the whole arm by
construction rather than record by record.
