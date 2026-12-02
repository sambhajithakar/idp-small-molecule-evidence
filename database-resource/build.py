#!/usr/bin/env python3
"""
Build the public-database resource for small-molecule constants against
disordered-region targets.

Reads the archived raw pulls in `raw/` (ChEMBL via the project's connector,
BindingDB via the browser, each file carrying its own query string and access
date), flattens them to one row per constant on the schema fixed in
`00-prespecified-protocol.md` §5, converts units, and assigns one of the
exclusion classes declared in §6 of that file.

What it does NOT do, by design: it assigns **no A1-A4 flag, no
`site_wholly_disordered` value and no tier**. Those columns are written empty for
a reader to fill from the primary source, because a database record cannot say
whether an assay's controls were run, whether a constant is apparent or
equilibrium, or whether the measured species was a disordered region. Recording
that inability with a countable denominator is the point of the resource.

Read-only on everything outside `out/`.

Usage:
    python3 build.py              # rebuild out/
    (counts are printed on the way out and written to out/counts.json)
"""
import json, os, re, sys, csv, hashlib
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
OUT = os.path.join(HERE, "out")

THRESHOLD_NM = 1000.0          # SI Table S13's refutation threshold, 1 uM
UNIT_TO_NM = {"pm": 1e-3, "nm": 1.0, "um": 1e3, "µm": 1e3, "mm": 1e6, "m": 1e9}
AFFINITY_KINDS = {"kd", "ki"}  # the only kinds SI Table S13 admits

# --- the exclusion classes of protocol §6, as ordered tests -----------------
# Each returns the verbatim substring the exclusion rests on, so that every
# exclusion in the released table can be checked against the record it came from.
EXCLUSION_TESTS = [
    ("aggregate_or_fibril_readout", [
        r"thioflavin", r"\bThT\b", r"\bThS\b", r"Thio-?\s?T\b", r"congo red",
        r"dye displacement", r"fibril", r"aggregat\w+", r"oligomer\w*", r"amyloid plaque",
        r"protofibril", r"brain homogenate", r"patient brain", r"brain[- ]derived",
        r"autoradiograph\w*", r"\bplaques?\b", r"tissue section"]),
    ("cell_based_functional", [
        r"cell-based", r"\bcells?\b", r"luciferase", r"reporter", r"transcriptional activity",
        r"cell viability", r"antiproliferative", r"cytotox\w+", r"in vivo", r"\bmice\b",
        r"\brats?\b", r"growth inhibition"]),
    ("folded_domain_or_complex", [
        r"heterodimer", r"\bcomplex\b", r"bromodomain", r"DNA-binding domain", r"\bDBD\b",
        r"ligand-binding domain", r"\bLBD\b", r"kinase domain", r"catalytic domain",
        r"RNA recognition motif", r"\bRRM\b", r"coiled.coil", r"Y220C"]),
    ("ligand_not_small_molecule", [
        r"peptide", r"aptamer", r"oligonucleotide", r"antibody", r"nanobody",
        r"heparin", r"polysaccharide", r"\bsiRNA\b", r"\bPROTAC\b", r"molecular glue"]),
]


def load_raw():
    """Every archived pull. Dotted files are backups and are skipped."""
    files, pulls = [], []
    if not os.path.isdir(RAW):
        return pulls, files
    for fn in sorted(os.listdir(RAW)):
        if not fn.endswith(".json") or fn.startswith("."):
            continue
        files.append(fn)
        with open(os.path.join(RAW, fn)) as f:
            try:
                pulls.append((fn, json.load(f)))
            except json.JSONDecodeError as e:
                pulls.append((fn, {"_unparsable": str(e)}))
    return pulls, files


def to_nm(value, units):
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    u = (units or "").strip().lower()
    if u in UNIT_TO_NM:
        return v * UNIT_TO_NM[u]
    return None


A1_RISK_WORDING = [r"displacement", r"displace\w*", r"competiti\w+", r"\[3H\]", r"\[(?:11C|18F)\]",
                   r"radioligand", r"apparent", r"Cheng[- ]Prusoff", r"\bK_?obs\b"]


def a1_risk(text):
    """Wording a reader must weigh for A1. This is reported, never scored."""
    out = []
    for p in A1_RISK_WORDING:
        m = re.search(p, text, re.I)
        if m:
            out.append(m.group(0))
    return "; ".join(dict.fromkeys(out))


def classify(text):
    """First declared exclusion class that applies, with its evidence."""
    for name, pats in EXCLUSION_TESTS:
        for p in pats:
            m = re.search(p, text, re.I)
            if m:
                return name, m.group(0)
    return None, ""


