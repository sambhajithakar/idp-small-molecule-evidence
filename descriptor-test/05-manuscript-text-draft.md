# Draft manuscript text for the new finding (not yet applied to any file)

Numbers below are the measured ones from `02-results.md`. Reference numbers are
left as `[NEW-n]` because adding references renumbers the list; the four public
resources that must be cited are named in full at the end.

---

## New subsection, to sit after §3.4 (proposed number §3.5)

**3.5 Public apo-side descriptors do not identify the graded regions, and the
disorder filter that would select them is itself unreliable**

The entries of Table 1 are, to our knowledge, the only set of disordered
small-molecule engagement sites carrying per-pair evidence grades, which makes
one question answerable for the first time: does the cheap, public layer of
descriptors that an in-silico triage pipeline would place in front of an
ensemble calculation carry any signal about where such a site will be found? We
tested fourteen descriptors computable for any sequence with no simulation and
no ligand: AlphaFold2 model confidence over the region (mean, minimum, and the
fraction of residues below pLDDT 50), the sequence distance from the region to
the nearest residue with pLDDT at or above 70, and ten composition descriptors
(net charge per residue, fraction charged, aromatic, hydrophobic, proline,
glycine and polar content, composition entropy, the most hydrophobic
twelve-residue window, and mean hydrophobic run length). Ten of the graded
entries can be placed on a single-fragment AlphaFold DB model; the remainder
cannot (the NS5A construct is strain-specific, EWS-FLI1 is a fusion). Two
control sets were used: 405 randomly sampled reviewed human proteins (208,799
residues) and 511 experimentally evidenced disorder regions from 196 human
proteins in DisProt, selected on evidence code so that no predicted region
enters the comparison. Each graded region was scored against control regions
within 50% of its own length, and the resulting percentiles tested against
uniformity. Full definitions, the pre-specified plan, the sampling seed and the
code are in the Supporting Information and the repository.

Two results follow, and neither is the one a predictor paper would want.

First, the region-selection step fails. Applying the filter in common use — a
residue is disordered below pLDDT 50, maximal disordered runs of at least 30
residues are kept as candidate regions, and a region counts as retrieved if at
least half of its residues fall inside one — retrieves **two of the ten graded
regions** (AR Tau-5, amyloid-beta 42). Six have no overlap at all, and four
contain no residue below pLDDT 50 anywhere in them: the c-Myc C203/D205 window
(mean pLDDT 64.8), NUPR1 (71.0), the TREX1 alpha7–alpha8 loop (78.1), with
p27Kip1's p27-D2 segment at 84.6 and 3 of 48 residues below the cut. **None of
the four Tier A regions is retrieved**, which is to say that the best-evidenced
cases are the ones the filter discards. For p27Kip1, alpha-synuclein, c-Myc and
NUPR1 the model contains no qualifying disordered segment anywhere in the chain.
This is not a property peculiar to our set: the same pipeline retrieves only
23.3% (119 of 511) of the DisProt control regions, with 323 at zero coverage.
Relaxing it to pLDDT below 70 with no length requirement recovers 76.5% of the
control but still misses four of the ten graded regions, and the difference
between 6/10 and 391/511 is not resolvable at this sample size (Fisher exact,
two-sided, p = 0.26). The defensible statement is therefore the weaker and more
useful one: **the graded ligandable regions are retrieved no better than
annotated disorder in general, and at the standard setting both are retrieved
badly.**

Second, no descriptor separates the graded regions from annotated disorder of
the same length. Mean percentiles range from 0.35 (fraction charged) to 0.69
(aromatic content) against a null of 0.5, and nothing survives correction for
the fourteen tests (smallest q = 0.41; aromatic content is the largest raw
effect, p = 0.040 uncorrected, in the direction the aromatic-cluster mechanism
of p27Kip1 and the androgen receptor would predict, but it cannot be claimed
from ten regions). Model confidence itself is uninformative: per-region
percentiles span 0.06 for AR Tau-5 to 0.84 for p27Kip1, so the graded set is
spread across the control distribution rather than occupying a corner of it.
With ten positives the bootstrap confidence intervals are about +/- 0.17 wide,
which excludes a descriptor usable for triage (AUC at or above 0.8) and does
not exclude a weak effect; this is a bound on usefulness, not a proof of
equivalence.

