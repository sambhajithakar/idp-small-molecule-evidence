# Extension of the blinded gold set: pre-specification

2 December 2026, written **before any new paper was fetched and before any
grader was run on a new unit**. Prompted by the objection that CRAG ties the
single agent at 15/19 and that n = 19 is too small to show anything.

## 1. The ceiling, measured first

Table 1 has 33 rows; 19 are in the blinded set because every source paper behind
them is open in PubMed Central. The other 14 were checked today, reference by
reference, by DOI-to-PMCID conversion:

| row | target | refs | in PMC? |
|---|---|---|---|
| 3 | AR activation domain, EPI-001 | 10, 14, 15, 16, 33 | four of five; **ref 16 is a bioRxiv preprint with no PMC record** |
| **5** | **α-synuclein, fasudil** | **11, 17, 18** | **all three** |
| 9 | NUPR1 hot-spot regions | 86 | no |
| **12** | **Amyloid-β 42 monomer** | **24, 25** | **both** |
| 13 | Tau monomer | 26 | no |
| **16** | **BRD4 phospho-IDR** | **76, 77** | **both** |
| 23, 24, 25 | α-synuclein variants | 92, 95, 103 | none |
| 26, 27, 28 | c-Myc sites 1–3 | 83, 108 | neither |
| 29, 30 | AR NTD, SC428 / SC912 | 104, 102 | neither |

**So the blinded set's ceiling is 22 of 33 rows, and that ceiling is set by
open-access availability, not by our effort.** Eleven rows rest on papers behind
paywalls and cannot enter a corpus we are able to release. This is itself a
reportable bound: the benchmark cannot be grown past 22 units from open sources,
so a tie at this size cannot be resolved by adding units.

Row 3 is **excluded** rather than admitted on four of five papers. The corpus
rule — every source paper present as PMC full text — is kept as written instead
of bent to gain one unit, and the preprint's full text was not substituted.

## 2. What will be run

The three new units (rows 5, 12, 16) are built exactly as the original nineteen:
gold tier = the Table 1 tier, held separately; the unit file carries target,
region, compounds and papers with the tier removed; graders see the frozen
`rubric-v1.md` and the supplied text only, with no access to the manuscript, to
project memory, to the web or to each other.

Both arms are re-run on **all 22 units**, not only the new three, because the
comparison is between arms on one set.

## 3. The decision rule, fixed now

The two arms are graded on the *same* units, so the comparison is paired and the
test is **McNemar on the discordant pairs**, not two independent proportions.
The arms are declared different only if McNemar reaches p < 0.05; otherwise the
result is reported as a tie at n = 22, with the discordant counts printed so a
reader can see how far from separation it is.

**The expectation, recorded so it can be refuted: the tie will hold.** Three
added units cannot plausibly separate two graders that agreed on 19, and if the
tie holds that is what will be written — not a win for either arm, and not a
claim that the architecture is validated.

## 4. What this cannot fix

Growing 19 to 22 does not make the benchmark large. It bounds the claim rather
than strengthening it: after this run the statement available is "CRAG matches a
single agent on every unit the open literature allows us to test, and the
available n cannot distinguish them", with the ceiling named. If that is judged
too weak to print, the honest response is to print it anyway and let a reader
weigh it, not to find a subgroup where the arms differ.
