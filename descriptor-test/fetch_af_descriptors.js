/* Archive of the browser code that produced `data-rerun/descriptors-n19.csv`,
   run 1 December 2026 on the alphafold.ebi.ac.uk origin. The container this
   project runs in cannot reach alphafold.ebi.ac.uk (CONNECT tunnel 403), so the
   AlphaFold models are fetched and the per-region descriptors computed in the
   page; only the descriptor table and the retrieval counts leave it.

   The descriptor definitions below are a line-for-line port of `analyse.py`'s
   `descriptors()` and `idr_segments()`; the statistics are NOT here, they are run
   on the extracted table by `percentile_test.py`, so that the released Python is
   the only implementation of the test itself. A regression check is in
   10-rerun-n19-results.md: the first 17 labels of this table reproduce the n = 17
   run's mean percentiles, which is what licenses comparing the two runs.

   Inputs: window.__C, the 358 control regions of data-rerun/control-regions-clean.txt
   (uniprot, start, end; 1-based inclusive), and window.__L, the 19 rows of
   benchmark/labels.csv with their label ids. Control regions on a labelled protein
   are already removed from that file; P04156 carries no control region, so adding
   the PrP label withdrew nothing from the arm. */

const AA3 = {ALA:'A',ARG:'R',ASN:'N',ASP:'D',CYS:'C',GLN:'Q',GLU:'E',GLY:'G',HIS:'H',ILE:'I',
             LEU:'L',LYS:'K',MET:'M',PHE:'F',PRO:'P',SER:'S',THR:'T',TRP:'W',TYR:'Y',VAL:'V'};

async function getAF(acc) {
  const api = await (await fetch('https://alphafold.ebi.ac.uk/api/prediction/' + acc)).json();
  if (!api || !api[0] || !api[0].pdbUrl) return {acc, err: 'no model'};
  const pdb = await (await fetch(api[0].pdbUrl)).text();
  const seq = [], pl = [], num = [];
  for (const line of pdb.split('\n')) {
    if (line.startsWith('ATOM') && line.slice(12, 16).trim() === 'CA') {
      num.push(parseInt(line.slice(22, 26)));
      seq.push(AA3[line.slice(17, 20).trim()] || 'X');
      pl.push(Math.round(parseFloat(line.slice(60, 66)) * 10) / 10);
    }
  }
  return {acc, version: api[0].latestVersion, n: seq.length, first: num[0],
          contiguous: num.every((v, i) => v === num[0] + i), seq: seq.join(''), pl};
}

/* ---- descriptor definitions, ported from analyse.py ---------------------- */
const POSset = new Set("KR"), NEGset = new Set("DE"), ARO = new Set("FWY"),
      HYD = new Set("AVLIMFWC"), POL = new Set("STNQ");
const IDR = 50.0, FOLD = 70.0, MINLEN = 30;

const shannon = (s) => { const n = s.length; if (!n) return 0; const c = {};
  for (const a of s) c[a] = (c[a] || 0) + 1;
  let h = 0; for (const k in c) { const p = c[k] / n; h -= p * Math.log2(p); } return h; };

const maxHydroW = (s, w = 12) => {
  if (s.length < w) { let k = 0; for (const a of s) if (HYD.has(a)) k++; return k / Math.max(1, s.length); }
  let run = 0; for (let i = 0; i < w; i++) if (HYD.has(s[i])) run++;
  let best = run;
  for (let i = w; i < s.length; i++) { run += (HYD.has(s[i]) ? 1 : 0) - (HYD.has(s[i - w]) ? 1 : 0); if (run > best) best = run; }
  return best / w; };

const meanHydroRun = (s) => { const runs = []; let cur = 0;
  for (const a of s) { if (HYD.has(a)) cur++; else { if (cur) runs.push(cur); cur = 0; } }
  if (cur) runs.push(cur);
  return runs.length ? runs.reduce((a, b) => a + b, 0) / runs.length : 0; };

