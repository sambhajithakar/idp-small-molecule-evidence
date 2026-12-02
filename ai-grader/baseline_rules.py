#!/usr/bin/env python3
"""
Non-AI baseline: grade a unit from keyword evidence in its paper(s).

The rule is the rubric reduced to what a keyword search can see, fixed before
any LLM output was scored:
  EXCLUDED  if the ligand string names a peptide / retro-inverso / DRI
  A         if an NMR residue map (HSQC / chemical shift perturbation / PRE)
            AND confirmation language (point mutant or 'mutant' near
            'binding', or a crystal/NMR structure of the complex) are present
  B         if any direct biophysical binding assay is named
  C         otherwise
It cannot read whether a mutant's readout was binding, whether a pH control
was run, or whether a covalent entry has a reactivity-matched control — which
is exactly the judgement the LLM grader is being tested on.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
MAP = r"HSQC|chemical[- ]shift perturbation|\bCSPs?\b|paramagnetic relaxation enhancement|\bPRE\b"
CONF = (r"(?:[ACDEFGHIKLMNPQRSTVWY]\d{1,4}[ACDEFGHIKLMNPQRSTVWY]|mutant)[^.]{0,80}(?:bind|affinity|K_?[dD]|label)"
        r"|crystal structure of[^.]{0,60}(?:complex|bound)|co-?crystal")
BIND = (r"isothermal titration calorimetry|\bITC\b|surface plasmon resonance|\bSPR\b|biolayer interferometry|\bBLI\b"
        r"|microscale thermophoresis|\bMST\b|fluorescence polari[sz]ation|HSQC|chemical[- ]shift perturbation"
        r"|WaterLOGSY|saturation transfer difference|\bK_?[dD]\b\s*(?:=|of|was)")

def grade(unit):
    if re.search(r"peptide|retro-inverso|\bDRI\b", unit["ligands"], re.I):
        return "EXCLUDED"
    t = " ".join(open(os.path.join(HERE, "corpus", p)).read() for p in unit["papers"])
    if re.search(MAP, t) and re.search(CONF, t, re.I):
        return "A"
    if re.search(BIND, t):
        return "B"
    return "C"

def run(units):
    return {u: {"unit": u, "tier": grade(x)} for u, x in units.items()}
