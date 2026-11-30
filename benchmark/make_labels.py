#!/usr/bin/env python3
"""Build benchmark/labels.csv from the thirteen graded regions of the paper.

The regions, their UniProt accessions and their residue ranges are the ones used
as labels in the paper's descriptor test (Methods; descriptor-test/00-prespecified-plan.md
and descriptor-test/06-extension-n13.md). They are written here explicitly rather
than parsed out of the manuscript, because a label set must be inspectable.

A label is a (protein, residue range) a small molecule is reported to engage with
evidence graded under the six controls of section 2.1. The tier is the evidence
tier of the strongest pair on that region, not of the region itself.
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))

LABELS = [
    # uniprot, start, end, label_id, tier, note
    ("Q00987", 12,  25,  "MDM2-lid",            "A", "disordered N-terminal lid; AM-7209; I19G abolishes ordering"),
    ("P46527", 58,  105, "p27Kip1-D2",          "A", "SJ compound series"),
    ("P10275", 330, 448, "AR-Tau5",             "B", "EPI series; demoted from A for want of a pH control"),
    ("P37840", 1,   140, "aSyn-full",           "B", "multiple ligands, multi-site"),
    ("P01106", 193, 213, "MYC-C203",            "A", "covalent capture at C203"),
    ("P04637", 1,   44,  "p53-TAD1",            "B", "computationally designed set"),
    ("O60356", 1,   82,  "NUPR1-full",          "B", "ZZW-115, trifluoperazine"),
    ("P05067", 672, 713, "Abeta42",             "B", "set aside as non-specific; retained as a label"),
    ("P10636", 1,   758, "Tau-full",            "B", "whole-protein label; excluded from length-matched tests"),
    ("Q91XB0", 167, 178, "TREX1-a7a8",          "A", "crystallographic; mouse TREX1"),
    ("P10997", 34,  70,  "hIAPP-mature",        "A", "YX-I-1, EGCG; S20G inside the mapped segment"),
    ("P01106", 161, 181, "MYC-C171",            "A", "EN4 series; disorder at C171 is predicted, not measured"),
    ("P10275", 119, 139, "AR-C129",             "B", "ARTADI two-step; adduct localised to C129"),
]

def main():
    p = os.path.join(HERE, "labels.csv")
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["uniprot", "start", "end", "label_id", "tier", "note"])
        for row in LABELS:
            w.writerow(row)
    print(f"wrote {p}: {len(LABELS)} labels over "
          f"{len({r[0] for r in LABELS})} proteins, "
          f"{sum(1 for r in LABELS if r[4] == 'A')} tier A")

if __name__ == "__main__":
    main()
