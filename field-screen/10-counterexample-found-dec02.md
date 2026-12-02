# The census found a counter-example. The scarcity claim is narrowed, not restated.

2 December 2026. Written as soon as the record was verified, before the rest of
the census was analysed, so that it cannot be framed by the final numbers.

## What `04-results.md` claimed

> not one record outside our own curation combines (i) a drug-like small
> molecule, (ii) a residue-level map of where it engages a disordered region,
> and (iii) mutagenesis at those mapped residues. … 0 of 36 included records.

**That statement is now false as an absolute.** The census of the frozen frame
found a record that satisfies all three, and it is not in our curation and not
cited anywhere in our manuscript.

## The record

**PMC9910435** — androgen receptor AF-1 / AR-V7 and the covalent "SARICA"
compounds **UT-143** and **UT-215**. I read the relevant passages myself rather
than taking the blinded screen's call, and every quotation below is verbatim
from the stored text.

- **Drug-like small molecule, covalent by Michael addition.** Not a peptide, not
  a biologic.
- **Residue-level map on purified protein, by mass spectrometry.** "UT-215 and
  UT-143 bound strongly to amino acids C406 and C327, but at best weakly to
  amino acid C267 in the AF-1" — LC-MS/MS on purified recombinant AF-1, with
  "8 cysteines and 11 lysines" present and only two modified.
- **Mutagenesis at the mapped residues, read out as labelling on purified
  protein.** "Mutation of C406, C327, and C267 to alanine (3C-A) resulted in a
  complete loss of UT-143 binding to recombinant AF-1". This is the readout our
  Tier A rule asks for, and it is not the paper's cellular readout: the AR-V7
  3C-A, C406A and C327A transactivation experiments are separate and are
  cellular.
- **And it carries the reactivity-matched control our covalent demotion rule
  demands.** The same Michael-addition electrophile was appended to two
  non-binding scaffolds — enobosarm (NB-enob) and a synthetic intermediate
  (NB-153): "Despite over 75% homology in the structure between UT-215, UT-143,
  and NB-enob, the striking difference in binding to AF-1 emphasizes the
  importance of the pyrazole B-ring". A reactivity-matched negative control is
  the criterion our own curation found almost nobody reports; this paper reports
  one.

On this paper's own evidence the unit therefore meets the **printed Tier A
rule** of §2.1, including the covalent demotion clause. That is a statement
about the rubric, not yet a decision to add the pair.

## What it does to the claims, stated at full strength

1. **The absolute form of the scarcity claim is refuted and must be rewritten.**
   The conjunction exists outside our collection, and a sweep of the frozen
   frame reaches it. §3.11 and `04-results.md` cannot keep "not one record".
2. **The claim that survives is a rate, not an absence** — one qualifying record
   in the census's included set. That is still a strikingly low rate and it
   still supports the ceiling argument, but it is a different and weaker
   sentence than the one printed, and the amendment pre-registered that a
   refutation would be written as a refutation.
3. **It cuts the other way too, and in our favour on a different axis.** Our own
   §3.1 ceiling argument says mutagenesis at mapped IDR sites repeatedly reads
   out something other than binding. This record is the exception that shows the
   experiment is *doable* — which makes the ceiling a reporting choice rather
   than a technical impossibility. That is the stronger version of our point,
   and we should prefer it.

## Two caveats that must travel with it, and one open decision

- **The disorder evidence in this paper is prediction plus phase behaviour, not
  a measured per-residue disorder assignment.** AF-1/AR-V7 are called disordered
  from PONDR scores, catGRANULE LLPS propensity, condensate formation, FRAP,
  1,6-hexanediol sensitivity and thermal instability. The AR N-terminal domain's
  disorder is well established elsewhere, but *this* paper does not measure it,
  and `idp-disprot-no-longer-means-measured` is the reason that distinction
  matters to us.
- **No dissociation constant is reported for the SARICAs on AF-1**, so under our
  affinity rules this pair contributes a site and a labelling result, not a
  constant.
- **Whether this becomes a Table 1 pair is a judged step and is not decided
  here.** AR is already in the collection through Tau-5 and the Cys129 window,
  so this would be a second, distinct region of the same protein (C327/C406 in
  the NTD), and the region boundaries and numbering have to be fixed against the
  UniProtKB canonical sequence before anything is added — the lesson of
  `idp-label-numbering-offsets-dec02`. It is logged as a strong candidate.

## How it was found, which is itself the method result

Not by a ranked query aimed at it. Arm B, the arm *built* to find exactly this,
returned nothing usable (`07-`, `08-`). This record came out of a census of a
frame assembled for a different question, read blind against field definitions
that ask what was measured rather than what was claimed. That is consistent with
`idp-handsearch-beats-ranked-search` and it is worth printing.