const distToFolded = (pl, s, e) => {
  for (let i = s; i < e; i++) if (pl[i] >= FOLD) return 0;
  let best = null;
  for (let i = 0; i < pl.length; i++) if (pl[i] >= FOLD) {
    const d = i < s ? (s - i) : (i - (e - 1));
    if (best === null || d < best) best = d; }
  return best === null ? pl.length : best; };

const desc = (seq, pl, s, e) => { const w = seq.slice(s, e), p = pl.slice(s, e), n = w.length;
  const cnt = (set) => { let k = 0; for (const a of w) if (set.has(a)) k++; return k; };
  return [ p.reduce((a, b) => a + b, 0) / n, Math.min(...p), p.filter(x => x < IDR).length / n,
    distToFolded(pl, s, e), (cnt(POSset) - cnt(NEGset)) / n, (cnt(POSset) + cnt(NEGset)) / n,
    cnt(ARO) / n, cnt(HYD) / n, (w.split('P').length - 1) / n, (w.split('G').length - 1) / n,
    cnt(POL) / n, shannon(w), maxHydroW(w), meanHydroRun(w) ]; };

const DESCNAMES = ["mean_plddt","min_plddt","frac_plddt_lt50","dist_to_folded","ncpr","fcr",
  "frac_aromatic","frac_hydrophobic","frac_pro","frac_gly","frac_polar","entropy",
  "max_hydro_w12","mean_hydro_run"];

/* maximal runs of pLDDT < 50 of at least 30 residues: the standard disorder filter */
const idrSegs = (pl) => { const segs = []; let s = null;
  for (let i = 0; i < pl.length; i++) {
    if (pl[i] < IDR) { if (s === null) s = i; }
    else { if (s !== null && i - s >= MINLEN) segs.push([s, i]); s = null; } }
  if (s !== null && pl.length - s >= MINLEN) segs.push([s, pl.length]);
  return segs; };

/* ---- acquisition -------------------------------------------------------- */
const ACC = Array.from(new Set([...window.__C.map(x => x[0]), ...window.__L.map(x => x[0])]));
const M = {}, ERR = [], vers = {};
let j = 0;
async function afloop() {
  while (j < ACC.length) {
    const a = ACC[j];
    try { const m = await getAF(a);
      if (m.err) ERR.push([a, m.err]); else { M[a] = m; vers[m.version] = (vers[m.version] || 0) + 1; } }
    catch (e) { ERR.push([a, String(e)]); }
    j++;
    await new Promise(s => setTimeout(s, 120));   // keep well inside EBI's rate limits
  }
}

/* ---- the table that leaves the page ------------------------------------- */
/* kind,id,uniprot,start,end,length,<14 descriptors>  plus a retrieval column:
   coverage = the fraction of the region's residues inside a qualifying segment;
   a region counts as retrieved at coverage >= 0.5. A region whose model is shorter
   than its end coordinate is reported as skipped rather than silently truncated —
   the silent-failure bug of the 30 November run. */
function rows() {
  const out = [], skipped = [];
  const emit = (kind, id, acc, s, e) => {
    const m = M[acc];
    if (!m || m.n < e) { skipped.push([kind, id, acc, m ? m.n : null, e]); return; }
    const d = desc(m.seq, m.pl, s - 1, e);
    const segs = idrSegs(m.pl);
    let inside = 0;
    for (let i = s - 1; i < e; i++) for (const [a, b] of segs) if (i >= a && i < b) { inside++; break; }
    out.push([kind, id, acc, s, e, e - s + 1, ...d.map(v => Math.round(v * 1e6) / 1e6),
              Math.round(inside / (e - s + 1) * 1e4) / 1e4]);
  };
  window.__L.forEach(([a, s, e, id]) => emit("label", id, a, s, e));
  window.__C.forEach(([a, s, e], i) => emit("control", "c" + i, a, s, e));
  return {out, skipped};
}
