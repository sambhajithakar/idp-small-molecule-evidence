/* Archive of the code that actually produced the dataset and the numbers in
   02-results.md, run in the Claude desktop built-in browser on 30 Nov 2026
   (the cloud container cannot reach alphafold.ebi.ac.uk, rest.uniprot.org or
   disprot.org: CONNECT tunnel 403). fetch_af.py / analyse.py / retrieval.py are
   the reference implementations of the same definitions for anyone with network
   access. Run from a page on the alphafold.ebi.ac.uk origin. */

const AA3={ALA:'A',ARG:'R',ASN:'N',ASP:'D',CYS:'C',GLN:'Q',GLU:'E',GLY:'G',HIS:'H',ILE:'I',
           LEU:'L',LYS:'K',MET:'M',PHE:'F',PRO:'P',SER:'S',THR:'T',TRP:'W',TYR:'Y',VAL:'V'};

async function getAF(acc){
  const api = await (await fetch('https://alphafold.ebi.ac.uk/api/prediction/'+acc)).json();
  if(!api || !api[0] || !api[0].pdbUrl) return {acc, err:'no model'};
  const pdb = await (await fetch(api[0].pdbUrl)).text();
  const seq=[], pl=[], num=[];
  for(const line of pdb.split('\n')){
    if(line.startsWith('ATOM') && line.slice(12,16).trim()==='CA'){
      num.push(parseInt(line.slice(22,26)));
      seq.push(AA3[line.slice(17,20).trim()]||'X');
      pl.push(Math.round(parseFloat(line.slice(60,66))*10)/10);
    }
  }
  return {acc, model:api[0].modelEntityId, version:api[0].latestVersion, n:seq.length,
          first:num[0], last:num[num.length-1], contiguous:num.every((v,i)=>v===num[0]+i),
          seq:seq.join(''), plddt:pl};
}

/* seeded sampling: mulberry32, seed 20261130; fetch_af.py ports it bit-for-bit */
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);
  t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}

/* --- sets ---------------------------------------------------------------- */
const TARGETS=['Q00987','P46527','P10275','P37840','P01106','P04637','O60356','P05067','P10636','Q91XB0'];
const EXCLUDE=[...TARGETS,'Q01844','P61244'];           // targets + EWSR1 + MAX
/* background: reviewed human proteome from
   https://rest.uniprot.org/uniprotkb/stream?query=organism_id:9606 AND reviewed:true&format=list
   shuffled with the seeded PRNG, first 420 taken.
   DisProt control:
   https://disprot.org/api/search?release=current&show_ambiguous=false&show_obsolete=false
       &ncbi_taxon_id=9606&page_size=600&format=json
   regions kept where term_namespace === 'Structural state', term_name === 'disorder',
   ec_name does not match /prediction|computational|sequence similarity|author statement|
   curator inference/i, and length >= 12; accessions shuffled with the same PRNG, first 200. */

/* --- definitions (identical to 00-prespecified-plan.md) ------------------ */
const POSC=new Set('KR'), NEGC=new Set('DE'), ARO=new Set('FWY'),
      HYD=new Set('AVLIMFWC'), POL=new Set('STNQ');
const IDRP=50, FOLD=70, MINIDR=30;

function idrSegs(pl){ const s2=[]; let s=null;
  for(let i=0;i<pl.length;i++){ if(pl[i]<IDRP){ if(s===null) s=i; }
    else { if(s!==null && i-s>=MINIDR) s2.push([s,i]); s=null; } }
  if(s!==null && pl.length-s>=MINIDR) s2.push([s,pl.length]); return s2; }

function desc(seq, pl, s, e){                // s,e: 0-based half-open
  const w=seq.slice(s,e), p=pl.slice(s,e), n=w.length;
  let mean=0,min=1e9,lt=0; for(const x of p){mean+=x; if(x<min)min=x; if(x<IDRP)lt++;} mean/=n;
  let dist; if(p.some(x=>x>=FOLD)) dist=0; else { dist=null;
    for(let i=0;i<pl.length;i++) if(pl[i]>=FOLD){ const d=i<s?(s-i):(i-(e-1)); if(dist===null||d<dist) dist=d; }
    if(dist===null) dist=pl.length; }
  const cnt=(set)=>{let c=0; for(const a of w) if(set.has(a)) c++; return c;};
  const cp=cnt(POSC), cn=cnt(NEGC);
  const m={}; for(const a of w) m[a]=(m[a]||0)+1;
  let H=0; for(const k in m){ const q=m[k]/n; H-=q*Math.log2(q); }
  let mh; if(n<12){ mh=cnt(HYD)/n; } else { let run=0; for(let i=0;i<12;i++) if(HYD.has(w[i])) run++;
    let best=run; for(let i=12;i<n;i++){ run+=(HYD.has(w[i])?1:0)-(HYD.has(w[i-12])?1:0); if(run>best) best=run; } mh=best/12; }
  const runs=[]; let cur=0; for(const a of w){ if(HYD.has(a)) cur++; else { if(cur) runs.push(cur); cur=0; } } if(cur) runs.push(cur);
  return {mean_plddt:mean, min_plddt:min, frac_plddt_lt50:lt/n, dist_to_folded:dist,
          ncpr:(cp-cn)/n, fcr:(cp+cn)/n, frac_aromatic:cnt(ARO)/n, frac_hydrophobic:cnt(HYD)/n,
          frac_pro:(w.match(/P/g)||[]).length/n, frac_gly:(w.match(/G/g)||[]).length/n,
          frac_polar:cnt(POL)/n, entropy:H, max_hydro_w12:mh,
          mean_hydro_run: runs.length? runs.reduce((a,b)=>a+b,0)/runs.length : 0};
}

/* retrieval metric: coverage of a region by IDR segments at a given
   (threshold, minimum length); retrieved at coverage >= 0.5 */
function segsTh(pl,th,minlen){ const s2=[]; let s=null;
  for(let i=0;i<pl.length;i++){ if(pl[i]<th){ if(s===null)s=i; }
    else { if(s!==null && i-s>=minlen) s2.push([s,i]); s=null; } }
  if(s!==null && pl.length-s>=minlen) s2.push([s,pl.length]); return s2; }
function covTh(pl,s,e,th,minlen){ let c=0;
  for(const [a,b] of segsTh(pl,th,minlen)) c+=Math.max(0, Math.min(b,e)-Math.max(a,s-1));
  return c/(e-s+1); }

/* statistics: per-positive percentile within its length-matched control pool
   (+/- 50% of its length, >= 10 regions required), then a two-sided
   permutation test of the percentiles against Uniform(0,1) (20,000 draws),
   a 10,000-resample bootstrap CI of the mean percentile, and
   Benjamini-Hochberg across the fourteen descriptors. */
