# Patch 49 (two-note): molecular machines (values) against algorithms and theory of computation (results)

Written 28 November 2026 by patch worker L (Opus), in the form of patch 1.

**What was read in full:** `v2/notes/CHEM.nano.molecular-machines-and-motors.value2.md` (11 value leaves with sources, obstacles and impressions) and `v2/notes/COMP.theory.result.md` (29 result leaves with details and link hints; note that its worker wrote every leaf from memory, since no search ran). About 43,000 characters. No pairing of these two notes appears in earlier patches; patch 15 used the molecular-machine values against a fuel seed.

**Method:** one web search and three arXiv queries, summaries only. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine.

## Candidates, in my order

### L-6. Sensorless delivery for molecular swarms: workspaces in which a few global signals send every unit to its own address even though each unit responds randomly

- **Where it came from:** the swarm leaf (V-602: microtubule and DNA swarms "have no exact direction", so cargo cannot be delivered to an address; the math line asks for "path control of many overdamped self-propelled units from a few global inputs") read against the robot-coordination leaf of COMP.theory (RP-084, local rules with proved completion time). The association that mattered came from neither note: the "tilt" results of Becker, Demaine, Fekete and McLurkin (2014 onward), found by the search, show that a uniform global command can produce any permutation of many identical robots if the obstacles are designed, and the older sensorless-manipulation results (Goldberg 1993, from memory) show that any polygonal part can be brought to a known orientation by a fixed sequence of squeezes, with no sensing, in a number of steps linear in its number of sides.
- **Capability:** sorting and delivering molecular cargo on a chip, and more generally positioning and orienting very many nanoscale parts at once with no sensing: a "parts feeder" for nanofabrication driven by a surface relief and a sequence of light, field or flow pulses.
- **Model:** designed: the workspace (tracks, walls, traps), the global signal alphabet (light patterns, field directions, fuel pulses) and a stochastic response per unit (each unit moves in the commanded direction with probability p, sideways or not at all otherwise).
- **Failure:** inside the model: the deterministic tilt theory assumes every unit moves fully and identically; molecular units do not, so a plan that works deterministically scatters units across wrong addresses.
- **Target:** for a stated stochastic response, (a) a workspace construction (funnels and traps that are absorbing, so that randomness only delays and never misroutes) and a global signal sequence that delivers n units to n assigned addresses with probability at least 1 − δ, with sequence length bounded in n and log(1/δ); (b) a lower bound showing which tasks need more signals or are impossible with absorbing traps only; (c) the same for orienting asymmetric parts by surface relief. Sensorless manipulation is the template: there the plan converges because each step shrinks the set of possible states, and here the step must shrink a probability distribution.
- **Search result:** deterministic theory is rich (arbitrary permutations and logic gates by obstacle design, 2014; hardness of reconfiguration, PSPACE-completeness of relocating units, 2020; motion plans for assembling particles with global control, 2023). The search found no stochastic version; one paper breaks symmetry with robots that respond differently to the common signal, and another uses wall friction. I did not search the molecular-swarm literature separately.
- **Worth:** speculative. Cargo delivery on chips is a modest prize; positioning many nanoparticles at once without sensing would be a large one, and this is the one route I know to it that is a pure design problem.
- **Weak point:** molecular swarms (gliding microtubules) are a weak engineering base and the units' randomness is fitted, not designed.
- **Kin:** V-602, RP-084, L-023 (simple robot teams with proved completion), L-138 (swarms compiled from a mission), L-087 (sorting trapped atoms).

### L-7. Long task sequences for molecular robots with an error rate that does not compound: von Neumann's question asked of physical actions that cannot be voted on

