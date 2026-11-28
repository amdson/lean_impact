"""Load result-pass notes (v2/notes/*.result.md) into results.csv, and their link hints into
v2/link_hints.csv. Safe to rerun: a note already imported (by origin) is skipped."""
import csv, glob, os, re
D = os.path.dirname(os.path.abspath(__file__))
res = list(csv.DictReader(open(f'{D}/results.csv'))); cols = list(res[0].keys())
topics = {r['id'] for r in csv.DictReader(open(f'{D}/topics.csv'))}
done = {r['origin'] for r in res}
n = max([int(r['id'][3:]) for r in res if r['id'].startswith('RP-')] or [0])
hints, added = [], 0
for path in sorted(glob.glob(f'{D}/notes/*.result.md')):
    sub = os.path.basename(path)[:-len('.result.md')]
    origin = f'result pass, notes/{os.path.basename(path)}'
    text = open(path).read()
    m = re.search(r'^## Link hints\s*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    if m: hints += [(sub, l[2:].strip()) for l in m.group(1).split('\n') if l.startswith('- ')]
    if origin in done: continue
    srcs = dict(re.findall(r'^- (S\d+) \| (\S+)', text, re.M))
    m = re.search(r'^## Result leaves\s*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m: print('no result section:', path); continue
    for block in re.split(r'^### R:\s*', m.group(1), flags=re.M)[1:]:
        lines = block.strip().split('\n'); f = {}
        for l in lines[1:]:
            mm = re.match(r'- (\w+):\s*(.*)', l.strip())
            if mm: f[mm.group(1)] = mm.group(2).strip()
        topic = (f.get('topic', '').strip('` ').split() or [sub])[0]
        if topic not in topics: topic = sub
        src = f.get('source', '')
        n += 1; added += 1
        res.append({'id': f'RP-{n:03d}', 'topic': topic, 'statement': lines[0].strip(), 'status': f.get('status', ''), 'type': f.get('type', ''),
                    'mark': f.get('mark', ''), 'source': '; '.join(srcs.get(s, s) for s in re.findall(r'S\d+', src)) or src, 'origin': origin,
                    'note': f.get('detail', '') + (' | used: ' + f['used'] if f.get('used') else ''), 'tags': ''})
w = csv.DictWriter(open(f'{D}/results.csv', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(res)
w = csv.writer(open(f'{D}/link_hints.csv', 'w', newline='')); w.writerow(['from', 'hint']); w.writerows(hints)
print('added', added, 'total', len(res), 'hints', len(hints))
