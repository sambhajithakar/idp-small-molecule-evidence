# Deviations from the pre-specified protocol

Every departure from `00-prespecified-protocol.md`, logged as it happened.

1. **PDBbind could not be queried at all** (both mirrors refuse the connection from the
   container and from the browser, 2 Dec 2026). Recorded as `NOT READABLE`, not as an empty
   result. Declared in the protocol's addendum before any target query was run.
2. **An RCSB PDB structural-coverage arm was added** in PDBbind's place, declared in the
   addendum before any per-target query was issued.
3. **BindingDB's record shape was established by a probe on EGFR (P00533)**, a protein outside
   this study, so that the finding "BindingDB affinity records carry no assay description
   field" rests on a record that contributes no datum to the resource.
4. **Two informational columns were added to the §5 schema after the first run**, neither of
   which is a judgement: `variant_mutation`, because ChEMBL activity records carry an
   `assay_variant_mutation` field and that is the only place a database record could speak to
   A2; and `a1_risk_wording`, which reports displacement, competition, radioligand and
   "apparent" wording found in the assay description. Both are reported, never scored, and the
   A1-A4 columns stay empty for a judged read.
5. **Patterns were added to the declared exclusion class `aggregate_or_fibril_readout`** after
   the first run surfaced records the class plainly covers but the initial pattern list missed:
   the "Thio-T" spelling of thioflavin-T, brain homogenate, patient- and brain-derived
   material, autoradiography, plaques and tissue sections. The class itself is unchanged; only
   its pattern list grew. Effect on the first three proteins pulled: 59 rows moved from
   `no_structural_state_recorded` into it, which makes the resource's headline class smaller
   and the aggregate class larger — i.e. the change works against the resource's own
   interesting finding, which is why it is recorded here rather than left silent.

## 6. UniProt consulted for gene names in the RCSB arm — 2 December 2026

The protocol's addendum declared the RCSB arm as two mechanical counts per accession and said
UniProt would not be used as a source of constants. In running the arm I also fetched the
primary gene name for each of the 49 accessions from UniProtKB REST, so that the output table
is readable by protein rather than by accession alone.

**Why it is a deviation and not a silent extra.** It is a third database call the protocol did
not list. It supplies no constant, no structural state and no part of any screen; it is a label.
It is logged because the alternative — typing the symbols myself — would have been a
bibliographic field filled from recall, which this project forbids. One name came back as
`NUCLEOLIN` rather than a symbol for P19338 and is recorded exactly as returned rather than
corrected.

## 7. The ChEMBL connector failed mid-pull — 2 December 2026

Partway through the ChEMBL arm the connector began returning HTTP 500 from the upstream API
and 30-second timeouts on every call, for roughly thirty minutes. I verified it directly:
`target_search(gene_symbol="CDKN1B")` returned `HTTP error in tool target_search: 500 from
upstream API`. There is no second route to ChEMBL from here — `www.ebi.ac.uk` is refused both
by this container's egress proxy and from the browser — so the arm could only wait and resume.

**Consequence for the resource.** The ChEMBL arm is partial at the time of writing, and
`out/coverage.csv` names exactly which target records were retrieved and which were not. A
protein absent from the coverage table is `NOT PULLED`, which is different from both
`no_target_record` and `no_activities`, and the results file keeps the three apart.

## 8. ChEMBL constants cannot be traced to a primary paper from here — 2 December 2026

The protocol's schema asks for `primary_reference` as the database's own DOI or PMID. The
activity records this connector serves carry only an internal `document_chembl_id`, and the
ChEMBL document endpoint that would resolve it (`https://www.ebi.ac.uk/chembl/api/data/
document/<id>.json`) does not answer. `build.py`
therefore reports three counts separately — rows with any reference field, rows with a DOI or
PMID, and rows carrying only an internal document id — rather than presenting an internal
identifier as a reference. Resolving those ids needs ChEMBL's API to answer, and
**entry 11 corrects what I first wrote about why it does not.**

## 9. An exclusion class the protocol did not declare, added because the data demanded it — 2 December 2026

