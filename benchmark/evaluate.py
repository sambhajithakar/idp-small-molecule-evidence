#!/usr/bin/env python3
"""
Evaluate a predictor of small-molecule-engaged regions in intrinsically
disordered proteins against the graded evidence base of this repository.

The benchmark asks one question: given a protein, can a method point at the
region a small molecule is reported to engage, where "reported" means the
evidence survived the six declared controls of the paper's Methods section 2.1?

    python3 evaluate.py predictions.csv [--labels labels.csv] [--protocol loto]

INPUT
-----
predictions.csv, with a header and one row per predicted region:

    uniprot,start,end,score
    P10275,330,448,0.91
    ...

`score` is any real number; only the ranking within a protein is used. Regions
may overlap. A protein with no predicted region scores zero recall on it.

Set --protocol loto (the default) to enforce leave-one-target-out: your method
must not have used any publication about the held-out target. That cannot be
checked mechanically, so the harness only reports the protocol you declared;
honesty about it is the author's responsibility and should be stated in the
paper that reports a score.

METRICS
-------
Retrieval@0.5   fraction of labelled regions covered at least 50% by the
                predictor's top-ranked region for that protein. This is the
                metric the paper's baselines are quoted on.
Mean IoU        mean intersection-over-union of the top-ranked region with the
                labelled region, over labelled regions.
Rank-1 hit      fraction of labelled regions where the top-ranked region
                overlaps the label at all.

Scores are reported with a bootstrap 95% interval over labelled regions,
because the label set is small by construction and a point estimate alone
invites over-reading. With n in the low tens, differences of a few percentage
points are not resolvable and the harness says so.

WHAT THE NEGATIVES ARE
----------------------
A benchmark needs negatives, and the honest negatives available here are weak
ones: regions annotated as disordered with experimental evidence for which no
small-molecule interaction is reported. Absence of a report is not evidence of
absence, so a false positive against this set is not proof of error. The
negative arm is therefore reported separately as a specificity figure and never
folded into a single headline number. Construct it with
`labels_negative.csv` if present; otherwise the negative metrics are skipped.
"""
import argparse, csv, math, random, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))

def read_regions(path, need_score):
    out = []
    with open(path, newline='') as f:
        for i, row in enumerate(csv.DictReader(f)):
            try:
                r = {'uniprot': row['uniprot'].strip(),
                     'start': int(row['start']), 'end': int(row['end'])}
                if need_score:
                    r['score'] = float(row['score'])
                else:
                    r['label_id'] = row.get('label_id') or f'{r["uniprot"]}:{r["start"]}-{r["end"]}'
                    r['tier'] = (row.get('tier') or '').strip()
            except (KeyError, ValueError) as e:
                sys.exit(f'{path}: row {i+2} is malformed ({e})')
            if r['end'] < r['start']:
                sys.exit(f'{path}: row {i+2} has end < start')
            out.append(r)
    if not out:
        sys.exit(f'{path}: no rows')
    return out

def overlap(a, b):
    return max(0, min(a['end'], b['end']) - max(a['start'], b['start']) + 1)

def score_against(labels, preds):
    by_prot = {}
    for p in preds:
        by_prot.setdefault(p['uniprot'], []).append(p)
    for v in by_prot.values():
        v.sort(key=lambda r: -r['score'])
    per = []
    for lab in labels:
        cand = by_prot.get(lab['uniprot'], [])
        if not cand:
            per.append({'label': lab, 'cov': 0.0, 'iou': 0.0, 'hit': 0,
                        'top1_cov': 0.0, 'rank': None})
            continue
        L = lab['end'] - lab['start'] + 1

        def cov_of(r):
            return overlap(lab, r) / L

        # Best-covering prediction anywhere in the ranking, and the rank it sits
        # at. Several labels can share a protein (AR and MYC each carry two), so
        # scoring only the rank-1 region would make the second label
        # unreachable by construction. The rank is reported so that a method
        # which buries the right region deep in its list is not rewarded.
        best_i = max(range(len(cand)), key=lambda i: cov_of(cand[i]))
        best = cand[best_i]
        inter = overlap(lab, best)
        union = L + (best['end'] - best['start'] + 1) - inter
        per.append({'label': lab,
                    'cov': inter / L,
                    'iou': inter / union if union else 0.0,
                    'hit': 1 if inter > 0 else 0,
                    'top1_cov': cov_of(cand[0]),
                    'rank': best_i + 1})
    return per

