#!/usr/bin/env python3
"""Per-pair Tier A gap report: which rubric items are present, which are absent.

Input : the manuscript's Table 1, read from the markdown given by $MANUSCRIPT_MD
        (the same source `regen_csv.py` uses), plus `config/tier_gap_rules.json`.

Output: out/tier-gap.md and out/tier-gap.json — one row per pair that is not
        already Tier A, listing each required item as present / absent, and, where
        the pair's own evidence cell says so, the pointer it gives to where the
        missing item might exist (a companion paper, an earlier paper, an SI we
        were not supplied).

What this script does NOT do: assign or change a tier, and it never decides that a
pair can be promoted. It makes the gap explicit and mechanical so that the judged
step starts from the same list every time instead of re-deriving it by hand. The
patterns are matched against the *verbatim evidence cell as curated*, so a hit
means "the curated text says this", not "the paper contains this".

Two readings of the rubric are reported side by side, because they differ:

  published  — the map-alone reading, which is the rule §2.1 printed before the
               1 December 2026 correction: residue-level binding information from
               NMR (CSP / HSQC titration / PRE) OR site-directed mutagenesis
               abolishing binding, with §2.1's pH clause demoting an entry that
               reports no pH control unless binding is independently confirmed.
               The field keeps its name so that earlier outputs stay comparable.
  applied    — the rule the grading actually used, recorded verbatim at the head of
               `out/decisions.json`: "Tier A = residue-level localisation confirmed
               by mutagenesis or a complex structure." Since 1 December 2026 this
               is also the rule §2.1 prints, so the two readings now differ only as
               a record of what the map-alone rule would have moved.

Where the two disagree the pair is flagged `RUBRIC-MISMATCH`. That flag is a
reason to fix the printed rubric or to state the stricter rule, never a licence to
promote the pair.
"""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.environ.get("MANUSCRIPT_MD")

ITEMS = ["residue_map", "mutagenesis_present", "mutagenesis_reads_binding",
         "complex_model", "specificity_control", "ph_control"]


def load_rules():
    with io.open(os.path.join(HERE, "config", "tier_gap_rules.json"), encoding="utf-8") as f:
        raw = json.load(f)
    return {k: [(re.compile(p, re.I), p) for p in v] for k, v in raw.items()}


def md_table1(path):
    lines = io.open(path, encoding="utf-8").read().split("\n")
    start = None
    for i, l in enumerate(lines):
        if l.strip().startswith("| Target | Region | Ligand(s)"):
            start = i
            break
    if start is None:
        raise SystemExit("Table 1 header not found in " + path)
    hdr = [c.strip() for c in lines[start].strip().strip("|").split("|")]
    rows, i = [], start + 1
    while i < len(lines) and lines[i].strip().startswith("|"):
        l = lines[i].strip()
        if not set(l) <= set("|- :"):
            cells = [c.strip() for c in l.strip("|").split("|")]
            if len(cells) == len(hdr):
                rows.append(dict(zip(hdr, cells)))
        i += 1
    return rows