- **Where it came from:** V-601 (DNA robots that walk, pick up, put down and decide over long sequences; the cargo-sorting robot needed about 24 hours for six cargoes) read against RP-071 (reliable circuits from unreliable gates at O(s log s) size).
- **Capability:** molecular assembly lines that carry out hundreds of steps on a board in minutes, with a stated chance of a wrong final product.
- **Model:** designed: a strand-displacement robot with a set of operations (step, grab, release, test whether a site is occupied, undo by a reverse fuel), each with a stated error rate.
- **Failure:** inside the model. Redundancy in a circuit works by copying signals and taking a majority. A physical action (a cargo dropped at the wrong site) cannot be copied and voted on; it can only be detected and undone, and the detection and undo steps fail too. So the classical theorem does not carry over, and success decays like (1 − e) to the power N.
- **Target:** for a stated set of operations including imperfect tests and imperfect undo, the largest task length reachable with failure probability δ as a function of the error rates, a construction (checkpoints with test-and-redo at a chosen spacing) that attains it within a constant factor, and the overhead in steps and fuel; or a proof that without an error-free test the success probability must decay.
- **Search result:** not searched separately; patch 18 (E3, link L-158) found no result for the closely related inspection-and-repair policy in atom-by-atom fabrication, and L-180 asks the same of automated synthesis. This candidate is the molecular-robot instance of one theory those three share.
- **Worth:** speculative; moderate. If the three links are one theorem, it is worth stating once.
- **Weak point:** experiments, not theory, currently cap DNA robots (speed of strand exchange); and it is close to L-158 and L-180.
- **Kin:** V-601, RP-071, L-158, L-180, L-002.

### L-8. A track whose footholds are destroyed as the robot passes, laid out so that a random walker sorts in time linear in board size

- **Where it came from:** V-601's math line (completion time of a random-walk sorting robot as the board grows, and designs with bias that beat it) read against the online and exploration leaves of COMP.theory.
- **Capability:** the same as L-7, with speed as the target.
- **Model:** designed: the track graph, which footholds are consumed when stepped on, and where cargo and goals sit.
- **Failure:** an unbiased random walk covers a board of n sites in time of order n log n in two dimensions (from memory), and the robot must find each cargo and then each goal.
- **Target:** a track layout with consumable footholds and goal-directed branching for which the expected sorting time is linear in the number of sites, with a lower bound for any layout, and the fuel spent.
- **Search result:** "burnt-bridge" ratchets are an established model of directed motion of molecular motors (2005 to 2018 papers); I found none on layout design for a task.
- **Worth:** small. A design exercise in a known model; the owner may count it as undone work.
- **Kin:** L-121 (walkers that follow a designed cycle), L-7.

## Considered and not written up

- **A fuel-driven molecular layer that keeps a written state against noise and against a bias, by a Toom-type local rule (the two-dimensional "eroder" of the fault-tolerant cellular automaton leaf):** equilibrium bistable layers cannot hold the minority state under a bias; a non-equilibrium rule can, and molecular machines are non-equilibrium units. I could not find a capability that needs it; holding a state without bias is already done by ordinary bistability.
- **Force adding up in rotaxane muscle layers (V-597):** a cooperativity model of coupled bistable units under load is physics with fitted constants; the leaf says a cheaper working route (liquid-crystal polymer films) competes.
- **Light motors stuck at the photostationary state:** nothing in COMP.theory touches it.
- **A molecular assembler reading a track (one fixed machine for any sequence):** same object as L-118 and L-176.
- **Bennett's space-time trade-off for reversible computation applied to waste from chemically fuelled machines:** a loose analogy; waste is removed by flow in practice.
- **Square-root-space simulation of time-t computation, for molecular computers short of addressable sites:** the simulation's running time is far too large to matter.

## What I noticed

- The COMP.theory note was written from memory with no sources, which shows: its leaves are textbook results. The productive step was bringing in a third body of results (global-signal control and sensorless manipulation) that neither note holds. That suggests adding a result leaf on sensorless manipulation to the tree.
- Three molecular-machine values (V-601, V-602 and the assembler) share one gap: no theory says what a machine with only noisy steps and noisy checks can reliably do over many steps. L-7 states it once.

## Sources for the searches

- https://arxiv.org/abs/1402.3749 (particle computation with global signals) ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SOCG.2015.16 ; https://arxiv.org/pdf/2307.02873 ; https://arxiv.org/pdf/2003.13097 ; https://arxiv.org/pdf/1609.01830 ; https://arxiv.org/pdf/1712.01197 ; https://arxiv.org/pdf/1804.10865 (search summaries)
- arXiv listings on burnt-bridge models (2005, 2007, 2009, 2018)
