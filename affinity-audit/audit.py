#!/usr/bin/env python3
"""Affinity admissibility audit. Rubric in 00-prespecified-rubric.md; flags in 01-flags.csv.
No external statistics package: Spearman, permutation test and bootstrap are implemented here.
Seeded 20261201 (mulberry32, the same generator the descriptor test uses)."""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CRIT = ["A1_direct", "A2_site_confirmed", "A3_above_floor", "A4_benign", "A5_reversible"]

def mulberry32(seed):
    s = seed & 0xFFFFFFFF
    def rnd():
        nonlocal s
        s = (s + 0x6D2B79F5) & 0xFFFFFFFF
        t = s
        t = (t ^ (t >> 15)) * (t | 1) & 0xFFFFFFFF
        t ^= (t + ((t ^ (t >> 7)) * (t | 61) & 0xFFFFFFFF)) & 0xFFFFFFFF
        t &= 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296.0
    return rnd

def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r

def pearson(x, y):
    n = len(x)
    mx = sum(x) / n; my = sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx and dy else float("nan")

def spearman(x, y):
    return pearson(ranks(x), ranks(y))

def perm_p(x, y, draws, rnd):
    obs = spearman(x, y)
    hits = 0
    yy = list(y)
    for _ in range(draws):
        for i in range(len(yy) - 1, 0, -1):
            j = int(rnd() * (i + 1))
            yy[i], yy[j] = yy[j], yy[i]
        if abs(spearman(x, yy)) >= abs(obs) - 1e-12:
            hits += 1
    return obs, (hits + 1) / (draws + 1)

def boot_ci(x, y, draws, rnd):
    n = len(x); out = []
    for _ in range(draws):
        idx = [int(rnd() * n) for _ in range(n)]
        xs = [x[i] for i in idx]; ys = [y[i] for i in idx]
        if len(set(ys)) > 1 and len(set(xs)) > 1:
            out.append(spearman(xs, ys))
    out.sort()
    lo = out[int(0.025 * len(out))]; hi = out[int(0.975 * len(out)) - 1]
    return lo, hi

# ---- confound check, added 1 Dec 2026 before any text was written from the result ----
# Assay class could explain both the score and the achievable constant. The stratified
# permutation shuffles the score vector only WITHIN assay class, so class is held fixed.
def stratified(rows, key="score_strict", draws=20000, seed=20261201):
    import collections
    rnd = mulberry32(seed)
    x = [r["logkd"] for r in rows]
    y = [r[key] for r in rows]
    obs = spearman(x, y)
    groups = collections.defaultdict(list)
    for i, r in enumerate(rows):
        groups[r["assay_class"]].append(i)
    hits = 0
    for _ in range(draws):
        yy = list(y)
        for idxs in groups.values():
            vals = [yy[i] for i in idxs]
            for i in range(len(vals) - 1, 0, -1):
                j = int(rnd() * (i + 1))
                vals[i], vals[j] = vals[j], vals[i]
            for i, v in zip(idxs, vals):
                yy[i] = v
        if abs(spearman(x, yy)) >= abs(obs) - 1e-12:
            hits += 1
    return obs, (hits + 1) / (draws + 1), {k: len(v) for k, v in sorted(groups.items())}

