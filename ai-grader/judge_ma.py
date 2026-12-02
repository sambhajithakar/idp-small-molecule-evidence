#!/usr/bin/env python3
"""
Two-agent arm: a deterministic judge over the answers of INDEPENDENT criterion
agents (eligibility, map_confirmation), each of which saw the papers but not
the rubric and not the other agent's answers.

The pH-control and covalent criterion agents were not run, so rules 1 and 2 of
rubric-v1 §Step 3 cannot be applied here. Units that need them are therefore
graded without them, and the script says which those are, because the
alternative — borrowing those fields from the single-pass grader — would
destroy the independence the arm exists to test.

    python3 judge_ma.py -o runs/ma-2agent
"""
import json, os, argparse
H = os.path.dirname(os.path.abspath(__file__))
L = lambda n: {x["unit"]: x for x in json.load(open(os.path.join(H, "runs", n)))}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("-o", required=True)
    a = ap.parse_args(); os.makedirs(a.o, exist_ok=True)
    el, mc = L("ma-eligibility.json"), L("ma-map_confirmation.json")
    for u in sorted(el):
        e, m = el[u]["answer"], mc[u]["answer"]
        cls = str(e.get("ligand_class", "")).lower()
        if cls != "small-molecule":
            t, why = "EXCLUDED", f"ligand_class={cls}"
        elif not e.get("direct_binding"):
            t, why = "C", "no direct binding measurement"
        elif not m.get("residue_map"):
            t, why = "B", "no residue-level map"
        elif str(m.get("confirmation")) in ("mutagenesis-binding", "structure"):
            t, why = "A", f"map confirmed: {m['confirmation']} (covalent and pH rules NOT applied — those agents were not run)"
        else:
            t, why = "B", f"map not confirmed ({m.get('confirmation')})"
        json.dump({"unit": u, "tier": t, "decisive_quote": mc[u].get("quote") or el[u].get("quote", ""),
                   "confidence": "", "notes": f"[two-agent judge: {why}]"},
                  open(os.path.join(a.o, u + ".json"), "w"), indent=1)
        print(u, t, "|", why)

if __name__ == "__main__":
    main()
