"""Link pass 1 (27 November 2026): free association by the coordinating model over
all result leaves and all value leaves. One-off; DO NOT RERUN."""
import csv, os, re, glob
D = os.path.dirname(os.path.abspath(__file__))
def load(n): return list(csv.DictReader(open(f'{D}/{n}')))
def save(n, rows, cols):
    w = csv.DictWriter(open(f'{D}/{n}', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
res, vals, links, rem = load('results.csv'), load('values.csv'), load('links.csv'), load('remarks.csv')
V = {v['id']: v for v in vals}
assert not any(l['id'] == 'L-012' for l in links), 'already run'
DATE = '2026-11-27'; ORIG = 'link pass 1, 27 November 2026'

# new result leaves a link needed: id, value leaf whose topic it takes, statement, status
NEW = [
 ('T-L01','V-170','For a photonic device layout and a bounded set of geometry errors (width, thickness, etch depth), a computable bound on the worst deviation of its response over the whole set, and a design method that returns layouts meeting a stated bound.','partial'),
 ('T-L02','V-173','A layout for a programmable mesh of optical interferometers in which the output error caused by imperfect elements stays bounded, or grows more slowly than the square root of depth, as the mesh grows, with a proof and a matching lower bound for meshes without correction.','partial'),
 ('T-L03','V-164','A condition on relay settings and inverter fault behaviour, checkable for a whole network at once, that guarantees every fault is isolated and no healthy line is disconnected, for networks with two-way flow and fault currents close to load currents.','open'),
 ('T-L04','V-109','For the standard model of light in optical fibre, either a transmission scheme whose proved rate keeps growing with power beyond the point where present schemes peak, or an upper bound on capacity that falls below the linear-channel bound.','open'),
 ('T-L05','V-087','A family of thin shells or lattices whose buckling load, for every imperfection up to a stated amplitude, is proved to stay within a stated fraction of the ideal load.','partial'),
 ('T-L06','V-111','Families of radar waveforms of a stated length and bandwidth with a proved bound on mutual interference between any two members, and a matching bound on how large such a family can be.','partial'),
 ('T-L07','V-053','For any target surface in a stated class, a construction of the alignment pattern in a flat sheet that makes the sheet take that shape on heating, with a proof that the shape is the unique stable one.','partial'),
 ('T-L08','V-063','A procedure that decides, for an application invariant and a set of operations in a stated class, whether the operations can run without coordination, and that generates a correct protocol for those that cannot.','partial'),
 ('T-L09','V-121','A procedure that turns a sequence-and-interlock specification into industrial controller code with a proof of the interlocks, composing machine by machine, with running time polynomial for a stated class of specifications.','partial'),
 ('T-L10','V-106','For antenna arrays built with phase shifters of a few bits and elements that drift within a stated bound, a construction that reaches a proved null depth and sidelobe level, with a lower bound showing how close it is to the best possible.','partial'),
]
cols = list(res[0].keys())
for i, v, s, st in NEW:
    res.append({'id': i, 'topic': V[v]['topic'], 'statement': s, 'status': st, 'type': '', 'mark': 'own', 'source': 'prior', 'origin': ORIG, 'note': f'written for a link to {v}; status from memory, unchecked', 'tags': ''})
save('results.csv', res, cols)

# links: result, value, target, gates, proposed grade
P = 'proposed by coordinator, link pass 1'
L = [
 ('T-L03','V-164','A network-wide protection condition for grids with weak, two-way fault current. Companion to L-005: a grid of inverters alone needs both a stability rule and protection that still works.','G1 passes (relay logic and inverter fault response are both programmed); G2 in source per worker; G3 passes, faults cannot be tested over all topologies; G4 large; G5 unchecked','strong'),
 ('T-S3','V-133','Logic constructions with a proved yield as a function of gate count and defect rate, for printed and flexible circuits where a sizeable fraction of devices is dead on arrival. Re-homes L-002 to a technology that exists today.','G1 passes; G2 own; G3 testing finds defects but does not remove them; G4 moderate, speculative; G5 unchecked','strong'),
 ('T-L01','V-170','A worst-case bound on a photonic circuit over all fabrication errors in a tolerance set, and layouts that meet it, so chips need no per-chip heater tuning. The mathematics extends PHY-071 (bounds on the best possible photonic design) from the nominal device to the worst case. Also serves V-022, V-139 and V-175.','G1 passes (Maxwell equations, specified geometry); G2 in source per worker; G3 in part, tuning works at a cost in power and test time; G4 large for data-centre optics; G5 unchecked','strong'),
 ('T-L02','V-173','A mesh layout whose error stays bounded as it grows, deciding whether analog optical computing can scale at all.','G1 passes; G2 in source per worker; G3 passes at scale; G4 speculative; G5 partly covered (error-correcting mesh designs exist), scaling law open','maybe'),
 ('R3-ETO-020','V-161','Export and import limits for each home that are proved safe for the feeder using local information only, so millions of small devices can be run as one plant.','G1 passes; G2 own; G3 passes, combinations cannot be tested; G4 large; G5 active field','maybe'),
 ('R3-HW-061','V-159','Electricity market clearing on the full network physics, by a relaxation with a proved gap and a repair step with a stated cost bound. D-A3 and R3-ETO-016 are the companion results.','G1 passes; G2 in source; G3 passes; G4 large (billions of dollars a year by regulator estimates, from memory); G5 crowded, long record of attempts','maybe'),
 ('D-A4','V-158','A set of study cases proved to cover all others, re-homed from operations to grid connection studies, so a batch of connection requests is cleared by one certified screen.','G1 passes; G2 weak, the backlog is partly process; G3 passes; G4 large; G5 unchecked','maybe'),
 ('D-A4','V-165','A real-time certificate that the grid survives any single failure, replacing conservative precomputed limits.','G1 passes; G2 own; G3 passes; G4 moderate; G5 partly covered','maybe'),
 ('T-R3','V-080','The air-traffic result of L-007 re-homed to orbit: a manoeuvre rule each operator follows, with proved separation, bounded fuel and no mutual deadlock under bounded position uncertainty.','G1 passes (orbital mechanics is close to exact); G2 own; G3 passes; G4 moderate now, growing; G5 unchecked. Needs operators to adopt it, as L-009 did','maybe'),
 ('T-L04','V-109','A scheme or bound for the nonlinear fibre channel. Every installed fibre would carry more if a scheme existed; a bound would end a stalled line of work. Also serves V-179.','G1 passes (the channel equation is well established); G2 in source; G3 passes; G4 large if positive, but the worker reports the field sees little headroom; G5 open for two decades','maybe'),
 ('T-L05','V-087','Shells and lattices that are provably insensitive to imperfection, removing the empirical knockdown factor in launch vehicles and light structures. Also serves V-020 and V-143.','G1 in part (geometry is designed, imperfections are measured); G2 in source; G3 in part, testing plus a knockdown factor works at a mass penalty; G4 moderate; G5 partly covered','maybe'),
 ('R3-ETO-033','V-124','Local rules with proved absence of deadlock and a throughput bound, carried from warehouses to farm, construction and search robots. D-G1 gives the throughput half.','G1 passes; G2 own; G3 in part; G4 moderate; G5 active','maybe'),
 ('R3-NRT-117','V-060','Checkpoint placement with a proved overhead bound under both kinds of failure, for machines that fail every few hours.','G1 passes; G2 in source; G3 in part; G4 moderate; G5 partly covered','maybe'),
 ('T-L08','V-063','A decision procedure for which operations need coordination, with generated protocols. R3-SYS-086 and R3-SYS-025 are neighbours.','G1 passes; G2 own; G3 in part; G4 moderate; G5 partly covered','maybe'),
 ('T-L09','V-121','Controller programs generated from the specification with proved interlocks, to cut commissioning time. R3-NRT-100 is the checking half; R3-NRT-080 serves the related V-122.','G1 passes; G2 own; G3 in part, commissioning tests catch most faults at a cost in time; G4 moderate to large; G5 synthesis exists at small scale','maybe'),
 ('T-L06','V-111','Waveform families with proved low mutual interference for hundreds of radars in view of each other.','G1 passes; G2 in source; G3 in part, signal processing mitigates today; G4 moderate; G5 partly covered','maybe'),
 ('T-L10','V-106','Arrays from coarse cheap parts with a proved null depth, for low-cost satellite terminals.','G1 in part; G2 in source; G3 in part, calibration works on the ground; G4 moderate; G5 partly covered','maybe'),
 ('T-L07','V-053','Exact inverse design of sheets that take a prescribed shape. Same kind of result as L-011.','G1 passes in part; G2 own; G4 small; G5 partly covered','maybe'),
 ('T-S5','V-050','The unique-product certificate of L-004 applied to a single target crystal, such as diamond for photonics. Also serves V-037 and V-051.','G1 in part; G2 in part; G5 a diamond colloidal crystal was reported in 2020 (from memory), so partly an experimental matter','maybe'),
 ('NUM-018','V-176','Fast direct solvers with proved stability, re-homed from general wave problems to the design of large lenses made of sub-wavelength structures on the full wave model.','G1 passes; G2 in source; G3 in part, approximations work for low numerical aperture; G4 moderate; G5 unchecked','maybe'),
 ('PDE-047','V-079','Trajectory optimisation with a certificate of global optimality, in bounded time on board.','G1 passes; G3 fails in part, local methods already land rockets; G4 small; G5 partly proven for powered descent','no'),
 ('OPT-021','V-119','A worst-case time bound for the solver inside a predictive controller. R2-CTL-012, R2-CTL-013 and D-I1 are the same family.','G1 passes; G3 fails in part, testing and margins serve today; G4 small to moderate; G5 partly covered','no'),
 ('COD-004','V-067','Storage codes with cheap repair over small alphabets. Already the home application of five result leaves.','G1 passes; G3 passes; G4 a constant factor in storage cost; G5 active','no'),
 ('R3-HW-051','V-137','Provably smallest arithmetic circuits. Already the home application of D-B6, COD-064 and R2-CHP-028.','G1 passes; G3 in part, search finds near-best circuits; G4 small','no'),
 ('T-R1','V-168','Same pairing as L-005; V-168 repeats V-013 from the converter side.','duplicate of L-005','no'),
]
n = 11
for r, v, t, g, gr in L:
    n += 1
    assert v in V and any(x['id'] == r for x in res), (r, v)
    links.append({'id': f'L-{n:03d}', 'result': r, 'value': v, 'target': t, 'gates': g, 'grade': gr, 'grade_by': P, 'user_comment': '', 'source': ORIG})
save('links.csv', links, list(links[0].keys()))

# remarks: workers' impressions on subfields; reasons for no link on value leaves
def R(node, author, text): rem.append({'node': node, 'date': DATE, 'author': author, 'text': text})
for p in sorted(glob.glob(f'{D}/notes/*.value.md')):
    sub = os.path.basename(p)[:-9]
    m = re.search(r'^## Impressions\s*\n(.*?)(?=^## |\Z)', open(p).read(), re.M | re.S)
    if m: R(sub, 'worker (Sonnet), value pass', ' '.join(m.group(1).split()))
NOLINK = {
 'V-032': 'No link. Block copolymer patterning failed the second-track tests on 27 November 2026: the energy model is fitted and defects are set by kinetics. V-048 repeats it.',
 'V-048': 'No link; repeats V-032.',
 'V-036': 'No link. Codes for DNA storage failed the second-track tests: synthesis cost is the bottleneck and codes already tolerate very noisy synthesis.',
 'V-135': 'No link. Analog in-memory computing failed the second-track tests: the remaining limit is small analog noise in every cell, which codes do not remove.',
 'V-184': 'No link of its own; it is V-001 for one hardware type.',
 'V-034': 'No new link; covered by L-003 (leak-free DNA circuits), which the user judged too dependent on biophysics experiments.',
 'V-040': 'No link. Likely bottlenecked on experiment, as the user judged L-003.',
 'V-041': 'No link. Likely bottlenecked on experiment, as the user judged L-003.',
 'V-061': 'No link. A verified kernel is undone engineering work more than a missing idea.',
 'V-076': 'No link. Undone engineering work more than a missing idea.',
 'V-074': 'No link. The aerodynamic model is fitted, so a certificate would be about the model and not the aircraft.',
 'V-130': 'No link. Device models are fitted; a proof about the abstraction would not carry to silicon without a certified device model, which is measurement.',
 'V-180': 'No link. The limit is a physical conservation law of the display, not a design question.',
 'V-102': 'No link. Scaling is limited by cabling and economics more than by a missing algorithm.',
 'V-108': 'No link. Stalled for economic and regulatory reasons; databases replaced sensing.',
 'V-088': 'No new link; same pairing as V-003, which shrank under the in-principle check.',
}
for k, t in NOLINK.items(): R(k, 'coordinator, link pass 1', t)
linked = {l['value'] for l in links} | {'V-022','V-139','V-175','V-179','V-020','V-143','V-037','V-051','V-122'}
fitted = 0
for v in vals:
    if v['origin'].startswith('value pass') and v['id'] not in linked and v['id'] not in NOLINK and v['model'].startswith('fitted'):
        R(v['id'], 'coordinator, link pass 1', 'No link sought in pass 1: the model is fitted to measurement, so an exact result carries over weakly.'); fitted += 1
save('remarks.csv', rem, list(rem[0].keys()))
left = [v['id'] for v in vals if v['id'] not in linked and v['id'] not in NOLINK and not v['model'].startswith('fitted') and v['origin'].startswith('value pass')]
print('links', len(L), 'new results', len(NEW), 'fitted remarks', fitted, 'designed leaves with neither link nor remark', len(left))
print(' '.join(left))
with open(f'{D}/link_passes.csv', 'a', newline='') as f:
    csv.writer(f).writerow([DATE, 'all 332 result leaves (short form) and all 184 value leaves', len(L), len(NEW), f'free association by coordinator; {len(left)} designed-model value leaves left for the backstop'])
