# Evidence-grading rubric, v1 (frozen 2 Dec 2026, before any grader run)

This is the grading rule of §2.1 of the manuscript, restated **without any
statement about a particular protein, compound or paper**, so that a grader
cannot read the answer off the rubric. Nothing in it was changed after a run.

## The unit
One unit = one target (a disordered protein or a disordered region) and the
compound(s) named for it, graded on the paper(s) supplied with that unit.
Where the named compounds differ in evidence, grade the unit by its
**best-supported drug-like compound** and say in `notes` which compounds fall
below it.

## Step 1 — is the unit gradeable at all? (else `EXCLUDED`)
Return `EXCLUDED` if any of these holds:
- the ligand is not a drug-like small molecule (a peptide, a peptidomimetic
  such as a D-retro-inverso peptide, a protein, an antibody, a nucleic acid,
  an enzyme cofactor or a substrate);
- the binding claim is not about a disordered protein or disordered region.

## Step 2 — the tier
- **A** — a residue-level map of binding to the disordered region (NMR
  chemical-shift perturbation, HSQC titration, paramagnetic relaxation
  enhancement, or the residue-level site of a covalent modification identified
  by mass spectrometry) **confirmed** by an independent experiment at the same
  residues: site-directed mutagenesis **whose readout is binding** (or
  labelling, for a covalent compound), or an experimentally determined
  structure or model of the complex. **A map alone is not sufficient.**
  Mutagenesis read out as cellular activity, aggregation or function does not
  confirm a map.
- **B** — direct binding of the compound to the disordered protein established
  biophysically (ITC, SPR, BLI, microscale thermophoresis, fluorescence,
  fluorescence polarisation, NMR titration, ligand-detected NMR relaxation,
  backscattering interferometry, intact-protein MS for covalent adducts), but
  Tier A is not met.
- **C** — cellular or functional activity attributed to the protein, with **no
  direct evidence** in the supplied paper(s) that the compound binds the
  disordered region (e.g. only reporter assays, cell viability, co-IP
  disruption in cells, thermal-shift in lysate, docking or simulation).

## Step 3 — demotion rules (apply after Step 2)
1. **pH control.** If the Tier A map is from NMR and no pH control is reported
   (a buffer-matched ligand stock or a pH-only titration), demote to **B**
   *unless* the confirming experiment is itself independent of pH
   (mutagenesis whose readout is binding, or a second orthogonal method).
2. **Covalent compounds.** A covalent entry reaches A only if a
   **reactivity-matched negative control** is reported (a compound of equal
   intrinsic electrophilicity that labels the protein less, e.g. an inactive
   stereoisomer with matched glutathione reactivity). Otherwise grade it **B**
   whatever its site mapping.
3. Simulation, docking or a computed model never confirms a map.

## Output, one JSON object per unit
```json
{
  "unit": "U01",
  "tier": "A | B | C | EXCLUDED",
  "best_compound": "name",
  "decisive_quote": "verbatim sentence from the paper on which the tier rests",
  "residue_map": true,
  "confirmation": "mutagenesis-binding | mutagenesis-other-readout | structure | none",
  "ph_control": "reported | not reported | not applicable",
  "covalent": false,
  "reactivity_matched_control": "reported | not reported | not applicable",
  "confidence": "high | medium | low",
  "notes": "one or two sentences"
}
```
Quote only text that is in the supplied file. If something the rule needs is
not in the text, say "not in text" — never fill it from memory.
