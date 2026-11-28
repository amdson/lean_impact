"""Readable view of stage1/categories.csv, ordered as spec section 3.5 orders the search:
kind of target, then checker result, then cluster. Run from the repo root."""
import csv,collections
rows=list(csv.DictReader(open('stage1/categories.csv')))
KO=['new object','unblocking proof','guarantee for an existing method','none']
KT={'new object':'1. New objects','unblocking proof':'2. Unblocking proofs','guarantee for an existing method':'3. Guarantees for existing methods','none':'4. No kind assigned (no named decision or use)'}
CO=['pass','uncertain','fail']
def cl(s,k):
    s=' '.join((s or '').split()); return s if len(s)<=k else s[:k].rsplit(' ',1)[0]+'…'
n=collections.Counter((r['target_kind'],r['checker']) for r in rows)
out=['# Candidate categories (stage 1B, runs 1 and 2)\n',
 f'{len(rows)} categories: {sum(r["run"]=="1" for r in rows)} from the 50 scopes of run 1 (ids like ALG-024), {sum(r["run"]=="2" for r in rows)} from run 2 (ids starting R2-) and {sum(r["run"]=="3" for r in rows)} from run 3 (ids starting R3-); runs 2 and 3 are the object-first scopes. Two scopes have leads but no categories: drug discovery (run 2, IND-07) and protein and biologics design (run 3, IND-31). Ordered by kind of target (spec section 3.5), then by checker result, then by cluster. Full fields, lead references and scale pointers are in `stage1/categories.csv`.\n',
 '**Read with care.** These are judgments from leads, not verified findings; nobody has gone back to the sources. For run 1 rows the kind of target and the `check` value are provisional: the kind was derived from the consolidation agents\' `type` field with a few overrides, and `check` is a default per cluster (`stage1/classify_kinds.py`); run 1 asked only the bottleneck question. For run 2 and run 3 rows both were set by the consolidation agents from object leads. Rows marked "possible duplicate of" were matched by word overlap only and have not been merged.\n',
 '**Checker:** pass = checkable target, named adopter, no gap between passing and usefulness; uncertain = missing adopter evidence or formal statement; fail = excluded, reason given.\n',
 '| Kind | Pass | Uncertain | Fail |','|---|---|---|---|']
for k in KO: out.append(f"| {KT[k]} | {n[(k,'pass')]} | {n[(k,'uncertain')]} | {n[(k,'fail')]} |")
for k in KO:
    out.append(f'\n## {KT[k]}\n')
    for c in CO:
        rs=sorted([r for r in rows if r['target_kind']==k and r['checker']==c],key=lambda r:(r['cluster'],r['category_id']))
        if not rs: continue
        out.append(f'\n### {c.capitalize()} ({len(rs)})\n')
        cur=None
        for r in rs:
            if r['cluster']!=cur: cur=r['cluster']; out.append(f'\n#### {cur}\n')
            fl=[r['formality'],'check: '+cl(r['check'],90)]
            if r['b2_flag'].lower() in('true','1','yes'): fl.append('B2-flag')
            if r['possible_duplicate_group']: fl.append('dup group '+r['possible_duplicate_group'])
            if r['kind_basis'].startswith('coordinator'): fl.append('kind set by override')
            if r.get('possible_duplicate_of'): fl.append('possible duplicate of '+r['possible_duplicate_of'])
            out.append(f"- **{r['category_id']} — {cl(r['object'],160)}**: {cl(r['property'],300)}")
            out.append(f"  - {' · '.join(fl)}")
            if r.get('bottleneck'): out.append(f"  - Bottleneck: {r['bottleneck']} ({r['bottleneck_evidence']})")
            if r.get('provable_part'): out.append(f"  - Provable part: {cl(r['provable_part'],300)}")
            if r.get('current_best'): out.append(f"  - Current best: {cl(r['current_best'],220)}")
            if r.get('exchange_rate'): out.append(f"  - Exchange rate: {cl(r['exchange_rate'],220)}")
            if r['checker_reason']: out.append(f"  - Checker: {cl(r['checker_reason'],350)}")
            if r['adopters'].strip() not in('','[]'): out.append(f"  - Adopters: {cl(r['adopters'],250)}")
            if r['status_note']: out.append(f"  - Status: {cl(r['status_note'],250)}")
open('stage1/categories.md','w').write('\n'.join(out)+'\n')
print(len(out),'lines')
