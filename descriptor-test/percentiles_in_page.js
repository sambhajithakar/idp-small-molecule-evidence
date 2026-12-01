/* The pooling and percentile step as it ran in the browser page on 1 December 2026, over the
   descriptor rows produced by fetch_af_descriptors.js. Archived because the 30 November run
   computed this step in the page without archiving it, which made that run's percentile table
   unreproducible from the repository alone.

   Method, as declared in 00-prespecified-plan.md and amended in 07-rerun-n13-log.md:
     * pool = every control region whose length is within +/-50% of the label's length;
     * a label is dropped if its pool holds fewer than 10 regions;
     * percentile = (below + 0.5 * tied) / pool size.
   Control regions on a labelled protein are removed from control-regions-clean.txt before the
   run, so no same-protein control can enter a pool. The statistics are NOT here: the percentile
   table is handed to stats_from_percentiles.py, the released Python, which is the only
   implementation of the permutation test, the bootstrap and the Benjamini-Hochberg step. */

const L = window.ROWS.filter(r => r[0] === 'label');
const C = window.ROWS.filter(r => r[0] === 'control');
const LEN = 5, D0 = 6;                 // column indices in a row emitted by fetch_af_descriptors.js

window.PCT = {}; window.POOLS = {}; window.DROP = []; window.ENTER = [];
for (const lab of L) {
  const len = lab[LEN];
  const pool = C.filter(c => c[LEN] >= 0.5 * len && c[LEN] <= 1.5 * len);
  window.POOLS[lab[1]] = pool.length;
  if (pool.length < 10) { window.DROP.push([lab[1], len, pool.length]); continue; }
  window.ENTER.push(lab[1]);
  for (let k = 0; k < 14; k++) {
    const v = lab[D0 + k];
    let below = 0, tied = 0;
    for (const c of pool) { const cv = c[D0 + k]; if (cv < v) below++; else if (cv === v) tied++; }
    (window.PCT[window.DESCNAMES[k]] = window.PCT[window.DESCNAMES[k]] || {})[lab[1]] =
      Math.round(((below + 0.5 * tied) / pool.length) * 1e6) / 1e6;
  }
}
/* one line per descriptor, label order = window.ENTER; this is percentiles-n19.txt */
window.PLINES = window.DESCNAMES.map(d => d + ' ' + window.ENTER.map(n => window.PCT[d][n].toFixed(6)).join(' '));
