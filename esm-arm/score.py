#!/usr/bin/env python3
"""
Scoring for the protein language model arm, exactly as §4 of 00-protocol-frozen.md
specifies. Written and self-tested BEFORE any embedding existed.

    python3 score.py embeddings-35M.csv -o 02-results-35M.md

No tuning, no subgroup that is not in §4. numpy only.
"""
import argparse, csv, json, math, os, sys
import numpy as np

RNG = np.random.default_rng(20261202)       # fixed before any result


def load(path):
    rows = list(csv.DictReader(open(path)))
    ecols = [c for c in rows[0] if c.startswith("e") and c[1:].isdigit()]
    ecols.sort(key=lambda c: int(c[1:]))
    X = np.array([[float(r[c]) for c in ecols] for r in rows])
    y = np.array([1 if r["kind"] == "label" else 0 for r in rows])
    g = np.array([r["acc"] for r in rows])
    arom = np.array([float(r["aromatic_frac"]) for r in rows])
    ln = np.array([float(r["region_len"]) for r in rows])
    seen = np.array([r.get("seen", "") for r in rows])
    return rows, X, y, g, arom, ln, seen, len(ecols)


def auroc(y, s):
    """Mann-Whitney AUROC with ties at 0.5."""
    pos, neg = s[y == 1], s[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    r = np.argsort(np.argsort(np.concatenate([pos, neg]), kind="stable"), kind="stable")
    # rank-based with tie correction
    allv = np.concatenate([pos, neg])
    order = np.argsort(allv, kind="stable")
    ranks = np.empty(len(allv), float)
    i = 0
    sv = allv[order]
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1
        i = j + 1
    R = ranks[:len(pos)].sum()
    return (R - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def lopo_meandiff(X, y, g, diag=None):
    """Out-of-fold score: project the held-out region onto the training-fold
    difference of class means.

    Standardisation is GLOBAL and unsupervised, deliberately. An earlier version
    standardised inside each fold and pooled the scores, and on this region set
    that produced a number that did not reproduce: see `03-correction.md`. No
    protein here carries both a label and a control, so every held-out fold is
    single-class, and pooling scores that were centred and scaled against 205
    different fold statistics compares incomparable things. What the fold
    structure does buy, and all it buys, is that a region's own label never
    contributes to the direction it is scored on.

    `diag`, if a dict is passed, receives a direction-stability diagnostic:
    the mean pairwise cosine between the per-fold directions, and the number of
    folds whose direction points opposite the pooled one. A near-zero mean
    difference makes the direction's sign unstable and the pooled AUROC
    meaningless, which is exactly the failure this diagnostic exists to catch."""
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd < 1e-9, 1.0, sd)
    Z = (X - mu) / sd
    out = np.full(len(y), np.nan)
    dirs = []
    for acc in np.unique(g):
        te = g == acc
        tr = ~te
        if y[tr].sum() == 0 or (1 - y[tr]).sum() == 0:
            out[te] = 0.0
            continue
        w = Z[tr][y[tr] == 1].mean(0) - Z[tr][y[tr] == 0].mean(0)
        nw = np.linalg.norm(w)
        if nw <= 1e-12:
            out[te] = 0.0
            continue
        w = w / nw
        dirs.append(w)
        out[te] = Z[te] @ w
    if diag is not None and dirs:
        D = np.array(dirs)
        ref = D.mean(0)
        ref = ref / max(1e-12, np.linalg.norm(ref))
        cos = D @ ref
        diag["mean_cos_to_pooled"] = float(cos.mean())
        diag["folds_opposed"] = int((cos < 0).sum())
        diag["folds"] = len(dirs)
    return out


def lopo_centroid(X, y, g):
    """Out-of-fold score: cosine to the training label centroid minus cosine to
    the training control centroid. Fold unit is the protein."""
    Xn = X / np.maximum(1e-12, np.linalg.norm(X, axis=1, keepdims=True))
    out = np.full(len(y), np.nan)
    for acc in np.unique(g):
        te = g == acc
        tr = ~te
        if y[tr].sum() == 0 or (1 - y[tr]).sum() == 0:
            out[te] = 0.0
            continue
        cp = Xn[tr][y[tr] == 1].mean(0)
        cn = Xn[tr][y[tr] == 0].mean(0)
        cp /= max(1e-12, np.linalg.norm(cp))
        cn /= max(1e-12, np.linalg.norm(cn))
        out[te] = Xn[te] @ cp - Xn[te] @ cn
    return out


def lopo_logistic(X, y, g, C=1.0, iters=50):
    """L2 logistic regression, Newton. Standardisation is global and
    unsupervised, for the reason given in lopo_meandiff."""
    out = np.full(len(y), np.nan)
    lam = 1.0 / C
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd < 1e-9, 1.0, sd)
    for acc in np.unique(g):
        te = g == acc
        tr = ~te
        A = np.c_[(X[tr] - mu) / sd, np.ones(tr.sum())]
        B = np.c_[(X[te] - mu) / sd, np.ones(te.sum())]
        w = np.zeros(A.shape[1])
        P = np.eye(A.shape[1]) * lam
        P[-1, -1] = 0.0                      # intercept unpenalised
        for _ in range(iters):
            p = 1 / (1 + np.exp(-np.clip(A @ w, -30, 30)))
            W = np.maximum(p * (1 - p), 1e-6)
            H = A.T @ (A * W[:, None]) + P
            gr = A.T @ (p - y[tr]) + P @ w
            try:
                step = np.linalg.solve(H, gr)
            except np.linalg.LinAlgError:
                break
            w -= step
            if np.max(np.abs(step)) < 1e-7:
                break
        out[te] = B @ w
    return out


