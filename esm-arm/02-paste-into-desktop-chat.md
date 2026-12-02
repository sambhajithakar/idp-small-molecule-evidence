# Ready to paste into the Claude desktop Chat (the one that can reach this computer)

**This file is now for the IDRdecoder job only.** The ESM-2 embedding job was in
an earlier version of it and must **not** be pasted: a Remote Control session is
already computing ESM-2 650M on the same machine, and a second job would compete
with it for memory and probably kill one of the two. The ESM instructions live in
`esm-arm/README.md` and `esm-arm/00-protocol-frozen.md` if that run ever has to
be restarted.

Copy everything between the lines and paste it as one message.

---

Please run one short job on this computer and push the result back to GitHub.
It is CPU-only, needs no login and no payment.

1. `git clone -b claude/project-thread-tgimwj https://github.com/sambhajithakar/idp-small-molecule-evidence`
   then `cd idp-small-molecule-evidence`.
2. **What this job does, before you approve it:** it clones the third-party
   repository `github.com/emplics/idrdecoder`, reassembles the 164 MB Keras
   weights from the authors' own `x??` shards (the joined file must be exactly
   164,016,059 bytes), builds a Python 3.11 venv with `tensorflow-cpu==2.12.0`
   and `numpy==1.23.5`, and runs the authors' `idr_map_all_241214.py` twice on
   205 protein sequences.
3. Run it with **absolute** paths, because the script changes directory into a
   temporary workdir before it uses its two arguments and relative paths break:
   `bash headtohead-dec02/run-idrdecoder.sh "$(pwd)/headtohead-dec02/benchmark-205-proteins.fasta" "$(pwd)/idrdecoder-out"`
4. **Do not patch `idr_map_all_241214.py` and do not change the TensorFlow
   version.** It imports `tensorflow.python.keras`, a path removed after TF 2.15,
   which is why 2.12 and Python ≤ 3.11 are pinned. The point of this arm is that
   it is the authors' implementation, unmodified.
5. The two runs are already in the script: `-ist 0.70`, the authors' default call
   set, and `-ist 0.001`, which prints a line for essentially every residue and
   so recovers the full score vector without touching their code.
6. Push both stdout files **unfiltered**: `idrdecoder-ist070.tsv` and
   `idrdecoder-ist0001.tsv`. Do not grep anything out — the `seq_<k>` numbering
   maps scores to accessions, so one dropped line breaks it. Warnings and
   headers can stay.
7. If anything fails, push the log and say where it stopped.
8. If something else is already running on this machine and using most of the
   memory, say so and wait rather than starting this alongside it.

---

Once it is pushed, tell me. The scorer is already written and will not be touched
after the numbers exist. If the job cannot run, the arm is reported as not run —
no softer wording, and no table row that reads as an IDRdecoder result.
