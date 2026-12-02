# What the public bioactivity databases hold — results

Build of 2 December 2026, with **every arm complete**. Every figure comes from
`out/counts.json`, written by `build.py` from the archived pulls in `raw/`. All 51 declared
proteins were queried in ChEMBL, all 49 accessions in BindingDB and RCSB. PDBbind is
unreachable and is recorded as such rather than as empty.

---

## 1. The headline

**Not one constant from either database reaches the judged §3.9 screen.** Of **30,990** constant
rows, **30,990 carry a declared exclusion** — the unexcluded count is zero, and it is zero at
every threshold, including the **4,928** rows at or below one micromolar.

Q2 of the protocol answers **zero**, and it answers zero *before any judgement was required*:
nothing survived routing to the point where a reader would have to weigh an assay's controls.
That is outcome **C** of the three declared in advance, carrying the denominator outcome **B**
asked for.

The claim is now made over the whole declared target set rather than over a part of it. When
this resource was two-thirds built the same claim held over 12,903 rows; completing it with the
proteins that carry the field's densest medicinal chemistry — MDM2, BRD4, AR, TP53, PTPN1 —
multiplied the denominator and did not produce a single surviving row.

## 2. The denominators

| arm | denominator | returned |
|---|---|---|
| ChEMBL | **51 of 51 proteins queried**: 41 returned rows, 9 have no target record at all, 1 has a target record holding no activity | the database reports **460,249 activities** for the 124 target records pulled; **30,950** constant rows extracted; 22 calls truncated at the protocol's 1,000-row limit, with both figures recorded per call in `out/coverage.csv` |
| BindingDB | 49 UniProt accessions, all queried | **61,219 affinity records**, of which **6,685** are Kd or Ki at or below 1 µM; **9 accessions return zero records** |
| RCSB PDB (structural coverage, declared in place of PDBbind) | the same 49 accessions | **3,565 experimental entries**, of which **2,236 contain at least one non-polymer chemical component**; 2 accessions have no entry at all, 6 none with a non-polymer component |
| PDBbind | — | `NOT READABLE`. Both mirrors refuse the connection from the container and from the browser. No claim is made about its contents. |

## 3. Why every row is excluded, and the pre-registered expectation that failed

The protocol predicted in §6 that `no_structural_state_recorded` — the database not recording
which part of the protein was measured — "is expected to be the largest class and is the point
of the resource."

**Over the whole table that prediction is wrong**, and the way it is wrong is the more
interesting result.

| exclusion class | all rows | rows ≤ 1 µM |
|---|---|---|
| `cell_based_functional` | 11,637 | 703 |
| `not_a_binding_constant` (IC50/EC50/Potency, no Kd or Ki) | 7,697 | 0 |
| `folded_domain_or_complex` | 3,703 | 1,574 |
| `no_structural_state_recorded` | 3,577 | 1,709 |
| `aggregate_or_fibril_readout` | 2,657 | 384 |
| `target_record_is_not_the_queried_protein` | 1,015 | 346 |
| `ligand_not_small_molecule` | 704 | 212 |
| **unexcluded** | **0** | **0** |

Of the 30,950 ChEMBL rows, **27,413 are excluded on what the record itself contains** and
**3,537** on the absence of structural information. The dominant failure is not silence. It is
that **the databases do record, in their own words, a measurement of something other than
small-molecule binding to a disordered region.**

This changes how the finding reads. "The databases are silent about disordered sites" would be
a gap better annotation could close. What the records show is that the measurements themselves
are overwhelmingly of a different quantity, which no amount of metadata would convert into a
binding label.

**At the sub-micromolar end the two leading classes are close** — 1,709 silent against 1,574
named folded domains — and §4 is about what sits in each.

## 4. What the tightest measurements actually are

**1,574 of the 4,928 sub-micromolar rows are excluded because the record names a folded
construct.** They are explicit. The ThermoFluor series that supplies the Nrf2 block states:

> "The details of the KEAP1 KELCH ThermoFluor® Assay Construct are as follows: Kelch domain of
> human KEAP1 (321-624 aa) was used in the assay."

So the sub-micromolar affinities a query for the disordered transcription factor Nrf2 returns
are a ligand binding **the folded Kelch β-propeller of its partner KEAP1** — not Nrf2's
disordered Neh2 region. By target: BRD4 979 (bromodomains), NFE2L2 562 (the KEAP1 Kelch
construct), STAT3 23 (the SH2 domain), then a handful on PTPN1, AR and MAX.

