#!/usr/bin/env python3
"""Descriptor-discrimination test for evidence-graded ligandable IDRs.

Input : af-dataset.json.gz  (per-residue AlphaFold DB v6 pLDDT + sequence for
        the 10 target proteins of Table 1 and a seeded random background sample
        of reviewed human proteins; acquired from the public AlphaFold DB API
        and UniProtKB REST, see 00-prespecified-plan.md)
Output: results JSON + a Markdown table, written next to this script.

Everything below follows 00-prespecified-plan.md. No literature-derived
constants are used: residue classes are declared explicitly here.
"""
import gzip, json, math, os, random, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261130

# ---- positive regions (ranges sourced in 00-prespecified-plan.md) -----------
POSITIVES = [
    # name, accession, start, end, tier, mechanism class
    ("MDM2 N-terminal lid",      "Q00987",  12,  25, "A", "pocket-like"),
    ("p27Kip1 (p27-D2)",         "P46527",  58, 105, "A", "pocket-like/oligomer"),
    ("AR Tau-5",                 "P10275", 330, 448, "B", "oligomer-stabilising"),
    ("alpha-synuclein",          "P37840",   1, 140, "B", "remodelling"),
    ("c-Myc C203/D205",          "P01106", 193, 213, "A", "covalent capture"),
    ("p53 TAD1",                 "P04637",   1,  44, "B", "unresolved"),
    ("NUPR1",                    "O60356",   1,  82, "B", "unresolved"),
    ("Amyloid-beta 42",          "P05067", 672, 713, "B", "remodelling"),
    ("Tau",                      "P10636",   1, 758, "B", "unresolved"),
    ("TREX1 alpha7-alpha8 loop", "Q91XB0", 167, 178, "A", "pocket-like"),
]

CHARGED_POS = set("KR")
CHARGED_NEG = set("DE")
AROMATIC    = set("FWY")
HYDROPHOBIC = set("AVLIMFWC")
POLAR       = set("STNQ")

IDR_PLDDT   = 50.0   # a residue is "disordered" below this
FOLDED_PLDDT= 70.0   # a residue is "confidently folded" at or above this
MIN_IDR_LEN = 30

# ---- descriptors ------------------------------------------------------------
def shannon(seq):
    n = len(seq)
    if n == 0: return 0.0
    c = Counter(seq)
    return -sum((v/n) * math.log(v/n, 2) for v in c.values())

def max_hydro_window(seq, w=12):
    if len(seq) < w:
        return sum(1 for a in seq if a in HYDROPHOBIC) / max(1, len(seq))
    best = 0.0
    run = sum(1 for a in seq[:w] if a in HYDROPHOBIC)
    best = run
    for i in range(w, len(seq)):
        run += (1 if seq[i] in HYDROPHOBIC else 0) - (1 if seq[i-w] in HYDROPHOBIC else 0)
        best = max(best, run)
    return best / w

def mean_hydro_run(seq):
    runs, cur = [], 0
    for a in seq:
        if a in HYDROPHOBIC: cur += 1
        else:
            if cur: runs.append(cur)
            cur = 0
    if cur: runs.append(cur)
    return sum(runs)/len(runs) if runs else 0.0

def dist_to_folded(plddt_full, s, e):
    """Sequence distance (residues) from window [s,e) to nearest residue with
    pLDDT >= FOLDED_PLDDT. 0 if the window itself contains one."""
    if any(p >= FOLDED_PLDDT for p in plddt_full[s:e]):
        return 0
    best = None
    for i, p in enumerate(plddt_full):
        if p >= FOLDED_PLDDT:
            d = (s - i) if i < s else (i - (e - 1))
            if best is None or d < best:
                best = d
    return best if best is not None else len(plddt_full)

