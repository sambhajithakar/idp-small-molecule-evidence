# What the public bioactivity databases hold — results

Build of 2 December 2026. Every figure here comes from `out/counts.json`, written by `build.py`
from the archived pulls in `raw/`. **The ChEMBL arm is incomplete** — ChEMBL's API went down
mid-pull and 19 of the 51 declared proteins were never queried. §7 says exactly what that does
and does not permit, and §11 corrects a wrong claim I first made about why. Re-running
`build.py` after a later pull updates these numbers without altering anything archived.

---

## 1. The headline

**Not one constant from either database reaches the judged §3.9 screen.** Of **12,903** constant
rows flattened out of the archived pulls, **12,903 carry a declared exclusion** — the unexcluded
count is zero, and it is zero at every threshold, including the **1,604** rows at or below one
micromolar.

Q2 of the protocol therefore answers **zero**, and it answers zero *before any judgement was
required*: nothing survived routing to the point where a reader would have to weigh an assay's
controls. That is outcome **C** of the three declared in advance, with the denominator outcome
**B** asked for.

## 2. The denominators

| arm | denominator | returned |
|---|---|---|
| BindingDB | 49 UniProt accessions, all queried | **61,219 affinity records**, of which **6,685** are Kd or Ki at or below 1 µM; **9 accessions return zero records** |
| ChEMBL | 51 proteins declared; **24 returned rows, 2 answered and hold none, 6 never answered, 19 not queried** | the database reports **296,384 activities** for the targets pulled; 12,863 constant rows extracted across 50 distinct target records; 9 calls truncated at the protocol's 1,000-row limit, both figures recorded per call in `out/coverage.csv` |
| RCSB PDB (structural coverage, declared in place of the unreachable PDBbind arm) | the same 49 accessions | **3,565 experimental entries**, of which **2,236 contain at least one non-polymer chemical component**; 2 accessions have no entry at all, 6 none carrying a non-polymer component |
| PDBbind | — | `NOT READABLE`. Both mirrors refuse the connection from the container and from the browser. No claim is made about its contents. |

## 3. Why every row is excluded, and the pre-registered expectation that failed

The protocol predicted in §6 that `no_structural_state_recorded` — the database simply not
recording which part of the protein was measured — "is expected to be the largest class and is
the point of the resource."

**That prediction is wrong, and the way it is wrong is the more interesting result.**

| exclusion class | all rows | rows ≤ 1 µM |
|---|---|---|
| `cell_based_functional` | 3,904 | 13 |
| `not_a_binding_constant` (IC50/EC50/Potency, no Kd or Ki) | 3,681 | 0 |
| `aggregate_or_fibril_readout` | 2,643 | 384 |
| `folded_domain_or_complex` | 1,034 | **585** |
| `target_record_is_not_the_queried_protein` | 1,005 | 345 |
| `no_structural_state_recorded` | 597 | 263 |
| `ligand_not_small_molecule` | 39 | 14 |
| **unexcluded** | **0** | **0** |

Of the 12,863 ChEMBL rows, **12,306 are excluded on what the record itself contains** and only
**557** on the absence of structural information. The dominant failure is not silence. It is
that **the databases do record, in their own words, a measurement of something other than
small-molecule binding to a disordered region.**

This changes how the finding should be read. "The databases are silent about disordered sites"
would be a gap that better annotation could close. What the records actually show is that the
measurements themselves are overwhelmingly of a different quantity, which no amount of metadata
would convert into a binding label.

## 4. The single most informative number in the table

**At or below one micromolar, the largest exclusion class is `folded_domain_or_complex`: 585 of
1,604 rows.** 562 of those 585 are Nrf2 (NFE2L2) records, and they are explicit about it. The
ThermoFluor series that supplies most of them states its own construct in the assay
description:

> "The details of the KEAP1 KELCH ThermoFluor® Assay Construct are as follows: Kelch domain of
> human KEAP1 (321-624 aa) was used in the assay."

