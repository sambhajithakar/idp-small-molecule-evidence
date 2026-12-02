# Ready to paste into the Claude desktop Chat (the one that can reach this computer)

Two independent jobs, both CPU-only, no login and no payment. Copy everything
between the lines and paste it as one message.

---

Please run two short jobs on this computer and push the results back to GitHub.
They are independent — either order, or alongside each other.

**Clone once, one branch:**
`git clone -b claude/project-thread-tgimwj https://github.com/sambhajithakar/idp-small-molecule-evidence`
then `cd idp-small-molecule-evidence`.

## Job 1 — ESM-2 embeddings

1. `cd esm-arm`
2. Read `00-protocol-frozen.md`. **Do not change it, and do not change
   `score.py`.** Both were frozen and validated before any result existed, and
   the arm's value is that the analysis was fixed first.
3. Sanity check: `python3 selftest.py` must print OK. It needs no torch.
4. `bash run-esm.sh` — it makes a venv, installs `torch` and `fair-esm` (CPU
   wheels are fine), downloads the ESM-2 weights, and computes mean-pooled
   embeddings for 378 protein regions. The 35M model is the one that matters; if
   the 650M download or run is slow, skip it, the script already writes
   "650M not run".
5. Commit and push `embeddings-*.csv`, `*.manifest.json` and `run-*.log` on the
   same branch.
6. **Please do not substitute a different protein language model or a different
   pooling for ESM-2.** A substituted representation cannot answer the question
   this arm exists to answer, and an unrun arm is reported as unrun.
7. If it fails, push the log anyway and say what failed.

## Job 2 — IDRdecoder, the authors' own implementation

8. From the same clone, at the repository root. The two files are
   `headtohead-dec02/run-idrdecoder.sh` and
   `headtohead-dec02/benchmark-205-proteins.fasta`.
9. Run it with **absolute** paths, because the script changes directory into a
   temporary workdir before it uses them and relative paths will break:
   `bash headtohead-dec02/run-idrdecoder.sh "$(pwd)/headtohead-dec02/benchmark-205-proteins.fasta" "$(pwd)/idrdecoder-out"`
10. What it does, so you know before you approve it: it clones the third-party
    repository `github.com/emplics/idrdecoder`, reassembles the 164 MB Keras
    weights from the authors' own `x??` shards (the joined file must be exactly
    164,016,059 bytes), builds a Python 3.11 venv with `tensorflow-cpu==2.12.0`
    and `numpy==1.23.5`, and runs the authors' `idr_map_all_241214.py` twice.
11. **Do not patch `idr_map_all_241214.py` and do not change the TensorFlow
    version.** It imports `tensorflow.python.keras`, a path removed after
    TF 2.15, which is why 2.12 and Python ≤ 3.11 are pinned. The point of this
    arm is that it is the authors' implementation, unmodified.
12. The two runs are already in the script: `-ist 0.70`, the authors' default
    call set, and `-ist 0.001`, which prints a line for essentially every
    residue and so recovers the full score vector without touching their code.
13. Push both stdout files **unfiltered**: `idrdecoder-ist070.tsv` and
    `idrdecoder-ist0001.tsv`. Do not grep anything out — the `seq_<k>` numbering
    maps scores to accessions, so one dropped line breaks it. Warnings and
    headers can stay.
14. If it fails, push the log and say where.

---

Once either job is pushed, tell me. The scorers for both are already written and
will not be touched after the numbers exist. If a job cannot run, it is reported
as not run — there is no softer wording and no table row that reads as a result.
