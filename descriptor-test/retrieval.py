#!/usr/bin/env python3
"""Retrieval test: does a standard AlphaFold-pLDDT disorder filter recover the
evidence-graded ligandable regions, and does it recover independently annotated
(DisProt, experimental evidence only) disordered regions of the same lengths?

Pipeline under test — the one a triage study would actually run:
  1. take the AlphaFold DB model of the protein;
  2. call a residue disordered if pLDDT < 50;
  3. keep maximal disordered runs of at least 30 residues as IDR segments;
  4. a region is "retrieved" if at least 50% of its residues fall inside one.

Inputs : af-dataset.json.gz  (see fetch_af.py)
Outputs: retrieval.json
"""
import base64, gzip, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
IDR_PLDDT, MIN_IDR_LEN, RETRIEVED_AT = 50, 30, 0.5

POSITIVES = [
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

def plddt(rec):
    return list(base64.b64decode(rec["pl_b64"]))

def idr_segments(pl):
    segs, s = [], None
    for i, p in enumerate(pl):
        if p < IDR_PLDDT:
            if s is None: s = i
        else:
            if s is not None and i - s >= MIN_IDR_LEN: segs.append((s, i))
            s = None
    if s is not None and len(pl) - s >= MIN_IDR_LEN: segs.append((s, len(pl)))
    return segs

def coverage(pl, start, end):
    """Fraction of region [start,end] (1-based inclusive) inside an IDR segment."""
    a, b = start - 1, end
    segs = idr_segments(pl)
    cov = sum(max(0, min(e, b) - max(s, a)) for s, e in segs)
    return cov / (b - a)

def region_stats(pl, start, end):
    seg = pl[start-1:end]
    n = len(seg)
    return {"length": n,
            "mean_plddt": round(sum(seg)/n, 1),
            "frac_res_lt50": round(sum(1 for p in seg if p < IDR_PLDDT)/n, 3),
            "coverage": round(coverage(pl, start, end), 3)}

def main():
    with gzip.open(os.path.join(HERE, "af-dataset.json.gz"), "rt") as fh:
        data = json.load(fh)
    tg = {d["acc"]: d for d in data["targets"] if d.get("n")}
    out = {"pipeline": {"idr_plddt": IDR_PLDDT, "min_idr_len": MIN_IDR_LEN,
                        "retrieved_at_coverage": RETRIEVED_AT},
           "positives": [], "disprot": []}
    for name, acc, s, e, tier, mech in POSITIVES:
        st = region_stats(plddt(tg[acc]), s, e)
        st.update(name=name, acc=acc, start=s, end=e, tier=tier, mechanism=mech,
                  retrieved=st["coverage"] >= RETRIEVED_AT)
        out["positives"].append(st)
    npos = len(out["positives"])
    out["positives_summary"] = {
        "n": npos,
        "retrieved": sum(1 for r in out["positives"] if r["retrieved"]),
        "zero_coverage": sum(1 for r in out["positives"] if r["coverage"] == 0),
        "no_residue_below_50": sum(1 for r in out["positives"] if r["frac_res_lt50"] == 0),
        "tierA_retrieved": sum(1 for r in out["positives"] if r["tier"] == "A" and r["retrieved"]),
        "tierA_n": sum(1 for r in out["positives"] if r["tier"] == "A")}

    # DisProt control arm: same pipeline, experimentally evidenced human
    # disorder regions, models from the same AlphaFold DB release
    models = {d["acc"]: d for d in data.get("disprot_models", []) if d.get("n")}
    for reg in data.get("disprot", {}).get("regions", []):
        m = models.get(reg["acc"])
        if not m or reg["end"] > m["n"]:
            continue
        st = region_stats(plddt(m), reg["start"], reg["end"])
        st.update(acc=reg["acc"], start=reg["start"], end=reg["end"],
                  ec_name=reg.get("ec_name"), region_id=reg.get("region_id"),
                  retrieved=st["coverage"] >= RETRIEVED_AT)
        out["disprot"].append(st)
    if out["disprot"]:
        n = len(out["disprot"])
        out["disprot_summary"] = {
            "n_regions": n,
            "n_proteins": len({r["acc"] for r in out["disprot"]}),
            "retrieved": sum(1 for r in out["disprot"] if r["retrieved"]),
            "retrieval_rate": round(sum(1 for r in out["disprot"] if r["retrieved"])/n, 3),
            "zero_coverage": sum(1 for r in out["disprot"] if r["coverage"] == 0),
            "no_residue_below_50": sum(1 for r in out["disprot"] if r["frac_res_lt50"] == 0)}
    with open(os.path.join(HERE, "retrieval.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out.get("positives_summary"), indent=1))
    print(json.dumps(out.get("disprot_summary", {}), indent=1))

if __name__ == "__main__":
    main()
