# Automated novelty / impact / scope audit

Generated 2026-12-01 by `audit-automation/audit.py`. Read-only: no manuscript file is modified. Rules come from `audit_config.json`.

## Verdict

Target venue for this run: **Journal of Chemical Information and Modeling - Article** (Article, gate: direct).

**0 item(s) to clear before submission there.** Counts the target venue's own scope and format failures, uncited required citations, live overclaims, missing required impact levers and HIGH literature rows.

## 1. Manuscript as measured

| Quantity | Value |
|---|---|
| Title | 10 words |
| Abstract | 357 words |
| Keywords | 10 |
| Highlights | 5 bullets, longest 81 chars |
| Body length | 31389 words |
| Display items | 3 (3 tables, 0 figures; graphical abstract counted separately) |
| References | 104 listed, 104 cited in the prose |
| Authors | 2 |
| Graphical abstract | 3984x1593 px |

## 2. Venue scope and format fit

| Venue | Type | Gate | Experimental data | Fails | Verdict |
|---|---|---|---|---|---|
| Pharmacology & Therapeutics | Review (reviews only) | proposal | not required | 1 | 1 rule(s) to fix |
| Drug Discovery Today - Keynote Review (Informatics) | Keynote Review | proposal | not required | 3 | 3 rule(s) to fix |
| International Journal of Biological Macromolecules - Review | Review | direct | not required | 1 | 1 rule(s) to fix |
| Journal of Molecular Biology - Full Length Article (DROPPED 30 Nov 2026) | Full Length Article | direct | required | 4 | 4 rule(s) to fix |
| Journal of Chemical Information and Modeling - Article **<- target** | Article | direct | not required | 0 | fits as measured |

### 2.1 Pharmacology & Therapeutics

Q1 Pharmacology x2, SJR 3.837 (Scimago 2025) · Elsevier · APC: hybrid; DOAJ absent; no charge on the subscription route

Route: Reviews are invited, but the Editors consider proposals: send the P&T Review Proposal form/template to the editorial office.

| Rule | Result | Detail |
|---|---|---|
| Abstract <= 250 words | FAIL | 357 words - **107 over** |
| Scope vocabulary present (title + abstract + introduction) | PASS | matched: drug target, druggab, drug discovery |
| Graphical abstract >= 1328 px wide, longest side horizontal | PASS | 3984x1593 px |

No word limit stated in the guide (could not be verified). The paper must be framed as pharmacology: how disordered proteins can be exploited as drug targets.

Source: journal-search-nov30/no-experiment-journals-2026-11-30.md

### 2.2 Drug Discovery Today - Keynote Review (Informatics)

Q1 Drug Discovery, Q1 Pharmacology, SJR 1.927 (Scimago 2025) · Elsevier · APC: hybrid; DOAJ absent

Route: Submission is by invitation only; send a 100-200 word proposal first. Author biography and photograph required.

| Rule | Result | Detail |
|---|---|---|
| Body length <= 7000 words | FAIL | 31389 words - **24389 over** |
| References <= 100 references | FAIL | 104 references - **4 over** |
| Display items <= 7 items | PASS | 3 items |
| Abstract <= 100 words | FAIL | 357 words - **257 over** |
| Longest highlight <= 85 chars | PASS | 81 chars |
| Highlights 4-5 bullets | PASS | 5 bullets |
| Scope vocabulary present (title + abstract + introduction) | PASS | matched: computational, machine learning, informatic, predict |
| Graphical abstract >= 1328 px wide, longest side horizontal | PASS | 3984x1593 px |

Also needs a 25-30 word teaser. The hardest limit for this manuscript is 7000 words.

Source: journal-search-nov30/no-experiment-journals-2026-11-30.md

### 2.3 International Journal of Biological Macromolecules - Review

Q1 Biochemistry, Q1 Structural Biology (Mol Biol Q2), SJR 1.287 (Scimago 2025) · Elsevier · APC: hybrid; DOAJ absent

Route: Direct submission, no proposal. Cover letter must carry each author's contribution and the corresponding author's CV; the corresponding author must not be a doctoral student.

| Rule | Result | Detail |
|---|---|---|
| References <= 150 references | PASS | 104 references |
| Authors <= 5 authors | PASS | 2 authors |
| Title ends with ': A Review.' | FAIL | title ends 'ered Cancer Proteins' |
| Title names a macromolecule | PASS | matched: protein |
| Scope vocabulary present (title + abstract + introduction) | PASS | matched: structure, mechanism, conformation |
| Graphical abstract >= 1328 px wide, longest side horizontal | PASS | 3984x1593 px |

