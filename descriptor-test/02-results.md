# Results — do public descriptors see the graded ligandable disordered regions?

Run 30 November 2026. Plan fixed in advance (`00-prespecified-plan.md`);
departures recorded in `03-deviations.md`. Data: AlphaFold DB **model v6** via
the public API, UniProtKB REST, DisProt current release. Sampling seed 20261130
(mulberry32; the Python port in `fetch_af.py` reproduces the JavaScript stream
bit-for-bit — first four draws 0.509038867, 0.454796551, 0.497266912,
0.300615798 in both).

Sets used:
- **Graded set (positives), n = 10**: the Table 1 entries placeable on a
  single-fragment AlphaFold model, ranges as listed in the plan.
- **Proteome background**: 405 reviewed human proteins (of 420 sampled),
  208,799 residues.
- **DisProt control**: 511 experimentally evidenced disorder regions in 196
  human proteins, drawn from 1,482 qualifying regions in 577 proteins
  (`term_namespace = Structural state`, `term_name = disorder`, evidence code
  not prediction / computational / sequence similarity / author statement /
  curator inference, length >= 12).

## 1. The standard AlphaFold disorder filter does not retrieve the graded regions

Pipeline under test: residue disordered at pLDDT < 50; keep maximal disordered
runs of >= 30 residues; a region counts as retrieved if >= 50% of its residues
fall inside such a run.

| Region | Tier | Mechanism | Length | Mean pLDDT | Residues < 50 | Covered by IDR segments | Retrieved |
|---|---|---|---|---|---|---|---|
| MDM2 N-terminal lid | A | pocket-like | 14 | 43.4 | 0.857 | 0.00 | no |
| p27Kip1 (p27-D2) | A | pocket-like / oligomer | 48 | 84.6 | 0.063 | 0.00 | no |
| AR Tau-5 | B | oligomer-stabilising | 119 | 33.7 | 0.983 | 0.97 | yes |
| alpha-synuclein | B | remodelling | 140 | 75.2 | 0.129 | 0.00 | no |
| c-Myc C203/D205 | A | covalent capture | 21 | 64.8 | 0.000 | 0.00 | no |
| p53 TAD1 | B | unresolved | 44 | 49.4 | 0.591 | 0.36 | no |
| NUPR1 | B | unresolved | 82 | 71.0 | 0.000 | 0.00 | no |
| Amyloid-beta 42 | B | remodelling | 42 | 48.8 | 0.619 | 0.62 | yes |
| Tau | B | unresolved | 758 | 49.3 | 0.642 | 0.09 | no |
| TREX1 alpha7-alpha8 loop | A | pocket-like | 12 | 78.1 | 0.000 | 0.00 | no |

**2 of 10 retrieved. Six have zero overlap. Four contain no residue with
pLDDT < 50 at all** (c-Myc C203 window, NUPR1, TREX1 loop; p27-D2 has 3 of 48).
**None of the four Tier A regions is retrieved.** For p27Kip1, alpha-synuclein,
c-Myc and NUPR1 the AlphaFold model contains no qualifying IDR segment anywhere
in the chain.

### Threshold sensitivity, and the control that keeps this honest

The same pipeline, same AlphaFold release, run over the DisProt control regions:

| pLDDT cut | Min segment length | Graded set retrieved (of 10) | DisProt retrieved (of 511) |
|---|---|---|---|
| 50 | 30 | 2 | 119 (23.3%) |
| 50 | 20 | 3 | 154 (30.1%) |
| 50 | 10 | 4 | 203 (39.7%) |
| 50 | 0 | 5 | 238 (46.6%) |
| 60 | 30 | 3 | 199 (38.9%) |
| 60 | 20 | 4 | 253 (49.5%) |
| 60 | 10 | 5 | 320 (62.6%) |
| 60 | 0 | 5 | 340 (66.5%) |
| 70 | 30 | 4 | 271 (53.0%) |
| 70 | 20 | 5 | 323 (63.2%) |
| 70 | 10 | 6 | 382 (74.8%) |
| 70 | 0 | 6 | 391 (76.5%) |

Two things follow, and they pull in different directions.

1. **The filter is weak in general, not only on our set.** At the setting in
   common use (pLDDT < 50, segments >= 30) it recovers under a quarter of
   experimentally evidenced human disorder regions; 323 of 511 have zero
   coverage and 92 of 511 contain no residue below 50.
