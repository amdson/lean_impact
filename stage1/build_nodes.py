import csv,re,collections
import xml.etree.ElementTree as ET
out=[]
def add(nid,tax,code,name,level,parent,disp,rule,note=''):
    out.append([nid,tax,code,name,level,parent,disp,rule,note])
NOTCLASS='s2: not a class of statements'
NODEP='s4: no deployment path (T1); default 9.2'
UNSURE='s5: unsure, so in'
# ---------- MSC
rows=list(csv.reader(open('taxonomies/msc2020.csv',encoding='latin1'),delimiter='\t'))[1:]
clean=lambda s:re.sub(r'\\\((.*?)\\\)',r'\1',s).strip()
two={r[0][:2]:clean(r[1]) for r in rows if re.fullmatch(r'\d\d-XX',r[0])}
three=[(r[0],clean(r[1])) for r in rows if re.fullmatch(r'\d\d[A-Z]xx',r[0])]
OUT2={'00':NOTCLASS,'01':NOTCLASS,'97':NOTCLASS}
for c in '17 18 19 22 32 54 83 85'.split(): OUT2[c]=NODEP
SPLIT={'03':'BDF','06':'E','08':'A','11':'HKLTYZ','12':'D','13':'P','14':'GNPQT','16':'Z','20':'BCFMP',
       '51':'EK','53':'AEZ','55':'NU','57':'QZ','58':'EJZ'}
LOW=set('26 28 30 31 39 40 43 44 46 47'.split())
NOTE3={'94Axx':'contains cryptography and authentication codes at five-digit level; those are out (s4)',
       '68Pxx':'contains encryption and privacy codes at five-digit level; those are out (s4, T2)',
       '81Pxx':'contains quantum cryptography at five-digit level; out (s4)',
       '91Axx':'incentive-compatibility statements are out (T2, B3); equilibrium computation is in',
       '91Bxx':'mechanism-design and auction-truthfulness statements are out (T2, B3)',
       '68Nxx':'verification of systems in use and single artifacts is out (T1, T3)',
       '68Mxx':'security and single-system results are out (T2, T3)'}
for c,n in two.items():
    if c in OUT2: add('MSC:'+c,'MSC2020',c+'-XX',n,2,'','out',OUT2[c])
    elif c in SPLIT: add('MSC:'+c,'MSC2020',c+'-XX',n,2,'','split','children differ')
    else: add('MSC:'+c,'MSC2020',c+'-XX',n,2,'','in',UNSURE if c in LOW else 'passes 3.1-3.3 at class level','low yield expected' if c in LOW else '')
n3=0
for code,n in three:
    c=code[:2]
    if c in OUT2: continue
    n3+=1
    if c in SPLIT:
        if code[2] in SPLIT[c]: add('MSC:'+code,'MSC2020',code,n,3,'MSC:'+c,'in','computational or applied child of a split class',NOTE3.get(code,''))
        else: add('MSC:'+code,'MSC2020',code,n,3,'MSC:'+c,'out',NODEP)
    else: add('MSC:'+code,'MSC2020',code,n,3,'MSC:'+c,'in','inherited',NOTE3.get(code,''))
# ---------- ACM
R='{http://www.w3.org/1999/02/22-rdf-syntax-ns#}'; ns={'skos':'http://www.w3.org/2004/02/skos/core#'}
C={}
for c in ET.parse('taxonomies/acm_ccs2012.xml').getroot().findall('skos:Concept',ns):
    C[c.get(R+'about')]=dict(name=c.find('skos:prefLabel',ns).text,nar=[n.get(R+'resource') for n in c.findall('skos:narrower',ns)],top=c.find('skos:topConceptOf',ns) is not None)
T31='3.1: no standard formal model'
A1={'General and reference':('out',NOTCLASS),'Security and privacy':('out','s4: cryptography, security, privacy (T2)'),
    'Social and professional topics':('out',T31)}
A2out={'Document types':NOTCLASS,'Cross-computing tools and techniques':NOTCLASS,
 'Human computer interaction (HCI)':T31,'Interaction design':T31,'Collaborative and social computing':T31,'Ubiquitous and mobile computing':T31,'Accessibility':T31,
 'Enterprise computing':T31,'Computer forensics':'T2','Arts and humanities':T31,'Education':T31,'Software creation and management':T31}
A2low={'Information systems applications','World Wide Web','Visualization','Network architectures','Network components','Network services','Network types',
 'Electronic commerce','Computers in other domains','Document management and text processing','Printed circuit boards','Communication hardware, interfaces and storage',
 'Hardware validation','Hardware test','Software organization and properties','Software notations and tools','Architectures'}
A2note={'Hardware validation':'per-design verification is out (B5); general algorithms only','Electronic commerce':'auction and payment-security statements are out (T2)',
 'Computational complexity and cryptography':'cryptography children are out (s4)','Semantics and reasoning':'verification of single artifacts is out (T3)',
 'Software organization and properties':'verification of systems in use and single artifacts is out (T1, T3)','Network properties':'network-security children are out (T2)'}
