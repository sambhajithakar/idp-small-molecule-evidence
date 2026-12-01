# IDR-Ligandability: a small, graded benchmark

A method that claims to find where a small molecule engages an intrinsically
disordered region has had nothing to be scored against. There is no labelled set,
because the published evidence is thin and uneven and most of it does not survive
a look at its controls. This directory is an attempt at the smallest honest
version of one: **18 labelled regions over 11 proteins**, every label traceable to
a primary source that was read in full and graded under six declared controls, with
a stated baseline and a runnable scorer.

It is deliberately small. Do not use it to train. Use it to find out whether a
method does better than the tools the field already reaches for.

## The task

Given a protein (sequence, and optionally its AlphaFold model), rank candidate
residue ranges by the probability that a small molecule engages them with graded
experimental evidence. Output one row per candidate region:

```
uniprot,start,end,score
P10275,330,448,0.91
```

Only the ranking within a protein is used. Residue numbering is UniProtKB
canonical, 1-based, inclusive.

## The protocol

**Leave-one-target-out.** With 18 labels on 11 proteins a train/test split is not credible. A
method is scored on a held-out target, and it must not have used any publication
about that target. No harness can check this, so `evaluate.py` only records the
protocol you declare, and a paper reporting a score here should say in words how
the held-out target was kept out. A method that read the paper behind a label is
not being tested on it.

## The baselines, which are this project's own negative results

| Baseline | What it is | Score |
|---|---|---|
| pLDDT disorder filter | a residue is disordered below pLDDT 50; maximal runs of >= 30 residues are the candidate regions; retrieved at >= 50% coverage | see `baselines.md` |
| 14 apo-side descriptors | mean/min pLDDT, fraction below 50, distance to the nearest pLDDT >= 70, and ten composition descriptors, each used as the ranking score | see `baselines.md` |

Both are reported in `baselines.md` with the run that produced them, against a
length-matched control arm of experimentally evidenced disorder regions. Beating
them is the bar. They are low bars, which is the point of publishing them.

## The negatives, and why they are weak

`labels_negative.csv` holds 358 regions annotated as disordered with
experimental evidence for which **no** small-molecule interaction is reported.
It is the descriptor test's own cleaned control arm: DisProt human disorder
regions with a non-predicted evidence code, deduplicated on (accession, start,
end), with every region on a protein that carries a positive label removed, so
no protein appears on both sides. The list is `../descriptor-test/data-rerun/
control-regions-clean.txt`, which is the reproducible artefact because DisProt's
`release=current` returns no release identifier and the query cannot be pinned.
Absence of a report is not evidence of absence, so a hit on this arm is not proof
of error. `evaluate.py` reports the negative arm separately and never folds it
into a headline number. Anyone combining the two into one AUC is overstating what
the data support.

## Scoring

```
python3 evaluate.py your_predictions.csv --protocol loto
```

Metrics: Retrieval@0.5, mean IoU and Rank-1 hit, each with a 10,000-resample
bootstrap 95% interval over labelled regions. With n = 18 the intervals are wide,
by about +/- 0.15 on a proportion near 0.5. **Quote the interval, not the point
estimate**, and treat a few percentage points as noise.

## Provenance and what would improve it

Labels come from the graded table of the accompanying paper; `make_labels.py`
writes them out explicitly so the set can be inspected rather than trusted. Each
label's evidence, assay and control status is in `../data/02-table1-graded-evidence-entries.csv`.

The honest limitations:

- **18 labels on 11 proteins.** This bounds what can be claimed. It excludes a
  triage-usable descriptor (AUC >= 0.8); it does not exclude a weak effect.
- **Eight of the 18 lie on two proteins** (five on c-Myc, three on
  alpha-synuclein), so the effective sample is smaller than the label count.
  Score per protein, not per label. The December 2026 descriptor re-run makes this
  concrete: a signal that looked real across all 17 testable labels vanished
  entirely when the set was restricted to one label per protein.
- **Five labels nest inside another label.** The three c-Myc site labels lie
  inside the bHLHZip region and the two alpha-synuclein site labels inside
  `aSyn-full`. They are kept as separate rows because they are separately mapped
  to the residue, and the nesting is stated in each row's note. A method that
  predicts one broad region per protein will be credited with its nested labels;
  report both the per-label and the per-protein number so this is visible.
- **Literature provenance.** The labels are where people looked, which is not a
  random sample of where ligands bind. A method that learns "famous disordered
  oncology target" would score well here for the wrong reason.
- **Region granularity varies.** Tau is labelled as a whole 758-residue protein
  and the TREX1 loop as 12 residues. Length-matched comparisons exclude the
  extremes; `evaluate.py` does not, and reports per-label results so this is
  visible.
- **Negatives are weak**, as above.

Growing it is the obvious next step, and the cost is not searching but reading:
every pair added so far required a full-text read to check six controls, and the
rounds that produced these 18 labels also left 8 pairs that could still only be
graded from abstracts. Those 8 are listed in the paper's Supporting Information
Section S10 and are **not** in this label set.

The December 2026 round is a warning about *how* to grow it. The paper projected
that two more labels would carry its compositional descriptor direction across the
correction threshold; five were added, and the direction weakened instead. The five
were further sites on proteins already in the set. More labels of that kind will
not settle anything. **What this benchmark needs is labelled proteins, not labelled
sites.**

## A worked example, and why it is a cautionary one

`example_predictions_oracle.csv` is an **oracle**: it simply predicts the labelled
regions back. Run it and it scores near the ceiling.

```
python3 evaluate.py example_predictions_oracle.csv
```

It is shipped for two reasons. It shows the harness runs, and it shows what
leakage looks like — a method that has read the papers behind the labels will
produce something close to this and will mean nothing by it. One label still
misses (MYC C171, because the oracle file omits that row), which is what a real
miss prints like. If your own numbers look like the oracle's, suspect leakage
before you believe them.

## Licence

Same as the rest of the repository: MIT for code, CC BY 4.0 for data.