**The 1,709 that stay in the silent class are, by inspection, the same story told less
explicitly** — and they stay because the resource does not route on inference. They are
dominated by MDM2 (419), BRD4 (409), AR (328) and PTPN1 (248), and their assay text is of the
form "Binding affinity to human AR", "Inhibition of PTP1B", "Displacement of [3H]DHT from human
androgen receptor", or an unlabelled fluorescence-polarisation assay. Every one of those four
proteins has a conventional folded drug target — the MDM2 p53-binding cleft, BRD4's
bromodomains, the AR ligand-binding domain, the PTP1B catalytic domain — and a reader of the
primary papers would assign most of these there. **The record does not say so, so the code does
not either.** What is recorded instead is a count: **300 of the 1,669 ChEMBL rows in this class
carry explicit competition or radioligand-displacement wording** in `a1_risk_wording`
("Displacement; [3H]", "Competitive", "competitive; [3H]; radioligand"), which is an A1 problem
for the judged screen independent of where the site is.

That division is the honest shape of the result: where the databases say what was measured, it
is a folded domain; where they do not, the surrounding evidence points the same way but the
resource declines to score it.

## 5. Where the records concentrate

| target queried | rows |
|---|---|
| BRD4 | 4,586 |
| MDM2 | 3,515 |
| AR | 3,340 |
| NFE2L2 | 2,894 |
| PTPN1 | 2,044 |
| HTT | 2,030 (of which 1,004 are a different protein — §6) |
| STAT3 | 1,375 |

Seven of the 43 proteins that returned anything supply **64%** of the ChEMBL arm, and the five
largest are all proteins with a well-characterised folded druggable domain. The BindingDB arm
concentrates the same way and more sharply: the 40 tightest sub-micromolar constants across all
49 accessions come from **five accessions only — MDM2, BRD4, NFE2L2, AR and APP**. BindingDB
cannot say why, because its affinity record carries no assay-description field at all
(established on EGFR before the study targets were queried).

## 6. One exclusion class the protocol did not declare, and the two things it caught

`target_record_is_not_the_queried_protein` is not in the pre-registration. It was added because
the data forced it (deviation 9) and it has since caught a second case it was not built for
(deviation 13).

- **1,004 rows: the serotonin transporter inside the huntingtin query.** ChEMBL's
  `target_search` matches a gene symbol against component *synonyms*, so `HTT` also returned
  `CHEMBL228`, accession **P31645 — SLC6A4**. 346 of the class's rows are sub-micromolar.
- **10 rows: Ataxin-10 inside the Ataxin-1 query.** `gene_symbol="ATXN1"` returns nothing, and
  the protocol's prescribed name fallback, "Ataxin-1", substring-matched **Ataxin-10**
  (`CHEMBL5725023`, accession Q9UBB4). The check caught it with no new rule.
- **1 row: mouse `Tardbp`** — an orthologue of the protein asked for rather than a different
  protein, reported rather than special-cased.

So the failure mode has now been observed in *both* query forms the protocol prescribes: the
gene symbol and the protein-name fallback. The check runs before every other class, because a
record for a different protein cannot be anything else, and its evidence column names the
protein the record is actually about, resolved from UniProtKB and archived in
`raw/uniprot-dec02-accession-identity.json`.

A second defect surfaced in the same pass and is fixed: the accession extractor had kept only
the *last* component of a multi-component target record and dropped the rest. Records naming our
protein alongside a partner (KEAP1, cereblon, VHL, PTPN9, AKT1) are now correctly kept rather
than mistaken for records of a different protein.

## 7. The ten proteins the databases hold nothing for

| protein | ChEMBL | BindingDB |
|---|---|---|
| NUPR1 | **no target record** | **zero affinity records** |
| CDKN1B (p27Kip1) | 11 rows, none sub-µM | **zero affinity records** |
| TREX1, SOX2, PTTG1 (securin), FMR1 (FMRP), HPV16 E7, SARS-CoV-2 N, HCV NS5A, measles NTAIL | **no target record** | — |
| SPP1 | a target record exists, holding **no activity** | — |

Those three states are kept apart in `out/chembl-arm-state.csv`, because "the search returns
nothing", "a record exists and is empty" and "we did not ask" are different facts. Nothing in
the final build is in the fourth state: every declared protein was asked.

