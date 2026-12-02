# One canonical framing for the length confound, and length in the released files

2 December 2026. Three framings of the same quantity were circulated in one
morning and produced 0.168, 0.611 and 0.70. This file fixes one, so that no
later thread and no reader of the released benchmark has to guess which.

## The canonical framing

**Per-region, label as the positive class, ties at half, and the orientation
stated in the same breath as the number.**

| population | AUROC, longer = label | oriented, shorter = label |
|---|---|---|
| **20 labels vs 358 controls — the headline** | **0.381** | **0.619** |
| 17 non-degenerate vs 358 | 0.296 | 0.704 |
| 20 vs 348 non-degenerate | 0.389 | 0.611 |
| 17 non-degenerate vs 348 | 0.304 | 0.696 |
| 19 labels, tau excluded, vs 358 | 0.349 | 0.651 |

Reproduced by three parties to three decimals. The headline is the all-twenty
row, at two-sided permutation p 0.0715 over 20,000 shuffles, **not
significant**. The seventeen-label row is higher because the non-degeneracy rule
removes `asyn-full` (140), `nupr1` (82) and `tau-full` (758) — three of the four
longest labels — so that subset is selected partly on the feature under test and
is printed as a subset with the rule named, never as the headline.

## Three things never to print

1. **A bare figure with no orientation.** 0.381 and 0.619 are the same result.
2. **A refitted direction on this one feature.** Mean region length is 74.2
   residues for labels against 74.7 for controls, so a fitted mean-difference
   direction is within noise of zero, its sign flips on 24 of 205 held-out
   proteins, and the pooled score measures that instability. It returned 0.168
   and it is an artefact. `esm-arm/score.py` now scores one-parameter arms
   plainly and prints a direction-stability diagnostic; `esm-arm/03-correction.md`
   has the full account.
3. **A detection floor without its tail convention.** On this group structure the
   protein-level null gives 0.628 / 0.664 / 0.691 / 0.724 at the 90th / 95th /
   97.5th / 99th percentiles. "About 0.69, protein-level, two-sided" is correct;
   "0.698" bare reads as one-sided.

## Length now travels with the released files

`descriptor-test-nov30/label-set-canonical-dec02.csv` had start and end but no
length column, while `dirseq-eval-dec02/02-controls-s15.csv` already carried `L`
— an asymmetry that invited exactly the confusion above. A derived **`length`**
column has been added to the label file after `end` (backup in
`.bak-dec02-lengthcol/`). Nothing else changed: all 20 rows and every other
field were diffed field by field, 0 unexpected changes, and every length was
checked to equal end − start + 1. Only CSV quoting of one free-text field
differs, which does not change a parsed value.

**The rule this enforces:** any result scored on these 378 regions is printed
with the length figure beside it, including ours, because on this set one trivial
feature is informative in a direction the construction explains — a graded label
is a mapped site, as short as the mutagenesis that confirmed it, while a control
is a whole predicted disordered segment.
