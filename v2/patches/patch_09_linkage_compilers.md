# Patch 9 (seeded wide patch): linkage universality as a compiler, against mechanisms, wings and materials

Written 28 November 2026 by patch worker B.

**Seed:** universality of linkages. Every bounded piece of a plane algebraic curve is traced by some joint of a linkage of rigid bars (Kempe 1876, first complete proof Kapovich and Millson 2002, embedded version Abbott and co-authors; RP-610), and every compact real algebraic set is the configuration space of some planar linkage (RP-307). Neighbour: the nine-point four-bar count (RP-614), which says how many prescribed positions a four-bar can pass through, with the missing part "which solutions are real, free of branch defects and singularity". The seed is read as an existence theorem for a compiler: a specification goes in, a mechanism comes out. The constructions use absurd numbers of bars, and Kempe's call for the simplest linkage for a given curve is open.

**Read in full:** the "Result leaves" sections of ENG.mechanical, MATH.pure and MATH.discrete result notes for the linkage, rigidity, origami and tensegrity leaves; titles of all leaves in the other three seed notes. Value titles of all eight value notes in my territory; value sections read in full: one-piece flexing machines (V-431), morphing wings (V-078), flat pieces that fold into a target shape (V-233), designed extreme materials (V-230), large space robots tested before launch, robots that hand-form sheet. The rigidity counting rule was deliberately not used.

**Method:** four searches, summaries only. Nothing is verified. Worth statements are guesses. Anything marked "from memory" is mine and unchecked.

## Candidates, in my order

### P9-A. Mechanical logic from unreliable flexures, with a proved error rate (von Neumann asked of mechanisms)

- **Where it came from:** Kempe's original paper proved that linkages can add, multiply and invert, so linkages compute. The value note on one-piece flexing machines says fatigue and stress limits are the obstacle. Put together with the strong-graded "circuits from unreliable parts" (L-002), the question is whether a computer built from flexing parts can be made reliable when every part has a stated failure rate, jams, or a stated position error.
- **Capability:** control systems that need no electronics, for places where electronics die: the surface of Venus (about 460 degrees Celsius), inside reactors and near accelerators, deep wells, and long-dormant safety interlocks. Also printed devices that sense, count and act with no battery.
- **Model:** designed. Each gate is a flexure or bistable beam with a stated input-force threshold, output force, position tolerance and probability of sticking. Signals are forces or displacements; gains are set by geometry.
- **Failure:** inside the model. The search confirms it: a five-layer mechanical logic circuit built for the NASA Venus rover concept "quickly ran into the limits of tolerances and friction" and could not be driven by the available input forces. Errors and force losses accumulate with depth, exactly as signal degradation does in early electronic logic. The NASA Jet Propulsion Laboratory concept (AREE) concluded a central processor was not workable and fell back to "simple, distributed, reactive mechanisms".
- **Target:** a family of flexure gates with a proved restoring property (output tolerance strictly smaller than input tolerance, output force at least the fan-out times the input threshold), and a composition theorem: any Boolean circuit of depth d compiles to a flexure network that is correct with stated probability given per-gate jam and drift rates, with an explicit overhead. The mechanical analogue of noise margins plus von Neumann's multiplexing, with fatigue life per gate as a resource.
- **Search result:** mechanical logic gates exist (Lawrence Livermore and University of California, Los Angeles printed flexure gates, about 2019; the Venus rover concept). No result found on fault tolerance, restoring gain or depth limits; the search summary says none of the results address it.
- **Worth:** speculative. A Venus lander that lasts months instead of hours is the headline (from the NASA concept); the broader prize is computation in heat and radiation where no electronics survive. Guess.
- **Weak point:** high-temperature silicon carbide electronics are improving and may get there first; part of the Venus problem is materials (springs soften), which is outside the model.
- **Kin:** L-002, L-013, L-041 (circuits from bad parts); V-431.

### P9-B. A compiler from a finite-state machine to a material of bistable elements that follows it under fabrication scatter

- **Where it came from:** the configuration-space form of universality (RP-307): a linkage can be built whose shapes are any given algebraic set. Its discrete cousin is a material of bistable elements ("hysterons") whose sequence of states under repeated squeezing is a finite-state machine. The value note on designed extreme materials asks for targeted behaviour with printability built in.
- **Capability:** materials that count, remember and respond to a sequence of pushes: a valve that opens on the third press, a medical implant that changes stiffness after a number of cycles, a shock absorber that logs overloads, sorting by sequence of loads, with no electronics.
- **Model:** designed: each element has switching thresholds; coupling between elements shifts the thresholds by designed amounts.
- **Failure:** inside the model. With interactions, the same element set can follow many pathways; small threshold scatter from printing changes which pathway is followed, so a design that works on paper fails as built.
- **Target:** a synthesis algorithm that, given any finite-state machine of n states, outputs a hysteron network (element count, thresholds, coupling signs) that realises it, with a proved margin: the machine is followed exactly for all threshold errors below a stated size. Plus a lower bound on the number of elements per state.
- **Search result:** a 2024 paper (Liu and co-authors, PNAS) shows the response of strongly interacting hysterons is a finite-state machine and builds sequential pattern generators and string parsing in a material; tunable interaction signs were realised in 2024. The search found no general compiler and no robustness margin; the summary says inverse design is not treated formally.
- **Worth:** speculative. Weak point: a young field moving fast; a compiler may appear from the physics groups within a few years, and market pull is unclear.
- **Kin:** P9-A (same family, sequential rather than combinational), L-065 (memory from local rules), V-230.

