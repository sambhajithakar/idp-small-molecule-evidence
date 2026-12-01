#!/usr/bin/env python3
"""Permutation test, bootstrap interval and BH correction over per-label percentiles.

Input: a whitespace table, one row per descriptor — `<name> p1 p2 ... pn` — as
`data-rerun/percentiles-n18.txt` holds it. The percentiles themselves are computed
by `fetch_af_descriptors.js` in the browser, because the container cannot reach
alphafold.ebi.ac.uk; `percentile_test.py` is the reference implementation of the
same pooling and percentile step for anyone with network access.

Under the null a percentile is Uniform(0,1), so the statistic is the mean
percentile, tested two-sided against 20,000 draws of n uniforms, bracketed by a
10,000-resample bootstrap, and corrected across the 14 descriptors by
Benjamini-Hochberg. Seed 20261201, mulberry32, bit for bit the generator used by
the browser code and by audit.py.

Usage: stats_from_percentiles.py [table] [seed] [arm-label-indices...]
  The optional trailing indices (0-based, into the row's columns) restrict the
  test to one arm, which is how the one-label-per-protein and old/new arms are run.
"""
import math, os, sys, json

PERM, BOOT = 20000, 10000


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


def bh(pvals):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [0.0] * m
    prev = 1.0
    for rank, i in enumerate(reversed(order), start=1):
        k = m - rank + 1
        prev = min(prev, pvals[i] * m / k)
        q[i] = prev
    return q


def one(pcts, seed):
    n = len(pcts)
    obs = sum(pcts) / n
    rnd = mulberry32(seed)
    hits = 0
    for _ in range(PERM):
        m = sum(rnd() for _ in range(n)) / n
        if abs(m - 0.5) >= abs(obs - 0.5) - 1e-12:
            hits += 1
    p = (hits + 1) / (PERM + 1)
    rnd2 = mulberry32(seed)
    means = []
    for _ in range(BOOT):
        means.append(sum(pcts[int(rnd2() * n)] for _ in range(n)) / n)
    means.sort()
    return obs, p, means[int(0.025 * BOOT)], means[int(0.975 * BOOT) - 1]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "data-rerun", "percentiles-n18.txt")
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261201
    pick = [int(x) for x in sys.argv[3:]] or None
    rows = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        parts = line.split()
        vals = [float(v) for v in parts[1:]]
        if pick is not None:
            vals = [vals[i] for i in pick]
        rows.append((parts[0], vals))
    n = len(rows[0][1])
    print(f"{len(rows)} descriptors, n = {n} labels, seed {seed}")
    res, raw = [], []
    for name, vals in rows:
        obs, p, lo, hi = one(vals, seed)
        res.append({"descriptor": name, "mean_percentile": obs, "raw_p": p, "ci_lo": lo, "ci_hi": hi})
        raw.append(p)
    for r, q in zip(res, bh(raw)):
        r["q"] = q
    print("| descriptor | mean percentile | 95% CI | raw p | q (BH/14) |")
    print("|---|---|---|---|---|")
    for r in sorted(res, key=lambda r: r["q"]):
        print(f"| {r['descriptor']} | {r['mean_percentile']:.3f} | {r['ci_lo']:.3f} to {r['ci_hi']:.3f} "
              f"| {r['raw_p']:.4f} | {r['q']:.3f} |")
    out = {"n": n, "seed": seed, "permutation_draws": PERM, "bootstrap_resamples": BOOT,
           "arm": pick, "descriptors": res}
    print("\nbest q = %.3f (%s)" % min((r["q"], r["descriptor"]) for r in res))
    if len(sys.argv) > 3:
        return out
    json.dump(out, open(path.replace(".txt", "-stats.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