def boot_ci(y, s, g, n=2000):
    accs = np.unique(g)
    vals = []
    for _ in range(n):
        pick = RNG.choice(accs, len(accs), replace=True)
        idx = np.concatenate([np.where(g == a)[0] for a in pick])
        a = auroc(y[idx], s[idx])
        if not math.isnan(a):
            vals.append(a)
    if not vals:
        return (float("nan"), float("nan"))
    return tuple(np.percentile(vals, [2.5, 97.5]))


def perm_p(X, y, g, obs, scorer, n=2000):
    """Permute the labels and refit the whole LOPO procedure."""
    ge = 0
    for _ in range(n):
        yp = RNG.permutation(y)
        a = auroc(yp, scorer(X, yp, g))
        if not math.isnan(a) and a >= obs:
            ge += 1
    return (ge + 1) / (n + 1)


def plain_arm(name, v, y, g, nboot, nperm):
    """A single feature, scored as itself: no fit, no folds, nothing to pool.
    This is the number another party can reproduce from the archived files, and
    for a one-parameter arm there is nothing a fitted direction adds."""
    a = auroc(y, v)
    lo, hi = boot_ci(y, v, g, nboot)
    obs, ge = abs(a - 0.5), 0
    for _ in range(nperm):
        if abs(auroc(RNG.permutation(y), v) - 0.5) >= obs:
            ge += 1
    return dict(arm=name, auroc=a, lo=lo, hi=hi, p=(ge + 1) / (nperm + 1),
                scores=v, diag=None)


