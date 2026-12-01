#!/usr/bin/env python3
"""Tally the graded pairs: existing + newly judged. Honest buckets only."""
import json, re, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
E=json.load(open(os.path.join(HERE,'config','existing_pairs.json')))
D=json.load(open(os.path.join(HERE,'out','decisions.json')))

def n_of(p):
    m=re.match(r'(\d+)\s+pairs', str(p.get('counts_as') or ''))
    return int(m.group(1)) if m else 1

rows=[]
for paper in D['judged']:
    for p in paper['pairs']:
        t=str(p.get('tier') or '')
        if t.startswith('adds evidence'): cls='evidence_only'
        elif 'excluded' in t: cls='excluded'
        elif t.startswith('C'): cls='tierC'
        elif t.startswith('pending'): cls='pending_class'
        elif t.startswith('A'): cls='tierA'
        elif t.startswith('B'): cls='tierB'
        else: cls='other'
        rows.append({'n':n_of(p),'cls':cls,'ft':paper.get('full_text_read',False),
                     'target':p.get('target'),'ligand':p.get('ligand'),'tier':t,'pmid':paper['pmid']})
tot=lambda f: sum(r['n'] for r in rows if f(r))
print('existing graded pairs (Table 2):               21')
print('new Tier A candidates (full text read):       ', tot(lambda r:r['cls']=='tierA' and r['ft']))
print('new Tier B (full text read):                  ', tot(lambda r:r['cls']=='tierB' and r['ft']))
print('new Tier B (abstract-level, controls unread): ', tot(lambda r:r['cls']=='tierB' and not r['ft']))
print('new Tier C / negative:                        ', tot(lambda r:r['cls']=='tierC'))
print('excluded, documented:                         ', tot(lambda r:r['cls']=='excluded'))
print('pending a class decision (14-3-3 glues):      ', tot(lambda r:r['cls']=='pending_class'))
print('evidence added to an existing pair:           ', tot(lambda r:r['cls']=='evidence_only'))
g=tot(lambda r:r['cls'] in ('tierA','tierB'))
print('-'*62)
print('new pairs that would enter Table 1 (A or B):  ', g)
print('TABLE TOTAL if all accepted:                   ', 21+g)
print('of which graded from a full-text read:        ', tot(lambda r:r['cls'] in ('tierA','tierB') and r['ft']))
print('papers judged:', len(D['judged']), '| full texts read:', sum(1 for p in D['judged'] if p.get('full_text_read')))
