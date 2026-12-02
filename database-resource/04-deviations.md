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
document/<id>.json`) is unreachable from the container and from the browser. `build.py`
therefore reports three counts separately — rows with any reference field, rows with a DOI or
PMID, and rows carrying only an internal document id — rather than presenting an internal
identifier as a reference. Resolving those ids needs a route to EBI that this session does not
have, and that is stated in the README as a limit rather than left as an empty column.
