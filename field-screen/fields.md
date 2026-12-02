# Screening fields

You are given the full text of one published paper (title, DOI, abstract, body;
no Supporting Information). Answer the fields below **only from that text**.
Never fill a field from prior knowledge of the paper or of the protein. If the
text does not say, use "not printed" / false / "none" as the field allows.

Output exactly this JSON object per paper (one file per paper):

{
 "file": "<the .txt filename>",
 "idp_claim": true/false,            // does the paper itself describe the protein or region it targets as intrinsically disordered / disordered / unstructured / an IDR or IDP?
 "idp_protein": "name or empty",
 "small_molecule": "name or empty",  // a drug-like small molecule. A peptide, peptidomimetic, protein, antibody, nucleic acid, enzyme cofactor or substrate is NOT one.
 "ligand_is_small_molecule": true/false,
 "binding_evidence": "biophysical | cellular-only | computational-only | none",
   // biophysical = a measurement on purified protein: ITC, SPR, BLI, MST, fluorescence, FP, NMR titration, ligand-detected NMR relaxation, intact-protein MS adduct.
   // cellular-only = reporters, viability, co-IP, CETSA in cells/lysate. computational-only = docking or simulation.
 "residue_map": true/false,          // a residue-level map of where the compound engages: NMR CSP/HSQC, PRE, MS-identified covalent residue, or a structure of the complex
 "map_method": "CSP/HSQC | PRE | MS-covalent | crystal | other | none",
 "mutagenesis_present": true/false,  // any site-directed mutant, point mutant, alanine substitution or internal deletion of the target protein
 "mutagenesis_at_mapped_site": true/false,  // is at least one such mutant at or inside the residues the compound was mapped to? false if there is no map, or the mutants are elsewhere
 "mutagenesis_readout": "binding | labelling | cellular | aggregation | enzymatic-activity | function | none",
   // binding = a measured binding quantity for the MUTANT on purified protein (Kd/KD, CSP titration, SPR/ITC/MST/FP).
   // labelling = covalent adduct formation on purified mutant protein.
   // Anything measured in cells, on aggregation kinetics, or as enzyme turnover is NOT binding, however the paper's own prose describes it.
 "ph_control": "reported | not reported | not applicable",  // for the NMR map: a buffer-matched ligand stock or a pH-only titration. not applicable if no NMR map.
 "map_pH": "value or not printed",
 "affinity_pH": "value or not printed",
 "covalent": true/false,
 "reactivity_matched_control": "reported | not reported | not applicable",
 "decisive_quote": "verbatim sentence from the text supporting mutagenesis_readout (empty if mutagenesis_readout is none)",
 "notes": "one or two sentences, including anything borderline"
}

The quote must be copied verbatim from the file; it is checked by script.
