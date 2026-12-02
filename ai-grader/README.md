# ai-grader-dec02 — an LLM evidence grader benchmarked against the hand-graded table

Run on 2 December 2026. Read `findings-2026-12-02.md` first; it carries the
numbers and the two things that need an author decision. `options-2026-12-02.md`
is the judgement on every AI option considered, including the ones to refuse.

## Reproduce
```
python3 score.py runs/llm-large runs/llm-small runs/judge-large runs/judge-small runs/ma-2agent -o results-2026-12-02.md
python3 judge.py runs/llm-large -o /tmp/check          # decomposed arm from one grader's fields
python3 judge_ma.py -o /tmp/check-ma                   # two independent criterion agents + rule judge
```

## Files
- `rubric-v1.md` — the grading rule, with every protein, compound and paper
  removed. Frozen before any model was run; not edited after.
- `criterion-protocol.md` — what each criterion agent was asked, frozen likewise.
- `corpus/` — 22 full texts, all open in PubMed Central, named by DOI. Served by
  the PMC full-text tool; **no Supporting Information**, so a field absent here
  is not necessarily absent from the paper.
- `units-blind.json` — 19 units (target + compounds + papers), gold tier removed.
  This is what the graders saw.
- `gold.json` — the Table 1 tier per unit, plus `flagged_in_table1` for the three
  rows whose Tier cell carries a qualifier about the assignment itself.
- `baseline_rules.py` — non-AI keyword baseline.
- `score.py` — scorer. Checks every `decisive_quote` verbatim against the corpus,
  so a fabricated quote is counted rather than trusted.
- `runs/` — one directory per arm, plus the two criterion agents' raw answers.

## What it is not
n = 19. The LLM arms beat the keyword baseline in direction only; the confidence
intervals overlap. Nothing here changes the paper's descriptor null or the
five-Tier-A ceiling.