**What went wrong.** ChEMBL's `target_search` matches a gene symbol against component
*synonyms*, not against the gene alone. The query for huntingtin (`HTT`) therefore also
returned `CHEMBL228`, whose component accession is **P31645 — SLC6A4, the sodium-dependent
serotonin transporter**. Its 1,004 activity rows had entered the table under the heading HTT,
next to huntingtin's own 1,026, and would have been released that way.

**The fix.** `build.py` now runs a target-identity check **before every other exclusion
class**, because a record for a different protein cannot be anything else. A row is excluded as
`target_record_is_not_the_queried_protein` when its ChEMBL target record carries none of the
accessions UniProtKB returns for the queried gene symbol. The identity map is archived as
`raw/uniprot-dec02-accession-identity.json` with its query string, so no name in it is supplied
from recall, and the exclusion evidence names the protein the record is actually about.

**What it caught.** 1,005 rows, of which **345 are at or below one micromolar — more than half
of that set.** Had this gone unnoticed, the resource's own sub-micromolar table would have been
majority serotonin-transporter data presented as disordered-protein measurement.

**One honest qualification about the class name.** 1,004 of the 1,005 are the serotonin
transporter. The remaining one is `Q921F2`, **mouse Tardbp** — an orthologue of the protein we
asked for, not a different protein. The class as implemented is therefore slightly broader than
its name reads. The single row is reported here rather than special-cased, and it carries an
exclusion on its own assay wording in any case.

**A second defect found in the same pass.** The accession extractor kept only the *last*
component of a multi-component ChEMBL target record and silently discarded the others. For
degrader and complex records that hid which protein the record was about. It now records every
component accession, which is also what makes the identity check correct: seven records carry
our protein alongside a partner (cereblon, VHL, PTPN9, CRBN) and are correctly kept rather than
excluded.

## 10. Manifest files in the raw layer — 2 December 2026

The agents running the ChEMBL pull each wrote a manifest of what they had queried, including
their failed attempts. These are JSON arrays rather than pull objects. They are released with
the resource because they are the retry history, but they are not pulls and contribute no row;
`build.py` counts them separately as `manifest_files`.


## 11. Correction: ChEMBL's API is down; EBI is not unreachable — 2 December 2026

**What I wrote earlier, in entry 8 and in the first version of the README, was wrong.** I
recorded that `www.ebi.ac.uk` is "unreachable from this container and from the browser". The
container half is right. The browser half is not: EBI answers from the browser. What is
actually happening is that **ChEMBL's own API is returning HTTP 500 on every endpoint**,
including its own status endpoint.

Measured from the browser on 2 December 2026, in one call:

| endpoint | result |
|---|---|
| `/chembl/api/data/status.json` | **500** |
| `/chembl/api/data/molecule/CHEMBL25.json` | **500** |
| `/chembl/api/data/document/CHEMBL4627295.json` | **500** |
| `/proteins/api/proteins/P37840` (EBI, not ChEMBL) | **200**, 170,931 bytes |

The host serves other EBI services normally and returns ChEMBL's own branded error page for
every ChEMBL path.

**Three things follow, and two of them are better news than what I first recorded.**

1. The connector was never the fault. Its HTTP 500s and 30-second timeouts are the upstream
   ChEMBL API being down. The three agents' retry histories — hundreds of failed calls
   preserved in the raw layer — are a record of a service outage, not of a flaky tool.
2. **There is no second route while the outage lasts.** The browser reaches the host but the
   service behind it is down, so the remaining 28 proteins cannot be pulled by any means
   available here until ChEMBL recovers. That is a wait, not a dead end.
3. **The traceability gap is temporary, not structural.** ChEMBL's document endpoint would
   resolve `document_chembl_id` to a DOI; it is answering 500 along with everything else. So
   the README must not say the ids are unresolvable in principle. It should say they are
   unresolved because the service is down, and that completing them is mechanical once it is up.

The lesson for this resource is the one it already applies to the literature: *could not read*
and *is not there* are different findings, and I had quietly merged "the service is down" into
"the host is blocked". The distinction is kept in the files from here on.

### Outage timeline, appended as it was measured

| checked (UTC, 2 Dec 2026) | route | result |
|---|---|---|
| ~18:10 | ChEMBL connector, `target_search(MDM2)` | HTTP 500 from upstream |
| ~18:15 | browser, `/chembl/api/data/status.json` | **500**; same host `/proteins/api/` **200** |
| 19:59 | ChEMBL connector, `target_search(MDM2)` | HTTP 500 from upstream |
| 23:02 | ChEMBL connector, `target_search(MDM2)` | **answered** — CHEMBL5023, count 1. Outage over; the remaining pull resumed at this point. |

