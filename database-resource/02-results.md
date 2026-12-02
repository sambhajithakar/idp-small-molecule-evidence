# What the public bioactivity databases hold — results

Build of 2 December 2026. Every figure here comes from `out/counts.json`, written by `build.py`
from the archived pulls in `raw/`. **The ChEMBL arm is incomplete** — its connector failed
mid-pull and 30 of the 51 declared proteins have not been queried at all. §7 says exactly what
that does and does not permit; re-running `build.py` after a later pull updates these numbers
without altering anything already archived.

---

## 1. The headline

**Not one constant from either database reaches the judged §3.9 screen.** Of **7,946** constant
rows flattened out of the archived pulls, **7,946 carry a declared exclusion** — the unexcluded
count is zero, and it is zero at every threshold, including the **949** rows at or below one
micromolar.

Q2 of the protocol therefore answers **zero**, and it answers zero *before any judgement was
required*: nothing survived routing to the point where a reader would have to weigh an assay's
controls. That is outcome **C** of the three declared in advance, with the denominator outcome
**B** asked for.

## 2. The denominators

| arm | denominator | returned |
|---|---|---|
| BindingDB | 49 UniProt accessions, all queried | **61,219 affinity records**, of which **6,685** are Kd or Ki at or below 1 µM; **9 accessions return zero records** |
| ChEMBL | 51 proteins declared; **16 returned rows, 1 answered and holds none, 6 never answered, 28 not queried** | the database reports **190,363 activities** for the targets pulled; 7,906 constant rows extracted across 34 distinct target records; 6 calls truncated at the 1,000-row limit, both figures recorded per call in `out/coverage.csv` |
| RCSB PDB (structural coverage, declared in place of the unreachable PDBbind arm) | the same 49 accessions | **3,565 experimental entries**, of which **2,236 contain at least one non-polymer chemical component**; 2 accessions have no entry at all, 6 none carrying a non-polymer component |
| PDBbind | — | `NOT READABLE`. Both mirrors refuse the connection from the container and from the browser. No claim is made about its contents. |

## 3. Why every row is excluded, and the pre-registered expectation that failed

The protocol predicted in §6 that `no_structural_state_recorded` — the database simply not
recording which part of the protein was measured — "is expected to be the largest class and is
the point of the resource."

**That prediction is wrong, and the way it is wrong is the more interesting result.**

| exclusion class | all rows | rows ≤ 1 µM |
|---|---|---|
| `aggregate_or_fibril_readout` | 2,643 | 384 |
| `not_a_binding_constant` (IC50/EC50/Potency, no Kd or Ki) | 2,484 | 0 |
| `cell_based_functional` | 1,411 | 4 |
| `target_record_is_not_the_queried_protein` | 1,005 | 345 |
| `no_structural_state_recorded` | 380 | 214 |
| `ligand_not_small_molecule` | 23 | 2 |
| **unexcluded** | **0** | **0** |

Of the 7,906 ChEMBL rows, **7,566 are excluded on what the record itself contains** and only
**340** on the absence of structural information. The dominant failure is therefore not silence.
It is that **the databases do record, in their own words, a measurement of something other than
small-molecule binding to a disordered region** — most often aggregation kinetics, a cellular
readout, or a potency rather than an affinity.

This changes how the finding should be read. "The databases are silent about disordered sites"
would be a gap that better annotation could close. What the records actually show is that the
measurements themselves are overwhelmingly of a different quantity, which no amount of metadata
would convert into a binding label.

## 4. One exclusion class the protocol did not declare, and why it matters most

`target_record_is_not_the_queried_protein` is not in the pre-registration. It was added because
the data forced it, and it is logged as deviation 9.

ChEMBL's `target_search` matches a gene symbol against component *synonyms*. The query for
huntingtin (`HTT`) consequently also returned `CHEMBL228`, whose component accession is
**P31645 — SLC6A4, the sodium-dependent serotonin transporter**. Its 1,004 rows had entered the
table under the heading HTT, beside huntingtin's own 1,026.

**345 of those 1,005 rows are at or below one micromolar — over a third of the entire
sub-micromolar set, and more than half of it before the tau and amyloid-β pulls landed.** Without this check, the resource's own sub-micromolar table would have
been majority serotonin-transporter data presented as disordered-protein measurement. The check
runs before every other class, because a record for a different protein cannot be anything
else, and its evidence column names the protein the record is actually about, resolved from
UniProtKB and archived in `raw/uniprot-dec02-accession-identity.json`.

One qualification: 1,004 of the 1,005 are the serotonin transporter; the remaining row is mouse
`Tardbp`, an orthologue of the protein asked for rather than a different protein. It is reported
rather than special-cased, and it carries an exclusion on its own assay wording in any case.

A second defect surfaced in the same pass and is fixed: the accession extractor had kept only
the *last* component of a multi-component target record and silently dropped the rest. Seven
records name our protein alongside a partner (cereblon, VHL, PTPN9) and are now correctly kept
rather than mistaken for records of a different protein.

## 5. Where the records concentrate

| target queried | rows | leading exclusions |
|---|---|---|
| HTT | 2,030 | wrong protein 1,004 (49%), `aggregate_or_fibril_readout` 998 (49%) |
| STAT3 | 1,375 | `cell_based_functional` 964 (70%), `not_a_binding_constant` 259 (19%) |
| SNCA | 1,318 | `not_a_binding_constant` 894 (68%), `aggregate_or_fibril_readout` 318 (24%) |
| TARDBP | 1,004 | `not_a_binding_constant` 1,000 (100%) |
| RELA | 645 | `cell_based_functional` 376 (58%), `not_a_binding_constant` 266 (41%) |
| IAPP | 45 | `aggregate_or_fibril_readout` 39 (87%) |

