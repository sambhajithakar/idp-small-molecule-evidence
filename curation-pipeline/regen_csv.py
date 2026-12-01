import csv, re, sys, os
MD = os.environ.get('MANUSCRIPT_MD', 'manuscript-v3-submission.md')  # the markdown master
# The published CSVs in data/ are generated from the manuscript's own tables, never
# edited by hand, so the dataset other groups cite cannot drift from the paper.
OUTS = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')]
lines = open(MD).read().split('\n')

def cells(l):
    l = l.strip()
    assert l.startswith('|') and l.endswith('|')
    return [c.strip() for c in l[1:-1].split('|')]

def grab(header_substr, start_line):
    """Collect the markdown table whose header row contains header_substr."""
    i = start_line
    while header_substr not in lines[i]:
        i += 1
    hdr = cells(lines[i]); i += 2  # skip the |---| separator
    rows = []
    while i < len(lines) and lines[i].strip().startswith('|'):
        rows.append(cells(lines[i])); i += 1
    return hdr, rows

def caption(idx_substr):
    for l in lines:
        if l.startswith(idx_substr):
            return re.sub(r'\*\*|\*', '', l).strip()
    raise KeyError(idx_substr)

def clean(c):
    c = re.sub(r'<!--.*?-->', '', c)
    return re.sub(r'\*+', '', c).strip()

def write(path, cap, hdr, rows):
    for out in OUTS:
        with open(os.path.join(out, path), 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow([cap])
            w.writerow([clean(c) for c in hdr])
            for r in rows:
                w.writerow([clean(c) for c in r])
    print(path, len(rows), 'data rows ->', len(OUTS), 'copies')

h1, r1 = grab('| Target | Region | Ligand(s) |', 170)
write('02-table1-graded-evidence-entries.csv', caption('**Table 1 '), h1, r1)
h2, r2 = grab('| | Count | Comment |', 200)
write('03-table2-tier-counts.csv', caption('**Table 2 '), h2, r2)
h3, r3 = grab('| Target | Ligand | Affinity |', 325)
write('05-table3-affinities.csv', caption('**Table 3 '), h3, r3)