Recorded so that the length of the outage is in the resource rather than only in a chat. The
28 unqueried proteins are waiting on this and on nothing else.

## 12. Named folded domains added to exclusion class 3 — 2 December 2026

**What was wrong.** When the Nrf2 pull landed, 610 of the 842 sub-micromolar rows in
`no_structural_state_recorded` were KEAP1 records, and 556 of them contain the word *Kelch*.
The largest block states its construct outright in the assay description: "Kelch domain of
human KEAP1 (321-624 aa) was used in the assay." Those are not records that fail to say what
was measured. They say it plainly, and my pattern list for class 3 did not know the names.

**The fix.** Added to `folded_domain_or_complex`, each a name that occurs in these records or a
standard folded-domain name: Kelch, β-propeller, SH2 domain, SH3 domain, PDZ, WD40, zinc
finger, protease domain, PH domain, bromo.

**What it moved.** `folded_domain_or_complex` went from 121 rows to 1,034, and from 6
sub-micromolar rows to **585**, which makes it the largest sub-micromolar class. The
corresponding drop in `no_structural_state_recorded` is from 1,302 to 597 overall and from 842
to 263 sub-micromolar. **The headline is unchanged** — still not one unexcluded row at any
threshold — so this change alters only the reason distribution, which is the resource's main
output and was wrong.

**Direction of the change, stated because it flatters us.** It moves rows *towards* the
manuscript's own argument: the tightest measurements for these disordered proteins turn out to
be on named folded domains. A reader should check the patterns rather than take that on trust,
which is why each pattern is a literal name and every exclusion keeps the substring it fired on
in `exclusion_evidence`.

**What is deliberately left in the silent class.** 21 sub-micromolar rows read "Inhibition of
Keap1-Nrf2 protein-protein interaction … assessed as inhibition constant by TR-FRET" and name
no construct. Disrupting a complex is not a measurement of binding to an isolated disordered
region, but the record does not say which species carries the site, so those stay in
`no_structural_state_recorded` rather than being routed on an inference. 54 Nrf2 rows remain
there for that reason.

## 13. The same defect in the other query form: Ataxin-10 under Ataxin-1 — 2 December 2026

The protocol's §4a prescribes a fallback: where `target_search(gene_symbol=…)` returns nothing,
query `target_search(target_name=…)`. For ataxin-1 the gene symbol returned count 0, and the
name fallback "Ataxin-1" **substring-matched Ataxin-10** — `CHEMBL5725023`, accession Q9UBB4 —
whose 10 activity rows were archived under `ATXN1` exactly as the mechanical protocol requires.

**The identity check of deviation 9 caught it with no new rule.** Q9UBB4 is not the accession
UniProtKB gives for ATXN1, so all 10 rows are excluded as
`target_record_is_not_the_queried_protein`, with the evidence column naming Ataxin-10.

This is worth logging for a reason beyond the 10 rows: it means the wrong-protein failure has
now been observed in **both** query forms the protocol offers — the gene symbol (serotonin
transporter under HTT) and the name fallback (Ataxin-10 under Ataxin-1). A resource built on
either form alone, without an accession check, would carry another protein's data under its own
labels.

## 14. `no_target_record` split from `no_activities` — 2 December 2026

`out/chembl-arm-state.csv` first reported "the database answered and holds none" for two
different situations: a search that returns count 0 on every query form, and a target record
that exists and carries no activity. Those are different facts, and the resource's whole
discipline is keeping such things apart. The state table now distinguishes them, and the final
build has nine proteins in the first state and one — SPP1 — in the second.

## 15. The arm finished; no state is left unqueried — 2 December 2026

The 25 proteins outstanding when ChEMBL went down were pulled after it returned, in 258 calls
with no failure. All 51 declared proteins have now been queried, so nothing remains in the
`NOT PULLED` or `NOT READABLE` state and the claim in §1 of the results is made over the whole
declared target set rather than part of it. The counts in `out/counts.json` are final for this
target set; adding a protein to the set would mean a new deviation entry and a new pull.