def boot(vals, f, n=10000, seed=20261130):
    rng = random.Random(seed)
    k = len(vals)
    draws = sorted(f([vals[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    return draws[int(0.025 * n)], draws[int(0.975 * n)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('predictions')
    ap.add_argument('--labels', default=os.path.join(HERE, 'labels.csv'))
    ap.add_argument('--negatives', default=os.path.join(HERE, 'labels_negative.csv'))
    ap.add_argument('--protocol', default='loto', choices=['loto', 'none'])
    a = ap.parse_args()

    labels = read_regions(a.labels, False)
    preds = read_regions(a.predictions, True)
    per = score_against(labels, preds)

    mean = lambda xs: sum(xs) / len(xs)
    ret = [1.0 if r['cov'] >= 0.5 else 0.0 for r in per]
    print(f'labelled regions      : {len(labels)}')
    print(f'declared protocol     : {a.protocol}'
          + ('  (leave-one-target-out; not machine-checkable)' if a.protocol == 'loto' else '  (NOT held out)'))
    top1 = [1.0 if r['top1_cov'] >= 0.5 else 0.0 for r in per]
    for name, vals, fmt in [('Retrieval@0.5 (any rank)', ret, '{:.3f}'),
                            ('Retrieval@0.5 (rank 1)', top1, '{:.3f}'),
                            ('Mean IoU', [r['iou'] for r in per], '{:.3f}'),
                            ('Overlap at all', [float(r['hit']) for r in per], '{:.3f}')]:
        lo, hi = boot(vals, mean)
        print(f'{name:<24}: ' + fmt.format(mean(vals))
              + f'   95% [{lo:.3f}, {hi:.3f}]')
    ranks = [r['rank'] for r in per if r['rank'] and r['cov'] >= 0.5]
    if ranks:
        ranks_sorted = sorted(ranks)
        print(f"{'Median rank of the hit':<24}: "
              f"{ranks_sorted[len(ranks_sorted) // 2]}  (over the {len(ranks)} retrieved)")
    print(f'\nper-region retrieval  : {int(sum(ret))}/{len(ret)}')
    for r in per:
        rk = f"rank {r['rank']}" if r['rank'] else 'no prediction'
        print(f"  {'HIT ' if r['cov'] >= 0.5 else 'miss'} "
              f"{r['label']['label_id']:<34} tier {r['label']['tier'] or '?':<4} "
              f"cov {r['cov']:.2f}  {rk}")

    if os.path.exists(a.negatives):
        negs = read_regions(a.negatives, False)
        nper = score_against(negs, preds)
        fp = mean([1.0 if r['cov'] >= 0.5 else 0.0 for r in nper])
        lo, hi = boot([1.0 if r['cov'] >= 0.5 else 0.0 for r in nper], mean)
        print(f'\nnegative arm          : {len(negs)} regions, '
              f'retrieved at >=0.5 in {fp:.3f}  95% [{lo:.3f}, {hi:.3f}]')
        print('  Weak negatives: no reported ligand is not evidence of none.'
              '\n  Report this figure beside the positive one; do not combine them.')
    else:
        print(f'\nnegative arm          : skipped ({a.negatives} not present)')

    if len(labels) < 60:
        print(f'\nNote: with {len(labels)} labelled regions a difference of a few '
              'percentage points is\nnot resolvable. Quote the interval, not the point estimate.')

if __name__ == '__main__':
    main()
