#!/usr/bin/env python3
"""Checks embed.py's indexing without torch: for every region, the windowed
offsets must recover exactly the region's residues. Run before the real run."""
import csv, importlib.util, sys
spec = importlib.util.spec_from_file_location("e", "embed.py")
e = importlib.util.module_from_spec(spec)
# embed.py imports torch only inside main(), so loading the module is safe
spec.loader.exec_module(e)
seqs = e.read_fasta("sequences.fasta")
bad = 0
for r in csv.DictReader(open("regions.csv")):
    s = seqs[r["acc"]]; st, en = int(r["start"]), int(r["end"])
    sub, i, j, tr = e.window(s, st, en)
    ok = sub[i:j] == (s[st-1:en][:1022] if tr else s[st-1:en])
    if not ok or len(sub) > 1022 or i < 0:
        bad += 1; print("BAD", r["name"], r["acc"], st, en, len(s), len(sub), i, j)
print(("FAIL %d" % bad) if bad else "OK: all 378 windows recover their region (long regions truncated to 1022)")
sys.exit(1 if bad else 0)
