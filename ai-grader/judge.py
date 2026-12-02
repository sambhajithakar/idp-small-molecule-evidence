#!/usr/bin/env python3
"""
Decomposed arm: a deterministic judge over the grader's per-criterion fields.

The single-pass grader emits both a holistic `tier` AND the criterion fields the
rubric turns on (residue_map, confirmation, ph_control, covalent,
reactivity_matched_control). This script ignores the holistic tier and derives
the tier from those fields by the rubric's own logic, so the two arms differ in
exactly one thing: who composes the criteria, the model or the rule.

That is the testable part of a "multi-agent / criterion-decomposed" design. If
the derived tier is no better than the model's own tier, decomposing the
judgement buys nothing on this task, and the comparison says so.

    python3 judge.py <grader-dir> -o <out-dir>
"""
import json, os, sys, argparse

def derive(p):
    t = str(p.get("tier", "")).strip().upper()
    if t.startswith("EXCL"):
        return "EXCLUDED", "eligibility (taken from the grader: tier only, no separate field)"
    rmap = p.get("residue_map")
    conf = str(p.get("confirmation", "none")).strip().lower()
    ph = str(p.get("ph_control", "")).strip().lower()
    cov = bool(p.get("covalent"))
    rmc = str(p.get("reactivity_matched_control", "")).strip().lower()
    if t == "C":
        return "C", "no direct binding reported (grader's tier C is the only field carrying this)"
    if not rmap:
        return "B", "no residue-level map"
    if conf not in ("mutagenesis-binding", "structure"):
        return "B", f"map not confirmed (confirmation={conf or 'none'})"
    if cov and rmc != "reported":
        return "B", "covalent with no reactivity-matched control"
    if conf == "structure":
        return "A", "map confirmed by a structure of the complex"
    if ph != "reported" and conf != "mutagenesis-binding":
        return "B", "NMR map, no pH control, confirmation not pH-independent"
    return "A", "map confirmed by mutagenesis with a binding readout"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("-o", required=True)
    a = ap.parse_args(); os.makedirs(a.o, exist_ok=True)
    for fn in sorted(os.listdir(a.src)):
        if not fn.endswith(".json"): continue
        p = json.load(open(os.path.join(a.src, fn)))
        t, why = derive(p)
        q = dict(p); q["tier"] = t; q["notes"] = f"[judge: {why}] model's own tier was {p.get('tier')}"
        json.dump(q, open(os.path.join(a.o, fn), "w"), indent=1)
        print(fn[:-5], p.get("tier"), "->", t, "|", why)

if __name__ == "__main__":
    main()