2. **The graded set is not retrieved better by relaxing the filter.** At the
   most permissive setting tested it still misses 4 of 10 graded regions while
   recovering 76.5% of the control. The difference between 6/10 and 391/511 is
   not significant at n = 10 (Fisher exact, two-sided, p = 0.2592; at the
   standard setting, 2/10 vs 119/511, p = 1.000; Tier A only, 0/4 vs 119/511,
   p = 0.5781), so the honest statement is that the graded regions are retrieved
   **no better than** ordinary annotated disorder, not that they are retrieved
   worse.

## 2. No public descriptor distinguishes ligandable regions from annotated disorder

Fourteen descriptors (definitions in the plan; residue classes declared
explicitly, no published scale used). Each positive is scored against
length-matched control regions (+/- 50% of its length), percentile computed,
and the 10 percentiles tested against Uniform(0,1) by permutation (20,000),
with a 10,000-resample bootstrap CI of the mean percentile and
Benjamini-Hochberg across the 14 descriptors. The mean percentile is the
AUC-equivalent: 0.5 is no discrimination.

| Descriptor | Mean percentile (AUC-equiv.) | 95% CI | p | q (BH) |
|---|---|---|---|---|
| mean pLDDT | 0.512 | 0.341–0.681 | 0.893 | 0.916 |
| min pLDDT | 0.524 | 0.373–0.665 | 0.795 | 0.916 |
| fraction of residues pLDDT < 50 | 0.440 | 0.276–0.616 | 0.517 | 0.719 |
| distance to nearest pLDDT >= 70 | 0.444 | 0.338–0.586 | 0.548 | 0.719 |
| net charge per residue | 0.447 | 0.298–0.609 | 0.565 | 0.719 |
| fraction charged | 0.345 | 0.207–0.494 | 0.095 | 0.405 |
| fraction aromatic | 0.688 | 0.544–0.821 | 0.040 | 0.405 |
| fraction hydrophobic | 0.625 | 0.412–0.810 | 0.174 | 0.405 |
| fraction proline | 0.634 | 0.461–0.782 | 0.144 | 0.405 |
| fraction glycine | 0.627 | 0.433–0.801 | 0.165 | 0.405 |
| fraction polar (S,T,N,Q) | 0.433 | 0.257–0.623 | 0.472 | 0.719 |
| composition entropy | 0.510 | 0.349–0.667 | 0.916 | 0.916 |
| max hydrophobic fraction, 12-residue window | 0.564 | 0.350–0.763 | 0.497 | 0.719 |
| mean hydrophobic run length | 0.648 | 0.436–0.834 | 0.103 | 0.405 |

**Nothing survives correction.** The largest raw effect is aromatic content
(0.688, p = 0.040, q = 0.405), the direction expected from the aromatic-cluster
mechanism in p27Kip1 and AR, but it is not significant here and is the kind of
single-descriptor result that n = 10 generates by chance. Per-region mean-pLDDT
percentiles span 0.06 (AR Tau-5) to 0.84 (p27Kip1): the graded set is spread
across the whole control distribution rather than occupying a corner of it.

**Power.** With 10 positives the bootstrap CIs are about +/- 0.17 wide. This
result excludes a descriptor usable for triage (AUC >= 0.8); it does not
exclude a weak effect, and it is not a claim of equivalence.

## 3. What this does to the manuscript's "abuts a folded domain" claim

Eight of the ten graded regions contain at least one residue with pLDDT >= 70,
so by this measure almost all of them sit against confident structure — but so
do a third of the DisProt control regions, and the percentile comparison is
null (0.444, q = 0.719). Against the fully-disordered background first used
(windows lying entirely inside pLDDT < 50 segments) the same descriptor looked
strongly discriminative (mean percentile 0.072, q = 0.0002) — that comparison
is **circular**, because the background was defined to exclude folded-adjacent
windows, and it is reported here only so the artefact is on record.

The manuscript's claim therefore stands as a description of the two
crystallographically resolved cases and must **not** be promoted to a
predictive feature. Folded adjacency does not separate ligandable disorder from
disorder in general.

## 4. Summary

- The disorder filter that an IDR triage pipeline starts from recovers 2 of the
  10 graded ligandable regions and none of the four Tier A regions, and under a
  quarter of 511 experimentally evidenced human disorder regions.
- Relaxing the filter recovers the control set (76.5%) but still misses 4 of
  the 10 graded regions.
- None of 14 public apo-side descriptors — AlphaFold confidence, folded
  adjacency, twelve composition descriptors — distinguishes the graded
  ligandable regions from length-matched experimentally annotated disorder
  (all q >= 0.40, n = 10).
- Consequence: there is no cheap public prior for IDR ligandability to put in
  front of an ensemble calculation, and the region-selection step that every
  such pipeline begins with is itself unreliable. This is a negative result and
  is reported as one.
