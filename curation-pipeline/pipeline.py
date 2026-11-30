#!/usr/bin/env python3
"""
Curation pipeline for the IDP small-molecule evidence base.

What it does (automated):
  1. loads every harvest/*.json record dropped in by the PubMed / Europe PMC
     connector (this container cannot reach those APIs itself),
  2. deduplicates against config/existing_pairs.json and against out/decisions.json
     (anything already judged in an earlier run),
  3. extracts the fields that §2.1 grading needs -- residue-level evidence words,
     mutagenesis, direct-binding assay, affinity values with units, and each of the
     six controls -- with the matched substring kept beside every hit,
  4. routes each record into a review bucket and writes out/review-queue.md.

What it does NOT do: assign a tier. A script cannot read an assay's controls, so
every record leaves here with tier=null and the extracted fields shown, for a
judged decision recorded in out/decisions.json.

Usage:
    python3 pipeline.py                 # rebuild the queue
    python3 pipeline.py --stats-only
"""
import json, re, sys, os, hashlib
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = os.path.join(HERE, "config")
HARVEST = os.path.join(HERE, "harvest")
OUT = os.path.join(HERE, "out")

def load(p):
    with open(p) as f:
        return json.load(f)

RULES = load(os.path.join(CFG, "extract_rules.json"))
EXISTING = load(os.path.join(CFG, "existing_pairs.json"))

def norm_doi(d):
    return (d or "").strip().lower().replace("https://doi.org/", "")

def existing_keys():
    pmids, dois, pairkeys = set(), set(), set()
    for p in EXISTING["pairs"]:
        for k in ("pmid", "doi"):
            v = p.get(k)
            if v:
                (pmids if k == "pmid" else dois).add(norm_doi(str(v)))
        pairkeys.add((p.get("uniprot") or p["target"]).lower() + "|" + p["ligand"].lower())
    return pmids, dois, pairkeys

def load_harvest():
    recs, files = [], sorted(f for f in os.listdir(HARVEST) if f.endswith(".json"))
    for fn in files:
        blob = load(os.path.join(HARVEST, fn))
        items = blob if isinstance(blob, list) else blob.get("records", [])
        for r in items:
            r["_harvest_file"] = fn
            recs.append(r)
    return recs, files

def find(patterns, text):
    hits = []
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            hits.append(m.group(0))
    return hits

def affinities(text):
    out = []
    for m in re.finditer(RULES["affinity"]["value_regex"], text, re.I):
        out.append(f"{m.group(1)} {m.group(2)} {m.group(3)}")
    return out

def targets(text):
    found = []
    for up, aliases in RULES["target_aliases"].items():
        for a in aliases:
            if re.search(a, text, re.I):
                found.append(up)
                break
    return found

def extract(rec):
    text = " ".join(str(rec.get(k) or "") for k in ("title", "abstract"))
    e = {
        "residue_level": find(RULES["residue_level"]["patterns"], text),
        "mutagenesis": find(RULES["mutagenesis"]["patterns"], text),
        "direct_binding": find(RULES["direct_binding"]["patterns"], text),
        "affinity_words": find(RULES["affinity"]["patterns"], text),
        "affinity_values": affinities(text),
        "controls": {k: find(v, text) for k, v in RULES["controls"].items()},
        "disqualifiers": {k: find(v, text) for k, v in RULES["disqualifiers"]["patterns"].items()},
        "targets_matched": targets(text),
    }
    return e

def bucket(e, rec):
    """Route to a review bucket. Never assigns a tier."""
    dq = {k: v for k, v in e["disqualifiers"].items() if v}
    has_direct = bool(e["direct_binding"]) or bool(e["affinity_values"])
    has_residue = bool(e["residue_level"])
    has_mut = bool(e["mutagenesis"])
    if not e["targets_matched"] and not has_direct and not has_residue:
        return "off_topic", "no known IDP target alias and no binding measurement in the abstract"
    if "review_article" in dq and not has_direct:
        return "handsearch_source", "reads as a review: use it as a reference-list hand-search source, not as a pair"
    if "computational_only" in dq and not has_direct and not has_residue:
        return "off_topic", "computational only, no experimental binding readout in the abstract"
    if "peptide_or_biologic" in dq and not has_direct:
        return "off_topic", "ligand reads as a peptide/biologic, outside §2.2's drug-like small-molecule criterion"
    if has_residue and (has_mut or "crystal structure" in " ".join(e["residue_level"]).lower()):
        return "grade_queue_high", "residue-level evidence plus mutagenesis or a structure: the Tier A questions must be asked of the full text"
    if has_direct or has_residue:
        return "grade_queue", "a direct binding or residue-level readout is claimed; full text needed for the controls"
    return "screen_again", "on-topic target but no readout visible in the abstract"

