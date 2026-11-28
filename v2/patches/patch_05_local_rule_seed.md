# Patch 5 (second trial of a wide patch): one result type against ten values chosen for it

Written 28 November 2026 by the coordinating model, in the form suggested at the end of patch 3.

**Seed:** one result type, "a rule applied locally guarantees a property of the whole, with errors that do not accumulate". Instances held in the tree: fault-tolerant cellular automata (RP-197), the rigidity count and its step-by-step build (RP-304), session types (RP-011), the device-level stability condition for inverters (T-R1), and from today's result pass the acyclic-dependency rule for deadlock-free routing and max-pressure traffic control.

**Values:** I read the titles of all 160 leaves in the twelve value notes written today, chose ten from eight subfields where the seed might bite, and read those ten note sections in full (obstacles with their sources). They are: trusses built to precision with no global measurement; space solar power stations kept aligned; tissue that builds itself to a target shape; replicators that resist parasites; gene circuits spread across cell types; molecular motors that move in step; chained plasma accelerator stages; safety certificates for mixed fleets; supply chains that do not amplify demand swings; metal printers that correct each layer.

**Method:** three searches, summaries only. Nothing is verified. Worth statements are guesses. Scaling statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### Y1. Which truss shapes can be built to precision from local measurements alone, and the fewest long-range checks when they cannot (L-088)

- **Where it came from:** the source says a global measuring system for a kilometre-scale truss is impractical and "errors accumulate across the truss". The seed asks when local correction is enough. There is a known answer for a neighbouring problem: when positions are estimated from noisy measurements between neighbours, the error of a far point grows in proportion to distance along a chain, grows only logarithmically in a sheet-like network, and stays bounded in a fully three-dimensional network (Barooah and Hespanha, about 2007, from memory). The quantity that decides it is the electrical resistance of the measurement network.
- **Capability:** antennas, telescopes and platforms hundreds of metres across, assembled by robots strut by strut, reaching a stated shape accuracy with only neighbour-to-neighbour sensing.
- **Model:** designed (truss topology, strut length tolerance, which neighbours each joint measures, the order of assembly).
- **Failure:** inside the model, and the interesting case is the one that matters most. A reflector is a thin curved sheet: its in-plane errors may stay small while out-of-plane (bending) errors accumulate much faster, because a thin truss resists bending weakly.
- **Target:** for a truss assembled with strut errors of stated size and local measurements only, the growth law of shape error with size as a function of topology and depth; the truss depth or the fewest added long-range measurements that make the error bounded; and an assembly order that attains it.
- **Search result:** a Caltech thesis reports that shape error grows with the number of connections and that thicker structures push the error toward the floor set by single parts, in simulation. Planar-truss error models and filter-based correction during assembly exist. I found no growth law, no use of the network-resistance result, and no minimum-measurement result.
- **Worth:** speculative. Large space structures are a bottom-up build that does not work yet, and the answer is a design rule usable before anything flies.
- **Kin:** L-081 (build order in which every stage stands), L-072 (unreliable struts), L-082 (rigidity and ranging). Four links now share the rigidity leaf.

### Y2. Shape from local rules that repairs itself, with a proved error rate (L-089)

- **Where it came from:** "tissue that builds itself to a target shape from programmed cell rules" and the abandoned shape-changing-matter programme (V-191), read against fault-tolerant cellular automata, where a local rule provably keeps a global state alive under constant random faults.
- **Capability:** a mass of identical units (cells, modules, particles) that grows into a specified shape and regrows it after damage.
- **Model:** designed for modules and particles; for living cells the rule set is designed but the cell behaviour is fitted, which is the weak point.
- **Target:** a compiler from a target shape to a local rule set for units that divide, move and die with stated noise, with a proof of convergence, of regrowth after removal of any part, and a bound on steady-state shape error.
- **Search result:** compilers from shape to local rules with self-repair exist since the early 2000s (Nagpal; Kondacs; the "shape bugs" system), demonstrated in simulation and on a thousand small robots, without an error bound. A proof method exists for whether a pattern always eventually emerges from given local rules. A known impossibility says a distributed system in general cannot both decide a problem and recover from arbitrary corruption, which limits what can be promised.
- **Worth:** speculative. Weak point: for tissue the owner's test "limited by laboratory experiments" applies; the clean case is modular hardware, where the units themselves are what failed.
- **Kin:** L-065, L-080, V-191.

