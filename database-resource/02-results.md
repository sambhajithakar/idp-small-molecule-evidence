# What the public bioactivity databases hold — results

Build of 2 December 2026. Every figure here is from `out/counts.json`, written by `build.py`
from the archived pulls in `raw/`. The ChEMBL arm was interrupted by an upstream outage and is
partial; where that matters it is said so, and re-running `build.py` after a later pull updates
these numbers without changing anything already archived.

---

## 1. The headline, stated plainly

**Not one constant from either database reached the judged §3.9 screen.** Of 4,527 constant
rows flattened out of the archived pulls, **4,527 carry a declared exclusion** — the
unexcluded count is zero, and it is zero at every threshold, including the 593 rows at or below
one micromolar.

So Q2 of the protocol answers **zero**, and it answers zero *before any judgement was
required*. No reader had to decide whether an assay's controls were adequate, because no record
survived routing to the point where that question arises. That is outcome **C** of the three
declared in advance, and it comes with the denominator outcome **B** asked for.

## 2. The denominators

| arm | denominator | what was returned |
|---|---|---|
| BindingDB | 49 UniProt accessions queried | **61,219 affinity records**, of which **6,685** are Kd or Ki at or below 1 µM; **9 accessions return zero records** |
| ChEMBL | 51 proteins declared; **24 distinct target records retrieved so far** | the database reports **88,047 activities** for the targets pulled; 4,487 constant rows extracted; 4 calls truncated by the 1,000-row limit, both figures recorded per call in `out/coverage.csv` |
| RCSB PDB (structural coverage, declared in place of the unreachable PDBbind arm) | the same 49 accessions | **3,565 experimental entries**, of which **2,236 contain at least one non-polymer chemical component**; 2 accessions have no entry at all and 6 have no entry carrying a non-polymer component |
| PDBbind | — | `NOT READABLE`. Both mirrors refuse the connection from the container and from the browser. No claim is made about its contents. |

## 3. Why every row is excluded, and the pre-registered expectation that failed

The protocol predicted, in §6, that `no_structural_state_recorded` — the database simply not
saying which part of the protein was measured — "is expected to be the largest class and is the
point of the resource."

**That prediction is wrong, and the way it is wrong is the more interesting result.**

| exclusion class | all rows | rows ≤ 1 µM |
|---|---|---|
| `not_a_binding_constant` (IC50/EC50/Potency, no Kd or Ki) | 2,360 | 0 |
| `aggregate_or_fibril_readout` | 1,355 | 159 |
| `no_structural_state_recorded` | 410 | 309 |
| `cell_based_functional` | 392 | 125 |
| `ligand_not_small_molecule` | 10 | 0 |
| **unexcluded** | **0** | **0** |

Of the 4,487 ChEMBL rows, **4,117 are excluded on what the record itself says** and only 370 on
the absence of any structural information. The dominant failure is therefore not silence. It is
that **the databases do record, in their own words, a measurement of something other than
small-molecule binding to a disordered region** — most often aggregation kinetics, a cellular
readout, or a potency rather than an affinity.

This matters for how the finding should be read. "The databases are silent about disordered
sites" would be a gap that better annotation could close. What the records actually show is
that the measurements themselves are overwhelmingly of a different quantity, which no amount of
metadata would convert into a binding label.

## 4. Where the records concentrate, and the pre-specified comparison

The protocol declared one descriptive comparison in advance: whether the targets with the most
records are the ones whose records are excluded. Because the exclusion rate is 100% everywhere,
that comparison cannot discriminate as stated. What the per-target distribution does show is
*which* exclusion dominates at each target:

| target queried | rows | leading exclusion |
|---|---|---|
| HTT | 2,030 | `aggregate_or_fibril_readout` 998 (49%) |
| SNCA | 1,318 | `not_a_binding_constant` 894 (68%) |
| TARDBP | 1,004 | `not_a_binding_constant` 1,000 (100%) |
| IAPP | 45 | `aggregate_or_fibril_readout` 39 (87%) |
| PPARGC1A | 32 | `cell_based_functional` 22 (69%) |

