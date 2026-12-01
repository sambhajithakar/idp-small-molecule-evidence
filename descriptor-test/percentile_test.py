#!/usr/bin/env python3
"""Percentile test for the evidence-graded labels against the DisProt control arm.

This is the reference implementation of the test reported in Section 3.6 and
Supporting Information Sections S11, S14 and S16. It consumes a descriptor table
(one row per region, 14 descriptor columns) computed from AlphaFold DB v6 models;
`fetch_af_descriptors.js` is the archived browser code that produced that table,
because the container this project runs in cannot reach alphafold.ebi.ac.uk.

Method, as declared in 00-prespecified-plan.md and amended in 07-rerun-n13-log.md:

  * For each label, the comparison pool is every control region whose length is
    within +/-50% of the label's length. Control regions on a labelled protein are
    removed from the arm before this script runs, so no same-protein control can
    enter a pool.
  * A label is dropped from the test if its pool holds fewer than 10 regions.
  * Its percentile within that pool is (below + 0.5 * tied) / pool size.
  * Under the null a percentile is Uniform(0,1), so the test statistic is the mean
    percentile across labels, with a 20,000-draw two-sided permutation test against
    draws from Uniform(0,1) and a 10,000-resample bootstrap interval.
  * Benjamini-Hochberg across the 14 descriptors.

Seeded with mulberry32, bit for bit the generator the browser code uses.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DESCS = ["mean_plddt", "min_plddt", "frac_plddt_lt50", "dist_to_folded", "ncpr",
         "fcr", "frac_aromatic", "frac_hydrophobic", "frac_pro", "frac_gly",
         "frac_polar", "entropy", "max_hydro_w12", "mean_hydro_run"]
PERM = 20000
BOOT = 10000
MIN_POOL = 10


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


def percentile(value, pool):
    below = sum(1 for v in pool if v < value)
    tied = sum(1 for v in pool if v == value)
    return (below + 0.5 * tied) / len(pool)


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


def run(labels, controls, seed):
    """labels, controls: list of dicts with 'length' and the 14 descriptor keys."""
    pools = {}
    used, dropped = [], []
    for lab in labels:
        L = lab["length"]
        pool = [c for c in controls if 0.5 * L <= c["length"] <= 1.5 * L]
        if len(pool) < MIN_POOL:
            dropped.append((lab["label"], len(pool)))
            continue
        pools[lab["label"]] = pool
        used.append(lab)

    out = {"labels_in_test": len(used), "dropped": dropped, "seed": seed,
           "permutation_draws": PERM, "bootstrap_resamples": BOOT,
           "pool_sizes": {k: len(v) for k, v in pools.items()}, "descriptors": []}
    raw_p = []
    for k in DESCS:
        pcts = [percentile(lab[k], [c[k] for c in pools[lab["label"]]]) for lab in used]
        obs = sum(pcts) / len(pcts)
        rnd = mulberry32(seed)
        hits = 0
        for _ in range(PERM):
            m = sum(rnd() for _ in range(len(pcts))) / len(pcts)
            if abs(m - 0.5) >= abs(obs - 0.5) - 1e-12:
                hits += 1
        p = (hits + 1) / (PERM + 1)
        rnd2 = mulberry32(seed)
        means = []
        for _ in range(BOOT):
            bs = [pcts[int(rnd2() * len(pcts))] for _ in range(len(pcts))]
            means.append(sum(bs) / len(bs))
        means.sort()
        lo, hi = means[int(0.025 * BOOT)], means[int(0.975 * BOOT) - 1]
        raw_p.append(p)
        out["descriptors"].append({"descriptor": k, "mean_percentile": obs, "raw_p": p,
                                   "ci_lo": lo, "ci_hi": hi,
                                   "percentiles": [round(v, 4) for v in pcts]})
    for row, q in zip(out["descriptors"], bh(raw_p)):
        row["q"] = q
    return out


def load(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    for r in rows:
        r["length"] = int(r["length"])
        for k in DESCS:
            r[k] = float(r[k])
    return rows


def main():
    table = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "data-rerun", "descriptors-n19.csv")
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261201
    rows = load(table)
    labels = [r for r in rows if r["kind"] == "label"]
    controls = [r for r in rows if r["kind"] == "control"]
    print(f"labels {len(labels)}  controls {len(controls)}  seed {seed}")
    res = run(labels, controls, seed)
    res["n_labels_supplied"] = len(labels)
    res["n_controls"] = len(controls)
    print(f"in test: {res['labels_in_test']}  dropped: {res['dropped']}")
    print("| descriptor | mean percentile | 95% CI | raw p | q (BH/14) |")
    print("|---|---|---|---|---|")
    for r in sorted(res["descriptors"], key=lambda r: r["q"]):
        print(f"| {r['descriptor']} | {r['mean_percentile']:.3f} | "
              f"{r['ci_lo']:.3f} to {r['ci_hi']:.3f} | {r['raw_p']:.4f} | {r['q']:.3f} |")
    json.dump(res, open(table.replace(".csv", "-results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