So the sub-micromolar affinities returned by a query for the disordered transcription factor
Nrf2 are measurements of a ligand binding **the folded Kelch β-propeller of its partner
KEAP1** — not Nrf2's disordered Neh2 region. The remaining 23 are STAT3 **SH2 domain** records.

This is the manuscript's own thesis arriving from an independent direction. The paper argues
that the resolved, ligandable cases in this literature are folded domains that disordered
regions abut. Here a blind query of two public databases for 51 disordered proteins returns, as
its tightest measurements, the folded domains — and says so in its own assay text.

## 5. Where the records concentrate

| target queried | rows |
|---|---|
| NFE2L2 | 2,894 |
| HTT | 2,030 (of which 1,004 are a different protein — §6) |
| STAT3 | 1,375 |
| SNCA | 1,318 |
| MAPT | 1,253 |
| CFTR | 1,046 |
| TARDBP | 1,004 |

Seven proteins supply **85%** of the ChEMBL arm; the other 19 that returned anything supply the
rest. The BindingDB arm concentrates the same way and more sharply: the 40 tightest
sub-micromolar constants across all 49 accessions come from **five accessions only — MDM2,
BRD4, NFE2L2, AR and APP** — each containing a well-characterised folded domain that is itself a
conventional drug target. BindingDB cannot say so, because its affinity record carries no
assay-description field at all (established on EGFR before the study targets were queried).

## 6. One exclusion class the protocol did not declare, and why it matters

`target_record_is_not_the_queried_protein` is not in the pre-registration. It was added because
the data forced it, and it is logged as deviation 9.

ChEMBL's `target_search` matches a gene symbol against component *synonyms*. The query for
huntingtin (`HTT`) consequently also returned `CHEMBL228`, whose component accession is
**P31645 — SLC6A4, the sodium-dependent serotonin transporter**. Its 1,004 rows had entered the
table under the heading HTT, beside huntingtin's own 1,026, and **345 of them are at or below
one micromolar.** The check runs before every other class, because a record for a different
protein cannot be anything else, and its evidence column names the protein the record is
actually about, resolved from UniProtKB and archived in
`raw/uniprot-dec02-accession-identity.json`.

One qualification: 1,004 of the 1,005 are the serotonin transporter; the remaining row is mouse
`Tardbp`, an orthologue of the protein asked for rather than a different protein. It is reported
rather than special-cased.

A second defect surfaced in the same pass and is fixed: the accession extractor had kept only
the *last* component of a multi-component target record and silently dropped the rest. Records
naming our protein alongside a partner (cereblon, VHL, PTPN9, KEAP1, AKT1) are now correctly
kept rather than mistaken for records of a different protein.

## 7. What the incomplete ChEMBL arm does and does not permit

`out/chembl-arm-state.csv` gives one row per declared protein in one of four states, kept apart
deliberately:

| state | n | meaning |
|---|---|---|
| rows returned | 24 | queried, answered, constants extracted |
| `no_activities` | 2 | the database answered and holds nothing — PTTG1 (securin) and FMR1 (FMRP), each on both the gene-symbol and the protein-name query |
| `NOT READABLE` | 6 | every call failed at the server; **this is not absence from ChEMBL** |
| `NOT PULLED` | 19 | never asked |

**The 19 unqueried proteins include several of the paper's Table 1 targets** — MDM2, AR, BRD4,
TP53, CDKN1B, NUPR1, PRNP, PTPN1, TREX1, FLI1, EWSR1, EWS-FLI1 and NS5A among them — and MDM2,
BRD4 and AR are precisely where BindingDB's tightest constants concentrate. So:

- The **count** in §1 is a floor and will rise.
- The **claim** in §1, that nothing reaches the judged screen, is established for what was
  pulled and is **open** for what was not. Completing the arm cannot create an unexcluded row at
  a target already pulled; whether it does so at an unpulled target is open until it runs, and
  it must not be reported as settled before then.
- No total count may enter the manuscript while this is true.

## 8. The structural-coverage arm

