#!/usr/bin/env bash
# IDRdecoder on the 205-protein benchmark set. Run on a machine where executing the authors'
# released code is permitted. Nothing here phones home; the only writes are the two .tsv outputs
# and the matplotlib figure the authors' script draws by itself.
set -euo pipefail

FASTA_IN="${1:?usage: run-idrdecoder.sh /path/to/benchmark-205-proteins.fasta /path/to/outdir}"
OUT_IN="${2:?}"
# Absolute paths before anything cds. The run below changes directory twice, so a relative path
# given on the command line would resolve inside the temporary workdir and the run would die on a
# missing input, or write its outputs somewhere nobody looks.
# realpath is absent on older macOS, so fall back to python.
abspath() { if command -v realpath >/dev/null 2>&1; then realpath "$1"; else python3 -c 'import os,sys; print(os.path.abspath(sys.argv[1]))' "$1"; fi; }
FASTA="$(abspath "$FASTA_IN")"
mkdir -p "$OUT_IN"
OUT="$(abspath "$OUT_IN")"
test -s "$FASTA" || { echo "input FASTA not found or empty: $FASTA_IN" >&2; exit 1; }
WORK="$(mktemp -d)"
cd "$WORK"

# 1. Code and weights. The 164 MB Keras saved_model ships as shards and must be reassembled;
#    this is the authors' own instruction from their README, not a workaround.
git clone --depth 1 https://github.com/emplics/idrdecoder.git
cd idrdecoder
cat idr_aetrain_pg_240420.hd5/variables/x?? > idr_aetrain_pg_240420.hd5/variables/variables.data-00000-of-00001
ls -l idr_aetrain_pg_240420.hd5/variables/variables.data-00000-of-00001   # expect 164016059 bytes

# 2. Environment. The script imports tensorflow.python.keras, which exists in TF 2.12 and was
#    removed later, so the version is load-bearing. Python 3.11 is the newest TF 2.12 supports.
python3.11 -m venv .venv
./.venv/bin/pip install --quiet --upgrade pip
./.venv/bin/pip install "tensorflow-cpu==2.12.0" "numpy==1.23.5" biopython pandas matplotlib scikit-learn

# 3. Two runs. The authors' default threshold gives the call set; the near-zero threshold makes the
#    script print an islst line for essentially every residue, which is how we recover the full
#    per-residue score vector without touching their code.
./.venv/bin/python idr_map_all_241214.py -ist 0.70  "$FASTA" > "$OUT/idrdecoder-ist070.tsv"
./.venv/bin/python idr_map_all_241214.py -ist 0.001 "$FASTA" > "$OUT/idrdecoder-ist0001.tsv"

echo "done; outputs in $OUT"
echo "workdir kept at $WORK (delete when the outputs are copied)"