def row_from_chembl(act, pull_meta, target_meta):
    def g(*names):
        for n in names:
            if isinstance(act, dict) and act.get(n) not in (None, ""):
                return act[n]
        return None

    kind = (g("standard_type", "type") or "").strip()
    units = g("standard_units", "units")
    value = g("standard_value", "value")
    nm = to_nm(value, units)
    assay = " ".join(str(g(k) or "") for k in
                     ("assay_description", "assay_type", "bao_label",
                      "assay_category", "activity_comment", "target_pref_name"))
    excl, evid = classify(assay)
    if excl is None:
        if kind.lower() not in AFFINITY_KINDS:
            excl, evid = "not_a_binding_constant", f"standard_type = {kind or 'MISSING'}"
        else:
            # the class the resource exists to measure: the record says nothing
            # about which part of the protein was measured
            excl, evid = "no_structural_state_recorded", (
                (g("assay_description") or "")[:200] or "no assay_description in the record")
    doc = g("document_chembl_id")
    doi = g("document_doi", "doi")
    pmid = g("document_pubmed_id", "pubmed_id", "pmid")
    ref = "; ".join(str(x) for x in (doc, doi and f"doi:{doi}", pmid and f"pmid:{pmid}") if x)
    aid = g("activity_id") or hashlib.sha1(
        json.dumps(act, sort_keys=True, default=str).encode()).hexdigest()[:10]
    return {
        "row_id": f"chembl-{target_meta.get('target_chembl_id','?')}-{aid}",
        "database": "ChEMBL",
        "access_date": pull_meta.get("access_date", "MISSING"),
        "query_string": pull_meta.get("query_string", pull_meta.get("queried", "MISSING")),
        "target_name_queried": pull_meta.get("queried", "MISSING"),
        "db_target_id": target_meta.get("target_chembl_id", "MISSING"),
        "db_target_type": target_meta.get("target_type", "MISSING"),
        "uniprot": target_meta.get("uniprot_accession") or "MISSING",
        "compound_id": g("molecule_chembl_id") or "MISSING",
        "compound_name": g("molecule_pref_name", "compound_name") or "MISSING",
        "smiles": g("canonical_smiles", "smiles") or "MISSING",
        "constant_kind": kind or "MISSING",
        "value": value if value is not None else "MISSING",
        "units": units or "MISSING",
        "value_nM": f"{nm:.6g}" if nm is not None else "MISSING",
        "assay_description": g("assay_description") or "MISSING",
        "assay_type": g("assay_type") or "MISSING",
        "bao_label": g("bao_label") or "MISSING",
        "primary_reference": ref or "MISSING",
        "variant_mutation": g("assay_variant_mutation") or "MISSING",
        "a1_risk_wording": a1_risk(assay) or "none in the record",
        "screen_A1": "", "screen_A2": "", "screen_A3": "", "screen_A4": "",
        "site_wholly_disordered": "", "tier": "",
        "exclusion_reason": excl or "",
        "exclusion_evidence": evid,
    }


def row_from_bindingdb(a, pull_meta, acc):
    nm = to_nm(str(a.get("nM", a.get("affinity", ""))).lstrip("><="), "nm")
    kind = (a.get("t") or a.get("affinity_type") or "").strip()
    # BindingDB's affinity record carries no assay description at all: query,
    # monomerid, smile, affinity_type, affinity, pmid, doi. So the structural
    # state of the measured species is not recordable from it, by construction.
    excl = None if kind.lower() in AFFINITY_KINDS else "not_a_binding_constant"
    evid = "" if excl is None else f"affinity_type = {kind or 'MISSING'}"
    if excl is None:
        excl, evid = "no_structural_state_recorded", (
            "BindingDB affinity records carry no assay description field")
    pmid, doi = a.get("pmid"), a.get("doi")
    ref = "; ".join(x for x in (pmid and f"pmid:{pmid}", doi and f"doi:{doi}") if x)
    return {
        "row_id": ("bindingdb-%s-%s-%s-%s-%s" % (
            acc, a.get("m", a.get("monomerid", "?")), kind,
            a.get("nM", a.get("affinity", "?")),
            (a.get("pmid") or a.get("doi") or "noref"))),
        "database": "BindingDB",
        "access_date": pull_meta.get("access_date", "MISSING"),
        "query_string": pull_meta.get("query_string", "MISSING"),
        "target_name_queried": pull_meta.get("queried", acc),
        "db_target_id": acc,
        "db_target_type": "UniProt accession query",
        "uniprot": acc,
        "compound_id": str(a.get("m", a.get("monomerid", "MISSING"))),
        "compound_name": "MISSING",
        "smiles": a.get("smile", "MISSING"),
        "constant_kind": kind or "MISSING",
        "value": a.get("nM", a.get("affinity", "MISSING")),
        "units": "nM",
        "value_nM": f"{nm:.6g}" if nm is not None else "MISSING",
        "assay_description": "MISSING — BindingDB affinity records carry no assay description",
        "assay_type": "MISSING", "bao_label": "MISSING",
        "primary_reference": ref or "MISSING",
        "variant_mutation": "MISSING",
        "a1_risk_wording": "none in the record — BindingDB stores no assay text",
        "screen_A1": "", "screen_A2": "", "screen_A3": "", "screen_A4": "",
        "site_wholly_disordered": "", "tier": "",
        "exclusion_reason": excl or "",
        "exclusion_evidence": evid,
    }


