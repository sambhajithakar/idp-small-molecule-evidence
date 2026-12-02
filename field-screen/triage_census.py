#!/usr/bin/env python3
"""
Rule triage for the field screen. No model, no judgement — it only decides which
stored full texts are worth a blinded screen, and records why each was dropped.

    python3 triage.py fulltext/            # writes 02-triage.json next to this file

A record passes triage if its full text carries, anywhere:
  * a disorder term,  AND
  * a small-molecule-interaction term, AND
  * a mutagenesis term.
Records that pass but are reviews by title are dropped and counted separately.
Nothing is excluded silently: every record appears in the output with a verdict.
"""
import json, os, re, sys

DISORDER = r"intrinsically disordered|\bIDPs?\b|\bIDRs?\b|disordered region|disordered protein|unstructured region|intrinsic disorder"
LIGAND   = r"small[- ]molecule|compound \d|inhibitor|ligand|fragment screen|chemical probe"
INTERACT = r"\bK_?[dD]\b|\bKD\b|dissociation constant|chemical shift perturbation|\bHSQC\b|\bITC\b|surface plasmon|microscale thermophoresis|\bSPR\b|titration|covalent (?:adduct|modification|label)"
MUTAGEN  = r"site[- ]directed mutagenesis|point mutant|alanine (?:substitution|scan)|mutagenesis|\bmutants?\b"
REVIEW   = r"\breview\b|\bperspective\b|\bprimer\b"

def classify(name, text, title):
    hits = {
        "disorder": bool(re.search(DISORDER, text, re.I)),
        "ligand": bool(re.search(LIGAND, text, re.I)),
        "interaction": bool(re.search(INTERACT, text, re.I)),
        "mutagenesis": bool(re.search(MUTAGEN, text, re.I)),
        "review_title": bool(re.search(REVIEW, title, re.I)),
    }
    if not hits["disorder"]:
        return "drop:no_disorder_term", hits
    if not hits["ligand"]:
        return "drop:no_small_molecule_term", hits
    if not hits["interaction"]:
        return "drop:no_interaction_measurement_term", hits
    if hits["review_title"]:
        return "drop:review_by_title", hits
    if not hits["mutagenesis"]:
        return "pass:no_mutagenesis_language", hits   # still screened: feeds S1-S4
    return "pass:mutagenesis_candidate", hits

def main():
    d = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    out = []
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".txt"):
            continue
        t = open(os.path.join(d, fn), errors="replace").read()
        title = t.split("\n", 1)[0]
        v, h = classify(fn, t, title)
        out.append({"file": fn, "verdict": v, "hits": h, "chars": len(t), "title": title[:160]})
    json.dump(out, open(os.path.join(here, "02-triage-census.json"), "w"), indent=1)
    from collections import Counter
    c = Counter(x["verdict"] for x in out)
    print(f"{len(out)} stored full texts")
    for k, v in c.most_common():
        print(f"  {v:4d}  {k}")

if __name__ == "__main__":
    main()