def descriptors(seq, plddt_full, s, e):
    """s, e are 0-based half-open indices into the full-length arrays."""
    w = seq[s:e]
    p = plddt_full[s:e]
    n = len(w)
    d = {}
    d["mean_plddt"]      = sum(p)/n
    d["min_plddt"]       = min(p)
    d["frac_plddt_lt50"] = sum(1 for x in p if x < IDR_PLDDT)/n
    d["dist_to_folded"]  = dist_to_folded(plddt_full, s, e)
    d["ncpr"]            = (sum(1 for a in w if a in CHARGED_POS) - sum(1 for a in w if a in CHARGED_NEG))/n
    d["fcr"]             = sum(1 for a in w if a in CHARGED_POS | CHARGED_NEG)/n
    d["frac_aromatic"]   = sum(1 for a in w if a in AROMATIC)/n
    d["frac_hydrophobic"]= sum(1 for a in w if a in HYDROPHOBIC)/n
    d["frac_pro"]        = w.count("P")/n
    d["frac_gly"]        = w.count("G")/n
    d["frac_polar"]      = sum(1 for a in w if a in POLAR)/n
    d["entropy"]         = shannon(w)
    d["max_hydro_w12"]   = max_hydro_window(w)
    d["mean_hydro_run"]  = mean_hydro_run(w)
    return d

DESCRIPTORS = ["mean_plddt","min_plddt","frac_plddt_lt50","dist_to_folded","ncpr",
               "fcr","frac_aromatic","frac_hydrophobic","frac_pro","frac_gly",
               "frac_polar","entropy","max_hydro_w12","mean_hydro_run"]

# ---- background windows -----------------------------------------------------
def idr_segments(plddt):
    segs, s = [], None
    for i, p in enumerate(plddt):
        if p < IDR_PLDDT:
            if s is None: s = i
        else:
            if s is not None and i - s >= MIN_IDR_LEN: segs.append((s, i))
            s = None
    if s is not None and len(plddt) - s >= MIN_IDR_LEN: segs.append((s, len(plddt)))
    return segs

def windows_for_length(prot, L, inside_idr):
    """Non-overlapping windows of length L; either inside IDR segments or across
    the whole chain."""
    out = []
    spans = idr_segments(prot["pl"]) if inside_idr else [(0, prot["n"])]
    for (a, b) in spans:
        i = a
        while i + L <= b:
            out.append((i, i + L))
            i += L
    return out

# ---- statistics -------------------------------------------------------------
def mannwhitney_auc(pos, neg):
    """AUC = P(pos > neg) + 0.5 P(tie); returns (auc, U)."""
    allv = sorted([(v, 0) for v in pos] + [(v, 1) for v in neg])
    # rank with ties
    ranks = [0.0]*len(allv)
    i = 0
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j+1][0] == allv[i][0]: j += 1
        r = (i + j)/2.0 + 1
        for k in range(i, j+1): ranks[k] = r
        i = j + 1
    rsum = sum(ranks[k] for k in range(len(allv)) if allv[k][1] == 0)
    n1, n2 = len(pos), len(neg)
    U = rsum - n1*(n1+1)/2.0
    return U/(n1*n2), U

def bootstrap_auc_ci(pos, neg, rng, B=10000):
    aucs = []
    for _ in range(B):
        bs = [pos[rng.randrange(len(pos))] for _ in range(len(pos))]
        aucs.append(mannwhitney_auc(bs, neg)[0])
    aucs.sort()
    return aucs[int(0.025*B)], aucs[int(0.975*B)]

def cluster_permutation_p(pos, by_protein, rng, P=10000):
    """Null: the 10 positive values are 10 draws from the pooled background,
    drawn protein-wise to respect clustering. Two-sided on |AUC-0.5|."""
    neg_all = [v for vals in by_protein.values() for v in vals]
    obs = abs(mannwhitney_auc(pos, neg_all)[0] - 0.5)
    prots = list(by_protein.keys())
    hits = 0
    for _ in range(P):
        fake = []
        while len(fake) < len(pos):
            vals = by_protein[prots[rng.randrange(len(prots))]]
            fake.append(vals[rng.randrange(len(vals))])
        if abs(mannwhitney_auc(fake, neg_all)[0] - 0.5) >= obs - 1e-12:
            hits += 1
    return (hits + 1)/(P + 1)

def boot_ci_mean(vals, rng, B=10000):
    ms = []
    for _ in range(B):
        bs = [vals[rng.randrange(len(vals))] for _ in range(len(vals))]
        ms.append(sum(bs)/len(bs))
    ms.sort()
    return [ms[int(0.025*B)], ms[int(0.975*B)]]