Scope demands a named biological macromolecule, named in the title, and refuses papers whose primary objective is evaluating a drug/ligand/inhibitor rather than advancing understanding of the macromolecule. A descriptive literature summary alone is not sufficient.

Source: journal-search-nov30/no-experiment-journals-2026-11-30.md

### 2.4 Journal of Molecular Biology - Full Length Article (DROPPED 30 Nov 2026)

Q1 · Elsevier · APC: hybrid

Route: Dropped on 30 Nov 2026: the guide asks for computational work in combination with experimental studies, and this work has none. Kept here so the earlier format checks stay reproducible.

| Rule | Result | Detail |
|---|---|---|
| Body length <= 15000 words | FAIL | 31389 words - **16389 over** |
| Display items <= 4 items | PASS | 3 items |
| Abstract <= 250 words | FAIL | 357 words - **107 over** |
| Keywords <= 7 keywords | FAIL | 10 keywords - **3 over** |
| Longest highlight <= 85 chars | PASS | 81 chars |
| Highlights 3-5 bullets | PASS | 5 bullets |
| Experimental data requirement | FAIL | this venue asks for experimental work; this manuscript has none |
| Graphical abstract >= 1328 px wide, longest side horizontal | PASS | 3984x1593 px |

words_max and display_items_max were referee-perception flags, not hard limits.

Source: manuscript/jmb-guide-compliance.md (Guide for Authors printed 25/10/2026)

### 2.5 Journal of Chemical Information and Modeling - Article

Q1 · ACS · APC: hybrid; the subscription route costs nothing

Route: Direct submission. Reviews and Perspectives need an accepted proposal; Articles do not.

| Rule | Result | Detail |
|---|---|---|
| Keywords <= 10 keywords | PASS | 10 keywords |
| Title <= 12 words | PASS | 10 words |
| Abstract <= 4 sentences | PASS | 4 sentences |
| Keywords >= 8 | PASS | 10 keywords |
| Scope vocabulary present (title + abstract + introduction) | PASS | matched: machine learning, drug discovery, computational |
| Graphical abstract >= 1328 px wide, longest side horizontal | PASS | 3984x1593 px |

From the JCIM Author Guidelines dated 9 November 2026 (author-supplied PDF, read 30 Nov 2026). The guide states word limits for Perspectives (~10,000), Reviews (~10,000-20,000), Letters (~3,500) and Application Notes (4,000) and STATES NONE FOR ARTICLES, so no words_max is set here. No reference limit for Articles. Abstract: 'an abstract of 3-4 sentences is required' - a sentence count, not a word count. Title 'preferably 12 words or fewer'. Keywords '~8-10'. AI use must be disclosed in the Acknowledgments, with protocol-level detail in the Methods for substantial use. Data Availability Statement required at submission (ACS Research Data Policy Level 2). Highlights are not a JCIM component. The live scope risk is the clause 'applications with experimental validation', which attaches to new methodologies; the PWTP score is therefore specified as a negative control and not offered as a method.

Source: journal-search-nov30/jcim-scope-read-nov30.md; author-supplied jcisd8_authguide.pdf dated 9 Nov 2026

## 3. Required citations