def arm(name, X, y, g, scorer, nperm, nboot):
    diag = {}
    s = scorer(X, y, g, diag) if scorer is lopo_meandiff else scorer(X, y, g)
    a = auroc(y, s)
    lo, hi = boot_ci(y, s, g, nboot)
    p = perm_p(X, y, g, a, scorer, nperm) if nperm else None
    return dict(arm=name, auroc=a, lo=lo, hi=hi, p=p, scores=s, diag=diag or None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("emb")
    ap.add_argument("-o", "--out")
    ap.add_argument("--nperm", type=int, default=2000)
    ap.add_argument("--nboot", type=int, default=2000)
    a = ap.parse_args()

    rows, X, y, g, arom, ln, seen, d = load(a.emb)
    res = []
    res.append(arm(f"ESM-2 embedding, {d}-d (primary, mean-difference projection)",
                   X, y, g, lopo_meandiff, a.nperm, a.nboot))
    res.append(plain_arm("aromatic fraction, 1 parameter (plain AUROC)",
                         arom, y, g, a.nboot, a.nperm))
    res.append(plain_arm("region length, 1 parameter — the known confound (plain AUROC)",
                         ln, y, g, a.nboot, a.nperm))
    res.append(arm(f"ESM-2 embedding, {d}-d, centroid cosine (secondary)",
                   X, y, g, lopo_centroid, a.nperm, a.nboot))
    res.append(arm(f"ESM-2 embedding, {d}-d, L2 logistic (secondary)", X, y, g,
                   lopo_logistic, 0, a.nboot))

    emb, aro, lng = res[0], res[1], res[2]
    # separation, not raw AUROC: an arm at 0.17 separates as strongly as one at
    # 0.83, in the opposite direction, and the guard must see that.
    sep = lambda r: abs(r["auroc"] - 0.5)
    guard = sep(lng) >= sep(emb) - 0.05

    # unseen subset: labels DIRseq did not validate on, against all controls
    uns = (y == 0) | (seen == "0")
    sub = []
    for r in res:
        sub.append((r["arm"], auroc(y[uns], r["scores"][uns]), int((y[uns] == 1).sum())))

    o = [f"# Protein language model arm — results ({os.path.basename(a.emb)})", "",
         "Protocol `00-protocol-frozen.md`, frozen before any embedding was computed. "
         "Analysis as its §4 specifies; no unlisted subgroup, no tuning.", "",
         f"- regions: **{len(y)}** ({int(y.sum())} graded labels, {int((1-y).sum())} controls) "
         f"from {len(np.unique(g))} proteins",
         f"- embedding dimension: **{d}**",
         f"- folds: leave-one-protein-out, {len(np.unique(g))} folds",
         "", "## Primary outcome and comparators, identical folds", "",
         "| arm | AUROC | 95% CI (bootstrap over proteins) | permutation p |", "|---|---|---|---|"]
    for r in res:
        pp = "—" if r["p"] is None else (f"{r['p']:.4f}" if r["p"] > 1e-4 else "<1e-4")
        o.append(f"| {r['arm']} | {r['auroc']:.3f} | {r['lo']:.3f}–{r['hi']:.3f} | {pp} |")
    d = res[0].get("diag")
    if d:
        o += ["", f"Direction stability of the primary arm: mean cosine of the "
                  f"{d['folds']} per-fold directions to the pooled direction "
                  f"**{d['mean_cos_to_pooled']:.3f}**, folds pointing opposite "
                  f"**{d['folds_opposed']}**. A low cosine or a non-trivial number of "
                  f"opposed folds means the direction is unstable and the pooled "
                  f"AUROC above must not be read as a separation; that is the failure "
                  f"recorded in `03-correction.md`."]
    o += ["", "## The pre-specified comparison", "",
          f"- embedding minus aromatic baseline: **{emb['auroc'] - aro['auroc']:+.3f}** AUROC",
          f"- §5 expectation was that the embedding would **not** beat the one-parameter "
          f"aromatic baseline and would fall below 0.70. Embedding = {emb['auroc']:.3f}, "
          f"aromatic = {aro['auroc']:.3f}: the expectation is "
          f"**{'held' if (emb['auroc'] <= aro['auroc'] and emb['auroc'] < 0.70) else 'REFUTED — read §4 of the protocol and the guard below before writing this up'}**.",
          "",
          "## Confound guard (pre-specified in §4)", "",
          f"Region length alone reaches AUROC {lng['auroc']:.3f}, a separation of "
          f"{sep(lng):.3f} from chance, against the embedding's {sep(emb):.3f}. "
          + ("**The length arm separates at least as strongly as the embedding "
             "(within 0.05), so the embedding result is reported as confounded by "
             "region length: nothing here may be read as the embedding knowing "
             "anything beyond how long the region is.**" if guard else
             "The embedding separates by more than 0.05 beyond the length arm, so "
             "the guard does not fire."),
          "", "## DIRseq-unseen labels only", "",
          f"Positives restricted to the {sub[0][2]} graded labels flagged `seen=0`, all controls kept:", "",
          "| arm | AUROC |", "|---|---|"]
    for nm, v, _ in sub:
        o.append(f"| {nm} | {v:.3f} |")
    o += ["", "## Limits", "",
          "As §6 of the protocol, unchanged: ESM-2 has seen every one of these",
          "sequences in UniRef pretraining (not the labels, which are ours); mean",
          "pooling discards position, so this bounds pooled embeddings and not",
          "ESM-2 as such; and 20 positives make every interval here wide.", ""]
    md = "\n".join(o)
    if a.out:
        open(a.out, "w").write(md)
    print(md)
    json.dump([{k: (v.tolist() if hasattr(v, "tolist") else v)
                for k, v in r.items() if k != "scores"} for r in res],
              open((a.out or "results") + ".json", "w"), indent=1)


if __name__ == "__main__":
    main()
