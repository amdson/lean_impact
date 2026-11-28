"""Link pass 2 (27 November 2026): free association by the coordinating model over
the 171 round-two value leaves and all result leaves. One-off; DO NOT RERUN."""
import csv, os, re, glob, collections
D = os.path.dirname(os.path.abspath(__file__))
def load(n): return list(csv.DictReader(open(f'{D}/{n}')))
def save(n, rows, cols):
    w = csv.DictWriter(open(f'{D}/{n}', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
res, vals, links, rem = load('results.csv'), load('values.csv'), load('links.csv'), load('remarks.csv')
V = {v['id']: v for v in vals}
assert not any(l['id'] == 'L-037' for l in links), 'already run'
DATE = '2026-11-27'; ORIG = 'link pass 2, 27 November 2026'
NEW = [
 ('T-M01','V-185','For a grid of switches in which each is defective independently with a stated probability, the largest defect rate at which any circuit of n gates can be laid out on a grid of size proportional to n with high probability, and a fast algorithm that finds the layout.','open'),
 ('T-M02','V-306','A switching sequence and a sizing rule under which a set of current-limited inverters energises a dead network step by step, with proved bounds on inrush current and proved stability at every step.','open'),
 ('T-M03','V-280','A theory for circuits that signal by handshake instead of a clock, in which timing correctness and test coverage are proved component by component and carry over to any composition.','partial'),
 ('T-M04','V-282','The best trade-off between extra memory and recomputation when an ordinary program is run reversibly, for the program structures that occur in practice, with schedules that reach it.','partial'),
 ('T-M05','V-334','For a network of optical switches with no buffers and a fixed dead time at each change, connection schedules with proved throughput and delay under bursty traffic, and the best possible trade-off between the two.','partial'),
 ('T-M06','V-197','A simulation rule for atoms at an electrode held at a chosen voltage and acidity that is proved to sample the correct open-system distribution, as thermostats do for temperature.','partial'),
 ('T-M07','V-253','A way of enclosing the set of states a system can reach whose over-estimate is proved not to grow with time, for a stated class of dynamics.','partial'),
 ('T-M08','V-346','A test that an analog quantum simulator is running the intended model, with cost growing polynomially in size and proved sensitivity to every error above a stated size.','partial'),
 ('T-M09','V-345','For a chain of quantum repeaters with stated loss and noise, the provably best node spacing and schedule of entanglement swapping and purification.','partial'),
 ('T-M10','V-206','Layouts of branching channels that divide a flow equally among many copies of a reactor, with a proved bound on the imbalance when some channels are partly blocked.','partial'),
 ('T-M11','V-241','A rule for sending over several network paths at once, proved fair to single-path connections, convergent and free of oscillation, without knowing which paths share a bottleneck.','partial'),
]
cols = list(res[0].keys())
for i, v, s, st in NEW:
    res.append({'id': i, 'topic': V[v]['topic'], 'statement': s, 'status': st, 'type': '', 'mark': 'own', 'source': 'prior', 'origin': ORIG, 'note': f'written for a link to {v}; status from memory, unchecked', 'tags': ''})
save('results.csv', res, cols)
P = 'proposed by coordinator, link pass 2'
L = [
 ('T-M01','V-185','A sharp threshold and a layout algorithm for building circuits on randomly defective switch grids. This is the configure-around-defects route to bottom-up hardware, abandoned after the 2000s; it pairs with L-001 and L-002. Also serves V-288, V-192 and V-284.','G1 passes; G2 in source (no mapping with guaranteed success; the worker read the page); G3 in part, each chip must still be tested to find its defects; G4 speculative, large if bottom-up fabrication returns; G5 unchecked','strong'),
 ('T-M02','V-306','A proved restart sequence for a grid of inverters after a total blackout. Third member of the inverter-grid group with L-005 (stability) and L-012 (protection).','G1 passes; G2 in source; G3 passes, a blackout restart cannot be rehearsed on the real grid; G4 large; G5 unchecked','strong'),
 ('T-R1','V-307','The device-level stability condition of L-005, used a second way: an inverter software update that still meets the condition needs no new grid study.','G1 passes; G2 in source; G3 passes; G4 large; G5 as L-005, active','maybe'),
 ('T-L03','V-302','The protection condition of L-012 carried to direct-current grids, where faults rise faster than breakers act. Also serves V-304 and V-310.','G1 passes; G2 in source (search summary only); G3 passes; G4 large for offshore wind; G5 unchecked; breaker hardware cost is a second obstacle','maybe'),
 ('T-S3','V-287','Logic that is correct for any pattern of wrong-type or missing nanotubes up to a stated fraction. Also serves V-186.','G1 passes; G2 in source; G4 speculative; G5 partly covered (layout methods for this exist), general yield theory open','maybe'),
 ('T-M03','V-280','Clockless chips with push-button design and test.','G1 passes; G2 in source (tools and test, not physics); G3 passes; G4 moderate (clock power and timing margin); G5 partly covered. May be undone engineering more than a missing idea','maybe'),
 ('T-M04','V-282','A compiler from ordinary programs to reversible circuits at least cost, a precondition for computing that recovers its switching energy (V-281).','G1 passes; G2 in part, the resonator is physics; G4 speculative; G5 partly covered','maybe'),
 ('T-M05','V-334','Schedules for buffer-free optical switching in data centres. Also serves V-243.','G1 passes; G2 in source; G3 passes; G4 moderate (network power); G5 partly covered by recent theory','maybe'),
 ('T-M06','V-197','Electrode simulation at fixed voltage and acidity. The object is a new sampling rule, exact by construction, although the energies it runs on are approximate.','G1 passes for the rule; G2 in source (page read); G3 passes; G4 moderate to large (electrolysers, batteries, corrosion); G5 partly covered','maybe'),
 ('D-D5','V-325','A wider class of interacting-electron models that can be simulated without the sign problem.','G1 passes (the model is exact by definition); G2 in source; G3 passes; G4 speculative; G5 open for decades, hardness results limit what is possible','maybe'),
 ('T-M08','V-346','A scalable test that an analog quantum simulator ran the model it was given.','G1 passes; G2 in source; G3 passes; G4 conditional on such machines being useful; G5 partly covered','maybe'),
 ('T-M09','V-345','A provably best repeater chain design for long-distance entanglement.','G1 passes; G2 in source; G4 conditional and speculative; G5 partly covered','maybe'),
 ('T-M07','V-253','Guaranteed enclosures that do not blow up over long times. Would also serve V-125 and V-118, where reachable-set growth is the limit.','G1 passes; G2 in source; G3 passes; G4 moderate, through verification of vehicles and plants; G5 partly covered, long record of attempts','maybe'),
 ('R2-CTL-105','V-229','Reliable brick-cell meshing of any solid. Same family as L-006, which the user graded strong.','as L-006','maybe'),
 ('T-L07','V-233','Printed flat pieces that take a specified shape on a trigger. Same result as L-029.','as L-029; G4 small','maybe'),
 ('R3-BLD-001','V-275','Building permits checked by computer against the code. Also serves V-269.','G1 passes; G2 weak, sources blame data formats and adoption as much as method; G4 large; G5 unchecked. Needs authorities to adopt it, as L-009 did','maybe'),
 ('T-M10','V-206','Scaling flow chemistry by copying channels with provably equal flow.','G1 passes; G2 in source; G3 in part; G4 moderate; G5 partly covered','maybe'),
 ('T-M11','V-241','Multipath transport that is fair by construction. D-E3 is the neighbouring result.','G1 passes; G2 in source (page read); G3 in part; G4 moderate; G5 partly covered','maybe'),
 ('T-L01','V-337','The tolerance certificate of L-014 applied to optical links inside computers, removing heater loops. Also serves V-342.','as L-014','maybe'),
 ('R3-TLL-020','V-249','Checkpoint schedules for differentiating large simulators in bounded memory. Home application of the result.','G1 passes; G3 in part; G4 moderate; G5 partly covered','maybe'),
 ('PDE-034','V-255','Stability of coupled simulations built from black-box codes. Home application.','G1 passes; G4 moderate; G5 unchecked','maybe'),
 ('R2-CTL-067','V-252','Automatic choice of number precision with an accuracy guarantee. Home application.','G3 fails in part, trial runs serve today; G4 small to moderate','no'),
 ('T-R6','V-247','Identical results on any machine. Same family as L-010, which the user graded no; also V-217 and V-218.','as L-010','no'),
 ('R2-CHP-089','V-224','Detecting silent hardware errors in training. Home application.','G3 in part; G4 small to moderate','no'),
 ('D-D1','V-202','One energy formula for all bonding situations. Home application; the area shrank under the in-principle check.','accuracy comes from fitting','no'),
 ('ALG-065','V-254','Computer algebra with checked answers. Home application.','G4 small','no'),
]
n = 36
for r, v, t, g, gr in L:
    n += 1
    assert v in V and any(x['id'] == r for x in res), (r, v)
    links.append({'id': f'L-{n:03d}', 'result': r, 'value': v, 'target': t, 'gates': g, 'grade': gr, 'grade_by': P, 'user_comment': '', 'source': ORIG})
save('links.csv', links, list(links[0].keys()))
def R(node, author, text): rem.append({'node': node, 'date': DATE, 'author': author, 'text': text})
for p in sorted(glob.glob(f'{D}/notes/*.value2.md')):
    sub = os.path.basename(p)[:-10]
    m = re.search(r'^## Impressions\s*\n(.*?)(?=^## |\Z)', open(p).read(), re.M | re.S)
    if m: R(sub, 'worker (Sonnet), value pass round 2', ' '.join(m.group(1).split()))
C = 'coordinator, link pass 2'
NOLINK = {
 'V-335': 'No link. The sources put the failure in the optical nonlinearity itself (power thousands of times over budget), which is physics.',
 'V-336': 'No link. Limited by a physical trade-off in the cavities.',
 'V-339': 'No link. Failure attributed to materials and drive engineering; no root cause in the design.',
 'V-341': 'No link. Loss is intrinsic; a bound would confirm the limit, not move it.',
 'V-308': 'No link. The barrier is the price of the tape.',
 'V-323': 'No link. Experiment and materials decide it. Same for V-324 and V-347.',
 'V-237': 'No link. The obstacle is hand-written models of each vendor\'s software, which is undone engineering work.',
 'V-240': 'No link. Sufficient local conditions have been known since about 2001 (from memory); what is missing is adoption.',
 'V-271': 'No link yet. A decentralised signal rule with proved network stability exists (from memory); the gap is field sensing and trials. Worth a status check.',
 'V-291': 'No link. The wake model is fitted and gains must be shown in the field.',
 'V-293': 'No link. Licensing time is set by process and evidence.',
 'V-258': 'No link. The patient model is fitted and insulin delay is physiology; V-312 repeats this leaf.',
 'V-262': 'No link. System engineering of a fluid circuit, not a missing idea.',
 'V-205': 'No link. Clogging by solids is physics and case-by-case engineering.',
 'V-191': 'No link. Shrinking the units is the obstacle, and the sources call that physics.',
 'V-222': 'No link sought. Crowded, with an annual competition measuring progress.',
 'V-349': 'No link written. A construction or an impossibility proof would settle it, but value is conditional on quantum computers and on algorithms that need the memory.',
 'V-226': 'No link written. A contact method with a no-intersection guarantee exists (from memory) and is slow; the open part is speed, which is partly engineering. Worth a status check.',
 'V-265': 'No link written; V-266 (compiling microfluidic chips from a protocol) is the designed half and tools for it exist at small scale.',
}
for k, t in NOLINK.items(): R(k, C, t)
linked = {l['value'] for l in links} | set('V-288 V-192 V-284 V-304 V-310 V-186 V-290 V-289 V-281 V-243 V-125 V-118 V-269 V-342 V-217 V-218 V-324 V-347 V-312 V-266'.split())
noted = {x['node'] for x in rem}
fitted = 0
for v in vals:
    if v['id'] not in linked and v['id'] not in noted and v['model'].startswith('fitted') and int(v['id'][2:]) > 184:
        R(v['id'], C, 'No link sought in pass 2: the model is fitted to measurement, so an exact result carries over weakly.'); fitted += 1
save('remarks.csv', rem, list(rem[0].keys()))
noted = {x['node'] for x in rem}
left = [v['id'] for v in vals if v['id'] not in linked and v['id'] not in noted and int(v['id'][2:]) > 19]
print('links', len(L), 'new results', len(NEW), 'fitted remarks', fitted, 'value leaves with neither link nor remark', len(left))
with open(f'{D}/link_passes.csv', 'a', newline='') as f:
    csv.writer(f).writerow([DATE, 'all 342 result leaves (short form) and the 171 round-two value leaves', len(L), len(NEW), f'free association by coordinator; {len(left)} value leaves in the whole tree have neither a link nor a remark'])
# recount leaves per topic
t = load('topics.csv'); tc = list(t[0].keys())
rc = collections.Counter(x['topic'] for x in res); vc = collections.Counter(x['topic'] for x in vals)
r2 = {os.path.basename(p)[:-10] for p in glob.glob(f'{D}/notes/*.value2.md')}
for x in t:
    x['result_leaves'] = str(rc.get(x['id'], 0)); x['value_leaves'] = str(vc.get(x['id'], 0))
    if x['id'] in r2: x['last_visit'] = DATE; x['note'] = (x['note'] + '; ' if x['note'] else 'value pass only: ') + f"notes/{x['id']}.value2.md"
save('topics.csv', t, tc)
