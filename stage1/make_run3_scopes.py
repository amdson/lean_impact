"""Scope files for run 3: the demand nodes added on 26 November 2026 (IND:19-31, INF:15-25) and 16 groups of
academic nodes chosen for their likelihood of wanted objects. Run from the repo root."""
import csv, json, re
rows=list(csv.DictReader(open('stage1/nodes.csv')))
src=open('stage1/make_run2_scopes.py').read()
DEMAND=re.search(r'DEMAND="""(.*?)"""',src,re.S).group(1).replace('leads/run2/','leads/run3/')
out=[]
for r in rows:
    if r['node_id'][:4] in ('IND:','INF:') and 'added 26 November' in r['note']:
        sid=r['node_id'].replace(':','-'); pre=sid.replace('-','')
        open(f'stage1/scopes/{sid}.md','w').write(DEMAND.format(sid=sid,nid=r['node_id'],name=r['name'],tax=r['taxonomy'],pre=pre)); out.append(sid)
ACAD="""# Scope {sid}

**Scope:** {what}

{kids}

Ask the two questions of the brief, the wanted-objects question first. This is an academic classification, so also go to the tools, libraries, standards and systems that practitioners in these areas build and maintain, and read what their maintainers say they lack.{note}

**Lead ids:** L-{pre}-001 onward. Set each lead's `scope` to the child area it belongs to.

**Output path:** /Users/amdson/dev/lean_impact/leads/run3/{sid}.md
"""
G=[('ACM-machine-learning','ML',['Machine learning']),
('ACM-distributed-concurrent-computing','DCC',['Distributed computing methodologies','Concurrent computing methodologies']),
('ACM-parallel-computing','PAR',['Parallel computing methodologies']),
('ACM-design-and-analysis-of-algorithms','DAA',['Design and analysis of algorithms']),
('ACM-logic-semantics','LOG',['Logic','Semantics and reasoning']),
('ACM-formal-languages-models','FLM',['Formal languages and automata theory','Models of computation']),
('ACM-real-time-systems','RTS',['Real-time systems']),
('ACM-embedded-cyber-physical','ECP',['Embedded and cyber-physical systems']),
('ACM-dependable-fault-tolerant','DFT',['Dependable and fault-tolerant systems and networks']),
('ACM-vlsi-design','VLSI',['Very large scale integration design']),
('ACM-integrated-circuits-power','ICP',['Integrated circuits','Power and energy']),
('ACM-hardware-robustness-test','HRT',['Robustness','Hardware test']),
('ACM-information-retrieval','IR',['Information retrieval']),
('ACM-network-algorithms-performance','NAP',['Network algorithms','Network performance evaluation']),
('ACM-software-notations-tools','SNT',['Software notations and tools'])]
for sid,pre,names in G:
    ns=[next(r for r in rows if r['taxonomy'].startswith('ACM') and r['level']=='2' and r['name']==n) for n in names]
    kids=[r for n in ns for r in rows if r['parent']==n['node_id'] and r['disposition']=='in']
    what=('taxonomy node'+('s ' if len(ns)>1 else ' ')+' and '.join(f"{n['node_id']} — \"{n['name']}\"" for n in ns)+' (ACM Computing Classification System 2012).')
    k=('Their listed children are the rows of your coverage table (split a broad child into two or three rows, merge very narrow ones):\n\n'+'\n'.join('- '+r['name'] for r in kids)) if kids else 'No children are listed in the backbone: choose five to eight child areas yourself for the coverage table, covering the largest activities first.'
    notes=[n['note'] for n in ns if n['note'] and 'third level' not in n['note'].split(';')[0] ]
    notes=[x for n in ns for x in n['note'].split('; ') if x and 'third level' not in x and 'low yield' not in x]
    note=(' Scope limits from the backbone: '+'; '.join(notes)+'.') if notes else ''
    if sid=='ACM-software-notations-tools': note+=' Give priority to programming languages, compilers\' front ends, type systems, build and package tools, and program analysis as general algorithms. Verification of one piece of software already in use is out of scope.'
    open(f'stage1/scopes/{sid}.md','w').write(ACAD.format(sid=sid,what=what,kids=k,note=note,pre=pre)); out.append(sid)
qf=[r for r in rows if r['code'].startswith('q-fin') or r['code']=='econ.EM']
open('stage1/scopes/ARX-q-fin-econ.md','w').write(ACAD.format(sid='ARX-q-fin-econ',what='the arXiv archive "Quantitative Finance" (q-fin) and the category econ.EM (Econometrics).',kids='The categories are the rows of your coverage table:\n\n'+'\n'.join(f"- {r['code']} {r['name']}" for r in qf),note=' A demand-side scope on finance and insurance computation was run earlier; favour areas it is unlikely to have reached (econometric estimators, market microstructure, portfolio construction, statistical finance). Incentive-compatibility statements are out of scope.',pre='QFE')); out.append('ARX-q-fin-econ')
json.dump(out,open('stage1/scopes/_run3.json','w'))
print(len(out)); print(json.dumps(out))