2,236 of 3,565 experimental PDB entries for these 49 proteins contain a non-polymer chemical
component. That is an **upper bound** on small-molecule complexes — a non-polymer component
includes ions, buffer and cryoprotectant — and it says nothing about whether the bound site is
disordered when free. It is reported because it bounds the other side of the same question:
structural coverage of these proteins is not scarce, and it concentrates where the affinity
records do. BRD4 alone accounts for 643 entries, 609 with a non-polymer component; PTPN1 for 441
and 420. Both are proteins whose disordered regions are appendages to a folded domain that the
structures resolve.

## 9. What this does and does not do for the manuscript

**It does not refute §3.9.** The refuting measurement — one Kd or Ki at or below 1 µM, passing
all four checks, for a site wholly inside a region with experimental evidence of disorder — is
not in what has been pulled, and not because the pull was careless. The quantity §3.9 asks about
is largely not the quantity these records hold.

**It does not add a graded pair.** Nothing survived to the judged step, so the graded table is
unchanged at 53 pairs across 17 targets.

**What it adds is a denominator, a mechanism, and one independent corroboration.** The
manuscript says the measured record for disordered-region binding is thin. This turns that from
a statement about our own curation into a count over two public databases, with the reason
distribution attached and every exclusion traceable to the substring it rests on. The
corroboration is §4: a blind database query for 51 disordered proteins returns, as its tightest
measurements, named folded domains — in the records' own words.

**One finding here is about data hygiene rather than about disorder, and is worth keeping.** A
gene-symbol query against a curated bioactivity database returned a different protein's 1,004
measurements, 345 of them sub-micromolar, under our protein's name. Anyone assembling a training
set for disordered-region binding by gene symbol inherits that silently.

**Honest grade.** A resource and a bounded negative, not a new positive finding. It firms up
§3.9, removes a referee's easiest objection — that we looked only at papers we had already
chosen — and §4 gives §3.1's folded-adjacency argument a second, independent line of support. It
does not move novelty to strong on its own, and under the standing submission gate the paper
remains a hold on that basis.

## 10. Status of the arms

| arm | status |
|---|---|
| BindingDB | complete, 49 of 49 accessions |
| RCSB structural coverage | complete, 49 of 49 accessions |
| ChEMBL | **partial** — see §7 and §11. Every ChEMBL API endpoint was answering HTTP 500 when the pull stopped, so the arm is waiting on a service, not on a method. Roughly 300 failed calls across the three pulls are preserved in the raw layer with `call_failed` and their verbatim error text, so the retry history is auditable rather than hidden. |
| PDBbind | `NOT READABLE`, both mirrors, from container and browser |
| ChEMBL → primary reference | **unresolved, not unresolvable.** The activity records carry an internal `document_chembl_id` and no DOI or PMID. The endpoint that resolves those ids is answering HTTP 500 along with the rest of ChEMBL's API. 40 rows carry a DOI or PMID (all BindingDB); 12,863 carry only an internal id. Completing them is mechanical once ChEMBL is up, and no reference is filled from recall meanwhile. |

## 11. A correction to §10, recorded because it changes what the gap means

I first wrote that `www.ebi.ac.uk` is unreachable from this container *and* from the browser.
The container half is right; **the browser half was wrong.** Checked directly on 2 December
2026: the host answers from the browser — `/proteins/api/proteins/P37840` returns 200 and
170,931 bytes — while **every ChEMBL path returns HTTP 500, including ChEMBL's own
`/chembl/api/data/status.json`.**

So the correct statement is that **ChEMBL's API is down**, not that the host is blocked. Three
consequences:

- The connector was never at fault. Its 500s and timeouts are the outage, and the three agents'
  hundreds of preserved failed calls are a record of a service being down.
- There is no second route while it lasts, so the 19 unpulled proteins are a **wait**, not a
  dead end.
- The DOI gap is **temporary**. ChEMBL's document endpoint would resolve every
  `document_chembl_id`; it is simply answering 500 with the rest. The resource must not imply
  those ids are unresolvable in principle.

This is the resource's own rule turned on itself: *could not read* and *is not there* are
different findings, and I had merged "the service is down" into "the host is blocked". The
outage's measured timeline is at the end of `04-deviations.md`.