def strip_md(s):
    s = s.replace("\\", "")
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\*(.+?)\*", r"\1", s)
    s = re.sub(r"`(.+?)`", r"\1", s)
    s = re.sub(r"\^(.+?)\^", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def judge(text, rules):
    """Mechanical presence test. Returns {item: (bool, matched_pattern_or_None)}."""
    out = {}
    for item in ITEMS:
        hit = None
        for rx, pat in rules.get(item, []):
            m = rx.search(text)
            if m:
                hit = (pat, m.group(0)[:90])
                break
        neg = None
        for rx, pat in rules.get("not_" + item, []):
            m = rx.search(text)
            if m:
                neg = (pat, m.group(0)[:90])
                break
        # an explicit denial in the curated text wins over a bare keyword hit
        out[item] = (False, neg) if neg else ((True, hit) if hit else (False, None))
    return out


def pointers(text, rules):
    found = []
    for rx, pat in rules.get("pointer", []):
        for m in rx.finditer(text):
            found.append(m.group(0).strip()[:140])
    return found


def main():
    if not MD:
        raise SystemExit("set MANUSCRIPT_MD to the manuscript markdown path")
    rules = load_rules()
    rows = md_table1(MD)
    out = []
    for n, r in enumerate(rows, 1):
        tier = strip_md(r.get("Tier", ""))
        ev = strip_md(r.get("Residue-level evidence", "")) + " || pH: " + strip_md(r.get("pH control", ""))
        if tier.startswith("A"):
            continue
        if tier.startswith("excl") or tier == "C":
            continue
        j = judge(ev, rules)
        present = {k: v[0] for k, v in j.items()}
        confirmed = (present["mutagenesis_present"] and present["mutagenesis_reads_binding"]) \
            or present["complex_model"]
        pub = (present["residue_map"] and (present["ph_control"] or confirmed)) or confirmed
        app = present["residue_map"] and confirmed
        missing_applied = []
        if not present["residue_map"]:
            missing_applied.append("residue-level map")
        if not app and present["residue_map"]:
            if not present["mutagenesis_present"]:
                missing_applied.append("any mutagenesis at the mapped residues")
            elif not present["mutagenesis_reads_binding"]:
                missing_applied.append("a binding readout for the mutant (the one present reads activity/potency)")
            if not present["complex_model"]:
                missing_applied.append("an atomic model of the complex")
        out.append({
            "row": n,
            "target": strip_md(r.get("Target", ""))[:90],
            "ligand": strip_md(r.get("Ligand(s)", ""))[:60],
            "ref": strip_md(r.get("Ref", "")),
            "tier_as_graded": tier[:60],
            "items": {k: {"present": v[0], "matched": v[1]} for k, v in j.items()},
            "tier_a_under_published_rubric": pub,
            "tier_a_under_applied_rule": app,
            "rubric_mismatch": bool(pub) != bool(app),
            "missing_for_applied_rule": missing_applied,
            "pointers_in_the_curated_text": pointers(ev, rules),
        })
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    with io.open(os.path.join(HERE, "out", "tier-gap.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    L = []
    L.append("# Tier A gap, per pair below Tier A\n")
    L.append("Generated by `curation-pipeline/tier_gap.py` from Table 1. "
             "A tick means the curated evidence cell says so; it is not a reading of the paper, "
             "and this file assigns no tier.\n")
    L.append("| # | Target | Ligand | Ref | graded | map | mut | mut=binding | complex | specificity | pH | pub. rubric | applied rule | missing for the applied rule |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    t = lambda b: "yes" if b else "—"
    for o in out:
        it = o["items"]
        L.append("| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            o["row"], o["target"][:46], o["ligand"][:26], o["ref"], o["tier_as_graded"][:18],
            t(it["residue_map"]["present"]), t(it["mutagenesis_present"]["present"]),
            t(it["mutagenesis_reads_binding"]["present"]), t(it["complex_model"]["present"]),
            t(it["specificity_control"]["present"]), t(it["ph_control"]["present"]),
            "A" if o["tier_a_under_published_rubric"] else "B",
            "A" if o["tier_a_under_applied_rule"] else "B",
            "; ".join(o["missing_for_applied_rule"]) or "nothing"))
    mism = [o for o in out if o["rubric_mismatch"]]
    L.append("\n## Pairs where the printed rubric and the applied rule disagree: %d\n" % len(mism))
    L.append("Every one of these is a record of what a **map-alone** Tier A rule would have moved, "
             "not a pair to promote. That rule \u2014 a residue-level NMR map sufficient on its own, "
             "subject to the pH clause \u2014 is the one \u00a72.1 printed until 1 December 2026, when the "
             "printed cell was corrected to the rule the grading had always applied: the map must be "
             "confirmed by mutagenesis of binding or by a structure of the complex. Promotion needs "
             "evidence we did not have, never a re-reading of our own rubric.\n")
    for o in mism:
        L.append("- **row %d, %s + %s (ref %s)** — graded %s. Published rubric would make it A; the "
                 "applied rule keeps it B. Missing for the applied rule: %s." % (
                     o["row"], o["target"], o["ligand"], o["ref"], o["tier_as_graded"],
                     "; ".join(o["missing_for_applied_rule"]) or "nothing"))
    ptr = [o for o in out if o["pointers_in_the_curated_text"]]
    L.append("\n## Pairs whose own evidence cell points somewhere the missing item might exist: %d\n" % len(ptr))
    for o in ptr:
        L.append("- **row %d, %s (ref %s)**: %s" % (
            o["row"], o["target"], o["ref"],
            " | ".join('"%s"' % p for p in o["pointers_in_the_curated_text"])))
    L.append("\nPairs below Tier A considered: %d\n" % len(out))
    with io.open(os.path.join(HERE, "out", "tier-gap.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
