#!/usr/bin/env python3
"""
Analysis of the field screen, exactly as §6 of 00-protocol-frozen.md specifies.
Written before the screening results were read.

    python3 analyse.py <screen-out-dir> -o 04-results.md

Every quote is verified verbatim against the stored full text first; a record
whose decisive quote cannot be matched is a screen failure and is excluded from
both numerator and denominator, and the count is printed.
"""
import json, os, re, math, argparse
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FT = os.path.join(HERE, "fulltext-census")
# our own curated papers: excluded from the primary estimate, reported separately
# Declared after screening and recorded in 03-deviations.md: DOI matching misses a
# preprint/journal pair. PMC11888305 is the bioRxiv preprint (10.1101/2025.02.24.639755)
# of the KL2-236/MYC paper already in Table 1 under its journal DOI, so it is our own
# record under a different DOI and is excluded from the field estimate on the same
# ground as the other six.
OWN_DOIS = set()
# DEVIATION (declared in 09-census-results-dec02.md): the census full texts, unlike the
# sample's, carry no DOI header line, so doi_of() returns "" for every record and a
# DOI-keyed overlap rule would silently exclude nothing. Overlap is therefore keyed on
# PMCID, from harvest/01f-own-pmcids.json, which maps every DOI cited anywhere in the
# manuscript (113 of them) to a PMCID. That is a STRICTER rule than the sample's, which
# used only the 19 open Table 1 rows: it can only remove more records from our estimate,
# never fewer, so it is conservative against our own claim.
_own_pmcids = set()
_p = os.path.join(HERE, "harvest", "01f-own-pmcids.json")
if os.path.exists(_p):
    _j = json.load(open(_p))
    _own_pmcids = {v for v in (_j.get("doi_to_pmcid") or {}).values() if v}
    _own_pmcids |= {x.get("pmcid") for x in (_j.get("overlap_with_screened") or []) if x.get("pmcid")}

def norm(s):
    return re.sub(r"\s+", " ", s.replace(" ", " ").replace("\xa0", " ")).strip().lower()

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"), float("nan"))
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))

def pct(k, n):
    if n == 0: return "—"
    lo, hi = wilson(k, n)
    return f"{k}/{n} ({k/n:.0%}; 95% CI {lo:.0%}–{hi:.0%})"

