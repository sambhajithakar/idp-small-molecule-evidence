# CRAG vs a single holistic grader at n=22 — the tie holds

Written 2 Dec 2026, after the run. The expectation recorded in
`extension-prespec-dec02.md` before any paper was fetched was: *the tie will hold.*
It held. This file is the honest record, including every deviation.

## The decision rule, as pre-specified

Two graders on the same items are compared by **McNemar's exact test on the
discordant pairs**, not by comparing two accuracies. A difference in raw
accuracy with no discordance to support it is not a difference.

## Result

| set | holistic (llm-large) | CRAG | discordant b / c | McNemar exact, two-sided |
|---|---|---|---|---|
| n=22 (pre-specified) | 16/22 (73%) | 17/22 (77%) | 1 / 2 | **p = 1.00** |
| n=19 (archived subset) | 15/19 | 15/19 | 1 / 1 | p = 1.00 |
| n=3 (new units only) | 1/3 | 2/3 | 0 / 1 | p = 1.00 |

Wilson 95% CIs overlap almost completely: holistic 52–87%, CRAG 57–90%.
Cohen's κ 0.45 vs 0.51. Baselines on the same 22: always-B 14/22 (64%),
keyword rules 15/22 (68%).

**So: CRAG does not beat a single holistic agent on tier accuracy at n=22.**
Three units separate them in total, in both directions. Nothing here licenses
the sentence "the multi-agent architecture is more accurate", and it will not
be written.

The three discordant units, in full:

| unit | gold | holistic | CRAG | who was right |
|---|---|---|---|---|
| U15 | A | A | B | holistic |
| U17 | A | B | A | CRAG |
| U34 | B | C | B | CRAG |

## What CRAG does have that the holistic grader cannot produce

The blocking-criterion census over the 22 units — the named reason each unit
fell short of the next tier up. A holistic grader returns a tier and never has
to say what was missing:

| count | blocking criterion |
|---|---|
| 8 | no residue-level map |
| 5 | map unconfirmed |
| 4 | mutagenesis readout is not binding |
| 3 | none (Tier A) |
| 1 | not a drug-like ligand |
| 1 | no direct binding measurement |

17 of 22 units are blocked by one of the three map-related criteria. That is a
measurement of what the field omits, and it is the same shortfall
`idp-tier-a-ceiling-is-the-fields-dec01` found by hand. It is a descriptive
census, not a hypothesis test, and carries no p-value.

## Deviations and limits, all of them

1. **The 19 archived gradings were reused, not re-graded.** Only U34–U36 were
   graded fresh. Model output is non-deterministic, so a full re-grade could
   move the 19 by a unit or two in either direction. The n=19 line above is
   therefore not an independent replication of the earlier run; it is the
   earlier run.
2. **One vocabulary normalisation.** My criterion-agent prompt asked for
   `confirmation: "mutagenesis-binding-readout"`; the resolver's published
   vocabulary is `"mutagenesis-binding"`. The two were mapped as identical
   before the resolver ran. It changed no tier: the only unit carrying that
   value (U36) exits at `no_residue_level_map`, upstream of the clause.
3. **The benchmark ceiling is 22 of 33 Table 1 rows, and it is set by open
   access, not by effort.** The 11 excluded rows have at least one source paper
   that PubMed Central does not serve. Row 3 was excluded because its source is
   a bioRxiv preprint whose full text the preprint tool does not return —
   excluded rather than admitted on four papers out of five, to keep the corpus
   rule unbent.
4. **The gold set can be right while the corpus cannot show it.** On U35
   (Aβ42 monomer) both graders returned C and both were counted wrong against
   gold B. The criterion agents independently found that the two supplied papers
   contain *no* direct binding measurement for homotaurine or scyllo-inositol —
   one is replica-exchange MD, the other a urea-denaturation NMR study with no
   ligand. If that is correct, gold B rests on evidence outside the supplied
   papers, and this unit measures corpus truncation rather than grader error.
   U35 is already flagged "treat separately" in Table 1. **The disagreement is
   therefore not evidence that the graders are wrong, and not evidence that the
   gold is wrong.** It is unresolvable from the open-access corpus and is
   reported as such.
5. Every one of the 44 quotes (22 units x 2 arms) was verified verbatim against
   the corpus by script. No fabricated quote in either arm.

## What this does to the paper's claim

The claim that can be made is: *a criterion-resolved multi-agent grader matches
a single holistic grader on tier accuracy (17/22 vs 16/22, McNemar p = 1.00)
while additionally returning the criterion that blocks each unit, which is what
yields the field-level census.* The accuracy claim is a non-inferiority
observation on 22 units with wide CIs, not a win.
