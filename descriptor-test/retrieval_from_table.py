#!/usr/bin/env python3
"""Retrieval by the standard pLDDT disorder filter, from the descriptor table.

The table's last column is `coverage`: the fraction of a region's residues that
fall inside a maximal run of pLDDT < 50 of at least 30 residues, computed on the
same AlphaFold DB v6 model the descriptors come from. A region counts as retrieved
at coverage >= 0.5, which is the filter as it is used in practice.

Fisher's exact test is implemented here (two-sided, by summing table
probabilities at or below the observed one) so that the script has no dependencies.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
THRESH = 0.5


def fisher_two_sided(a, b, c, d):
    """2x2 table [[a,b],[c,d]]; returns the two-sided p-value."""
    n = a + b + c + d
    r1, r2 = a + b, c + d
    c1 = a + c

    def logp(x):
        return (math.lgamma(r1 + 1) + math.lgamma(r2 + 1) + math.lgamma(c1 + 1) +
                math.lgamma(n - c1 + 1) - math.lgamma(n + 1) - math.lgamma(x + 1) -
                math.lgamma(r1 - x + 1) - math.lgamma(c1 - x + 1) -
                math.lgamma(r2 - c1 + x + 1))

    lo, hi = max(0, c1 - r2), min(r1, c1)
    obs = logp(a)
    tot = 0.0
    for x in range(lo, hi + 1):
        if logp(x) <= obs + 1e-9:
            tot += math.exp(logp(x))
    return min(1.0, tot)


def main():
    table = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "data-rerun", "descriptors-n19.csv")
    rows = list(csv.DictReader(open(table, encoding="utf-8")))
    for r in rows:
        r["coverage"] = float(r["coverage"])
    labels = [r for r in rows if r["kind"] == "label"]
    ctrl = [r for r in rows if r["kind"] == "control"]
    lh = [r for r in labels if r["coverage"] >= THRESH]
    ch = [r for r in ctrl if r["coverage"] >= THRESH]
    print(f"labels {len(lh)}/{len(labels)} = {100*len(lh)/len(labels):.1f}%  "
          f"controls {len(ch)}/{len(ctrl)} = {100*len(ch)/len(ctrl):.1f}%")
    p = fisher_two_sided(len(lh), len(labels) - len(lh), len(ch), len(ctrl) - len(ch))
    print(f"Fisher exact, two-sided: p = {p:.3f}")
    print("retrieved labels: " + ", ".join(f"{r['id']} ({r['coverage']:.3f})" for r in lh))
    zero = [r["id"] for r in labels if r["coverage"] == 0.0]
    print(f"labels with exactly zero coverage: {len(zero)}/{len(labels)} — " + ", ".join(zero))


if __name__ == "__main__":
    main()