| DOI | Paper | Cited? | Why it is required |
|---|---|---|---|
| 10.1016/j.sbi.2026.103236 | Lohr/Karunanithy/Heller COSB 2026 (BMRB+BindingDB gap) | yes | overlaps claim 4 (database negative result); must be credited, not re-discovered |
| 10.1021/jacs.6c05891 | Louet/Hummer/Vendruscolo JACS 2026 (binding paths) | yes | published non-pocket framework; counter-example to 'every' in the abstract |
| 10.1021/acs.chemrev.4c00969 | Sun/Lai Chem Rev 2025 (CADD for undruggable targets) | yes | the main computational review of the field; conspicuous omission for an AI-framed title |
| 10.1016/j.molcel.2023.11.022 | Wu/Chiang Mol Cell 2024 (phospho-BRD4 IDR compounds) | yes | the primary paper behind the BRD4-IDR class; its Kd values bear on claim 3 |
| 10.1002/pro.70881 | Basu et al. Protein Sci 2026 (peptide docking fails on disordered pockets) | yes | independent support for the labels/methods premise |
| 10.1021/acs.jcim.6c02197 | Ge/Lu/Marti JCIM 2026 (metadynamics pockets on c-MYC) | yes | a 2026 'disordered target does have druggable pockets' claim the thesis must answer |
| 10.3390/ph19101578 | Stanczak & Niazi Pharmaceuticals 2026 (drugging the undruggable, AI) | yes | nearest-neighbour narrative review; shows what our evidence grading adds over a review |
| 10.1016/j.compbiolchem.2026.109292 | Wang et al. Comput Biol Chem 2026 (9,628 alpha-synuclein compounds from ChEMBL) | yes | protein-level mining demonstrably works; forces 'residue-level' into claim 4 |
| 10.1016/j.molcel.2026.07.004 | Wu & Chiang Mol Cell 2026 (BRD4 review) | yes | names the phospho-IDR compound class; cited beside the primary paper |

## 4. Wording that overclaims

| Phrase | Found in | Verdict | Why |
|---|---|---|---|
| every transferred cryptic-pocket | not present | fix | Louet 2026 is not pocket-based; 'every' invites a counter-example |
| the whole computational toolchain | not present | fix | same counter-example, in the cover letter |
| each is a measurement | not present | fix | the taxonomy is a classification, not a measurement |
| we are the first | not present | forbidden | the hedged form is what the searches support. As of 30 Nov 2026 the preprint arm is closed (Europe PMC SRC:PPR and OpenAlex preprints, 4 queries, no competing graded set) but Scopus and Web of Science were never searched - OpenAlex substitutes for them. See prisma-search-log.md arm 5. |
| cannot exceed micromolar | not present | forbidden | a hard affinity ceiling has been falsified twice in this project |
| no binding pockets | not present | check | the strong form is unsupported; cavity counts are comparable to folded proteins |
| no descriptor can | not present | forbidden | the descriptor test has n = 10 and 95% CIs about +/- 0.17 wide; it excludes a triage-usable effect (AUC >= 0.8), not any effect |
| AlphaFold cannot find | not present | fix | what was measured is one filter (pLDDT < 50, segments >= 30) on one release (v6), not AlphaFold in general |
| picomolar needs adjacent folded structure | not present | forbidden | retired 30 Nov 2026: three ARTADIs report apparent nanomolar Kd to AR101-485, a region with no confident structure within 40 residues (PMID 42045150) |
| nanomolar cases abut folded structure | not present | forbidden | same counter-example; the surviving claim is about reversibility, not structure |
| only where folded structure carries the ligand | not present | forbidden | same counter-example |
| retrieves two of ten | not present | fix | the retrieval test now stands at 3 of 13; the 14-descriptor test is still n = 10 and the two must not be conflated |
| high-affinity binding of celastrol | manuscript | check | the phrase is the source paper's title; no dissociation constant is visible in any record reachable from this project, so it must not be repeated as our own characterisation |

## 5. Claim ledger (novelty)

| # | Claim | Novelty grade | Section | A single counter-example that breaks it |
|---|---|---|---|---|
| 1 | first evidence-graded per-pair account | high (hedged form only) | §3.1 | any published or preprinted set carrying per-pair evidence tiers for IDR small-molecule binding; five indexes now searched (PubMed, Europe PMC, Europe PMC preprints, OpenAlex, ChEMBL sweep) with none found |
| 2 | four mechanism classes, pocket occupancy smallest | moderate | §3.3 | a fifth documented class, or a count showing occupancy is not smallest |
| 3 | reversible affinity at a wholly disordered site is micromolar; nanomolar means slow-onset covalent | moderate-high | §3.4 | a measured equilibrium Kd below 1 uM for a non-covalent ligand whose site lies wholly inside a disordered region with no adjacent folded structure |
| 4 | bioactivity databases cannot supply residue-level labels | low-moderate (framed as an extension of Lohr 2026 since 30 Nov) | §3.2 | nothing; but the gap itself is published (Lohr 2026), so it must be framed as an extension |
| 5 | PWTP metric | low (novelty suspended in text) | §3.5 | n/a - claim already withdrawn |
| 6 | public apo-side descriptors do not discriminate graded ligandable IDRs; the pLDDT filter retrieves 3 of 13 | moderate-high | §3.6 | any single public apo-side descriptor separating graded ligandable IDRs from length-matched evidence-filtered DisProt regions at AUC >= 0.8 |
| 7 | the four-class taxonomy has three documented residuals after one expansion round | moderate | §? | a published taxonomy already covering two-step reversible-then-covalent engagement, ligand-induced release from a membrane-bound state, and glue stabilisation of a disordered phospho-peptide, or evidence that any of the three reduces to one of the four classes |