def walk_chembl(pull):
    """Yield (activity, target_meta) from an archived ChEMBL pull."""
    targets = {}
    for call in pull.get("calls", []):
        resp = call.get("response") or {}
        if not isinstance(resp, dict):
            continue
        if call.get("tool", "").endswith("target_search"):
            for t in (resp.get("targets") or []):
                acc = None
                for comp in (t.get("components") or t.get("target_components") or []):
                    acc = comp.get("accession") or comp.get("uniprot") or acc
                pdbe = sorted({x.get("xref_id") for comp in (t.get("components") or [])
                               for x in (comp.get("target_component_xrefs") or [])
                               if x.get("xref_src_db") == "PDBe" and x.get("xref_id")})
                targets[t.get("target_chembl_id")] = {
                    "pdbe_entries": pdbe,
                    "target_chembl_id": t.get("target_chembl_id"),
                    "target_type": t.get("target_type"),
                    "pref_name": t.get("pref_name"),
                    "uniprot_accession": acc,
                }
    for call in pull.get("calls", []):
        if not call.get("tool", "").endswith("get_bioactivity"):
            continue
        resp = call.get("response") or {}
        if not isinstance(resp, dict):
            continue
        acts = resp.get("activities") or resp.get("bioactivities") or resp.get("results") or []
        tid = (call.get("args") or {}).get("target_chembl_id")
        tmeta = targets.get(tid, {"target_chembl_id": tid})
        for a in acts:
            yield a, tmeta


