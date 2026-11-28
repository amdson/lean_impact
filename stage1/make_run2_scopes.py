"""Scope files for run 2: the spec-defined demand nodes (IND, INF) and the three MSC classes
the first consolidation showed were missing (90, 93, 76). Run from the repo root."""
import csv, json
rows=list(csv.DictReader(open('stage1/nodes.csv')))
out=[]
DEMAND="""# Scope {sid}

**Scope:** demand-side node {nid} — "{name}" ({tax}).

This is a demand-side node: start from what is built, run or designed here, not from the academic literature about it. Ask the two questions of the brief, the wanted-objects question first. Name the main tools, libraries, engines, protocols or design flows in use, then find what their maintainers and users say they lack: read "limitations" and "future work" sections of the papers that describe them, roadmaps, wish lists, issue trackers, standards requirements, contest and benchmark reports. For each wanted object record the five parts of an `object` lead and whether a passed check would be `exact` or `through a model`. Record any exchange rate a source states between a metric and money, time or outcomes. Record, in the source's words, whether the missing piece is an object, a guarantee, or instead model fidelity, validation data, or specification.

Choose five to eight child areas yourself for the coverage table, covering the largest activities first. This list of nodes was drafted by hand and is not complete: in "Not reached", name any neighbouring industry or class of software you met that deserves a node of its own.

**Lead ids:** L-{pre}-001 onward. Set each lead's `scope` to the child area it belongs to.

**Output path:** /Users/amdson/dev/lean_impact/leads/run2/{sid}.md
"""
MSC="""# Scope {sid}

**Scope:** the sibling group under {nid} — "{name}" (Mathematics Subject Classification 2020).

Its in-scope three-digit children are the rows of your coverage table:

{kids}

Ask the two questions of the brief, the wanted-objects question first.

**Lead ids:** L-{pre}-001 onward. Set each lead's `scope` to the child code it belongs to.

**Output path:** /Users/amdson/dev/lean_impact/leads/run2/{sid}.md
"""
for r in rows:
    if r['node_id'][:4] in ('IND:','INF:'):
        sid=r['node_id'].replace(':','-'); pre=sid.replace('-','')
        open(f'stage1/scopes/{sid}.md','w').write(DEMAND.format(sid=sid,nid=r['node_id'],name=r['name'],tax=r['taxonomy'],pre=pre)); out.append(sid)
for code in ('90','93','76'):
    p=next(r for r in rows if r['node_id']=='MSC:'+code)
    kids='\n'.join(f"- {r['code']} {r['name']}" for r in rows if r['parent']==p['node_id'] and r['disposition']=='in')
    assert kids, code
    sid='MSC-'+code
    open(f'stage1/scopes/{sid}.md','w').write(MSC.format(sid=sid,nid=p['node_id'],name=p['name'],kids=kids,pre=code)); out.append(sid)
json.dump(out,open('stage1/scopes/_run2.json','w'))
print(len(out),'scopes'); 