def bh(pvals):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [0.0]*m
    prev = 1.0
    for rank, i in enumerate(reversed(order), start=1):
        k = m - rank + 1
        prev = min(prev, pvals[i]*m/k)
        q[i] = prev
    return q

# ---- main -------------------------------------------------------------------
def main():
    with gzip.open(os.path.join(HERE, "af-dataset.json.gz"), "rt") as fh:
        data = json.load(fh)
    tg = {d["acc"]: d for d in data["targets"]}
    bg = [d for d in data["background"] if d["n"] > 0]
    print(f"targets {len(tg)}  background proteins {len(bg)}  "
          f"background residues {sum(d['n'] for d in bg)}")

    # positives
    pos_rows = []
    for name, acc, start, end in [(p[0], p[1], p[2], p[3]) for p in POSITIVES]:
        prot = tg[acc]
        assert prot["n"] >= end, (acc, prot["n"], end)
        d = descriptors(prot["seq"], prot["pl"], start-1, end)
        d.update(name=name, acc=acc, start=start, end=end, length=end-start+1)
        pos_rows.append(d)
    meta = {p[0]: (p[4], p[5]) for p in POSITIVES}
    for r in pos_rows:
        r["tier"], r["mechanism"] = meta[r["name"]]

    rng = random.Random(SEED)
    results = {"positives": pos_rows, "comparisons": {}}

    for label, inside in (("disorder_matched", True), ("whole_chain", False)):
        per_desc = {k: {"pos": [], "by_protein": {}} for k in DESCRIPTORS}
        # background windows are length-matched per positive region
        lengths = sorted({r["length"] for r in pos_rows})
        bgwin = {}
        for L in lengths:
            rows = {}
            for prot in bg:
                ws = windows_for_length(prot, L, inside)
                if not ws: continue
                vals = [descriptors(prot["seq"], prot["pl"], s, e) for (s, e) in ws]
                rows[prot["acc"]] = vals
            bgwin[L] = rows
        comp = {}
        for k in DESCRIPTORS:
            # pool across positives: each positive compared to its own
            # length-matched background, ranks pooled via per-positive AUC
            per_pos = []
            for r in pos_rows:
                rows = bgwin[r["length"]]
                neg = [v[k] for vals in rows.values() for v in vals]
                if not neg:
                    per_pos.append(None); continue
                pct = sum(1 for v in neg if v < r[k])/len(neg)
                per_pos.append({"name": r["name"], "value": r[k],
                                "n_bg_windows": len(neg), "n_bg_proteins": len(rows),
                                "percentile": pct})
            # group test on the common length-matched pool: use the shortest
            # length pool that every positive can be compared against is not
            # possible, so the group test uses per-positive percentiles:
            # H0 -> percentiles ~ Uniform(0,1).  One-sample two-sided test on
            # the mean percentile by permutation.
            pcts = [p["percentile"] for p in per_pos if p]
            obs = abs(sum(pcts)/len(pcts) - 0.5)
            P = 20000
            hits = 0
            for _ in range(P):
                fake = [rng.random() for _ in pcts]
                if abs(sum(fake)/len(fake) - 0.5) >= obs - 1e-12: hits += 1
            p_unif = (hits + 1)/(P + 1)
            # AUC against the pooled, length-matched background of the same
            # positive, averaged (equals mean percentile by construction)
            comp[k] = {"per_positive": per_pos,
                       "mean_percentile": sum(pcts)/len(pcts),
                       "auc_equivalent": sum(pcts)/len(pcts),
                       "p_permutation": p_unif,
                       "ci95_mean_percentile": boot_ci_mean(pcts, rng),
                       "n_pos": len(pcts)}
        qs = bh([comp[k]["p_permutation"] for k in DESCRIPTORS])
        for k, q in zip(DESCRIPTORS, qs): comp[k]["q_bh"] = q
        results["comparisons"][label] = comp
        # background inventory
        results.setdefault("background_inventory", {})[label] = {
            str(L): {"n_proteins": len(bgwin[L]),
                     "n_windows": sum(len(v) for v in bgwin[L].values())}
            for L in lengths}

    with open(os.path.join(HERE, "results.json"), "w") as fh:
        json.dump(results, fh, indent=1)
    print("wrote results.json")

if __name__ == "__main__":
    main()