## 6. Scientific impact

**25 of 25 required levers in place; 3 of 3 optional.**

| Lever | Result | Detail | Why it is an impact lever |
|---|---|---|---|
| The graded table is machine-readable, so the evidence base can be reused rather than re-curated | PASS | ../repository-package/data/02-table1-graded-evidence-entries.csv | the project's largest impact lever (memory idp-novelty-check-nov28): turn the graded table into a versioned resource answering Lohr 2026's call for community data |
| Tier definitions ship with the data, so another group can grade new pairs the same way | PASS | ../repository-package/data/01-evidence-tier-definitions.csv | a grading scheme nobody else can apply has no downstream use |
| The mechanism taxonomy ships as data | PASS | ../repository-package/data/04-mechanism-class-details.csv | claim 2 is a classification; it is reusable only if the class assignments are readable |
| Code licence present | PASS | ../repository-package/LICENSE | no licence means no reuse |
| Data licence present and separate from the code licence | PASS | ../repository-package/data/LICENSE-DATA | CC BY on data, MIT on code; reusers need both stated |
| The descriptor test's analysis plan was written before the result | PASS | ../descriptor-test-nov30/00-prespecified-plan.md | a pre-specified plan is what makes a negative result citable instead of dismissible |
| The descriptor test's numbers were independently re-derived | PASS | ../descriptor-test-nov30/04-verification.md | claim 6 is the paper's newest claim and carries the least external scrutiny |
| The literature search is logged in PRISMA form | PASS | ../prisma-search-log.md | a review's credibility rests on a reproducible search; also what blocks 'first' language |
| Repository URL in the manuscript | PASS | found 'github.com/sambhajithakar/idp-small-molecule-evidence' |  |
| Archived persistent identifier (Zenodo concept DOI) in the manuscript | PASS | found '10.5281/zenodo.23841802' |  |
| The absence of experimental data is stated plainly, not left for a referee to find | PASS | found 'No new experimental data were generated' |  |
| A limitations passage exists in the body | PASS | found 'Limitations' |  |
| Per-row provenance is promised to reusers | PASS | found 're-verified against that source' |  |
| The metric is offered as triage, not as a predictor | PASS | found 'triage' |  |
| Claim 1 sits in a section a reader can cite (§3.1) | PASS | §3.1 present | a claim with no addressable section cannot be cited, agreed with or refuted |
| Claim 2 sits in a section a reader can cite (§3.3) | PASS | §3.3 present | a claim with no addressable section cannot be cited, agreed with or refuted |
| Claim 3 sits in a section a reader can cite (§3.4) | PASS | §3.4 present | a claim with no addressable section cannot be cited, agreed with or refuted |
| Claim 4 sits in a section a reader can cite (§3.2) | PASS | §3.2 present | a claim with no addressable section cannot be cited, agreed with or refuted |
| Claim 5 sits in a section a reader can cite (§3.5) | PASS | §3.5 present | a claim with no addressable section cannot be cited, agreed with or refuted |
| Claim 6 sits in a section a reader can cite (§3.6) | PASS | §3.6 present | a claim with no addressable section cannot be cited, agreed with or refuted |
| Published graded table carries every column a reuser needs | PASS | 9 columns, 30 data rows | the published dataset (GitHub + Zenodo) is the resource other groups cite; if its counts drift from the manuscript's, a reuser gets a different evidence base from the one the paper describes. Expected counts come from the 1 Dec 2026 round: thirty Table 1 rows over sixteen distinct targets, and forty-eight graded pairs after all three rounds — the 30 Nov figure of forty-three plus the five pairs closed on 1 Dec from author-supplied full texts (PcTS on alpha-synuclein 1-40, celastrol on the alpha-synuclein monomer, and the three tricyclic antidepressants on alpha-synuclein 119-137, which had been named in §3.1's prose since the first expansion round but counted nowhere). The CSVs are regenerated from the manuscript tables by regen_csv.py rather than edited by hand, so a mismatch now means the regeneration was not re-run. |
| Published graded table has the 30 target rows the manuscript describes | PASS | 30 rows | the published dataset (GitHub + Zenodo) is the resource other groups cite; if its counts drift from the manuscript's, a reuser gets a different evidence base from the one the paper describes. Expected counts come from the 1 Dec 2026 round: thirty Table 1 rows over sixteen distinct targets, and forty-eight graded pairs after all three rounds — the 30 Nov figure of forty-three plus the five pairs closed on 1 Dec from author-supplied full texts (PcTS on alpha-synuclein 1-40, celastrol on the alpha-synuclein monomer, and the three tricyclic antidepressants on alpha-synuclein 119-137, which had been named in §3.1's prose since the first expansion round but counted nowhere). The CSVs are regenerated from the manuscript tables by regen_csv.py rather than edited by hand, so a mismatch now means the regeneration was not re-run. |
| Published graded table contains every entry added to the manuscript (BRD4, hIAPP, NUPR1 hot-spot, c-Myc bHLHZip site 1) | PASS | all present | the published dataset (GitHub + Zenodo) is the resource other groups cite; if its counts drift from the manuscript's, a reuser gets a different evidence base from the one the paper describes. Expected counts come from the 1 Dec 2026 round: thirty Table 1 rows over sixteen distinct targets, and forty-eight graded pairs after all three rounds — the 30 Nov figure of forty-three plus the five pairs closed on 1 Dec from author-supplied full texts (PcTS on alpha-synuclein 1-40, celastrol on the alpha-synuclein monomer, and the three tricyclic antidepressants on alpha-synuclein 119-137, which had been named in §3.1's prose since the first expansion round but counted nowhere). The CSVs are regenerated from the manuscript tables by regen_csv.py rather than edited by hand, so a mismatch now means the regeneration was not re-run. |
| Published tier-count table states the 48 graded pairs the manuscript states | PASS | states 48 | the published dataset (GitHub + Zenodo) is the resource other groups cite; if its counts drift from the manuscript's, a reuser gets a different evidence base from the one the paper describes. Expected counts come from the 1 Dec 2026 round: thirty Table 1 rows over sixteen distinct targets, and forty-eight graded pairs after all three rounds — the 30 Nov figure of forty-three plus the five pairs closed on 1 Dec from author-supplied full texts (PcTS on alpha-synuclein 1-40, celastrol on the alpha-synuclein monomer, and the three tricyclic antidepressants on alpha-synuclein 119-137, which had been named in §3.1's prose since the first expansion round but counted nowhere). The CSVs are regenerated from the manuscript tables by regen_csv.py rather than edited by hand, so a mismatch now means the regeneration was not re-run. |
| Every listed reference is cited in the prose | PASS | 104/104 cited |  |
| Claim 6's negative result is bounded (the text must say in words that it is not an equivalence claim) | PASS | found 'equivalence' | n = 12 with CIs about +/- 0.17 excludes a triage-usable effect, not any effect |
| The paper names the community resource it is answering (Lohr 2026's call), which is the citation hook for the dataset | PASS | found 'community' |  |
| The dataset is described as versioned, so later releases can be cited | PASS | found 'version' |  |

Source: novelty-check-nov28/novelty-check-2025-2026.md; descriptor-test-nov30/; memory idp-novelty-check-nov28, idp-descriptor-test-nov30

## 7. Literature watch

| Priority | Year | Journal | DOI | Cited? | Title |
|---|---|---|---|---|---|
| MEDIUM | 2024 | ACS Omega | 10.1021/acsomega.4c02516 | no | Identification of a Cryptic Pocket in Methionine Aminopeptidase-II Using Adaptive Bandit Molecular Dynamics Simulations and Markov State Models. |
| LOW | 2026 | Comput Biol Chem | 10.1016/j.compbiolchem.2026.109292 | yes | Fused framework for predicting binding affinity to ɑ-synuclein using three-dimensional molecular graphs and attention. |
| LOW | 2026 | J Chem Inf Model | 10.1021/acs.jcim.6c02197 | yes | Drugging Pockets at the Surface of c-MYC Oncoproteins Revealed by Well-Tempered Metadynamics. |
| LOW | 2026 | Pharmaceutics | 10.3390/pharmaceutics18111378 | no | Targeted Degradation of the c-Myc Oncoprotein: Molecular Mechanisms, Technological Platforms, and Therapeutic Perspectives in Oncology. |
| LOW | 2026 | Angew Chem Int Ed Engl | 10.1002/anie.4950007 | no | Downsizing Electrophilic MAX-Derived Helical Zipper Peptides to Covalently Bind and Degrade Oncogenic MYC. |
| LOW | 2026 | J Am Chem Soc | 10.1021/jacs.6c05891 | yes | Binding without Docking: Small-Molecule Binding Paths on Disordered Proteins. |
| LOW | 2026 | RSC Chem Biol | 10.1039/d6cb00156d | yes | 14-3-3/Tau molecular glues modulate in vitro tau condensation. |
| LOW | 2026 | Pharmaceuticals (Basel) | 10.3390/ph19101578 | yes | Drugging the Undruggable in Oncology: Structural Computation, Machine Learning, and Generative AI for Historically Intractable Targets. |
| LOW | 2026 | Mol Cell | 10.1016/j.molcel.2026.07.004 | yes | BRD4: From molecular understanding to therapeutics development. |
| LOW | 2026 | Chem Asian J | 10.1002/asia.70961 | no | Polyphenols at the Helm: Excited State Photophysics and Mechanistic Insights Into Protein-Aggregation Inhibition Through Ultrafast Studies. |
| LOW | 2026 | J Biomol Struct Dyn | 10.1080/07391102.2026.2671163 | no | Overinvestment in ultra‑rare APOE variants and highly speculative apoE-inhibitor docking risks undermining translational progress in sporadic Alzheimer's diseas |
| LOW | 2026 | ACS Chem Biol | 10.1021/acschembio.6c00462 | no | Development of Oligo-PROTACs That Target C/EBPα. |
| LOW | 2026 | ACS Chem Biol | 10.1021/acschembio.6c00096 | no | Tau-Targeted PROTACs Degrade Pathology-Associated Tau and Improve Memory in Alzheimer's Disease Models. |
| LOW | 2026 | RSC Adv | 10.1039/d6ra04117e | no | Inhibition of protein-protein interactions among tubulins in vitro and in cellulo using C-terminal-binding nanoparticles. |
| LOW | 2026 | FEBS Open Bio | 10.1002/2211-5463.70312 | no | Adenosine triphosphate as a modulator of protein interactions and stability. |
| LOW | 2026 | ACS Cent Sci | 10.1021/acscentsci.5c02277 | no | Targeted Transcriptional Repression by Induced Proximity. |
| LOW | 2026 | ACS Chem Biol | 10.1021/acschembio.6c00258 | no | Chemical Induction of MYC Protein Degradation via MYC-MAX Disruption and 20S Proteasome Activation. |
| LOW | 2026 | Protein Sci | 10.1002/pro.70881 | yes | Peptide docking methods underperform for binding pockets that are intrinsically disordered. |

Priority: HIGH = on-topic, carries affinity or dataset numbers, and uncited. A HIGH row needs a human read of the full text before submission.

## 8. Known deviations (logged, not silently carried)

- **Reference list is not in order of first appearance** — 30 Nov 2026, second pass: 104 references listed and all 104 cited in the prose; the first-appearance order still carries 23 inversions. Rule: ACS/JCIM: references are numbered in the order of first citation. Fix: One scripted renumbering pass over the manuscript, the tables' bare Ref columns and the Supporting Information, followed by a mechanical check that every citation still points at the same paper. Not done because it restates all 104 numbers and makes every older project note's reference numbers stale (see memory idp-reference-numbering-map-oct15). *(reported to the author 30 Nov 2026, awaiting a decision)*
- **Venue fixed on 30 Nov 2026 (JCIM Article); the residual risk is the scope phrase, not the format** — 30 Nov 2026: JCIM Article passes every measured format rule (no word or reference limit, 10-word title, 4-sentence abstract, 10 keywords, supplementary tables allowed). The three review venues and JMB are retained in the table for comparison only. Rule: See journal-search-nov30/ and memory jcim-reassessed-nov30, jcim-author-guide-nov30. Fix: Nothing to fix in the format layer. The open risk is JCIM's scope phrase 'with experimental validation' and the 26 Oct desk rejection of a sibling paper on general-interest grounds; the cover letter answers both head-on. *(venue chosen by the author 30 Nov 2026; submission still gated on the novelty/impact/scope test)*