One of our own statements is narrowed by this analysis. §3.3 reports that the
structurally resolved pocket-like cases are disordered segments of folded
proteins, and we had noted that the cheapest triage question for a new target
might therefore be whether a region abuts a folded domain. Eight of the ten
graded regions do contain a residue above pLDDT 70 — but so do a third of the
DisProt control regions, and the comparison is null (mean percentile 0.44,
q = 0.72). Folded adjacency describes the resolved cases; it does not
discriminate ligandable disorder from disorder. We report this explicitly
because an earlier version of the same analysis, run against a background of
windows lying entirely inside pLDDT < 50 segments, made folded adjacency look
strongly discriminative (mean percentile 0.07, q = 0.0002). That background is
circular: it was constructed to exclude folded-adjacent windows. The control
arm was added for that reason, and the effect disappeared.

Taken with §3.2, the consequence for method development is concrete. The
missing ingredient for an IDR ligandability predictor is not a better
architecture on top of existing features. It is the labels, and before the
labels, the regions: the selection step that every such pipeline begins with
retrieves neither the graded ligandable set nor most experimentally annotated
disorder, and the public descriptor layer provides no prior to compensate.

---

## Abstract — proposed replacement for the penultimate sentence

The abstract currently stands at 249 words against a 250-word limit, so this
substitutes rather than adds (net change: within limit; exact count to be
checked by `audit.py` after the edit):

> Using the graded set as labels, we further show that fourteen public
> apo-side descriptors — AlphaFold confidence, folded adjacency and twelve
> composition descriptors — do not distinguish these regions from
> length-matched experimentally annotated disorder, and that the standard
> pLDDT disorder filter retrieves two of ten graded regions and under a
> quarter of 511 DisProt regions.

## Highlights — proposed replacement for the weakest existing bullet (<= 85 characters)

> pLDDT disorder filters retrieve 2 of 10 graded ligandable IDRs; no descriptor ranks them

(87 characters — trim to:)

> pLDDT filters retrieve 2 of 10 graded ligandable IDRs; no descriptor ranks them

(78 characters.)

## New limitation, to join the existing list

> The descriptor analysis of §3.5 rests on ten regions. Its confidence
> intervals are about +/- 0.17 wide, so it excludes a descriptor accurate
> enough for triage and not a weak signal; it uses one AlphaFold DB release
> (v6) and one filter family; and the DisProt control inherits whatever
> provenance bias literature-curated disorder annotation carries, the same
> caveat we raise for Table 1 itself.

## Cover letter — one sentence to add to the contribution paragraph

> Because the graded set exists, we were also able to test whether the public
> descriptor layer that computational triage of disordered targets relies on
> carries any signal about these sites: it does not, and the disorder filter
> used to select candidate regions retrieves two of our ten graded regions and
> under a quarter of 511 experimentally evidenced DisProt regions.

## References needed for §3.5 (fields to be taken from the resources' own citation pages, never from recall)

1. AlphaFold Protein Structure Database — the database paper, for the pLDDT
   values and model release v6.
2. AlphaFold2 — the method paper, for pLDDT as a confidence measure.
3. DisProt — the current database paper, for the control regions and evidence
   codes.
4. UniProtKB — the current database paper, for sequences, the reviewed human
   proteome and the two feature-derived ranges (p53 TAD1, amyloid-beta 42).

Each of the four is a standard citation, but none of their bibliographic fields
may be filled in from memory; fetch each from the resource's own "how to cite"
page or from PubMed before the edit, per the project's standing rule.
