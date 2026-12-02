#!/usr/bin/env python3
"""
Score evidence graders against the hand-graded Table 1 tiers.

    python3 score.py runs/<grader-dir> [more dirs...] [-o report.md]

A grader dir holds one <unit>.json per unit (rubric-v1.md schema). Two
baselines are always scored alongside: MAJORITY (always the commonest gold
tier) and RULES (keyword rules, baseline_rules.py). For every LLM output the
decisive_quote is checked verbatim against the corpus, so a fabricated quote is
counted, not trusted.
"""
import json, os, sys, re, math, argparse
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
TIERS = ["A", "B", "C", "EXCLUDED"]

def load_gold():
    g = json.load(open(os.path.join(HERE, "gold.json")))
    return {x["unit"]: x for x in g}

def load_units():
    return {u["unit"]: u for u in json.load(open(os.path.join(HERE, "units-blind.json")))}

def norm_ws(s):
    s = s.replace(" ", " ").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()

def quote_found(q, papers):
    if not q or not q.strip():
        return False
    nq = norm_ws(q).strip(' ."“”')
    for p in papers:
        t = norm_ws(open(os.path.join(HERE, "corpus", p)).read())
        if nq in t:
            return True
        # allow an ellipsis-joined quote if every fragment is present
        frags = [f.strip() for f in re.split(r"\.\.\.|…", nq) if len(f.strip()) > 15]
        if frags and all(f in t for f in frags):
            return True
    return False

def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0, c - h), min(1, c + h))

def kappa(pairs):
    n = len(pairs)
    if n == 0: return float("nan")
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[t] * cb[t] for t in set(ca) | set(cb)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")

def score(name, pred, gold, units, check_quotes):
    rows, pairs, qok, qn = [], [], 0, 0
    for u, g in sorted(gold.items()):
        p = pred.get(u)
        t = (p or {}).get("tier", "MISSING")
        t = str(t).strip().upper()
        if t.startswith("EXCL"): t = "EXCLUDED"
        pairs.append((g["gold_tier"], t))
        q = None
        if check_quotes and p:
            qn += 1; q = quote_found(p.get("decisive_quote", ""), units[u]["papers"]); qok += q
        rows.append((u, g["gold_tier"], t, q, (p or {}).get("confidence", ""), (p or {}).get("notes", "")))
    n = len(pairs); k = sum(a == b for a, b in pairs)
    lo, hi = wilson(k, n)
    per = {}
    for t in TIERS:
        tp = sum(a == t and b == t for a, b in pairs); fn = sum(a == t and b != t for a, b in pairs)
        fp = sum(a != t and b == t for a, b in pairs)
        per[t] = dict(n=tp + fn, recall=(tp / (tp + fn)) if tp + fn else None,
                      precision=(tp / (tp + fp)) if tp + fp else None)
    # the decision the tiers exist for: is the pair label-grade at residue level (A) or not
    a_pairs = [(a == "A", b == "A") for a, b in pairs]
    over = sum(1 for a, b in pairs if TIERS.index(b) < TIERS.index(a) if b in TIERS and a in TIERS and a != "EXCLUDED" and b != "EXCLUDED")
    under = sum(1 for a, b in pairs if b in TIERS and a in TIERS and a != "EXCLUDED" and b != "EXCLUDED" and TIERS.index(b) > TIERS.index(a))
    return dict(name=name, n=n, correct=k, acc=k / n, ci=(lo, hi), kappa=kappa(pairs), per=per,
                rows=rows, quotes=(qok, qn), overgrade=over, undergrade=under,
                confusion=Counter(pairs))

def render(results):
    o = ["# Evidence-grader benchmark — scores", "",
         "Gold = Table 1 tier of the manuscript (hand-graded, author-confirmed). "
         "Units = Table 1 rows whose every source paper is open in PubMed Central.", ""]
    o.append("| Grader | n | Exact agreement | 95% CI (Wilson) | Cohen's κ | Over-graded | Under-graded | Verbatim quotes |")
    o.append("|---|---|---|---|---|---|---|---|")
    for r in results:
        q = f"{r['quotes'][0]}/{r['quotes'][1]}" if r["quotes"][1] else "—"
        o.append(f"| {r['name']} | {r['n']} | {r['correct']}/{r['n']} ({r['acc']:.0%}) | {r['ci'][0]:.0%}–{r['ci'][1]:.0%} | {r['kappa']:.2f} | {r['overgrade']} | {r['undergrade']} | {q} |")
    o += ["", "Over-graded = a higher tier than gold (A above B above C); the costly error, because it puts a weak pair into the labels.", ""]
    o.append("## Per-tier recall and precision"); o.append("")
    o.append("| Grader | " + " | ".join(f"{t} recall | {t} precision" for t in TIERS) + " |")
    o.append("|---|" + "---|" * (2 * len(TIERS)))
    f = lambda v: "—" if v is None else f"{v:.0%}"
    for r in results:
        o.append(f"| {r['name']} | " + " | ".join(f"{f(r['per'][t]['recall'])} (n={r['per'][t]['n']}) | {f(r['per'][t]['precision'])}" for t in TIERS) + " |")
    o.append("")
    o.append("## Per unit"); o.append("")
    hdr = "| Unit | Gold | " + " | ".join(r["name"] for r in results) + " |"
    o.append(hdr); o.append("|---|---|" + "---|" * len(results))
    units = [row[0] for row in results[0]["rows"]]
    for i, u in enumerate(units):
        cells = []
        for r in results:
            _, g, t, q, c, _n = r["rows"][i]
            mark = "" if t == g else " ✗"
            qq = "" if q is None else ("" if q else " (quote not found)")
            cells.append(f"{t}{mark}{qq}")
        o.append(f"| {u} | {results[0]['rows'][i][1]} | " + " | ".join(cells) + " |")
    return "\n".join(o) + "\n"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dirs", nargs="*"); ap.add_argument("-o")
    a = ap.parse_args()
    gold, units = load_gold(), load_units()
    res = []
    maj = Counter(g["gold_tier"] for g in gold.values()).most_common(1)[0][0]
    res.append(score(f"MAJORITY (always {maj})", {u: {"tier": maj} for u in gold}, gold, units, False))
    import baseline_rules
    res.append(score("RULES (keywords)", baseline_rules.run(units), gold, units, False))
    for d in a.dirs:
        pred = {}
        for fn in os.listdir(d):
            if fn.endswith(".json"):
                try: x = json.load(open(os.path.join(d, fn)))
                except Exception as e: print("unreadable", fn, e); continue
                pred[x.get("unit", fn[:-5])] = x
        res.append(score(os.path.basename(os.path.normpath(d)), pred, gold, units, True))
    md = render(res)
    if a.o: open(a.o, "w").write(md)
    print(md)

if __name__ == "__main__":
    sys.path.insert(0, HERE); main()