Seven proteins supply 7,752 of the 7,906 ChEMBL rows: **98% of the arm comes from seven of the
16 targets that returned anything**, and at each of them the leading exclusion is a different
quantity being measured, not a missing annotation. The remaining nine targets return 154 rows
between them.

The BindingDB arm concentrates the same way and more sharply. The 40 tightest sub-micromolar
constants across all 49 accessions come from **five accessions only — MDM2, BRD4, NFE2L2, AR and
APP** — each of which contains a well-characterised folded domain that is itself a conventional
drug target. BindingDB cannot say so, because its affinity record carries no assay-description
field at all (established on EGFR before the study targets were queried).

## 6. The nine accessions BindingDB holds nothing for

Nine of the 49 return zero affinity records. Two, **p27Kip1 (CDKN1B) and NUPR1**, carry some of
the most sustained small-molecule campaigns in the disordered-protein literature — NUPR1's own
medicinal-chemistry series is cited in the manuscript. **Their absence from BindingDB is a fact
about BindingDB, not about the literature**, and it is the cleanest available demonstration of
the limit stated in the README: a database query's denominator is the database's coverage, not
the field's.

## 7. What the incomplete ChEMBL arm does and does not permit

`out/chembl-arm-state.csv` gives one row per declared protein in one of four states, kept apart
deliberately:

| state | n | meaning |
|---|---|---|
| rows returned | 16 | queried, answered, constants extracted |
| `no_activities` | 1 | the database answered and holds nothing |
| `NOT READABLE` | 6 | every call failed at the server; **this is not absence from ChEMBL** |
| `NOT PULLED` | 28 | never asked |

**The 28 unqueried proteins include most of the paper's Table 1 targets** — MDM2, AR, BRD4,
TP53, CDKN1B, NUPR1, PRNP, PTPN1, MYC and MAX among them (tau and amyloid-β have since been
pulled) — and those are precisely
where BindingDB's tightest constants concentrate. So:

- The **count** in §1 is a floor and will rise.
- The **claim** in §1, that nothing reaches the judged screen, is established for what was
  pulled and is **open** for what was not. Completing the arm cannot create an unexcluded row at
  a target already pulled; whether it does so at an unpulled target is an open question until it
  runs, and it must not be reported as settled before then.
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
not in what has been pulled, and not because the pull was careless. It is that the quantity
§3.9 asks about is largely not the quantity these records hold.

**It does not add a graded pair.** Nothing survived to the judged step, so the graded table is
unchanged at 53 pairs across 17 targets.

**What it adds is a denominator, and a mechanism for a claim the paper currently asserts.** The
manuscript says the measured record for disordered-region binding is thin. This turns that from
a statement about our own curation into a count over two public databases, with the reason
distribution attached and every exclusion traceable to the substring it rests on. It also shows,
with numbers, that the scarcity is not an annotation gap.

**One finding here is about data hygiene rather than about disorder, and is worth keeping.** A
gene-symbol query against a curated bioactivity database returned a different protein's 1,004
measurements, 345 of them sub-micromolar, under our protein's name. Anyone assembling a training
set for disordered-region binding by gene symbol inherits that silently.

**Honest grade.** A resource and a bounded negative, not a new positive finding. It firms up
§3.9 and removes a referee's easiest objection — that we looked only at papers we had already
chosen. It does not move novelty to strong, and under the standing submission gate the paper
remains a hold on that basis.

## 10. Status of the arms

| arm | status |
|---|---|
| BindingDB | complete, 49 of 49 accessions |
| RCSB structural coverage | complete, 49 of 49 accessions |
| ChEMBL | **partial** — see §7 and §11. Every ChEMBL API endpoint is answering HTTP 500, so the arm is waiting on a service, not on a method. Failed attempts are preserved in the raw layer with `call_failed`, so the retry history is auditable. |
| PDBbind | `NOT READABLE`, both mirrors, from container and browser |
| ChEMBL → primary reference | **unresolved, not unresolvable.** The activity records carry an internal `document_chembl_id` and no DOI or PMID. The endpoint that resolves those ids is answering HTTP 500 along with the rest of ChEMBL's API. 40 rows carry a DOI or PMID (all BindingDB); 7,906 carry only an internal id. Completing them is mechanical once ChEMBL is up, and no reference is filled from recall meanwhile. |


## 11. A correction to §10, recorded because it changes what the gap means

I first wrote that `www.ebi.ac.uk` is unreachable from this container *and* from the browser.
The container half is right; **the browser half was wrong.** Checked directly on 2 December
2026: the host answers from the browser — `/proteins/api/proteins/P37840` returns 200 and
170,931 bytes — while **every ChEMBL path returns HTTP 500, including ChEMBL's own
`/chembl/api/data/status.json`.**

So the correct statement is that **ChEMBL's API is down**, not that the host is blocked. Three
consequences:

- The connector was never at fault. Its 500s and timeouts are the outage, and the three
  agents' hundreds of preserved failed calls are a record of a service being down.
- There is no second route while it lasts, so the 28 unpulled proteins are a **wait**, not a
  dead end.
- The DOI gap is **temporary**. ChEMBL's document endpoint would resolve every
  `document_chembl_id`; it is simply answering 500 with the rest. The resource must not imply
  those ids are unresolvable in principle.

This is the resource's own rule turned on itself: *could not read* and *is not there* are
different findings, and I had merged "the service is down" into "the host is blocked".