def main():
    os.makedirs(OUT, exist_ok=True)
    pmids, dois, pairkeys = existing_keys()
    decisions_path = os.path.join(OUT, "decisions.json")
    decisions = load(decisions_path) if os.path.exists(decisions_path) else {"judged": []}
    judged = {str(d.get("pmid")) for d in decisions["judged"]}

    recs, files = load_harvest()
    seen, cands, dropped = set(), [], []
    for r in recs:
        pid = str(r.get("pmid") or "")
        doi = norm_doi(r.get("doi"))
        key = pid or doi or hashlib.sha1((r.get("title") or "").encode()).hexdigest()[:12]
        if key in seen:
            dropped.append((key, "duplicate within harvest"))
            continue
        seen.add(key)
        if pid and pid in pmids or doi and doi in dois:
            dropped.append((key, "already a reference of a graded pair"))
            continue
        if pid and pid in judged:
            dropped.append((key, "already judged in out/decisions.json"))
            continue
        e = extract(r)
        b, why = bucket(e, r)
        cands.append({
            "pmid": pid, "doi": doi, "title": r.get("title"), "journal": r.get("journal"),
            "year": r.get("year"), "harvest_file": r.get("_harvest_file"),
            "bucket": b, "routing_reason": why, "extracted": e,
            "tier": None, "tier_assigned_by": None, "full_text_read": False,
        })

    order = ["grade_queue_high", "grade_queue", "screen_again", "handsearch_source", "off_topic"]
    cands.sort(key=lambda c: (order.index(c["bucket"]), -(int(c["year"] or 0))))
    with open(os.path.join(OUT, "candidates.json"), "w") as f:
        json.dump({"generated": str(date.today()), "harvest_files": files,
                   "n_records": len(recs), "n_candidates": len(cands),
                   "n_dropped": len(dropped), "candidates": cands}, f, indent=1)

    counts = {b: sum(1 for c in cands if c["bucket"] == b) for b in order}
    L = [f"# Review queue — generated {date.today()}", "",
         f"Harvest files: {len(files)}; records in: {len(recs)}; after dedupe: {len(cands)}; dropped: {len(dropped)}.",
         "", "No tier is assigned by this script. Each entry below shows the fields the",
         "§2.1 grading rule needs, with the matched wording, and whether a full-text read",
         "is still required.", "", "| bucket | n |", "|---|---|"]
    L += [f"| {b} | {counts[b]} |" for b in order]
    for b in order:
        rows = [c for c in cands if c["bucket"] == b]
        if not rows:
            continue
        L += ["", f"## {b} ({len(rows)})", "", f"*{rows[0]['routing_reason']}*"]
        for c in rows:
            e = c["extracted"]
            ctrl = ", ".join(f"{k}: {v[0]}" for k, v in e["controls"].items() if v) or "none visible"
            L += ["", f"### {c['title']}",
                  f"- {c['journal']} {c['year']}; PMID {c['pmid'] or '-'}; doi {c['doi'] or '-'}",
                  f"- targets matched: {', '.join(e['targets_matched']) or 'none'}",
                  f"- residue-level: {', '.join(e['residue_level']) or 'none'}",
                  f"- mutagenesis: {', '.join(e['mutagenesis'][:4]) or 'none'}",
                  f"- direct binding: {', '.join(e['direct_binding']) or 'none'}",
                  f"- affinity: {', '.join(e['affinity_values']) or (', '.join(e['affinity_words']) or 'none')}",
                  f"- controls visible: {ctrl}",
                  f"- disqualifier words: {', '.join(k for k, v in e['disqualifiers'].items() if v) or 'none'}",
                  f"- **decision: pending (full-text read required)**"]
    with open(os.path.join(OUT, "review-queue.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(json.dumps({"records": len(recs), "candidates": len(cands), "dropped": len(dropped), **counts}, indent=1))

if __name__ == "__main__":
    main()
