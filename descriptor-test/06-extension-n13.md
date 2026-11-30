# Extension of the descriptor test to the regions added on 30 November 2026

Run after the curation expansion of the same day, on the three *new distinct
regions* the expansion produced that can be placed on a single-fragment
AlphaFold DB model. New compounds on an already-tested region do not change n;
only new regions do.

All values below were computed in the browser from AlphaFold DB **v6** models
(`AF-<acc>-F1-model_v6.pdb`, resolved through `api/prediction/<acc>`, because the
v4 file paths used in the first run now return 404), using the same definitions
as `00-prespecified-plan.md`: IDR segment = maximal run of pLDDT < 50 of at least
30 residues; retrieval at >= 50% coverage; distance to the nearest residue with
pLDDT >= 70.

## The three new regions

| Region | Accession | Residues (model numbering) | mean pLDDT | min | frac < 50 | distance to pLDDT >= 70 | retrieved by the filter? |
|---|---|---|---|---|---|---|---|
| **hIAPP, mature peptide** | P10997 | **34–70** (UniProt feature "Peptide: Islet amyloid polypeptide", read from the UniProtKB record) | **76.4** | 58.3 | **0.000** | 0 | **no — the model has no qualifying IDR segment anywhere** |
| **MYC Cys171 window** | P01106 | 161–181 | 54.8 | 38.1 | 0.429 | 0 | **no — 43% of residues below 50, but no run of 30 reaches the length minimum; the model has no qualifying segment anywhere** |
| **AR Cys129 window** | P10275 | 119–139 | 35.4 | 30.0 | 1.000 | 42 | **yes — the window lies wholly inside the segment 82–231, so 100% coverage** |

Supporting numbers, same source: P10997 is 89 residues and **69 of them are at
pLDDT >= 70**; the three CSP-mapped sub-regions of the ligand site (mature 10–14,
17–20, 23–28, i.e. model 43–47, 50–53, 56–61) have mean pLDDT **85.7, 82.3 and
61.7**. The AR model carries four qualifying IDR segments (82–231, 246–378,
380–557, 630–670); the whole AR101-485 construct has mean pLDDT 35.0 with 96.1%
of residues below 50.

## What this does to §3.6

**Retrieval goes from 2 of 10 to 3 of 13.** The one newly retrieved region is a
second region of the one protein the filter already worked on, and the two misses
are the two newest and best-evidenced additions.

The hIAPP case is a sharper version of the original finding, not merely another
miss. The region is not borderline: AlphaFold models the mature peptide as
**confidently structured**, mean pLDDT 76.4 with no residue below 50, and the
sub-regions the ligand actually perturbs score 82–86. hIAPP in solution is a
textbook disordered peptide, and the ligand in question binds the monomeric
disordered ensemble. So on the strongest new Tier A candidate the public
confidence signal does not merely fail to flag the site — it points the other way.

The MYC Cys171 window shows the second failure mode, the length minimum: 43% of
its residues are below pLDDT 50 and it still produces no segment, because the
low-confidence residues do not form a run of thirty.

## What was not re-run

The fourteen-descriptor percentile test was **not** recomputed at n = 13. Doing so
honestly requires re-fetching both control arms — the 405 random reviewed human
proteins and the 511 evidence-filtered DisProt regions — because only the
summaries of the first run were transferred out of the browser, not the arrays.
The retrieval statistic above needs three models and is therefore complete; the
percentile test is not, and §3.6 must keep reporting the fourteen-descriptor
result at n = 10 until that re-fetch is done. Stated here so the two numbers in
the paper are not read as coming from the same run.
