# Patch 24 (seeded wide patch): the algorithmic local lemma, or "fix only what is locally wrong, and the fixing provably ends", against manufactured hardware

Written 28 November 2026 by patch worker F (Opus), in the form of patch 5. Seed from a mathematics note.

**Seed:** RP-156 (MATH.discrete): if each bad event depends on few variables and each variable lies in few bad events, and probability times dependency is below a threshold (Lovász local lemma), then an assignment avoiding every bad event exists. The Moser-Tardos procedure finds one: pick any bad event that holds, redraw only its own variables, repeat. The expected number of redraws is linear in the number of events. Distributed versions do it in few rounds of purely local communication. Relatives found in the search: "partial rejection sampling" (the same redraw rule, under stronger conditions, gives an *exact uniform sample* of the good assignments, not just one of them), and versions in which the repair move is not a fresh random draw but any move from a stated family (the "flaws" or "resampling oracle" frameworks).

**Why this seed:** the shape "a defect is local, a repair is local, and the total repair work is provably linear" is what any maskless or self-built manufacturing process needs. The note says it is "little used in hardware or materials".

**What was read, in full:** RP-156 and the distributed-algorithms leaf in `MATH.discrete.result.md`; the frequency-allocation leaf RP-1728 in `PHYS.quantum.quantum-hardware-and-control.result.md`; value sections V-1010 (frequency plan despite spread), V-950 (print-time repair), V-939 (lane repair in bonded stacks), V-981 (photonic compiler with dead cells), V-982 (self-configuring photonic meshes), V-284 (wafer-scale processors) and the DNA random-access leaf; and patch 16, B1 in full, because candidate G2 bears on it.

**Method:** two web searches and three arXiv queries. Summaries only. Nothing is verified. Worth statements are guesses.

## Candidates, in my order

### G1. Printed and direct-written circuits that are tested and then wired around their own defects in the same print run, with a repair that always succeeds below a stated defect density

- **Where it came from:** V-950. A printer has no mask, so every copy can be printed with different wiring at no extra cost. The value leaf's worker flagged this as their own idea and could not find it tried. The tree already holds the idea of "compiling a circuit around each chip's defect map" (L-037, L-064, L-079), but there the routing is done by programmable switches. The switches cost area and are themselves unreliable, and that has stalled the approach. Printing removes the switches: the defect map is read after the active layer is printed, and the last wiring layer is printed to suit it.
- **Capability:** printed or laser-direct-written logic with thousands to tens of thousands of transistors at useful yield, despite per-device failure rates of a percent or more. This is the gate count at which printed processors, memories and classifiers (other leaves in the same note) become useful.
- **Model:** designed: a fabric of cells with a few spare cells per neighbourhood, a test that marks bad cells, and a final wiring layer chosen per copy.
- **Failure inside the model:** spares are shared between neighbouring cells, so local repairs compete for the same spares and for routing tracks. With random defects, some neighbourhood somewhere eventually has too many, and a global search for a repair per copy is too slow to run in line on a printer.
- **Target:** a cell-and-spare layout, with a local repair rule (Moser-Tardos style: repair a violated neighbourhood by reassigning only its own spares and tracks), and a theorem: if each cell fails independently with probability below p*, which depends only on the local layout, then a valid wiring exists, and the rule finds it in time linear in circuit size, in parallel. Also the least spare fraction for a given p and failure rate of the routing itself. Clustered defects (nozzle failure, dust) need the lopsided or partial-resampling versions.
- **Search result:** printed-electronics yield is known to be far below lithography. Redundancy appears in inkjet print-head chips and in fault-aware training of printed neuromorphic circuits. Repair of printed metal lines by a second printing method is patented and described as hard. I found no inspect-then-wire scheme for printed logic and no guarantee of repairability.
- **Worth:** a guess, possibly large within printed electronics: it would turn an exponential yield loss in gate count into a fixed overhead. The same object serves any maskless process (laser direct write, electron-beam writing, the last layer of a wafer-scale machine).
- **Weak point:** in-line electrical test of every printed cell is a hardware problem of its own, and inkjet resolution (about 50 micrometres) limits the density of spare routing. The theorem is close to known redundancy theory, so the new part is the per-copy wiring and the locality of the repair, not the probability.
- **Kin:** L-037, L-064, L-079, L-013, L-111 (printed logic with variation, patch 6), V-284.

### G2. A theorem shape for patch 16's man-made chaperone: when the repair is "redraw only what is locally wrong", the yield and the work are provable

