#!/usr/bin/env bash
# Run the ESM-2 arm on a machine where the weights are reachable.
# Writes embeddings-35M.csv (and embeddings-650M.csv if the larger model runs),
# plus a .manifest.json beside each. CPU is fine: 378 short regions.
set -euo pipefail
cd "$(dirname "$0")"

python3 -m venv .venv
. .venv/bin/activate            # Windows: . .venv/Scripts/activate
python -m pip -q install --upgrade pip
python -m pip -q install torch fair-esm          # CPU wheel is enough

echo "== 35M (480-d) =="
python embed.py --model esm2_t12_35M_UR50D -o embeddings-35M.csv | tee run-35M.log

echo "== 650M (1280-d): skip if it is slow or the download is large =="
python embed.py --model esm2_t33_650M_UR50D -o embeddings-650M.csv | tee run-650M.log || \
  echo "650M not run" | tee -a run-650M.log

echo
echo "Done. Send back: embeddings-*.csv, *.manifest.json, run-*.log"