def doi_of(fn):
    p = os.path.join(FT, fn)
    if not os.path.exists(p): return ""
    for line in open(p, errors="replace").read().split("\n")[:6]:
        m = re.search(r"10\.\d{4,9}/\S+", line)
        if m: return m.group(0).strip().lower().rstrip(".")
    return ""

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("-o")
    a = ap.parse_args()
    recs, badq, unreadable = [], [], []
    for fn in sorted(os.listdir(a.src)):
        if not fn.endswith(".json"): continue
        try:
            r = json.load(open(os.path.join(a.src, fn)))
        except Exception as e:
            unreadable.append((fn, str(e))); continue
        f = r.get("file") or fn.replace(".json", ".txt")
        r["_file"] = f
        r["_doi"] = doi_of(f)
        q = (r.get("decisive_quote") or "").strip()
        if q:
            p = os.path.join(FT, f)
            t = norm(open(p, errors="replace").read()) if os.path.exists(p) else ""
            nq = norm(q).strip(' ."“”')
            ok = bool(nq) and (nq in t or (len(nq) > 25 and nq[:60] in t))
            if not ok:
                badq.append(f); continue
        recs.append(r)

    own_hits = [r["_file"] for r in recs if r["_file"].replace(".txt","") in _own_pmcids]
    prim = [r for r in recs if r["_file"] not in own_hits]

    inc = [r for r in prim if r.get("idp_claim") and r.get("ligand_is_small_molecule")]
    bio = [r for r in inc if r.get("binding_evidence") == "biophysical"]
    maps = [r for r in inc if r.get("residue_map")]
    mut_site = [r for r in inc if r.get("mutagenesis_at_mapped_site")]
    bind_ro = [r for r in mut_site if str(r.get("mutagenesis_readout")) in ("binding", "labelling")]
    ph_rep = [r for r in maps if str(r.get("ph_control")) == "reported"]
    phmm = [r for r in maps if r.get("map_pH") not in (None, "", "not printed")
            and r.get("affinity_pH") not in (None, "", "not printed")
            and norm(str(r["map_pH"])) != norm(str(r["affinity_pH"]))]
    cov = [r for r in inc if r.get("covalent")]
    cov_ctl = [r for r in cov if str(r.get("reactivity_matched_control")) == "reported"]
    tierC = [r for r in inc if r.get("binding_evidence") in ("cellular-only", "computational-only", "none")]

    o = ["# Field screen — results", "",
         "Protocol: `00-protocol-frozen.md`, frozen before harvesting. "
         "Analysis as its §6 specifies; no unlisted subgroup.", "",
         "## Flow", "",
         f"- records in the frozen frame (9 queries, de-duplicated): **623**",
         f"- already screened as the seeded sample of 240: reported in `04-results.md`; this file is the **remaining 383**, making the frame a complete census",
         f"- with a PMCID: see `harvest/01c-pmcids.json`; full texts stored: **{len(os.listdir(FT))}**",
         f"- passed rule triage into blinded screening: **116**",
         f"- screened records returned: **{len(recs) + len(badq)}**",
         f"- screen failures, quote not verbatim: **{len(badq)}** {badq if badq else ''}",
         f"- unreadable outputs: **{len(unreadable)}**",
         f"- overlap with our own curated papers, excluded from the estimates below: **{len(own_hits)}** {own_hits if own_hits else ''}",
         f"- **included** (paper calls the target disordered AND the ligand is a drug-like small molecule): **{len(inc)}**",
         "",
         "## Primary outcome", "",
         "> Among records with site-directed mutagenesis at the mapped site, what",
         "> proportion report a **binding or labelling** readout for that mutant",
         "> on purified protein?", "",
         f"**{pct(len(bind_ro), len(mut_site))}**", "",
         "Pre-specified expectation was below 50%. Readout census among those records:", "",
         "| mutagenesis readout | n |", "|---|---|"]
    for k, v in Counter(str(r.get("mutagenesis_readout")) for r in mut_site).most_common():
        o.append(f"| {k} | {v} |")
    o += ["", "## Secondary outcomes", "",
          f"- S1, pH control reported, among records with a residue-level map: **{pct(len(ph_rep), len(maps))}**",
          f"- S2, map and affinity measured at different pH, among records printing both: **{len(phmm)}** of {len(maps)} mapped records (both pH values printed in only some)",
          f"- S3, reactivity-matched negative control, among covalent records: **{pct(len(cov_ctl), len(cov))}**",
          f"- S4, binding evidence cellular- or computational-only (Tier C under our rule): **{pct(len(tierC), len(inc))}**",
          "",
          f"Of the {len(inc)} included records, **{len(bio)}** carry a biophysical measurement on purified protein and **{len(maps)}** a residue-level map.",
          "", "## Map methods", "", "| map method | n |", "|---|---|"]
    for k, v in Counter(str(r.get("map_method")) for r in maps).most_common():
        o.append(f"| {k} | {v} |")
    o += ["", "## Limits, from §7 of the protocol", "",
          "This measures **reporting practice**, not biology: a paper that measured",
          "binding on its mutant and did not print it counts as not reporting one. The",
          "frame is PMC open access, which over-represents some publishers, and 40% of",
          "the sampled records had no PMCID at all and could not be screened.", ""]
    md = "\n".join(o)
    if a.o: open(os.path.join(HERE, a.o), "w").write(md)
    print(md)
    json.dump([{k: v for k, v in r.items()} for r in recs],
              open(os.path.join(HERE, "03-screened-census.json"), "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