def coverage(pulls):
    """Per call: what the database reported holding vs what the pull returned."""
    rows = []
    for fn, pull in pulls:
        if "_unparsable" in pull:
            continue
        for call in pull.get("calls", []):
            resp = call.get("response")
            if not isinstance(resp, dict) or not call.get("tool", "").endswith("get_bioactivity"):
                continue
            args = call.get("args") or {}
            total, got = resp.get("total"), resp.get("count")
            rows.append({
                "file": fn,
                "target_name_queried": pull.get("queried", "MISSING"),
                "db_target_id": args.get("target_chembl_id", "MISSING"),
                "activity_type_filter": args.get("activity_type", "(unfiltered)"),
                "database_reports_total": total if total is not None else "MISSING",
                "rows_returned": got if got is not None else "MISSING",
                "truncated": "yes" if (isinstance(total, int) and isinstance(got, int)
                                       and total > got) else "no",
            })
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    pulls, files = load_raw()
    rows, seen = [], set()
    unparsable = []
    for fn, pull in pulls:
        if "_unparsable" in pull:
            unparsable.append((fn, pull["_unparsable"]))
            continue
        db = (pull.get("database") or "").lower()
        if db.startswith("bindingdb"):
            # two archived shapes: the per-accession summary (counts only, no rows) and
            # the top-40 row file. The summary contributes to the denominator, not to rows.
            for a in pull.get("rows", []):
                acc = a.get("uniprot", "?")
                r = row_from_bindingdb({"m": a.get("bindingdb_monomerid"),
                                        "t": a.get("affinity_type"),
                                        "nM": a.get("value_nM"),
                                        "pmid": None if a.get("pmid") == "MISSING" else a.get("pmid"),
                                        "doi": None if a.get("doi") == "MISSING" else a.get("doi")},
                                       pull, acc)
                if r["row_id"] in seen:
                    continue
                seen.add(r["row_id"]); rows.append(r)
        else:
            for a, tmeta in walk_chembl(pull):
                r = row_from_chembl(a, pull, tmeta)
                if r["row_id"] in seen:
                    continue
                seen.add(r["row_id"]); rows.append(r)

    def nm(r):
        try:
            return float(r["value_nM"])
        except ValueError:
            return None

    affinity_rows = [r for r in rows if r["constant_kind"].lower() in AFFINITY_KINDS]
    sub = [r for r in affinity_rows if (nm(r) is not None and nm(r) <= THRESHOLD_NM)]
    counts = {
        "raw_files": len(files),
        "unparsable_files": len(unparsable),
        "constant_rows_total": len(rows),
        "rows_Kd_or_Ki": len(affinity_rows),
        "rows_Kd_or_Ki_at_or_below_1uM": len(sub),
        "by_database": dict(Counter(r["database"] for r in rows)),
        "by_exclusion_reason": dict(Counter(r["exclusion_reason"] or "(none)" for r in rows)),
        "by_exclusion_reason_sub_uM": dict(Counter(r["exclusion_reason"] or "(none)" for r in sub)),
        "rows_with_any_reference_field": sum(1 for r in rows if r["primary_reference"] != "MISSING"),
        # the distinction that matters for traceability: a DOI or a PMID can be read,
        # an internal document id cannot be resolved without a second service
        "rows_with_doi_or_pmid": sum(1 for r in rows if ("doi:" in r["primary_reference"]
                                                         or "pmid:" in r["primary_reference"])),
        "rows_with_only_internal_document_id": sum(
            1 for r in rows if r["primary_reference"].startswith("CHEMBL")
            and "doi:" not in r["primary_reference"] and "pmid:" not in r["primary_reference"]),
        "distinct_targets": len({(r["database"], r["db_target_id"]) for r in rows}),
    }

    # BindingDB denominator, from the archived per-accession summary
    bdb = {"accessions": 0, "affinity_records": 0, "sub_1uM_Kd_or_Ki": 0,
           "accessions_with_zero_records": 0}
    for fn, pull in pulls:
        if "_unparsable" in pull or not (pull.get("database", "").lower().startswith("bindingdb")):
            continue
        for a in pull.get("accessions", []):
            bdb["accessions"] += 1
            bdb["affinity_records"] += a.get("affinity_records_total", 0)
            bdb["sub_1uM_Kd_or_Ki"] += a.get("sub_1uM_Kd_or_Ki", 0)
            if a.get("affinity_records_total", 0) == 0:
                bdb["accessions_with_zero_records"] += 1
    if bdb["accessions"]:
        counts["bindingdb"] = bdb

    # RCSB structural-coverage arm: its own table, its own denominator. It supplies no
    # constant, so it never enters constants.csv.
    rcsb_rows = []
    for fn, pull in pulls:
        if "_unparsable" in pull or not (pull.get("database", "")).lower().startswith("rcsb"):
            continue
        for a in pull.get("accessions", []):
            rcsb_rows.append({
                "uniprot": a.get("uniprot", ""),
                "gene_name_returned_by_uniprot": a.get("gene_name_returned_by_uniprot", ""),
                "pdb_entries": a.get("pdb_entries", 0),
                "pdb_entries_with_nonpolymer_ligand": a.get("pdb_entries_with_nonpolymer_ligand", 0),
                "access_date": pull.get("access_date", ""),
                "query_string": pull.get("query_string_entries", ""),
            })
    if rcsb_rows:
        with open(os.path.join(OUT, "rcsb-structural-coverage.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rcsb_rows[0].keys()))
            w.writeheader()
            for r in rcsb_rows:
                w.writerow(r)
        counts["rcsb_structural_coverage"] = {
            "accessions": len(rcsb_rows),
            "pdb_entries_total": sum(r["pdb_entries"] for r in rcsb_rows),
            "entries_with_a_nonpolymer_component": sum(
                r["pdb_entries_with_nonpolymer_ligand"] for r in rcsb_rows),
            "accessions_with_no_pdb_entry": sum(1 for r in rcsb_rows if r["pdb_entries"] == 0),
            "accessions_with_no_entry_carrying_a_nonpolymer_component": sum(
                1 for r in rcsb_rows if r["pdb_entries_with_nonpolymer_ligand"] == 0),
            "note": ("a non-polymer component includes ions, buffer and cryoprotectant, so the "
                     "second figure is an upper bound on small-molecule complexes and says "
                     "nothing about whether the site is disordered"),
        }

    cov = coverage(pulls)
    counts["calls_truncated"] = sum(1 for c in cov if c["truncated"] == "yes")
    counts["activities_reported_by_database"] = sum(
        c["database_reports_total"] for c in cov
        if c["activity_type_filter"] == "(unfiltered)" and isinstance(c["database_reports_total"], int))
    with open(os.path.join(OUT, "coverage.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cov[0].keys()) if cov else ["file"])
        w.writeheader()
        for c in cov:
            w.writerow(c)

    cols = list(rows[0].keys()) if rows else []
    with open(os.path.join(OUT, "constants.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    with open(os.path.join(OUT, "constants-sub-1uM.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in sub:
            w.writerow(r)
    with open(os.path.join(OUT, "counts.json"), "w") as f:
        json.dump({"counts": counts,
                   "unparsable": unparsable,
                   "threshold_nM": THRESHOLD_NM,
                   "note": "screen_A1..A4, site_wholly_disordered and tier are left empty "
                           "by this code on purpose; they are judged on the primary source."},
                  f, indent=1)
    print(json.dumps(counts, indent=1))


if __name__ == "__main__":
    main()
