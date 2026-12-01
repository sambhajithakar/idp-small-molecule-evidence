# Curation pipeline

The pipeline that reopened the curation in November 2026 and took the graded
evidence base from 21 to 31 target–compound pairs, with 19 further pairs
provisionally graded and reported separately.

## What is automated

| Step | Script | What it does |
|---|---|---|
| Ingest | `ingest.py` | Normalises a literature-connector result file into `harvest/<slug>.json` (pmid, doi, title, journal, year, abstract, authors, citation). |
| Dedupe and route | `pipeline.py` | Drops anything already a reference of a graded pair or already judged, extracts the fields §2.1 grading needs **with the matched wording kept beside each hit**, and routes every record into one of five review buckets. Writes `out/candidates.json` and `out/review-queue.md`. |
| Locate the evidence in a full text | `fulltext_fields.py` | Prints every grading-relevant sentence of a full-text record, grouped by the signal that matched: residue-level localisation, mutagenesis, direct-binding assay, affinity with units, and each of the six controls. |
| Reference entries | `make_refs.py` | Builds Elsevier-numbered entries from the records on disk. Any field a record does not carry is emitted as a bold `[to verify: ...]` marker and is never filled in. |
| Tally | `count_pairs.py` | Counts the pairs by tier and, separately, by whether the grade came from a full-text read. |

## What is not automated, by design

**The tier.** A script cannot read an assay's controls, so no script here assigns
one. Every record leaves the pipeline with `tier: null` and a `full_text_read`
flag, and the judged decisions are recorded in `out/decisions.json` together with
the sentence each field was read from. `out/decisions.json` is therefore the
audit trail for Table 1, not an output of the code.

## Running it

    python3 ingest.py <connector-result-file> <slug>   # once per harvest batch
    python3 pipeline.py                               # rebuild the queue
    python3 count_pairs.py                            # the counts in Table 2

`harvest/` is not committed: the records are third-party metadata and are
reproducible from the queries logged in the Supporting Information search log.
`config/existing_pairs.json` holds the graded pairs the pipeline dedupes against,
and `config/extract_rules.json` holds the patterns, each tagged with the section
of the paper it comes from.

## The honest counts, 30 November 2026

- 8 sweeps, 143 records, 22 papers judged, 7 full texts read.
- **31 graded pairs**: 21 from the first curation, 10 added here, every one of
  the 10 from a full-text read.
- **19 provisionally graded pairs**: abstract level only, controls unverified,
  capped at Tier B, listed in Supporting Information Section S10 and never
  counted among the 31.
- 3 records screened and excluded, with the reason recorded.

## The NUPR1 full-text read, 30 November 2026

One of the eighteen abstract-level records was read in full on 30 November 2026 and shows
what the full-text step is for. The organosilicon/NUPR1 paper (PMID 40543738) stood in
Supporting Information S10 as **one** pair at "about 20 uM". Its full text gives **three**
compounds (C1, C2, C3) at **Kd 10-20 uM** by ITC, and two things no abstract carried: the
residue-level site map was recorded at **pH 4.5** rather than at the pH of the calorimetry,
and the authors state they **suspect the compounds self-associate**. The entry therefore
enters Table 1 and Table 3 as three graded pairs but stays Tier B, and the pH defect is
stated in its row. Graded pairs went 31 -> 34; the abstract-level list went 19 -> 18.

The remaining pending reads are blocked by publishers, not by the pipeline. Of the ten,
four were closed through PMC and one through ScienceDirect; five sit behind ACS (a bot
check we do not attempt to pass), Taylor & Francis, Wiley and AACR. `out/decisions.json`
records this under `access_notes`, with the DOI of each.

## Published CSVs are generated, not maintained

`regen_csv.py` rebuilds `data/02-table1-graded-evidence-entries.csv`,
`data/03-table2-tier-counts.csv` and `data/05-table3-affinities.csv` from the manuscript's
own markdown tables, so the dataset other groups cite cannot drift from the paper. Run it
with `MANUSCRIPT_MD` pointing at the manuscript markdown. Before this script existed the
published table had fallen eight rows and fourteen graded pairs behind the manuscript.

## The Tier A gap report, 1 December 2026

`tier_gap.py` reads Table 1 from `$MANUSCRIPT_MD` and prints, for **every pair not already Tier A**,
which rubric items are present and which are absent: a residue-level map, mutagenesis, whether that
mutagenesis reads out *binding* rather than a cellular phenotype or a potency, a complex model, a
specificity control, and a pH control. The item patterns live in `config/tier_gap_rules.json`, each
with a denial group so that a bare keyword match cannot stand in for the item.

```
MANUSCRIPT_MD=../../manuscript/manuscript-v3-submission.md python3 tier_gap.py
```

Outputs `out/tier-gap.md` and `out/tier-gap.json`. It reported 25 pairs below Tier A.

**It assigns no tier and it never decides that a pair may be promoted.** As with the rest of the
pipeline, the judged step stays with a reader: a script cannot tell whether a mutagenesis result is
a loss of binding or a loss of a cellular phenotype, and that distinction is exactly what separates
Tier A from Tier B here. The script's job is to make the gap explicit per pair so that the reading
is directed rather than exhaustive.

The report also prints a section where the **printed** §2.1 Tier A rule and the **applied** rule
recorded in `out/decisions.json` disagree. Every pair listed there is a **documentation defect, not a
pair to promote**; the paper resolves the conflict in favour of the stricter applied rule and names
the affected pairs in Supporting Information Section S19.