BAD=re.compile(r'crypt|secur|privacy|trust|adversar|mechanism design|auction|malware|forensic|digital cash|authenticat',re.I)
a3=0
for i,c in C.items():
    if not c['top']: continue
    n=c['name']; kids=[C[k]['name'] for k in c['nar']]
    if n in A1: d,r=A1[n]
    elif all(k in A2out for k in kids): d,r='out','all children out'
    elif any(k in A2out for k in kids): d,r='split','children differ'
    else: d,r='in','passes 3.1-3.3 at class level'
    add('ACM:'+i,'ACM CCS 2012',i,n,1,'',d,r)
    for k in c['nar']:
        kn=C[k]['name']
        if n in A1: add('ACM:'+k,'ACM CCS 2012',k,kn,2,'ACM:'+i,'out','inherited'); continue
        if kn in A2out: add('ACM:'+k,'ACM CCS 2012',k,kn,2,'ACM:'+i,'out',A2out[kn]); continue
        broad=len(C[k]['nar'])>=8
        g=[C[x]['name'] for x in C[k]['nar']]
        sp=broad and any(BAD.search(x) for x in g)
        note='; '.join(x for x in ['low yield expected' if kn in A2low else '',A2note.get(kn,''),'third level listed (%d children)'%len(g) if broad else ''] if x)
        add('ACM:'+k,'ACM CCS 2012',k,kn,2,'ACM:'+i,'split' if sp else 'in','children differ' if sp else (UNSURE if kn in A2low else 'passes 3.1-3.3 at class level'),note)
        if broad:
            for x in C[k]['nar']:
                a3+=1; xn=C[x]['name']
                if BAD.search(xn): add('ACM:'+x,'ACM CCS 2012',x,xn,3,'ACM:'+k,'out','s4/T2: cryptography, security, privacy, incentives')
                else: add('ACM:'+x,'ACM CCS 2012',x,xn,3,'ACM:'+k,'in','inherited')
# ---------- arXiv
s=open('taxonomies/arxiv_category_taxonomy.html').read()
ax=re.findall(r'<h4>([^<]*?)\s*<span>\(([^<]*)\)</span>',s)
XO={}
for c in 'math.HO math.GM cs.GL cs.OH cond-mat.other q-bio.OT stat.OT physics.gen-ph physics.pop-ph physics.ed-ph physics.hist-ph'.split(): XO[c]=NOTCLASS
for c in 'math.CT math.GN math.GT math.KT math.QA math.SG math.OA math.RA math.RT math.LO math.CV hep-th hep-ph astro-ph.CO astro-ph.GA astro-ph.HE astro-ph.SR astro-ph.EP'.split(): XO[c]=NODEP
for c in 'cs.CY cs.HC cs.DL'.split(): XO[c]=T31
for c in 'hep-ex nucl-ex'.split(): XO[c]='3.1: experimental results, not mathematical statements'
XO['cs.CR']='s4: cryptography and security'
XL=set('math.AC math.AG math.AT math.NT math.GR math.DG math.FA cs.SE cs.MM cs.SD cs.OS physics.soc-ph physics.ins-det physics.acc-ph gr-qc nucl-th astro-ph.IM cond-mat.mes-hall cond-mat.quant-gas cond-mat.supr-con nlin.AO nlin.CD nlin.CG nlin.PS nlin.SI econ.GN q-fin.GN physics.atm-clus physics.atom-ph physics.class-ph physics.space-ph'.split())
XN={'cs.GT':'incentive-compatibility statements are out (T2, B3)','econ.TH':'incentive-compatibility statements are out (T2, B3)','cs.LG':'adversarial-robustness and privacy statements are out (T2)','cs.IT':'cryptographic uses are out (s4)','math.IT':'alias of cs.IT'}
assert all(c in dict(ax) for c in list(XO)+list(XL)+list(XN)), [c for c in list(XO)+list(XL)+list(XN) if c not in dict(ax)]
for c,n in ax:
    if c in XO: add('ARX:'+c,'arXiv',c,n,1,'','out',XO[c])
    else: add('ARX:'+c,'arXiv',c,n,1,'','in',UNSURE if c in XL else 'passes 3.1-3.3 at class level','; '.join(x for x in ['low yield expected' if c in XL else '',XN.get(c,'')] if x))
# ---------- dwarfs (names as on pp. 11-12 and 16 of the report)
D=['Dense Linear Algebra','Sparse Linear Algebra','Spectral Methods','N-Body Methods','Structured Grids','Unstructured Grids','Monte Carlo','Combinational Logic','Graph traversal','Dynamic Programming','Backtrack and Branch+Bound','Construct Graphical Models','Finite State Machine']
for i,n in enumerate(D,1):
    add('DWF:%02d'%i,'Berkeley dwarfs (EECS-2006-183)',str(i),n,1,'','in','demand sweep','the report renames this dwarf MapReduce in its later summary (p. 20)' if i==7 else '')