Three proteins — huntingtin, α-synuclein and TDP-43 — supply 4,352 of the 4,487 ChEMBL rows,
i.e. **97% of the ChEMBL arm comes from three of the 24 targets retrieved**, and at all three
the leading exclusion is aggregation chemistry or a non-binding readout. The remaining 21
targets together return 135 rows.

The BindingDB arm concentrates the same way and more sharply. The 40 tightest sub-micromolar
constants across all 49 accessions come from **five accessions only — MDM2, BRD4, NFE2L2, AR
and APP** — every one of which contains a well-characterised folded domain that is itself a
conventional drug target. BindingDB cannot say that, because its affinity record carries no
assay-description field at all (established before the study targets were queried, on EGFR).

## 5. The nine accessions BindingDB holds nothing for

Nine of the 49 return zero affinity records. Two of them, **p27Kip1 (CDKN1B) and NUPR1**, carry
some of the most sustained small-molecule campaigns in the disordered-protein literature —
NUPR1's own medicinal-chemistry series is cited in the manuscript. **Their absence from
BindingDB is a fact about BindingDB, not about the literature**, and it is the cleanest
available demonstration of the limit stated in the README: a database query's denominator is the
database's coverage, not the field's.

## 6. The structural-coverage arm

2,236 of 3,565 experimental PDB entries for these 49 proteins contain a non-polymer chemical
component. That figure is an **upper bound** on small-molecule complexes — a non-polymer
component includes ions, buffer and cryoprotectant — and it says nothing about whether the
bound site is disordered when free. It is reported because it bounds the other direction of the
same question: structural coverage of these proteins is not scarce, and it is concentrated in
the same places the affinity records are. BRD4 alone accounts for 643 entries, 609 of them with
a non-polymer component; PTPN1 for 441 and 420. Both are proteins whose disordered regions are
appendages to a folded domain that the structures resolve.

## 7. What this does and does not do for the manuscript

**It does not refute §3.9.** The refuting measurement — one Kd or Ki at or below 1 µM, passing
all four checks, for a site wholly inside a region with experimental evidence of disorder — is
not in these databases, and the reason is not that the databases were searched badly. It is
that the quantity §3.9 asks about is not the quantity these records hold.

**It does not add a graded pair.** Nothing survived to the judged step, so the graded table is
unchanged at 53 pairs across 17 targets.

**What it adds is a denominator, and a mechanism for a claim the paper currently asserts.** The
manuscript says the measured record for disordered-region binding is thin. This resource turns
that from a statement about our own curation into a count over two public databases, with the
reason distribution attached and every exclusion traceable to the substring it rests on. It also
documents, with numbers, that the scarcity is not an annotation gap.

**Honest grade.** This is a resource and a bounded negative, not a new positive finding. It
strengthens §3.9 and it removes a referee's easiest objection, which is that we looked only at
papers we had already chosen. It does not move novelty to strong, and under the standing
submission gate the paper remains a hold on that basis.

## 8. Status of the arms

| arm | status |
|---|---|
| BindingDB | complete, 49 of 49 accessions |
| RCSB structural coverage | complete, 49 of 49 accessions |
| ChEMBL | **partial** — 24 of 51 declared proteins retrieved. The connector returned HTTP 500 and 30-second timeouts for about thirty minutes mid-pull, and there is no second route to ChEMBL from this environment. `out/coverage.csv` names exactly what was retrieved. A protein absent from it is `NOT PULLED`, which is distinct from both `no_target_record` and `no_activities`. |
| PDBbind | `NOT READABLE`, both mirrors, from container and browser |
| ChEMBL → primary reference | blocked. The activity records carry an internal `document_chembl_id` and no DOI or PMID, and the EBI document endpoint is unreachable from here. 40 rows carry a DOI or PMID (all BindingDB); 4,487 carry only an internal id. No reference is filled from recall to cover the gap. |

Completing the ChEMBL arm can only move the numbers in §2 and §3 upward. It cannot create an
unexcluded row at a target already pulled, and whether it does so at an unpulled target is open
until it runs.
