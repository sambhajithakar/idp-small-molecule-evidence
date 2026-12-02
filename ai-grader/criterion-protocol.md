# Criterion agents (multi-agent arm), v1, frozen before run

Each criterion agent answers ONE question for every unit in units-blind.json,
from the supplied corpus text only, and writes ma-<criterion>.json as a list of
{"unit": "...", "answer": ..., "quote": "verbatim sentence or empty", "notes": "..."}.
It does NOT assign a tier. A deterministic script (judge.py) applies
rubric-v1.md to the four answers.

- eligibility: answer one of "small-molecule" | "not-small-molecule" (peptide,
  peptidomimetic, retro-inverso, protein, nucleic acid, cofactor, substrate) |
  "not-disordered-target"; plus "direct_binding": true/false — is there any
  direct biophysical binding measurement of the compound on the purified
  protein/region (ITC, SPR, BLI, MST, fluorescence, FP, NMR titration,
  ligand-detected NMR, intact MS adduct)? Cell-only, lysate-only, docking or
  simulation evidence = false.
- map_confirmation: "residue_map": true/false (residue-level NMR CSP/HSQC/PRE map,
  or MS-identified covalent residue); "confirmation": "mutagenesis-binding" |
  "mutagenesis-other-readout" | "structure" | "none". mutagenesis-binding means a
  point mutant at the mapped residues whose readout is binding or labelling of
  the purified protein; structure means an experimentally determined structure
  or model of the complex (crystal, NMR structure of the complex). Docking/MD
  never counts.
- ph_control: "reported" | "not reported" — a buffer-matched ligand stock, or
  a pH-only titration, for the NMR map. "not applicable" if there is no NMR map.
- covalent: "covalent": true/false; "reactivity_matched_control": "reported" |
  "not reported" | "not applicable" — a compound of equal intrinsic
  electrophilicity (e.g. a stereoisomer with matched glutathione reactivity)
  that labels the protein less.
