# What the public bioactivity databases hold for disordered-region drug targets

A released resource: for a declared set of proteins carrying an intrinsically disordered
region, this records **every measured constant the public bioactivity databases return, the
reason each one cannot serve as a disordered-region binding label, and the denominator both
numbers are drawn from.**

It is a companion to the evidence-graded benchmark released with the manuscript. The benchmark
says what the primary literature supports. This says what the databases hold — which is a
different and, it turns out, much larger and much less usable thing.

Built 2 December 2026. Every number in `out/` is produced by `build.py` from the archived
pulls in `raw/`; nothing is typed in by hand, and no bibliographic field anywhere in this
resource is filled from recall.

---

## Layout

| path | what it is |
|---|---|
| `00-prespecified-protocol.md` | the pre-registration: question, target set, query shape, schema, exclusion classes and declared analyses, written **before the first query** |
| `raw/` | the raw layer. One file per queried protein, each carrying the exact query string, the tool or URL, the access date and the response |
| `build.py` | the extractor. Flattens `raw/` to one row per constant, converts units, assigns an exclusion class with the verbatim evidence for it |
| `out/constants.csv` | one row per constant, on the schema of the protocol's §5 |
| `out/constants-sub-1uM.csv` | the subset at or below 1 µM — the only rows that could bear on the manuscript's §3.9 claim |
| `out/coverage.csv` | per call: what the database reported holding, and how many rows the pull actually returned |
| `out/chembl-arm-state.csv` | one row per declared protein, in one of five states: rows returned, `no_target_record`, `no_activities`, `NOT READABLE` (the server never answered) or `NOT PULLED` (never asked). They are different facts and are never merged. In the final build every protein is in one of the first three |
| `out/rcsb-structural-coverage.csv` | PDB entries per accession, and how many carry a non-polymer component |
| `out/counts.json` | every count in `02-results.md`, machine-readable |
| `02-results.md` | the counts and the honest read |
| `04-deviations.md` | every departure from the pre-registration, logged as it happened |

## The one thing to understand before using it

**The screen columns are empty on purpose.** `screen_A1` … `screen_A4`,
`site_wholly_disordered` and `tier` are written blank by `build.py` and are meant to be filled
by a reader working from the primary source. A database record cannot say whether an assay's
controls were run, whether a constant is an apparent or an equilibrium value, or which part of
the protein was measured. Having a script assign those flags would manufacture labels, which
is the failure mode this whole project exists to avoid.

What the code does instead is route and count: it applies the exclusion classes declared in
advance, and it keeps the substring each exclusion rests on in `exclusion_evidence`, so every
exclusion in the table can be checked against the record it came from.

## The exclusion classes

Declared before any record was seen (protocol §6), and derived from the four categories a
hand-run ChEMBL sweep found in October 2026:

1. `aggregate_or_fibril_readout` — the assay reports binding to an aggregated or fibrillar
   species: thioflavin-T/S, Congo red, dye displacement, fibril or oligomer substrate, brain
   homogenate, autoradiography on tissue.
2. `cell_based_functional` — the readout is cellular or transcriptional activity, not binding.
3. `folded_domain_or_complex` — the measured species is a folded domain, a folded complex or a
   heterodimer rather than a disordered region. Matched on names the records use themselves,
   including the KEAP1 **Kelch** construct that supplies most of the sub-micromolar set and the
   STAT3 **SH2** domain (deviation 12). **This is the largest sub-micromolar class**, which is
   the resource's most informative single number: see `02-results.md` §4.
4. `no_structural_state_recorded` — the record gives no information about which part of the
   protein was measured. **This is the class the resource exists to measure.**
5. `not_a_binding_constant` — an IC50, EC50 or Potency where no Kd or Ki is reported.
6. `ligand_not_small_molecule` — peptide, oligonucleotide, antibody, polysaccharide, designed
   binder, PROTAC, molecular glue.
7. `no_target_record` / `no_activities` — the database holds nothing for that protein. These
   two are kept apart: a search that returns count 0 on every query form is not the same fact
   as a target record that exists and carries no activity (deviation 14).
8. `target_record_is_not_the_queried_protein` — **added during the build, not pre-registered**
   (deviation 9). ChEMBL matches a gene symbol against component synonyms, so the query for
   huntingtin also returned the serotonin transporter, whose 1,004 rows had entered the table
   under `HTT`. A row is excluded here when its target record carries none of the accessions
   UniProtKB returns for the queried symbol. It runs before every other class, because a record
   for a different protein cannot be anything else, and it caught 346 of the 4,928
   sub-micromolar rows — in both query forms the protocol offers (deviations 9 and 13). An orthologue of the queried protein lands in this class too; the results file says how
   many (one).

