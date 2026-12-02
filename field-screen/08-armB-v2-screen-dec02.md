# Arm B v2 — the three retrieved papers, screened blind. No counter-example.

2 December 2026. Three of the four records Arm B v2 reached outside the frozen
frame had a PMC full text; one (PMID 23318954) has no PMCID and could not be
read. All three were screened by an agent given `fields.md` and the three texts
and nothing else — no protocol, no expectation, no other project file. All three
decisive quotes were script-verified as exact single occurrences.

| file | small molecule? | binding evidence | residue map of the compound's site | mutagenesis at the mapped site | mutant readout |
|---|---|---|---|---|---|
| PMC3210020 | **no** (eptifibatide and HHLGGAKQAGDV are peptides) | biophysical (SPR) | no | no | binding |
| PMC12190369 | yes (tadalafil, BC11-38) | **cellular-only** | no | no | cellular |
| PMC13160384 | **no compound of any kind** | biophysical (FA, NMR) | no | no | binding |

**None of the three satisfies the conjunction.** Two fail on ligand class — one
has only peptide ligands, the other has no compound at all despite rich
residue-level NMR of a protein–protein complex. The third has genuine small
molecules but every quantitative measurement in it is in cells or mice; the
pure-enzyme IC50 values it quotes are cited from other papers, not measured
there. Its only target-protein mutant is an N-terminal IDR deletion read out as
the percentage of cells carrying droplets.

## What this does and does not add

It does **not** add a null. By the criterion frozen in
`06-armB-deviation-and-respec-dec02.md` — at least 25 hits per query before a
nil contributes — Arm B v2 is uninformative about the rate, and screening three
papers does not change that. Three papers is not a denominator.

What it does is close the arm honestly: Arm B was built to look for a
counter-example, it looked, and it found none, from four records. **Arm B
therefore contributes nothing to the paper in either direction**, and §3.11 and
`04-results.md` cite neither its queries nor its counts. The whole of the
amendment's evidential weight sits on Arm A, the census of the frozen frame.

One observation worth keeping for method rather than for the paper: the third
paper is exactly the shape that inflates this literature's apparent size — a
real small molecule, a real IDR, the word "binding" in the prose, and not one
binding measurement on purified protein in the work itself. The screen caught it
because `fields.md` asks what was measured rather than what was claimed.