### Y3. A printer control law under which defects cannot grow from layer to layer (L-090)

- **Where it came from:** the source says printer control is mostly open-loop and shown only on single tracks. The seed points to an existing body of theory for processes that repeat pass after pass, which has a precise notion of stability from one pass to the next.
- **Target:** for powder-bed metal printing with a reduced heat model of stated error, a layer-to-layer feedback law with a proof that any defect in one layer shrinks in the next, for whole parts and not single tracks.
- **Search result:** largely an existing line of work. A layer-to-layer stability condition from exactly this theory was derived for laser metal deposition in 2015; repetitive and layer-to-layer controllers for powder-bed printing appear from 2019 to 2025. None claims a guarantee against defect accumulation for bulky parts.
- **Worth:** moderate, and the remaining gap looks like extension of known work, which the owner counts as undone work.
- **Kin:** V-429.

### Y4. Safety certificates for mixed fleets that combine without recomputing (L-091)

- **Where it came from:** a survey read by the worker says certificate methods cover fleets of identical machines only and suggests composition as the way forward. This is the value side of a result type already held: component contracts (RP-006, L-063) and the decentralised separation rule (L-007).
- **Target:** a certificate per machine type and a proved rule for combining them, tolerant of communication delay and loss of a member.
- **Search result:** no search run; recorded because the source names the gap and the result leaf already exists.
- **Kin:** L-007, L-023, L-063.

## Considered and not written up

- **Chained plasma accelerator stages:** here the seed gives a no-go. Beam quality (the volume the beam occupies in position and momentum) cannot be reduced by any focusing element, so errors added at each stage cannot be corrected locally; only the tolerance per stage can be tightened. That is standard accelerator physics, not a missing idea.
- **Supply chains that do not amplify swings:** the local condition is known (each stage's ordering rule must not amplify at any frequency) and has been published since about 2003; the source blames human behaviour.
- **Space solar power phasing:** a purely local rule already exists (each element returns the reverse of an incoming pilot signal). The shape-alignment half is Y1.
- **Replicators and parasites:** compartment models with conditions for parasite suppression exist (from memory); the rest is laboratory work.
- **Gene circuits across cell types; molecular motors in step:** designs exist case by case; limited by biology and chemistry.

## What the trial shows

- **Better than the random wide patch.** Four candidates from ten values, and Y1 is a new, crisp target that no two-note patch would have reached: it needed a value from aerospace, a result type from control and a remembered theorem from sensor networks.
- **The seed also said "no" usefully,** for accelerator stages and supply chains, each in one line.
- **Choosing values by title from 160 leaves, then reading ten sections in full, kept the detail** that the csv rows lost in patch 3. Y1 was triggered by one phrase in a source ("a global metrology system is impractical").
- **Cost:** about 12,000 characters read, three searches.
- **Bias to watch:** I chose the ten values knowing the seed, so the hit rate flatters the method.

## Sources for the searches

- https://thesis.library.caltech.edu/9890/1/thesis.pdf , https://ntrs.nasa.gov/api/citations/20170009378/downloads/20170009378.pdf , https://www.mdpi.com/2076-3417/13/8/4999 , https://ntrs.nasa.gov/api/citations/19890006823/downloads/19890006823.pdf (truss assembly error)
- https://jmvidal.cse.sc.edu/library/cheng05a.pdf , https://link.springer.com/article/10.1007/s11721-019-00163-0 , https://arxiv.org/pdf/2010.09667.pdf (shape from local rules)
- https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-108-Sammons.pdf , https://par.nsf.gov//servlets/purl/10105073 , https://pdf.arxiv.org/pdf/2309.04556 , https://arxiv.org/pdf/2512.17518.pdf (layer-to-layer control)
