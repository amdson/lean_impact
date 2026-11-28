"""27 November 2026: record the 20 link checks, and link pass 3 from result-pass hints. One-off; DO NOT RERUN."""
import csv, os, re, glob, collections
D = os.path.dirname(os.path.abspath(__file__))
def load(n): return list(csv.DictReader(open(f'{D}/{n}')))
def save(n, rows, cols):
    w = csv.DictWriter(open(f'{D}/{n}', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
res, vals, links, rem = load('results.csv'), load('values.csv'), load('links.csv'), load('remarks.csv')
assert not any(l['id'] == 'L-063' for l in links), 'already run'
DATE = '2026-11-27'
def R(node, author, text): rem.append({'node': node, 'date': DATE, 'author': author, 'text': text})
# 1. checks
LD = {l['id']: l for l in links}; tally = collections.Counter()
for p in sorted(glob.glob(f'{D}/deep/L-*.check.md')):
    i = os.path.basename(p)[:5]
    m = re.search(r'^## Verdict\s*\n(.*?)(?=^## |\Z)', open(p).read(), re.M | re.S)
    text = ' '.join(m.group(1).split()) if m else ''
    v = re.match(r'\W*(holds, narrowed|holds|weakened|fails)', text, re.I)
    verdict = v.group(1).lower() if v else 'unclear'; tally[verdict] += 1
    l = LD[i]; old = l['grade']
    new = {'fails': 'no', 'weakened': 'maybe' if old == 'strong' else old}.get(verdict, old)
    l['gates'] += f' | checked {DATE}: {verdict} (deep/{i}.check.md)'
    if new != old: l['grade'] = new; l['grade_by'] += f'; lowered from {old} after check'
    R(i, 'checker (Sonnet)', text)
print(dict(tally))
# 2. link pass 3
ORIG = 'link pass 3, 27 November 2026'; P = 'proposed by coordinator, link pass 3'
L = [
 ('RP-006','V-122','A theory of component contracts that carries physical quantities (timing, heat, power, flow) through composition. One open result type behind three stalled plug-and-play capabilities: production lines (V-122), buildings assembled from standard components (V-269) and multistep chemistry lines (V-207).','G1 passes; G2 in source for buildings and flow chemistry (pages read), own for the theory being the gap; G3 passes; G4 large for construction; G5 unchecked','maybe'),
 ('RP-198','V-185','Proven and partial results on circuits with permanently defective parts bear directly on L-037; they suggest the mathematics is further along than L-037 assumed.','supports the check verdict on L-037 (weakened)','maybe'),
 ('RP-197','V-192','Self-repairing memory from local rules is proven possible; the known construction is far too large to build. The target is a construction with practical size.','G1 passes; G2 own; G4 speculative; G5 proven in principle, practical constants open','maybe'),
 ('RP-241','V-050','A proven method for showing that a designed lattice model has one stable low-temperature phase, applied to particles with designed interactions. Would turn the unique-product certificate of L-004 into a theorem for a stated interaction design.','G1 in part; G2 in part; G5 method proven, application open','maybe'),
 ('RP-311','V-019','A theorem that a whole fold pattern cannot branch at its flat state. States the open result behind L-011 from a source.','as L-011; G4 small','maybe'),
 ('RP-225','V-020','Effective stiffness of a lattice with a bounded density of missing members. A sourced partial result for the L-022 family.','as L-022 (weakened by check)','maybe'),
 ('RP-051','V-244','Demand-independent routing with proved congestion bounds, re-homed to satellite constellations whose links change every few minutes on a known timetable.','G1 passes; G2 in source (page read); G3 in part; G4 moderate; G5 unchecked','maybe'),
 ('RP-033','V-063','The coordination question is largely answered by a proven theorem; T-L08 (L-025) is mostly covered.','G5 mostly covered','no'),
 ('RP-052','V-240','Sufficient conditions for routing convergence are proven; the gap is adoption. Confirms the earlier remark.','G2 fails','no'),
]
n = 62
ids = {x['id'] for x in res} ; V = {v['id'] for v in vals}
for r, v, t, g, gr in L:
    n += 1; assert r in ids and v in V, (r, v)
    links.append({'id': f'L-{n:03d}', 'result': r, 'value': v, 'target': t, 'gates': g, 'grade': gr, 'grade_by': P, 'user_comment': '', 'source': ORIG})
save('links.csv', links, list(links[0].keys()))
for p in sorted(glob.glob(f'{D}/notes/*.result.md')):
    sub = os.path.basename(p)[:-10]
    m = re.search(r'^## Impressions\s*\n(.*?)(?=^## |\Z)', open(p).read(), re.M | re.S)
    if m: R(sub, 'worker (Sonnet), result pass', ' '.join(m.group(1).split()))
R('ROOT', 'coordinator', 'Link checks, 27 November 2026: of 20 links written by free association and checked against sources, 1 failed, 2 held in narrowed form and 17 were weakened, including all 5 graded strong. The usual reason: the mathematical gap is real, but practitioners name something else as what stops the capability (cost, hardware, standards, adoption), or testing and heuristics already get most of the benefit. In the value passes the workers wrote the line saying what mathematics would help; the sources did not. The links the user graded strong earlier (L-001, L-002, L-005, L-006) came from a process that searched for the attribution first. Lesson: gate G2 needs a source that names the missing result before a link is graded above maybe. Several checkers ran out of search budget, so some verdicts rest on thin evidence.')
save('remarks.csv', rem, list(rem[0].keys()))
# 3. topic counts and sources read
t = load('topics.csv'); tc = list(t[0].keys())
rc = collections.Counter(x['topic'] for x in res); vc = collections.Counter(x['topic'] for x in vals)
for x in t:
    x['result_leaves'] = str(rc.get(x['id'], 0)); x['value_leaves'] = str(vc.get(x['id'], 0))
    s = 0
    for suf in ('value', 'value2', 'result'):
        p = f"{D}/notes/{x['id']}.{suf}.md"
        if os.path.exists(p):
            s += len(re.findall(r'^- S\d+ \|', open(p).read(), re.M))
            if suf == 'result': x['last_visit'] = DATE; x['note'] = (x['note'] + '; ' if x['note'] else '') + f"result pass: notes/{x['id']}.result.md" if 'result pass' not in x['note'] else x['note']
    if s: x['sources_read'] = str(s)
save('topics.csv', t, tc)
with open(f'{D}/link_passes.csv', 'a', newline='') as f:
    csv.writer(f).writerow([DATE, '265 link hints from the 12 result-pass notes; new result leaves matched by keyword, not all read', len(L), 0, 'selective: 9 links; most hints pair a result with its home application and were not written as links'])