**NUPR1 is the sharpest single illustration in the resource.** It is absent from both
databases, and it is the subject of the field's most sustained small-molecule campaign against
a disordered protein — a series the manuscript cites, whose own best constant sits above one
micromolar. **Its absence is a fact about the databases, not about the literature.** That is the
limit stated in the README made concrete: a database query's denominator is the database's
coverage, not the field's.

## 8. The structural-coverage arm

2,236 of 3,565 experimental PDB entries for these 49 proteins contain a non-polymer chemical
component. That is an **upper bound** on small-molecule complexes — a non-polymer component
includes ions, buffer and cryoprotectant — and it says nothing about whether the bound site is
disordered when free. It bounds the other side of the same question: structural coverage of
these proteins is not scarce, and it concentrates where the affinity records do. BRD4 alone
accounts for 643 entries, 609 with a non-polymer component; PTPN1 for 441 and 420. Both are
proteins whose disordered regions are appendages to a folded domain that the structures resolve.

## 9. What this does and does not do for the manuscript

**It does not refute §3.9.** The refuting measurement — one Kd or Ki at or below 1 µM passing
all four checks, for a site wholly inside a region with experimental evidence of disorder — is
not in 460,249 reported activities across 51 proteins, and not because the pull was careless.
The quantity §3.9 asks about is largely not the quantity these records hold.

**It does not add a graded pair.** Nothing survived to the judged step, so the graded table is
unchanged at 53 pairs across 17 targets.

**What it adds is a denominator, a mechanism, and one independent corroboration.** The
manuscript says the measured record for disordered-region binding is thin. This turns that from
a statement about our own curation into a count over two public databases with the reason
distribution attached and every exclusion traceable to the substring it rests on. The
corroboration is §4: a blind query for 51 disordered proteins returns, as its tightest
measurements, named folded domains — in the records' own assay text.

**One finding here is about data hygiene rather than about disorder, and is worth keeping.** Both
query forms a curated bioactivity database offers returned a *different protein's* measurements
under our protein's name — 1,004 serotonin-transporter rows under huntingtin and 10 Ataxin-10
rows under Ataxin-1, 346 of them sub-micromolar. Anyone assembling a training set for
disordered-region binding by gene symbol or protein name inherits that silently.

**Honest grade.** A resource and a bounded negative, not a new positive finding. It firms up
§3.9, removes a referee's easiest objection — that we looked only at papers we had already
chosen — and §4 gives the folded-adjacency argument a second, independent line of support. It
does not move novelty to strong on its own, and under the standing submission gate the paper
remains a hold on that basis.

## 10. Status of the arms

| arm | status |
|---|---|
| ChEMBL | **complete.** 51 of 51 proteins queried; see §7 for the ten that hold nothing. The pull spanned a multi-hour ChEMBL outage (§11); roughly 300 failed calls from the earlier attempts are preserved in the raw layer with `call_failed` and their verbatim error text, so the retry history is auditable rather than hidden. The final 25 proteins went through after the service returned, with no failed call. |
| BindingDB | complete, 49 of 49 accessions |
| RCSB structural coverage | complete, 49 of 49 accessions |
| PDBbind | `NOT READABLE`, both mirrors, from container and browser |
| ChEMBL → primary reference | **unresolved, not unresolvable.** The activity records carry an internal `document_chembl_id` and no DOI or PMID. 40 rows carry a DOI or PMID (all BindingDB); 30,950 carry only an internal id. ChEMBL's document endpoint resolves those ids and is reachable now that the service is up, so completing them is mechanical. No reference is filled from recall meanwhile. |

## 11. A correction to §10, recorded because it changes what a gap means

I first wrote that `www.ebi.ac.uk` is unreachable from this container *and* from the browser.
The container half is right; **the browser half was wrong.** Checked directly on 2 December
2026: the host answered from the browser — `/proteins/api/proteins/P37840` returned 200 and
170,931 bytes — while **every ChEMBL path returned HTTP 500, including ChEMBL's own
`/chembl/api/data/status.json`.** The service was down, not the host blocked, and it came back
at 23:02 UTC, at which point the rest of the pull went through without a single failure. The
measured timeline is at the end of `04-deviations.md`.

The lesson is the resource's own rule turned on itself: *could not read* and *is not there* are
different findings, and I had merged "the service is down" into "the host is blocked". The same
distinction is now kept per protein in `out/chembl-arm-state.csv`.
