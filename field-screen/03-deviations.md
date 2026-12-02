# Deviations from the frozen protocol

Every departure from `00-protocol-frozen.md`, recorded rather than absorbed by
editing that file. 2 December 2026.

## D1 — The query set was broadened before harvesting began

The eight queries as written in §2 were run and the first returned **9 records**:
PubMed ANDs every term, so a five-term query is far narrower than intended. The
frame was therefore rewritten to nine three- and four-term queries **before any
record was read**, and the nine actually used are listed in `harvest/01-pool.json`
under `queries`. Target was ≥400 records; 623 unique were harvested. No query was
added after harvesting.

## D2 — A sample was screened, not the whole frame

§4 implies screening everything that passes triage. 623 full texts is beyond what
this session could read, so a **seeded random sample** was drawn:
`random.Random(20261202).sample(sorted(pool), 240)`, recorded with the call string
in `harvest/01b-sample.json` so it reproduces exactly. This is a sampling
deviation, not a selection one: the seed was fixed before the draw and no record
was swapped afterwards.

## D3 — The pre-specified primary outcome turned out to be unanswerable

The protocol's primary outcome was a *proportion* among records with mutagenesis
at the mapped site. In the screened sample that denominator is **1**, and that one
record is our own work under a different DOI (D4). A proportion cannot be
estimated from a denominator of zero, so the primary outcome **is reported as
unanswerable at this sample size**, and the measurement the sample does support —
how rare the combination is — is reported in its place and labelled as what it
is: a post-hoc reframing of the same data, not a pre-specified estimate. The
pre-specified expectation ("below 50%") is therefore **neither confirmed nor
refuted**; it was not tested.

## D4 — The overlap filter missed a preprint/journal pair

Overlap with our own curation was computed by DOI. `PMC11888305` carries
`10.1101/2025.02.24.639755`, the **bioRxiv preprint of the KL2-236 / MYC paper
already in Table 1** under its journal DOI, so DOI matching did not catch it. It
was found by reading the record, not by the script. It is excluded from the field
estimate on the same ground as the other six overlaps, and the DOI is now
declared in `analyse.py` with this reason beside it. **The defect is general**:
a DOI-only overlap filter will keep missing preprint/journal pairs, and any reuse
of this pipeline needs title-and-compound matching as well.

## D5 — One field was answered outside its listed options

`binding_evidence` lists four values. One screener recorded a nanopore
measurement as `biophysical` although nanopore sensing is not in the field's
list of assays. The call is kept — it is a measurement on purified components —
and noted here so the reader knows the list is not exhaustive.

## Not deviations, but worth stating

- 97 of the 240 sampled records (40%) have no PMCID and could not be screened;
  11 more returned an empty full text from PMC. Both counts are in the flow.
- No publisher website was accessed at any point; PMC only, consistent with
  every earlier round of this project.
- Every decisive quote was verified verbatim against the stored text:
  **0 screen failures of 82**.
