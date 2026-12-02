# CRAG — Criterion-Resolved Agent Grading

A described architecture for grading the evidence behind a published
protein–small-molecule binding claim, built and run on 2 December 2026. Code:
`judge4.py` (the resolver), `runs/ma-*.json` (the agents' answers),
`score.py` (the evaluation), `criterion-protocol.md` (what each agent was asked,
frozen before the run).

## 1. The problem the architecture is for

Grading an evidence claim is not one judgement. Our own rule (§2.1) is a
conjunction of four independent questions — is the ligand in scope, is there a
residue-level map and is it confirmed, is the map pH-controlled, and for a
covalent compound is there a reactivity-matched control — and in practice a
human curator answers them one at a time, from different parts of a paper, and
only then composes a tier. A single holistic grader collapses that into one
opaque call: it returns a tier, and if the tier is wrong there is nothing to
inspect but prose.

## 2. The architecture

**Four criterion agents.** Each receives the full texts for one unit and the
definition of **one** field, and returns that field plus the verbatim sentence it
was read from. Each is isolated: no agent sees the grading rubric, the gold
tiers, the manuscript, project memory, the web, or another agent's answers. The
four criteria are `eligibility` (ligand class and whether any direct binding
measurement exists), `map_confirmation` (residue map present; confirmation by
mutagenesis-with-a-binding-readout, by a structure of the complex, by mutagenesis
with some other readout, or none), `ph_control` (pH control reported; the pH of
the map and of the affinity measurement, and whether they differ), and
`covalent` (covalent or not; reactivity-matched negative control reported or not).

**No agent assigns a tier.** That is the design constraint that makes the rest
work: the agents locate and quote, and composition is not theirs to do.

**A deterministic resolver.** `judge4.py` applies the published rule to the four
answers in a fixed order and returns *two* things: the tier, and the
**blocking criterion** — the named reason the unit did not reach the next tier
up (`no_residue_level_map`, `map_unconfirmed`,
`mutagenesis_readout_is_not_binding`, `covalent_without_reactivity_matched_control`,
`no_direct_binding_measurement`, `not_drug_like_ligand`). Because the resolver is
code, a grade is reproducible from the agents' JSON without re-running any model,
and the trace of which rule fired is stored with each unit.

**Explicit unavailability.** If a criterion agent's answer file is absent, the
rules that depend on it are recorded as `rule_unavailable:<criterion>` rather
than assumed. A partial system says so instead of guessing.

## 3. What it measures that a single grader cannot

A holistic grader never has to name what a paper was missing, so it cannot be
aggregated. CRAG's blocking criteria can. Over the 19 benchmark units:

| Blocking criterion | Units |
|---|---|
| no residue-level map | 6 |
| map present but unconfirmed | 5 |
| **mutagenesis present, readout is not binding** | **4** |
| none — Tier A | 3 |
| ligand not drug-like | 1 |

And the derived rates, each produced mechanically from the agents' answers:

- **Of the 7 units with mutagenesis at the mapped site, 3 read out binding —
  43% (Wilson 95% CI 16–75%).** This is the quantified form of the Tier A
  ceiling: the field does mutate the residues it maps, and then measures
  something else.
- **Of the 13 units with a residue-level map, 1 reports a pH control — 8%
  (CI 1–33%).** In 4 further units the map and the affinity were measured at
  different pH.
- **Of the 4 covalent units, 1 reports a reactivity-matched negative control.**

These are small-n numbers on a curated set, and the paper must print them as
such. They are reported here because the architecture, not a reader's memory, is
what produced them.

## 4. Measured against the single-agent baseline

Honest comparison, same 19 units, same gold tiers:

| System | Agreement | κ | Over-graded | Errors |
|---|---|---|---|---|
| Keyword rules (no model) | 13/19 (68%) | 0.47 | 3 | — |
| Single holistic agent, larger model | 15/19 (79%) | 0.57 | 1 | U06, U11, U17, U19 |
| Single holistic agent, smaller model | 14/19 (74%) | 0.45 | 1 | +U15 |
| **CRAG, four criterion agents + resolver** | **15/19 (79%)** | **0.57** | **1** | U06, U11, U15, U19 |

**CRAG does not beat the single holistic agent on accuracy.** It matches it, with
a different error set: it recovers the hIAPP row the single agent misses, and
loses the TREX1 row, whose localisation is crystallographic rather than NMR and
whose map agent answered `residue_map: false` while still returning
`confirmation: structure` — a real inconsistency in the agents' answers that the
resolver then propagated. That inconsistency is visible only because the
criteria are separate, which is the architecture's point, and it is the first
thing to fix.

So the claim that can be defended is **not** "multi-agent grading is more
accurate". It is: at equal accuracy, the decomposed system is auditable per
criterion, reproducible without re-running a model, and **yields a
blocking-criterion census that the holistic system cannot produce.** That is the
contribution, and it is also the limit.

## 5. Known defects, recorded rather than fixed quietly

1. The map agent returned `residue_map: false` with `confirmation: structure` for
   the crystallographic unit. The resolver should treat a complex structure as a
   map, and currently does not.
2. The eligibility agent's quote extraction was programmatic and returned one
   degenerate quote (`"c."`).
3. The covalent agent found a reactivity-matched control that the single holistic
   grader missed, so the two arms disagree on a field, not only on a tier. Field
   disagreement between arms is not yet scored; it should be.
4. n = 19 units, drawn from the 19 of 33 Table 1 rows whose every source paper is
   open in PubMed Central. The other 14 rows rest on papers not in the open
   corpus and are outside the benchmark.
