#!/usr/bin/env python3
"""
Build Elsevier-numbered reference entries from the PubMed records already on
disk. Every field comes from a record; a field a record does not carry is
emitted as a bold [to verify: ...] marker, never filled in.

    python3 make_refs.py 82 42045150 19432426 ...
"""
import json, os, sys, glob
TR = os.path.expanduser("~/.claude/projects/-home-user/69f10951-5412-5f55-b993-9ea32d8549a8/tool-results")

def load_all():
    recs = {}
    for f in glob.glob(os.path.join(TR, "mcp-PubMed-get_*.txt")):
        try:
            blob = json.load(open(f))
        except Exception:
            continue
        for a in blob.get("articles", []):
            pid = (a.get("identifiers") or {}).get("pmid")
            if pid:
                old = recs.get(str(pid))
                # prefer the richer record: one that carries authors and a journal object
                score = lambda r: (bool(r.get("authors")), isinstance(r.get("journal"), dict))
                if old is None or score(a) > score(old):
                    recs[str(pid)] = a
    return recs

def initials(au):
    fore = (au.get("fore_name") or "").strip()
    if fore:
        return "".join(p[0] + "." for p in fore.replace("-", " ").split() if p)
    return (au.get("initials") or "") and "".join(c + "." for c in au["initials"])

def fmt(n, a):
    aus = a.get("authors") or []
    names = [f"{initials(x)} {x.get('last_name','')}".strip() for x in aus]
    if len(names) > 25:
        names = names[:25] + ["et al."]
    authors = ", ".join(names) if names else "**[to verify: authors]**"
    title = (a.get("title") or "").rstrip(". ")
    j = a.get("journal") or {}
    jab = j.get("iso_abbreviation") or j.get("title") or "**[to verify: journal]**"
    cit = a.get("citation") or {}
    vol = cit.get("volume") or "**[to verify: volume]**"
    pages = cit.get("pages") or cit.get("elocation_id") or "**[to verify: pages]**"
    year = ""
    for k in ("publication_date", "electronic_publication_date"):
        v = str(a.get(k) or "")
        import re as _re
        m = _re.search(r"(19|20)\d{2}", v)
        if m:
            year = m.group(0); break
    doi = (a.get("identifiers") or {}).get("doi") or a.get("doi")
    doi = f" https://doi.org/{doi}" if doi else " **[to verify: doi]**"
    return f"[{n}] {authors}, {title}, {jab} {vol} ({year or '**[to verify: year]**'}) {pages}.{doi}"

if __name__ == "__main__":
    start = int(sys.argv[1]); recs = load_all()
    for i, pid in enumerate(sys.argv[2:]):
        a = recs.get(pid)
        print(fmt(start + i, a) if a else f"[{start+i}] **[to verify: whole entry — PMID {pid} not in any record file]**")