def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "01-flags.csv"), encoding="utf-8")))
    for r in rows:
        strict = sum(1 for c in CRIT if r[c] == "1")
        known = [c for c in CRIT if r[c] in ("0", "1")]
        r["score_strict"] = strict
        r["n_known"] = len(known)
        r["score_lenient"] = strict / len(known) if known else float("nan")
        r["logkd"] = math.log10(float(r["kd_molar"]))
    print("# Affinity admissibility audit — result\n")
    print(f"Constants audited: **{len(rows)}**. Criteria: {', '.join(CRIT)}.\n")
    for c in CRIT:
        n1 = sum(1 for r in rows if r[c] == "1"); n0 = sum(1 for r in rows if r[c] == "0")
        nu = sum(1 for r in rows if r[c] == "u"); na = sum(1 for r in rows if r[c] == "na")
        note = "  <- uninformative: constant across the set" if n1 == len(rows) else ""
        print(f"- {c}: pass {n1}, fail {n0}, unknown {nu}, not applicable {na}{note}")
    print()
    x = [r["logkd"] for r in rows]
    for name, key in (("strict (unknown and n/a count as not passed)", "score_strict"),
                      ("lenient (score as a fraction of the criteria that could be judged)", "score_lenient")):
        y = [r[key] for r in rows]
        rho, p = perm_p(x, y, 20000, mulberry32(20261201))
        lo, hi = boot_ci(x, y, 10000, mulberry32(20261201))
        print(f"**{name}**  Spearman rho = {rho:+.3f}, permutation p = {p:.4f} "
              f"(20,000 draws, two-sided), bootstrap 95% CI {lo:+.3f} to {hi:+.3f}")
    print()
    print("## The record sorted by score\n")
    print("| score | n | weakest Kd | strongest Kd | strongest constant in the band |")
    print("|---|---|---|---|---|")
    for s in range(5, -1, -1):
        band = [r for r in rows if r["score_strict"] == s]
        if not band: continue
        best = min(band, key=lambda r: float(r["kd_molar"]))
        worst = max(band, key=lambda r: float(r["kd_molar"]))
        print(f"| {s}/5 | {len(band)} | {worst['kd_text']} | {best['kd_text']} | {best['ligand']} on {best['target']} |")
    print()
    sub = [r for r in rows if float(r["kd_molar"]) <= 1e-6]
    print(f"Constants at or below 1 µM: **{len(sub)}**; the highest score any of them reaches is "
          f"**{max(r['score_strict'] for r in sub)}/5**.")
    full = [r for r in rows if r["score_strict"] == 5]
    if full:
        b = min(full, key=lambda r: float(r["kd_molar"]))
        print(f"Constants passing all five: **{len(full)}**; the strongest is **{b['kd_text']}** "
              f"({b['ligand']}, {b['target']}).")
    four = [r for r in rows if r["score_strict"] >= 4]
    b4 = min(four, key=lambda r: float(r["kd_molar"]))
    print(f"Constants scoring 4 or 5: **{len(four)}**; the strongest is **{b4['kd_text']}** "
          f"({b4['ligand']}, {b4['target']}).")
    unk_rows = [r for r in rows if r["A3_above_floor"] == "u"]
    # One unknown (t3-35, DMR) is unknown for a different reason: the concentration series
    # lives in Supporting Information we could not obtain. Reported separately rather than
    # folded into the protein-concentration count, which would misstate why it is unknown.
    si_only = [r for r in unk_rows if "Supporting Information" in r.get("basis", "")]
    print(f"\nConstants whose assay resolution floor cannot be checked: **{len(unk_rows)} of {len(rows)}** "
          f"\u2014 {len(unk_rows) - len(si_only)} because the protein concentration is not reported, and "
          f"{len(si_only)} because the concentration series is in Supporting Information we could not obtain.")
    # ---- confound check, printed here from 1 Dec 2026 so that this report regenerates in full.
    # Until then the stratified numbers were computed with stratified() by hand and pasted in,
    # which meant 02-results.md could not be reproduced from audit.py alone.
    print("\n## The confound check, and what it does to the headline\n")
    print("Assay class could explain both the score and the achievable constant: an NMR titration")
    print("cannot report a nanomolar constant and an MST experiment is rarely run at millimolar")
    print("ligand. So the score vector was permuted **within assay class**, 20,000 draws, same seed,")
    print("holding class fixed.\n")
    print("| Test | rho | p |")
    print("|---|---|---|")
    strat = {}
    for label, key in (("strict", "score_strict"), ("lenient", "score_lenient")):
        y = [r[key] for r in rows]
        rho_u, p_u = perm_p(x, y, 20000, mulberry32(20261201))
        rho_s, p_s, sizes = stratified(rows, key)
        strat[label] = (rho_u, p_u, rho_s, p_s, sizes)
        print(f"| unstratified, {label} score | {rho_u:+.3f} | {p_u:.4f} |")
    for label in ("strict", "lenient"):
        rho_u, p_u, rho_s, p_s, sizes = strat[label]
        print(f"| stratified within assay class, {label} score | {rho_s:+.3f} | {p_s:.4f} |")
    print()
    print("| Assay class | n | rho within class (strict score) |")
    print("|---|---|---|")
    sizes = strat["strict"][4]
    for cls, n in sorted(sizes.items(), key=lambda kv: -kv[1]):
        band = [r for r in rows if r["assay_class"] == cls]
        ys = [r["score_strict"] for r in band]
        if len(band) < 2 or len(set(ys)) < 2:
            print(f"| {cls} | {n} | score constant, no rho |")
        else:
            print(f"| {cls} | {n} | {spearman([r['logkd'] for r in band], ys):+.3f} |")
    print()
    with open(os.path.join(HERE, "02-scored.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["row_id", "target", "ligand", "kd_text", "kd_molar", "assay_class"] + CRIT +
                   ["score_strict", "n_known", "score_lenient"])
        for r in sorted(rows, key=lambda r: float(r["kd_molar"])):
            w.writerow([r["row_id"], r["target"], r["ligand"], r["kd_text"], r["kd_molar"], r["assay_class"]] +
                       [r[c] for c in CRIT] + [r["score_strict"], r["n_known"], f"{r['score_lenient']:.3f}"])

if __name__ == "__main__":
    main()
