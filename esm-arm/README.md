# Protein language model arm

The first test of the Section 3.6 descriptor null with a *learned*
representation rather than hand-built features. Read
`00-protocol-frozen.md` first: it was frozen, with its expectation recorded so
it could be refuted, before any embedding was computed.

| file | what it is |
|---|---|
| `00-protocol-frozen.md` | the protocol, including the confound guard and the limits |
| `regions.csv` | 378 regions — 20 graded labels, 358 control IDRs, 206 proteins |
| `sequences.fasta` | the 206 UniProt sequences |
| `embed.py` | computes ESM-2 mean-pooled region embeddings; needs the weights |
| `selftest.py` | checks every one of the 378 windows recovers its region, no torch needed |
| `run-esm.sh` | venv, install, both model sizes, logs |
| `score.py` | the analysis, written and validated on synthetic data **before** any embedding existed |
| `01-length-control.md` | the length control, which needed no embedding and was run first |
| `03-correction.md` | the method defect that made the first version of that control wrong, and what was changed in the code because of it |

`embed.py` must run where the ESM weights are reachable; `score.py` runs
anywhere. Results and any departure from the protocol go in numbered files
beside these, never into the protocol.
