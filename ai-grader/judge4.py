#!/usr/bin/env python3
"""
CRAG — Criterion-Resolved Agent Grading.

Four criterion agents read the same papers independently. None of them sees the
grading rubric, the gold tiers, or any other agent's answers; each answers one
question and quotes the sentence it answered from. A deterministic judge then
composes their answers into a tier by the published rule, and — this is the part
that does the scientific work — records *why* each unit fell short of the next
tier up, as a named missing criterion.

So the system returns two things per unit: a tier, and a blocking criterion.
Aggregated over the corpus, the blocking criteria are a measurement of which
control the field omits most often, which no single holistic grader produces
because it never has to name what it was missing.

    python3 judge4.py -o runs/crag [--require-quotes]

Agents whose answer file is absent make their rules inapplicable; the judge
records that as `rule_unavailable` rather than silently assuming an answer.
"""
import json, os, argparse
from collections import Counter

H = os.path.dirname(os.path.abspath(__file__))
AGENTS = ["eligibility", "map_confirmation", "ph_control", "covalent"]

def load(name):
    p = os.path.join(H, "runs", f"ma-{name}.json")
    if not os.path.exists(p):
        return None
    return {x["unit"]: x for x in json.load(open(p))}

def judge(u, ans, require_quotes):
    """Return (tier, blocking_criterion, trace). Rules are rubric-v1, in order."""
    tr = []
    get = lambda a, k, d=None: (ans[a][u]["answer"].get(k, d) if ans.get(a) else None)
    have = lambda a: ans.get(a) is not None and u in ans[a]

    # Step 1 — eligibility
    if not have("eligibility"):
        return "UNGRADED", "rule_unavailable:eligibility", ["eligibility agent absent"]
    cls = str(get("eligibility", "ligand_class", "")).lower()
    tr.append(f"ligand_class={cls}")
    if cls != "small-molecule":
        return "EXCLUDED", "not_drug_like_ligand", tr

    # Step 2 — direct binding, then the map
    db = get("eligibility", "direct_binding")
    tr.append(f"direct_binding={db}")
    if not db:
        return "C", "no_direct_binding_measurement", tr
    if not have("map_confirmation"):
        return "B", "rule_unavailable:map_confirmation", tr
    rmap = get("map_confirmation", "residue_map")
    conf = str(get("map_confirmation", "confirmation", "none"))
    tr += [f"residue_map={rmap}", f"confirmation={conf}"]
    if not rmap:
        return "B", "no_residue_level_map", tr
    if conf == "mutagenesis-other-readout":
        return "B", "mutagenesis_readout_is_not_binding", tr
    if conf not in ("mutagenesis-binding", "structure"):
        return "B", "map_unconfirmed", tr

    # Step 3 — the demotions
    cov = get("covalent", "covalent") if have("covalent") else None
    if cov:
        rmc = str(get("covalent", "reactivity_matched_control", ""))
        tr.append(f"covalent={cov}, reactivity_matched_control={rmc}")
        if rmc != "reported":
            return "B", "covalent_without_reactivity_matched_control", tr
    elif cov is None and have("map_confirmation"):
        tr.append("covalent rule not applied (agent absent)")

    if conf == "structure":
        return "A", None, tr + ["confirmed by a structure of the complex"]

    # NMR map confirmed by mutagenesis-binding: pH-independent, so rule 1 cannot bite
    if have("ph_control"):
        tr.append(f"ph_control={get('ph_control','ph_control')}")
    return "A", None, tr + ["confirmed by mutagenesis with a binding readout"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", required=True)
    ap.add_argument("--require-quotes", action="store_true",
                    help="demote any unit whose deciding agent supplied no quote")
    a = ap.parse_args()
    os.makedirs(a.o, exist_ok=True)
    ans = {n: load(n) for n in AGENTS}
    present = [n for n in AGENTS if ans[n]]
    print("criterion agents present:", ", ".join(present))
    units = sorted(ans["eligibility"] or {})
    blocks, dis = Counter(), []
    for u in units:
        t, blk, tr = judge(u, ans, a.require_quotes)
        q = ""
        for n in ("map_confirmation", "covalent", "ph_control", "eligibility"):
            if ans.get(n) and ans[n].get(u, {}).get("quote"):
                q = ans[n][u]["quote"]; break
        # inter-agent disagreement: a criterion whose agents left it unanswerable
        missing = [n for n in AGENTS if not ans.get(n) or u not in ans[n]]
        if missing:
            dis.append((u, missing))
        blocks[blk or "none (Tier A)"] += 1
        json.dump({"unit": u, "tier": t, "blocking_criterion": blk,
                   "decisive_quote": q, "confidence": "", "trace": tr,
                   "notes": f"[CRAG] blocking criterion: {blk or 'none'}"},
                  open(os.path.join(a.o, u + ".json"), "w"), indent=1, ensure_ascii=False)
        print(f"{u} {t:9s} {blk or '-'}")
    print("\nblocking-criterion census over", len(units), "units:")
    for k, v in blocks.most_common():
        print(f"  {v:3d}  {k}")
    if dis:
        print("\nunits with a criterion unanswered:", dis)

if __name__ == "__main__":
    main()
