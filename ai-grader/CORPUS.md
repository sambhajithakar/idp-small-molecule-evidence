# Why the full texts are not in this repository

Both the grader benchmark (`ai-grader/`) and the field screen (`field-screen/`)
were run over published full texts retrieved from PubMed Central. Those texts are
the publishers' content, so **they are not redistributed here.** What is shipped
instead is everything needed to rebuild the corpus and check our work:

- `ai-grader/corpus-manifest.json` — the 22 papers of the grader benchmark, by
  title and DOI, with the filename each was stored under.
- `field-screen/fulltext-manifest.json` — the 132 papers of the screen, by PMC
  identifier, title and DOI.
- `field-screen/harvest/01-pool.json` — the nine queries and all 623 PMIDs.
- `field-screen/harvest/01b-sample.json` — the seeded sample and the exact call
  that drew it, so the sample reproduces.

Every paper is open access in PubMed Central and can be fetched by its PMC
identifier. No publisher website was accessed at any point in this work.

The agents' own answers *are* here in full (`ai-grader/runs/`,
`field-screen/screened-json/`), each with the sentence it was read from, so any
figure we report can be recomputed, or disputed, without refetching anything.