for i,n in enumerate(['Aerospace certification','Medical devices','Nuclear licensing','Automotive'],1):
    add('REG:%02d'%i,'Regulated simulation domains (spec section 5)',str(i),n,1,'','in','demand sweep','named in the spec; no publisher taxonomy retrieved')
# ---------- spec-defined demand lists (spec section 5, exception to the retrieval rule; written out in taxonomies/README.md)
IND=['Electric grid operation and power markets','Logistics, routing and supply chains','Airline, rail and transit scheduling','Semiconductor manufacturing (lithography, process and device simulation)','Chip design (arithmetic, analog, memory, physical design)','Batteries and electrochemical devices','Drug discovery and molecular design','Chemical process engineering and catalysis','Combustion, engines and turbomachinery','Oil, gas and subsurface engineering','Telecommunications and wireless network operation','Finance and insurance computation','Medical imaging and diagnostics','Robotics and autonomous machines','Cloud and datacentre operations','AI training and inference at scale','Structural, civil and geotechnical engineering','Manufacturing and industrial process control','Gas pipelines and gas-electric coordination','Distribution grids and distributed energy resources','On-demand dispatch and warehouse robot fleets','Ports, maritime shipping and airport slot allocation','Airline revenue management and pricing','Payments, clearing and exchange matching engines','Insurance, catastrophe and actuarial modelling','Radiotherapy planning and nuclear imaging','Geothermal, CO2 storage and groundwater','Additive manufacturing, toolpaths, cutting and packing','Semiconductor fab operations','Buildings, code compliance and natural hazards','Protein and biologics design']
INF=['Database engines and query processing','Storage systems (file, object, flash, archival)','Distributed coordination, consensus and replication','Network protocols, congestion control and traffic engineering','Compilers, code generation and program optimisation','Numerical and mathematical libraries','Operating-system schedulers and memory allocators','Compression and media codecs','Geometry, CAD and meshing kernels','Optimisation and constraint solvers (LP, MIP, SAT, SMT)','Machine-learning frameworks and tensor compilers','Caching and content delivery','Hardware arithmetic and standard-cell libraries','Concurrent data structures and runtimes','LLM inference serving','Stream processing and incremental view maintenance','HPC batch scheduling','Garbage collectors and managed runtimes','Network configuration synthesis and routing','Video streaming and adaptive bitrate','FPGA mapping and hardware compilers','Equivalence checking and model checking algorithms','Model counting and constraint programming','Automatic differentiation and arbitrary-precision libraries','Geometric constraint solvers and CAD data exchange']
for pre,tax,L in [('IND','Compute- and design-heavy industries (spec section 5)',IND),('INF','Deployed software infrastructure (spec section 5)',INF)]:
    for i,n in enumerate(L,1):
        add('%s:%02d'%(pre,i),tax,str(i),n,1,'','in','demand sweep','spec-defined; no publisher list; '+('first draft of 25 November 2026' if i<=(18 if pre=='IND' else 14) else 'added 26 November 2026 from neighbours reported by run 2 agents'))
add('IEEE:--','IEEE technical societies','','(list not retrieved)','','','not retrieved','R7','ieee.org returned an empty response to an automated fetch')
add('SIAM:--','SIAM activity groups','','(list not retrieved)','','','not retrieved','R7','siam.org returned 403 to an automated fetch')
w=csv.writer(open('stage1/nodes.csv','w',newline=''))
w.writerow('node_id,taxonomy,code,name,level,parent,disposition,rule,note'.split(','))
w.writerows(out)
ids=[r[0] for r in out]; assert len(ids)==len(set(ids))
print('rows',len(out)); print('MSC two-digit',len(two),'three-digit raw',len(three),'three-digit listed',n3)
print('ACM raw concepts',len(C),'L1',sum(1 for r in out if r[1].startswith('ACM') and r[4]==1),'L2',sum(1 for r in out if r[1].startswith('ACM') and r[4]==2),'L3 listed',a3)
print('arXiv',len(ax))
cnt=collections.Counter((r[1].split(' ')[0],r[4],r[6]) for r in out)
for k in sorted(cnt,key=str): print(k,cnt[k])
print('IN leaf nodes (to search in 1B):')
par={r[5] for r in out}
leaf=[r for r in out if r[6]=='in' and r[0] not in par]
print(len(leaf), collections.Counter(r[1].split(' ')[0] for r in leaf), 'low-yield', sum('low yield' in r[8] for r in leaf))
print([ (r[2],r[3]) for r in out if r[1].startswith('ACM') and r[4]==3 and r[6]=='out'])
print([ r[3] for r in out if r[1].startswith('ACM') and r[4]==2 and r[6]=='split'])
