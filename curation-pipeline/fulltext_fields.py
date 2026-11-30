#!/usr/bin/env python3
"""
Pull the grading-relevant sentences out of a full-text result file.

The §2.1 decision needs: which residues, what measurement, which controls, what
number. This finds every sentence carrying one of those signals and prints it
under the signal that matched, so the judged read works from located sentences
instead of the whole paper. It decides nothing.

    python3 fulltext_fields.py <fulltext-result-file> [pmcid-substring]
"""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
RULES = json.load(open(os.path.join(HERE, "config", "extract_rules.json")))

GROUPS = {
    "residue_level": RULES["residue_level"]["patterns"],
    "mutagenesis": RULES["mutagenesis"]["patterns"],
    "direct_binding": RULES["direct_binding"]["patterns"],
    "affinity": RULES["affinity"]["patterns"] + [RULES["affinity"]["value_regex"]],
}
for k, v in RULES["controls"].items():
    GROUPS["control:" + k] = v

def sentences(text):
    text = re.sub(r"\s+", " ", text)
    return re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(])", text)

def body(a):
    out = [a.get("title") or "", a.get("abstract") or ""]
    for key in ("full_text", "body", "text", "sections", "content"):
        v = a.get(key)
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, list):
            for s in v:
                out.append(s if isinstance(s, str) else json.dumps(s))
        elif isinstance(v, dict):
            out.append(json.dumps(v))
    return " ".join(out)

def main(src, want=None):
    blob = json.load(open(src))
    arts = blob.get("articles", blob if isinstance(blob, list) else [])
    for a in arts:
        ident = json.dumps(a.get("identifiers") or a.get("pmcid") or "")
        if want and want not in ident and want not in json.dumps(a)[:400]:
            continue
        txt = body(a)
        print("=" * 100)
        print((a.get("title") or "")[:160], "|", ident[:60], "|", len(txt), "chars")
        for g, pats in GROUPS.items():
            hits, seen = [], set()
            for s in sentences(txt):
                if len(s) > 600:
                    s = s[:600]
                for p in pats:
                    if re.search(p, s, re.I):
                        if s not in seen:
                            seen.add(s); hits.append(s)
                        break
            if hits:
                print(f"\n--- {g} ({len(hits)}) ---")
                for h in hits[:14]:
                    print("  *", h)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