## Limits, stated here rather than left for a referee to find

- **A database query's denominator is the database's coverage, not the field's.** Absence from
  BindingDB or ChEMBL is not absence of a measurement. Nine of the 49 accessions queried in
  BindingDB return zero affinity records, and two proteins return no ChEMBL record at all, and two of them — p27Kip1 and NUPR1 — carry some of
  the best-characterised small-molecule constants in the disordered-protein literature. The
  database's silence about them says nothing about the literature.
- **These databases index by target protein, not by the structural state of the measured
  species.** A measurement on a disordered monomer and a measurement on a folded domain of the
  same protein arrive with the same metadata. The resource's value is in recording that
  precisely; its limit is that it cannot recover what the record never held.
- **BindingDB's affinity record has no assay-description field at all** — it carries exactly
  `query`, `monomerid`, `smile`, `affinity_type`, `affinity`, `pmid`, `doi`. Established
  before the study targets were queried, on a protein outside the study (EGFR, P00533), so
  that this finding rests on no datum of ours. Exclusion class 4 therefore applies to that
  whole arm by construction.
- **Traceability differs sharply between the two databases, for now.** Every BindingDB row
  carries a PMID or a DOI. The ChEMBL activity records served by this connector carry an
  internal `document_chembl_id` and no DOI or PMID. The ChEMBL endpoint that would resolve
  those ids to a DOI is answering **HTTP 500**, as is every other ChEMBL endpoint including its
  own status endpoint, so the ids are **unresolved rather than unresolvable**: completing them
  is mechanical once the service is up. Meanwhile `out/counts.json` reports the populations
  separately rather than calling an internal id a reference.
- **Curated-database records are secondary sources.** A constant that passes the screen on a
  database record must be confirmed against the primary paper before it enters the graded
  table.
- **The judged half rests on one reader**, as the manuscript's tiers and §3.9 flags do, and
  awaits the second author's confirmation.
- **Row-level BindingDB data was not carried out of the browser.** `bindingdb.org` is refused
  by this container's egress proxy, the browser transport truncates a returned string at about
  one kilobyte, and the sub-micromolar set runs to thousands of rows. The per-accession counts
  archived here are exact and every row is regenerable by re-issuing the archived query
  string, which is a deterministic GET.
- **PDBbind could not be queried at all**: both `pdbbind.org.cn` and `pdbbind-plus.org.cn`
  refuse the connection from the container *and* from the browser. That arm is `NOT READABLE`,
  not empty, and no claim is made about its contents.
- **A gene symbol is not a protein identifier in these databases.** Querying by symbol
  returned another protein's measurements under ours, and only an accession check caught it.
  Anyone assembling a training set for disordered-region binding by gene symbol inherits that
  silently. The check here is mechanical and archived, but it depends on the accession UniProtKB
  gives for the symbol, and a record carrying no accession at all cannot be checked this way.
- **The ChEMBL arm spanned a multi-hour ChEMBL outage and is now complete.** Every ChEMBL API
  endpoint was returning HTTP 500 — checked directly from a browser that reached other EBI
  services on the same host normally (`/proteins/api/` answered 200), so the connector's
  failures were the service being down, not a tool fault. It returned at 23:02 UTC and the
  remaining 25 proteins went through with no failed call. All 51 declared proteins have been
  queried; roughly 300 failed calls from the outage are kept in the raw layer so the retry
  history is auditable. `out/coverage.csv` lists exactly which
  target records were retrieved, and re-running `build.py` after a later pull extends the
  resource without changing anything already in it.

## Reproducing it

```
python3 build.py              # rebuild out/ from raw/
# out/counts.json holds every count, and build.py prints it on the way out
```

`build.py` is read-only on everything outside `out/`. Adding a new pull means dropping another
file into `raw/` in the shape the existing files use and re-running.

## Licence and citation

Released under the licences of the parent repository (MIT for code, CC BY 4.0 for data).
ChEMBL and BindingDB are redistributed here only as the archived responses to the queries
recorded in `raw/`, under those databases' own terms; cite them, and the primary papers behind
each constant, rather than this resource alone.