### P9-C. A morphing wing driven by one actuator through a prescribed family of best shapes, with real, branch-free solutions and a stress bound

- **Where it came from:** the nine-point count (RP-614) generalised from points to shapes. A morphing wing wants to pass through, say, eight best airfoils for eight flight conditions. If one actuator drives a one-degree-of-freedom mechanism, the problem is precision-point synthesis in a shape space, and the Kempe theorem says some mechanism always exists.
- **Capability:** wings that change shape continuously in flight with one actuator, saving a few percent fuel (worth figure in the value note, from source S2).
- **Model:** designed.
- **Failure:** inside the model: the note lists complexity, reliability and certification; synthesis is done by random or genetic search, which the 2012 paper says is ineffective once sliding joints are added.
- **Target:** for a stated mechanism class (bars and sliders, or flexures), how many target shapes a mechanism of n links can pass through exactly; an algorithm that returns all real solutions that pass through them in order on one branch with no singular position; and the least number of links for a given accuracy.
- **Search result:** largely an existing line of engineering: Murray, Schmiedeler and co-authors (2008, 2012) synthesise one-degree-of-freedom mechanisms through two, three and eight wing profiles by optimisation; other groups use genetic search. No exact count or completeness result found.
- **Worth:** moderate, but this is close to a guarantee on something that works in wind tunnels already, and the note says actuator weight and certification also block. Ranked below A and B.
- **Kin:** V-078, L-011 and L-067 (motion along one branch for fold patterns), L-029.

### P9-D. Strain-bounded universality: can any motion be made by a one-piece flexure with strain below a fixed limit?

- **Where it came from:** Kempe for flexures. A rigid linkage can trace any curve; a one-piece flexing machine is limited by strain, and range of motion falls with stiffness in the directions that should stay rigid.
- **Target:** a theorem that any planar motion of range R can be produced by a one-piece flexure with peak strain below e and support stiffness above k, at a stated size, or a trade-off law showing it cannot; and a construction meeting it.
- **Search result:** standard scaling only (displacement about one tenth of the flexure length for metals; support stiffness falls at large stroke); no fundamental bound found.
- **Worth:** low to moderate. Mainly a design rule for precision stages; it feeds V-431 and P9-A. Weak point: it may be routine beam theory once posed.
- **Kin:** V-431.

## Considered and not written up

- **Large space robots verified before launch:** the issue is simulation fidelity of contact and gravity offloading, not mechanism synthesis.
- **Robots that hand-form sheet metal:** a process-model and control problem; the linkage seed does not touch it.
- **Folding flat pieces to a target shape (V-233):** already held by L-029 and L-051.
- **Tensegrity stress certificates for deployable structures:** certificates are already the practice in tensegrity design; a guarantee on something that works.
- **Simplest linkage for a given curve (Kempe's own open question) for its own sake:** no capability needs the absolute minimum; folded into C and D.

## What I noticed

- Reading universality as "a compiler exists, its cost is unbounded" was productive: the targets become cost-bounded compilers with error margins, which is the shape of the owner's strong grades.
- A and B are one family (computing with designed mechanical parts) and could be one link with two results.
- C showed the cost of starting from a classical result in a mature field: the engineering already does the synthesis by search.

## Sources for the searches

- https://ecommons.udayton.edu/mee_fac_pub/175 , https://vtechworks.lib.vt.edu/items/13a16bf0-017b-41e5-8f9e-ca8e456b6973 (morphing wing synthesis)
- https://www.jpl.nasa.gov/news/a-clockwork-rover-for-venus/ , https://hackaday.com/2024/10/26/clockwork-rover-for-venus , https://www.llnl.gov/article/45106/researchers-look-computings-past-unlock-3d-printed-mechanical-logic-gates-future (mechanical logic)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11145188/ , https://arxiv.org/pdf/2409.07726 (hysteron finite-state machines)
- https://web.mit.edu/mact/www/Blog/Flexures/FlexureIndex.html , https://research.tudelft.nl/en/publications/design-strategies-for-large-range-flexure-mechanisms (flexure range)
