#!/usr/bin/env python3
"""Data acquisition for the descriptor-discrimination test.

Reference implementation of the fetch that produced af-dataset.json.gz.
It needs outbound access to alphafold.ebi.ac.uk, rest.uniprot.org and
disprot.org. In the cloud container those three hosts are blocked by the
environment's network policy (CONNECT tunnel 403, checked 30 Nov 2026), so the
dataset used in the report was produced by the identical routine run in the
Claude desktop built-in browser on the author's machine; the JavaScript that
ran there is archived as fetch_af.js in this folder. Anyone with ordinary
network access can regenerate the dataset with this script.

Sampling is reproducible: mulberry32 with seed 20261130, the same PRNG as the
browser run, so the 420-protein background sample and the 200-protein DisProt
sample are identical.
"""
import gzip, json, urllib.request, base64

SEED = 20261130
AF_API = "https://alphafold.ebi.ac.uk/api/prediction/%s"
UNIPROT_LIST = ("https://rest.uniprot.org/uniprotkb/stream?query="
                "organism_id%3A9606+AND+reviewed%3Atrue&format=list")
DISPROT = ("https://disprot.org/api/search?release=current&show_ambiguous=false"
           "&show_obsolete=false&ncbi_taxon_id=9606&page_size=600&format=json")

TARGETS = ["Q00987","P46527","P10275","P37840","P01106",
           "P04637","O60356","P05067","P10636","Q91XB0"]
EXCLUDE_FROM_BACKGROUND = TARGETS + ["Q01844","P61244"]
AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
       "GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F",
       "PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

def mulberry32(a):
    """Bit-exact port of the mulberry32 PRNG used in the browser run."""
    state = a & 0xFFFFFFFF
    def rnd():
        nonlocal state
        state = (state + 0x6D2B79F5) & 0xFFFFFFFF
        t = state
        t = (t ^ (t >> 15)) * (1 | t) & 0xFFFFFFFF
        t = (t + ((t ^ (t >> 7)) * (61 | t) & 0xFFFFFFFF)) & 0xFFFFFFFF ^ t
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296
    return rnd

def get(url):
    with urllib.request.urlopen(url, timeout=120) as fh:
        return fh.read()

def af_model(acc):
    api = json.loads(get(AF_API % acc))
    if not api or "pdbUrl" not in api[0]:
        return {"acc": acc, "err": "no model"}
    pdb = get(api[0]["pdbUrl"]).decode()
    seq, pl, num = [], [], []
    for line in pdb.split("\n"):
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            num.append(int(line[22:26]))
            seq.append(AA3.get(line[17:20].strip(), "X"))
            pl.append(round(float(line[60:66])))
    if not seq:
        return {"acc": acc, "err": "empty parse"}
    return {"acc": acc, "n": len(seq), "v": api[0].get("latestVersion"),
            "seq": "".join(seq),
            "pl_b64": base64.b64encode(bytes(min(255, max(0, p)) for p in pl)).decode(),
            "contiguous": num == list(range(num[0], num[0] + len(num)))}

def shuffle_seeded(items, seed=SEED):
    rnd = mulberry32(seed)
    arr = list(items)
    for i in range(len(arr) - 1, 0, -1):
        j = int(rnd() * (i + 1))
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def main(out="af-dataset.json.gz", n_background=420, n_disprot=200):
    universe = [a for a in get(UNIPROT_LIST).decode().split() if len(a) >= 6]
    pool = [a for a in universe if a not in set(EXCLUDE_FROM_BACKGROUND)]
    bg_list = shuffle_seeded(pool)[:n_background]

    dp = json.loads(get(DISPROT))
    bad_ec = ("prediction", "computational", "sequence similarity",
              "author statement", "curator inference")
    regions = []
    for e in dp["data"]:
        for g in e.get("regions", []):
            if (g.get("term_namespace") == "Structural state"
                    and str(g.get("term_name", "")).lower() == "disorder"
                    and not any(b in str(g.get("ec_name", "")).lower() for b in bad_ec)
                    and g["end"] - g["start"] + 1 >= 12):
                regions.append({"acc": e.get("acc"), "start": g["start"], "end": g["end"],
                                "ec_name": g.get("ec_name"), "region_id": g.get("region_id")})
    dp_accs = shuffle_seeded(sorted({r["acc"] for r in regions}, key=lambda x: x))[:n_disprot]

    data = {"source": "AlphaFold DB API + UniProtKB REST + DisProt API",
            "note": "pl_b64 = one unsigned byte per residue, pLDDT rounded to integer",
            "bg_sample": {"seed": SEED, "prng": "mulberry32",
                          "n_requested": n_background, "universe": len(universe)},
            "disprot": {"n_regions_qualifying": len(regions),
                        "n_proteins_qualifying": len({r['acc'] for r in regions}),
                        "n_sampled": len(dp_accs), "regions": regions},
            "targets": [af_model(a) for a in TARGETS],
            "background": [af_model(a) for a in bg_list],
            "disprot_models": [af_model(a) for a in dp_accs]}
    with gzip.open(out, "wt") as fh:
        json.dump(data, fh)
    print("wrote", out)

if __name__ == "__main__":
    main()
