#!/usr/bin/env python3
"""
Normalise a PubMed-connector result file into harvest/<name>.json.

The connector saves any large result to a file on disk; this reads that file
(or an inline-shaped JSON) and writes the five fields the pipeline needs, so no
record is ever retyped by hand.

    python3 ingest.py <result-file> <harvest-slug>
"""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

def pmid_of(a):
    ids = a.get("identifiers") or {}
    for k in ("pubmed", "pmid", "PMID"):
        if ids.get(k):
            return str(ids[k])
    m = re.search(r"\b(\d{7,8})\b", str(a.get("citation") or ""))
    return m.group(1) if m else ""

def year_of(a):
    for k in ("publication_date", "electronic_publication_date"):
        m = re.search(r"(19|20)\d{2}", str(a.get(k) or ""))
        if m:
            return m.group(0)
    return ""

def main(src, slug):
    blob = json.load(open(src))
    arts = blob.get("articles", blob if isinstance(blob, list) else [])
    out = [{
        "pmid": pmid_of(a),
        "doi": a.get("doi") or "",
        "title": a.get("title") or "",
        "journal": (a.get("journal") or {}).get("title") if isinstance(a.get("journal"), dict) else a.get("journal") or "",
        "year": year_of(a),
        "abstract": a.get("abstract") or "",
        "article_types": a.get("article_types") or [],
        "authors": a.get("authors") or [],
        "citation": a.get("citation") or "",
        "source": os.path.basename(src),
    } for a in arts]
    dst = os.path.join(HERE, "harvest", f"{slug}.json")
    json.dump(out, open(dst, "w"), indent=1)
    print(f"{len(out)} records -> harvest/{slug}.json")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
