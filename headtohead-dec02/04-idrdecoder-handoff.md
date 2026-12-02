# IDRdecoder: ready to run elsewhere — what to run, and what the benchmark needs back

For whichever session gets permission to execute third-party model code (the Remote Control
session on Sambhaji's machine). Everything below was verified here up to the execution step; only
the execution itself was refused.

## Run this

From the root of a clone of `sambhajithakar/idp-small-molecule-evidence` (branch
`claude/project-thread-tgimwj` or `claude/project-thread-pzsbh4` — both carry these files):

```
bash headtohead-dec02/run-idrdecoder.sh \
     headtohead-dec02/benchmark-205-proteins.fasta \
     idrdecoder-out
```

The script clones, reassembles the weights, builds the venv and does both runs. It takes no
arguments beyond those two paths.

Relative paths are safe as of the 2 Dec fix: the script resolves both arguments to absolute paths
(`realpath`, falling back to python on older macOS) and checks the FASTA is non-empty **before** it
cds into its temporary workdir. In the version first distributed it did not, so a relative input
resolved inside the workdir and the run died on a missing file while the outputs went nowhere —
caught by the AI-method thread on review. Absolute paths, or `"$(pwd)/…"`, work either way.

## The three things that are easy to get wrong

1. **Weights.** The 164 MB Keras `saved_model` ships as shards `xaa`…`xai` under
   `idr_aetrain_pg_240420.hd5/variables/`. They must be concatenated into
   `variables.data-00000-of-00001` before the model loads — this is the authors' own README step,
   and the reassembled file is exactly **164,016,059 bytes**. Verified here.
   Source: `https://github.com/emplics/idrdecoder` (clone over HTTPS; `codeload.github.com` is
   blocked from the cloud container but `git clone` from `github.com` worked, and
   `raw.githubusercontent.com` serves individual files if a clone is refused).
2. **TensorFlow version.** The script imports `tensorflow.python.keras`, a path removed after
   TF 2.15, so **TF 2.12 with Keras 2.12** is required, which caps Python at **3.11**. The exact
   set that installed cleanly here: `tensorflow-cpu==2.12.0`, `numpy==1.23.5`, `biopython`,
   `pandas`, `matplotlib`, `scikit-learn`.
3. **Two thresholds, not one.** The per-residue score the script prints is normalised by each
   protein's own maximum, so the authors' `-ist 0.70` default is a within-protein top-fraction
   rule, not an absolute one. Run it twice: `-ist 0.70` for the call set as the authors intend it,
   and `-ist 0.001` so that the `islst` block prints a line for essentially every residue, which
   recovers the full per-residue score vector **without modifying their code**. Do not patch the
   script to get the scores out; the point of this arm is that it is the authors' own
   implementation.

## What the benchmark needs back

Just the two stdout files, unfiltered:

- `idrdecoder-ist070.tsv`
- `idrdecoder-ist0001.tsv`

The lines that matter are `seq_<k>\tislst\t<rank>\t<resno><aa>\t<score>` and the preceding
`seq_<k>\tname\t><accession>` line that binds `seq_<k>` to an accession. Keep the warnings and the
header lines; do not grep anything out, because the `seq_<k>` numbering is what maps scores to
proteins and a dropped line breaks the mapping.

From those I compute the same four metrics the other three arms were scored on
(`02-results.md`): retrieval at coverage ≥ 0.5, any-overlap, mean coverage, and the within-protein
length-matched-window percentile, each for the 20 graded labels against the 358 controls, with the
seen/unseen split. **Nothing needs to be analysed on that machine** — the raw stdout is enough.

## Inputs, so the arm is comparable

`benchmark-205-proteins.fasta` holds the **206 sequences** for the 205 benchmark proteins (one
accession appears in two isoforms), 112,312 residues, assembled from UniProt and length-checked
(P37840 = 140, P01106 = 454, Q09472 = 2414), no non-standard characters. It is the identical input
the DIRseq, aromatic and hydropathy arms were run on, so the comparison is like-for-like. Label
coordinates come from `../descriptor-test-nov30/label-set-canonical-dec02.csv` — the corrected set,
with MYC +15 and AR +2 already applied.

## If permission does not come through there either

We print **"not run"**, as `02-results.md` already does, and the head-to-head stands on DIRseq, the
two composition baselines and the pLDDT filter. No softer wording, and no table row that could be
read as an IDRdecoder result.
