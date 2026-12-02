#!/usr/bin/env python3
"""
Compute ESM-2 mean-pooled embeddings for every region in regions.csv.

    python3 embed.py --model esm2_t12_35M_UR50D -o embeddings-35M.csv

Runs where ESM weights are reachable. Writes one row per region:
    kind,name,acc,start,end,tier,seen,aromatic_frac,region_len,e0..eN
and prints a manifest line (model, checksum, torch version, timings) that must
travel with the numbers. No analysis here; scoring is score.py, written first.
"""
import argparse, csv, hashlib, json, os, sys, time

def read_fasta(p):
    seq, acc = {}, None
    for line in open(p):
        line = line.strip()
        if line.startswith(">"):
            h = line[1:].split()[0]
            acc = h.split("|")[-1] if "|" in h else h
            seq[acc] = ""
        elif acc:
            seq[acc] += line
    return seq

def window(s, start, end, cap=1022):
    """1022 residues centred on the region. 1-based inclusive in, 0-based out.
    Returns (subsequence, i, j, truncated): s[start-1:end] == sub[i:j] unless the
    region itself exceeds the cap, in which case only its first cap residues are
    kept and truncated is True."""
    i, j = start - 1, end          # python slice of the region
    if len(s) <= cap:
        return s, i, j, False
    if j - i > cap:                # the region alone is longer than the model takes
        return s[i:i + cap], 0, cap, True
    half = (cap - (j - i)) // 2
    lo = max(0, i - half)
    hi = min(len(s), lo + cap)
    lo = max(0, hi - cap)
    return s[lo:hi], i - lo, j - lo, False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="esm2_t12_35M_UR50D")
    ap.add_argument("--regions", default="regions.csv")
    ap.add_argument("--fasta", default="sequences.fasta")
    ap.add_argument("-o", "--out", required=True)
    a = ap.parse_args()

    import torch, esm
    t0 = time.time()
    model, alphabet = getattr(esm.pretrained, a.model)()
    model.eval()
    bc = alphabet.get_batch_converter()
    nlayers = model.num_layers
    load_s = time.time() - t0

    seqs = read_fasta(a.fasta)
    rows = list(csv.DictReader(open(a.regions)))
    out, t1 = [], time.time()
    for n, r in enumerate(rows, 1):
        s = seqs[r["acc"]]
        st, en = int(r["start"]), int(r["end"])
        sub, i, j, trunc = window(s, st, en)
        _, _, toks = bc([(r["name"] or r["acc"], sub)])
        with torch.no_grad():
            rep = model(toks, repr_layers=[nlayers])["representations"][nlayers]
        # token 0 is <cls>, so residue k of sub is token k+1
        v = rep[0, 1 + i: 1 + j].mean(0).tolist()
        reg = s[st - 1:en]
        out.append(dict(r,
                        aromatic_frac=sum(c in "FWY" for c in reg) / max(1, len(reg)),
                        region_len=len(reg),
                        truncated=int(trunc),
                        emb=v))
        if n % 50 == 0:
            print(f"  {n}/{len(rows)} regions", file=sys.stderr, flush=True)
    embed_s = time.time() - t1

    d = len(out[0]["emb"])
    cols = ["kind", "name", "acc", "start", "end", "tier", "seen",
            "aromatic_frac", "region_len", "truncated"] + [f"e{k}" for k in range(d)]
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in out:
            w.writerow([r[c] for c in cols[:10]] + [f"{x:.6g}" for x in r["emb"]])

    h = hashlib.sha256(open(a.out, "rb").read()).hexdigest()[:16]
    man = dict(model=a.model, dim=d, layers=nlayers, regions=len(out),
               torch=torch.__version__, load_s=round(load_s, 1),
               embed_s=round(embed_s, 1), out=a.out, sha256_16=h)
    print("MANIFEST " + json.dumps(man))
    open(a.out + ".manifest.json", "w").write(json.dumps(man, indent=1))

if __name__ == "__main__":
    main()
