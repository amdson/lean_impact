"""Merges stage1/categories_parts/run2-*.jsonl and run3-*.jsonl into stage1/categories.csv (idempotent), flags possible
duplicates between rows by word overlap, and writes the agents' inferred wants to gaps/unformulated.md.
Run from the repo root."""
import csv,json,glob,re,os,collections
P='stage1/categories.csv'
old=[r for r in csv.DictReader(open(P)) if r.get('run','1')=='1']
for r in old: r['run']='1'
PRE={'optimisation-operations':'OPS','chips-compilers-ai':'CHP','data-systems':'DAT','networks-media-imaging':'NET','control-numerics-geometry':'CTL','physical-engineering':'ENG','physical-engineering-a':'ENA','physical-engineering-b':'ENB','energy-transport-ops':'ETO','finance-ml-retrieval':'FMR','engineering-health':'EHL','systems-software':'SYS','networks-realtime':'NRT','hardware':'HW','theory-languages-libraries':'TLL','buildings-hazards':'BLD'}
def j(v): return '; '.join(map(str,v)) if isinstance(v,list) else ('' if v is None else str(v))
new=[]; inferred=[]
for f in sorted(glob.glob('stage1/categories_parts/run[23]-*.jsonl')):
    b=os.path.basename(f); run=b[3]; cl=b[5:-6]; n=0
    for l in open(f):
        if not l.strip(): continue
        x=json.loads(l)
        if 'object' not in x: inferred+= [('run%s/%s'%(run,cl),s) for s in x.get('inferred',[])]; continue
        n+=1; r={k:j(v) for k,v in x.items()}
        r.update(category_id='R%s-%s-%03d'%(run,PRE[cl],n),cluster='run%s/%s'%(run,cl),run=run,kind_basis='consolidation agent, from leads',b2_flag=str(bool(x.get('b2_flag'))))
        new.append(r)
rows=old+new
STOP=set('the a an of for and or in on to with under by at from as is are that which its their be can not no than into over per via vs versus e g incl including etc based new existing method methods algorithm algorithms guarantee guarantees bound bounds error problem problems model models solver solvers large scale stated class'.split())
def toks(r): return {w for w in re.findall(r'[a-z0-9]+',(r['object']+' '+r['property']).lower()) if len(w)>2 and w not in STOP}
T=[toks(r) for r in rows]
df=collections.Counter(w for t in T for w in t)
import math
def wt(w): return math.log(len(rows)/df[w])
for r in rows: r['possible_duplicate_of']=''
pairs=0
for i in range(len(old),len(rows)):
    best=(0,None)
    for k in range(len(rows)):
        if k==i: continue
        inter=T[i]&T[k]
        if len(inter)<3: continue
        s=sum(wt(w) for w in inter)/max(1e-9,min(sum(wt(w) for w in T[i]),sum(wt(w) for w in T[k])))
        if s>best[0]: best=(s,k)
    if best[0]>=0.5:
        rows[i]['possible_duplicate_of']='%s (%.2f)'%(rows[best[1]]['category_id'],best[0]); pairs+=1
f=list(csv.DictReader(open(P)).fieldnames)
for c in ['run','current_best','metric','exchange_rate','provable_part','possible_duplicate_of']:
    if c not in f: f.append(c)
w=csv.DictWriter(open(P,'w',newline=''),fieldnames=f,extrasaction='ignore',restval=''); w.writeheader(); w.writerows(rows)
os.makedirs('gaps',exist_ok=True)
with open('gaps/unformulated.md','w') as g:
    g.write('# Unformulated and inferred targets\n\nNot entries (rule R2). Each item below is a leads agent\'s own inference: an object no source asks for, which would remove a bottleneck a source describes. Collected from the "Inferred wants" sections of the run 2 and run 3 lead files by the consolidation agents. The drug discovery scope (IND-07) is not included.\n')
    cur=None
    for cl,s in inferred:
        if cl!=cur: cur=cl; g.write('\n## %s\n\n'%cl)
        g.write('- [inferred] %s\n'%' '.join(s.split()))
print(len(old),'run 1 +',len(new),'runs 2-3 =',len(rows),'| flagged',pairs,'| inferred',len(inferred))
c=collections.Counter((r['target_kind'],r['checker']) for r in rows)
for k in sorted(c): print(k,c[k])
for r in rows[len(old):]:
    if r['possible_duplicate_of'] and r['checker']=='pass':
        o=next(x for x in rows if x['category_id']==r['possible_duplicate_of'].split()[0])
        print(r['category_id'],'|',r['object'][:60],'  ~  ',o['category_id'],o['object'][:60])
