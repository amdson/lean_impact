"""Adds target_kind, check and kind_basis to stage1/categories.csv (spec section 3.5).
Provisional: derived from the consolidation agents' `type` field, with a few overrides made by
the coordinating model after reading every row. No source was re-read. Run from the repo root."""
import csv
P='stage1/categories.csv'
rows=list(csv.DictReader(open(P)))
OVER={ # coordinator overrides, with the reason
 'NUM-034':('new object','the target is a new family of polynomial compositions'),
 'COD-054':('new object','a congestion-control algorithm with a starvation-freedom proof is wanted'),
 'COD-062':('new object','an eviction policy with a miss-ratio guarantee is wanted'),
 'COD-018':('new object','a code with a proven error floor is wanted'),
 'STA-016':('unblocking proof','regulators are the named party; the proof replaces per-design simulation'),
}
PHYS={'physical-sciences','earth-bio-regulated','pde-mechanics'}
for r in rows:
    t=r['type']
    if r['category_id'] in OVER: k,b=OVER[r['category_id']]; b='coordinator override: '+b
    elif t=='constructive': k,b='new object','from type=constructive'
    elif t=='certificate': k,b='guarantee for an existing method','from type=certificate'
    elif r['adopters'].strip() not in ('','[]'): k,b='unblocking proof','from type=%s with a named adopter'%t
    else: k,b='none','type=%s and no named party whose decision would change'%t
    if r['b2_flag'].strip().lower() in ('true','1','yes'): c='through a model (controlled plant)'
    elif r['cluster'] in PHYS: c='not assessed'
    else: c='exact'
    r['target_kind'],r['check'],r['kind_basis']=k,c,b+'; check is a cluster default; provisional'
f=[c for c in rows[0].keys() if c not in('target_kind','check','kind_basis')]
i=f.index('checker'); f=f[:i]+['target_kind','check','kind_basis']+f[i:]
w=csv.DictWriter(open(P,'w',newline=''),fieldnames=f); w.writeheader(); w.writerows(rows)
import collections
print(collections.Counter((r['target_kind'],r['checker']) for r in rows))
print(collections.Counter(r['check'] for r in rows))
