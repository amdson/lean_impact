"""Load value-pass notes (v2/notes/*.value.md) into values.csv. Safe to rerun:
a note already imported (by origin) is skipped."""
import csv, glob, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
vals = list(csv.DictReader(open(f'{D}/values.csv')))
cols = list(vals[0].keys())
topics = {r['id'] for r in csv.DictReader(open(f'{D}/topics.csv'))}
done = {v['origin'] for v in vals}
n = max(int(v['id'][2:]) for v in vals)
added = 0
for path in sorted(glob.glob(f'{D}/notes/*.value.md') + glob.glob(f'{D}/notes/*.value2.md')):
    sub = re.sub(r'\.value2?\.md$', '', os.path.basename(path))
    origin = f'value pass, notes/{os.path.basename(path)}'
    if origin in done:
        continue
    text = open(path).read()
    srcs = dict(re.findall(r'^- (S\d+) \| (\S+)', text, re.M))
    m = re.search(r'^## Value leaves\s*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m:
        print('no value section:', path); continue
    for block in re.split(r'^### V:\s*', m.group(1), flags=re.M)[1:]:
        lines = block.strip().split('\n')
        f = {}
        for l in lines[1:]:
            mm = re.match(r'- (\w+):\s*(.*)', l.strip())
            if mm: f[mm.group(1)] = mm.group(2).strip()
        topic = f.get('topic', '').strip('` ').split()[0] if f.get('topic') else sub
        if topic not in topics: topic = sub
        src = f.get('source', '')
        link = '; '.join(srcs.get(s, s) for s in re.findall(r'S\d+', src)) or src
        state = f.get('state', '')
        worth = f.get('worth', '')
        n += 1; added += 1
        vals.append({
            'id': f'V-{n:03d}', 'topic': topic, 'description': lines[0].strip(),
            'state': state, 'worth': worth, 'model': f.get('model', ''),
            'obstacles': f.get('obstacles', ''), 'practice': f.get('practice', ''),
            'mark': f.get('mark', ''), 'source': link, 'origin': origin,
            'note': ('wants: ' + f.get('wants', '') + (' | math: ' + f['math'] if f.get('math') else '')),
            'tags': 'speculative' if (worth.lower().startswith('speculative') or state in ('stalled', 'abandoned', 'works at toy scale')) else '',
        })
w = csv.DictWriter(open(f'{D}/values.csv', 'w', newline=''), fieldnames=cols)
w.writeheader(); w.writerows(vals)
print('added', added, 'total', len(vals))
