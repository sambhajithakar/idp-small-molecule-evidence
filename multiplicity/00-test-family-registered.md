# The test family for the new sections, registered, and the corrected values

2 December 2026. Written in response to the objection that a reviewer will apply
a multiplicity correction we did not, and that after one only a single test
survives. The second half of that objection turns out to be **wrong in our own
disfavour**: under the family the paper itself names, two tests survive
Bonferroni, not one, and the manuscript currently understates its own result.
What correction does kill is a different claim, and that is stated below too.

## 1. The families, defined before the corrections were computed

A single correction across every test in §3.6 would pool tests of unrelated
hypotheses, which is not conservative so much as arbitrary. The tests divide
into four families by the question each is evidence about:

| family | question | n tests |
|---|---|---|
| **A** | does any apo-side descriptor, published predictor or learned representation identify the graded regions? | 13 |
| **B** | does a one-parameter composition baseline separate the graded regions from the control arm, and does the trained predictor? | 12 |
| **C** | how strongly does region length separate the two arms? | 2 |
| **D** | where do the graded labels sit against same-protein windows? | in A |

**Family A is a family of nulls, and that matters.** Its smallest raw p is
0.082; Bonferroni at 13 takes it to 1.000 and Benjamini–Hochberg to 0.621.
Correcting a family of nulls can only make them more null, so **the multiplicity
objection has no purchase on the negative results of §3.6** — the descriptor
null, the predictor null and the ESM null are unaffected by any correction. It
bites only on the positives, which is family B, and that is where we apply it.

**Family B is 3 arms × 4 metrics = 12**, exactly as `02-results.md` already
names it. The aromatic arm was chosen *after* seeing which of the three arms
separated, so the family is all twelve and not the four metrics of one arm. That
is the stricter reading and the one we use.

## 2. Family B, corrected

m = 12. Benjamini–Hochberg at the same m beside it.

| test | raw p | Bonferroni | BH q | Bonf < 0.05 | BH < 0.05 |
|---|---|---|---|---|---|
| Aromatic / mean coverage | 0.0003 | **0.0036** | **0.0036** | yes | yes |
| Aromatic / within-protein percentile | 0.0024 | **0.0288** | **0.0100** | **yes** | yes |
| Hydropathy / within-protein percentile | 0.0025 | **0.0300** | **0.0100** | **yes** | yes |
| Aromatic / any-overlap | 0.0104 | 0.1248 | 0.0312 | no | yes |
| Hydropathy / mean coverage | 0.0215 | 0.2580 | 0.0516 | no | no |
| DIRseq / mean coverage | 0.1750 | 1.000 | 0.3429 | no | no |
| Hydropathy / retrieval | 0.2000 | 1.000 | 0.3429 | no | no |
| DIRseq / retrieval | 0.3200 | 1.000 | 0.4800 | no | no |
| DIRseq / within-protein percentile | 0.4020 | 1.000 | 0.5360 | no | no |
| Hydropathy / any-overlap | 0.8100 | 1.000 | 0.8945 | no | no |
| DIRseq / any-overlap | 0.8200 | 1.000 | 0.8945 | no | no |
| Aromatic / retrieval | 1.0000 | 1.000 | 1.000 | no | no |

## 3. Two printed claims this corrects

**(a) "Only the aromatic coverage result survives Bonferroni at 12" is wrong.**
It appears in `headtohead-dec02/02-results.md` limit 4 and, as "only the aromatic
coverage result survives correction for that number", in §3.6. The aromatic
within-protein percentile at 0.0024 gives 0.0288, which survives. **Two of the
aromatic arm's three granularity-neutral metrics survive Bonferroni, not one.**
Our own result is stronger than we printed it.

**(b) What correction does kill is the comparison on the percentile metric.**
The hydropathy percentile at 0.0025 gives 0.0300 and survives too. So after
correction, **mean coverage is the only metric on which the aromatic arm is
distinguishable from the hydropathy arm**; on the percentile metric both
composition baselines clear correction and the sentence "the aromatic baseline
is the only arm that separates labels from controls on all three
granularity-neutral metrics" must not be read as a statement about corrected
significance. It is true of raw p-values at 0.05 and we should say which.

## 4. Family C, and the length figure

| test | raw p | Bonferroni (m = 2) |
|---|---|---|
| length AUROC, all 20 labels | 0.07 | 0.14 |
| length AUROC, 17 non-degenerate labels | 0.004 | 0.008 |

The 17-label figure survives its own family's correction, which does not change
the reading already agreed: that subset is selected partly on the feature under
test, since the non-degeneracy rule removes three of the four longest labels, so
the all-twenty figure stays the headline and remains non-significant.

## 5. A whole-section correction, for the reader who wants one

m = 28 over every test in §3.6. Bonferroni leaves **one** survivor, the aromatic
mean coverage result at 0.0084. BH leaves four: aromatic coverage (q 0.0084),
aromatic percentile (0.0233), hydropathy percentile (0.0233) and the 17-label
length figure (0.0280). We print this because a reviewer will do it, and because
it is the version under which the objection as stated — one surviving test — is
correct. It is also the version that pools unrelated hypotheses, which is why it
is not the registered family.

## 6. What to print, and what this does to the grade

The honest summary is three sentences, and none of them is softer than the data:
the §3.6 negatives are unaffected by any correction because they are nulls; the
aromatic positive survives Bonferroni on two of four metrics under its own
twelve-test family and on one under a whole-section correction; and after
correction only mean coverage distinguishes the aromatic arm from the hydropathy
arm. **The grade does not move on this.** Pre-registering the family and
printing corrected values removes a reviewer's objection; it does not add a
finding, and the surviving effect still rests on 20 labels from 13 proteins.