- **Where it came from:** patch 16, B1 (L-122) asks for one fuel-driven repair rule, ignorant of the target, under which any designed assembly reaches it. Its own weak point is that a correct but unfinished structure also has unmatched bonds, so a careless rule eats good intermediates. The local lemma separates the two cleanly: bad events are *mismatches* (a part bound next to a wrong neighbour), not *absences*. The Moser-Tardos rule only redraws the parts in a mismatch, and its analysis then bounds the total number of redraws by the number of possible bad events times a constant. The flaws framework allows the redraw to be a physical move (a part leaves and a random part from solution takes its place), not an ideal fresh draw. Partial rejection sampling adds that, under its conditions, the final state is an *unbiased* sample of all good states. For a design with a unique good state, that means the target.
- **Capability:** as in B1: large assemblies from many part types, built fast with strong bonds, because mismatches are undone and replaced.
- **Model:** designed: a tile or slat set; a fuel-driven reaction that removes a part only when it sits in a mismatch (sensed, for example, by a strand that can only bind across a mismatched junction).
- **Failure inside the model:** physical repair is not an ideal redraw. A correct part also leaves now and then (thermal off-rate). A replacement comes from a solution whose composition changes as the assembly grows. Growth itself creates new events. All of these break the independence that the analysis uses.
- **Target:** a repair rule and a design class for which the local-lemma condition can be checked from the tile set alone (mismatch probability per site times the number of sites a mismatch can touch, below a threshold). The theorem should bound the expected fuel per correctly placed part, independent of size, and give yield tending to one, with the effect of spontaneous detachment of correct parts included as a bounded perturbation.
- **Search result:** the algorithmic lemma has many extensions (partial resampling, oblivious resampling oracles, a link to the statistical mechanics of a "subset gas", few-random-bit versions). The arXiv queries found none applied to self-assembly or to any physical repair process. Patch 16 found fuel-driven DNA tube reassembly experiments but no theory.
- **Worth:** speculative, and the patch 16 judgement applies (it would change how every bottom-up assembly is run). What this adds is a route to the theorem, not a new capability.
- **Weak point:** very close to B1, which the owner has not yet graded; I record it as a theorem shape so it can be attached to that link rather than stand alone. Molecular sensing of a mismatch is the real experimental difficulty, and the owner marks down "limited by laboratory experiments".
- **Kin:** L-122 (patch 16, B1), L-001, L-086, RP-373.

### G3. A qubit lattice and trimming protocol whose frequency repair provably terminates with a linear number of trims

- **Where it came from:** RP-1728 (frequency allocation is a colouring problem with no guarantee under fabrication spread; the probability of some collision tends to one as devices grow) and V-1010. A collision is a local bad event on a few neighbouring qubits; laser trimming of one junction is a local redraw with a residual random error. That is exactly the Moser-Tardos setting, apart from one property: trimming only lowers a frequency.
- **Target:** a lattice and frequency-class pattern whose collision events satisfy a (one-sided) local-lemma condition at the trimming precision, so that trim-until-clean ends after a number of trims linear in qubit count, with the expected count stated. Or the largest frequency spread for which this holds.
- **Search result:** largely answered by engineering. Laser annealing raised the zero-collision yield of small lattices about fifteenfold, and its authors project that a trimming precision of about 4.7 MHz suffices beyond a thousand qubits. Tunable couplers also reduce the problem.
- **Worth:** small. Heuristics and trimming already deliver most of the benefit, so this fails the owner's test; written up only because the fit with the seed is exact and the bound would be cheap to prove.
- **Kin:** L-127 (spin qubits without per-device tuning), V-1010.

## Considered and not written up

- **Lane repair in hybrid-bonded stacks (V-939):** the defects are clustered (voids, edge delamination), spare-lane schemes are old in memory stacks, and the open part is a yield calculation, not a new object.
- **Photonic mesh compiler with dead cells (V-981) and self-configuring meshes (V-982):** routing around a dead interferometer is a global, not a local, constraint in a unitary mesh (one dead cell changes what every later cell must do), so the seed does not fit.
- **Large primer libraries for DNA archives:** every primer must avoid every other, so the dependency is global and the local lemma gives nothing beyond random codes.
- **Wafer-scale fabrics (V-284):** the question there is connectivity of the working fabric, which is percolation, not local repair; Cerebras ships a working design.

## What I noticed

- The seed's best match was not a defect problem as such, but a *process* change that makes local repair free: a maskless process can print a different repair for every copy. This turns an old idea held in the tree (compiling around a defect map) from "needs switches" into "needs only a local theorem".
- Twice the seed pointed back to earlier work (patch 16 B1; L-037). The algorithmic local lemma looks more useful as a proof tool for links already held than as a source of new capabilities.
- Partial rejection sampling (exact sampling by local redraws) is the sharper version for physical systems, because a physical process samples rather than searches.

## Sources for the searches

- https://arxiv.org/abs/2009.00781 , https://ar5iv.labs.arxiv.org/html/2012.08475 (laser annealing of transmons)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5030703/ (inkjet transistor yield); https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9198299 (repair of printed lines); https://publikationen.bibliothek.kit.edu/1000186922/169613983 (defects in printed neuromorphic systems)
- arXiv query results: 1504.02044 (resampling oracles), 1406.5943 (partial resampling), 2106.07744 (partial rejection sampling), 2001.00880 (Moser-Tardos and the subset gas), 1506.08547 (flaws framework)
