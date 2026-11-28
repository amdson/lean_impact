# CHEM.nano.atomically-precise-manufacturing: Atomically precise manufacturing (result pass)

## Before reading
Atomically precise manufacturing means placing atoms or small molecules at chosen positions with bonds as designed: with a probe microscope tip (hydrogen depassivation lithography, mechanosynthesis), with electron beams, or by hierarchical assembly of precise parts. It has little formal theory of its own, because its status is that of an experimental programme with a few demonstrations. Mathematical results that bear on it are (1) reliability arithmetic for long sequences of uncertain steps, with detection and repair; (2) planning and scheduling (tip paths, parallel probes, rearrangement of atoms, the cheapest synthesis route in a reaction network); (3) closure and bootstrapping (can a set of tools make and recharge itself from simple feedstock: autocatalytic sets, von Neumann's constructor); (4) control of the probe (stability at high speed); (5) sensitivity of a device to placement errors. I already hold leaves on tweezer-array rearrangement and cheapest synthesis routes (RP-384, RP-385) and on defect-tolerant layouts (RP-382, RP-383, T-M01). From memory I expected the closure question (autocatalytic sets), the von Neumann constructor, and the throughput bound of serial writing; I was less sure that anything is proved about repair strategies.

## Sources
- S1 | https://arxiv.org/pdf/2501.04535 (Schofield and others, "Roadmap on atomic-scale semiconductor devices", 2025), sections 5.2 (atomic fabrication by electron beams), 5.4 (scaling up hydrogen depassivation lithography) and 5.5 (digital atomic-scale fabrication) | read in full: yes for those three sections (about 4,000 of 38,000 words; the other sections, including dopant physics and quantum devices, were not opened; an earlier pass read others) | status, challenges and needed advances of probe and beam fabrication | new leaves: 6
- S2 | https://arxiv.org/pdf/2605.27250 (Cowie and others, CBN Nano Technologies, "Atomically precise mechanosynthesis of carbon structures on hydrogenated Si(100) by inverted-mode STM", May 2026) | read in full: no (abstract, introduction, the first three results sections: single-site donation, patterning, start of the mechanism; about 2,500 of 6,500 words) | the first demonstration of controlled fragment donation and stepwise polyyne growth | new leaves: 2
- S3 | https://en.wikipedia.org/wiki/Autocatalytic_set | read in full: yes (about 2,400 words) | formal definition of autocatalytic sets, closure of a food set, the generalised self-reproducing system of von Neumann (universal constructor plus copy function) | new leaves: 3
- S4 | memory, no page | read in full: no | Euclidean travelling salesman approximations, algorithms for maximal autocatalytic subsets | new leaves: 2
- (Wikipedia and a published roadmap on mechanosynthesis and molecular assemblers were read in an earlier pass, see CHEM.nano.atomically-precise-manufacturing.value2.md.)

## Result leaves
### R: Digital atomic-scale fabrication as a defined class: a fabrication process is digital if (a) its binary operations are the making and breaking of one chemical bond, (b) a spatial address grid fixes with atomic precision where bonds are made and broken, and (c) there are error detection and correction processes; hydrogen depassivation lithography on silicon (the lattice is the grid, imaging detects an extra or missing hydrogen, the tip removes or replaces it) and biology (bases along a strand are the grid, polymerase proofreading corrects) both meet it.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: proven
- detail: Definition proposed by Randall (S1 section 5.5); not a theorem, but a clear specification of what a result about such processes must model.
- type: definition of a class of processes
- used: not used outside the field
- mark: in source
- source: S1

### R: Write-and-repair reliability theorem for digital fabrication: for an N-site pattern in which each write operation fails independently with probability e, each inspection misses a failed site with probability m, and the repair cycle (inspect, repair, inspect) is repeated k times, the expected residual error per site is about e times m to the power k (with perfect repair), the expected number of operations is of order N times (1 plus e plus ... ) bounded by N over (1 minus e), and for correlated failures (a tip change affecting all later writes) a stated bound holds only if inspection is also done after any detectable change of tip; and the minimal number of inspection passes for a target final error is logarithmic in the target.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: My formulation of the model implied by S1's digital definition (images detect errors in the figure of section 5.5); the independent-errors case is elementary, the content would be the correlated-error and imperfect-repair cases, with a proof that no scheme without detection can reach a stated structure size. No source states a theorem of this kind.
- type: error-correcting construction for sequential fabrication
- used: not used
- mark: own
- source: S1

### R: Throughput limit of serial probe writing and the case for parallel probes: a single tip writing a square micron at resolution 0.768 nm needs more than 200 hours by Tennant's law; hydrogen depassivation lithography in atomically precise mode writes about 100 atoms per second (tip speed 10 to 20 nm per second), and in a field-emission mode about 1,000 atoms per second but with line widths of several dimer rows and loss of atomic precision; raising throughput by several orders of magnitude needs parallel tips, with arrays of microelectromechanical z-actuators (control bandwidth 1 kHz limit of piezo tubes, tenfold higher for the actuators) as the proposed route.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: partial
- detail: S1 section 5.4 (engineering numbers, not theorems). Missing: a scheduling theorem for k tips with shared control signals, drift and wear, giving throughput and error guarantees; this is V-043.
- type: throughput bound
- used: not used
- mark: in source
- source: S1

### R: Open: a probe controller with a proved no-crash guarantee at high speed. With tip speed approaching 1 micrometre per second and a gap under 1 nm, the standard proportional-integral feedback loop is likely to be insufficient and tips crash; adaptive tuning from a local barrier-height estimate works experimentally; model-predictive control that anticipates the change of the local electronic structure when a hydrogen atom is removed is proposed but needs a model of the process (for example the spatial distribution of tunnel current, unknown).
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: S1 section 5.4. A guarantee would be a robust-control theorem for a nonlinear plant whose parameters jump with each removed atom (compare the switched-system literature); none is cited.
- type: robust control with parameter jumps
- used: not used
- mark: in source
- source: S1

### R: Open: a sequential decision policy for beam-induced atom placement with proved regret. In scanning transmission electron microscopy atoms in 2D materials can be moved one beam position at a time; humans control it at seconds per step whereas hundreds of steps per second are possible; the reaction rates under the beam are only probabilistically known; the paper expects contextual bandit algorithms in the early stage, notes that myopic optimisation fails for harder tasks and that reinforcement learning is needed for long-term stability; no regret or success-probability bound for the placement task is stated.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: S1 section 5.2 states the proposal; the regret formulation (unknown transition probabilities, target configuration, policy with a bound on expected number of beam steps) is mine. Requires non-adiabatic simulation of beam effects for the model.
- type: learning-based control with guarantee
- used: not used
- mark: own
- source: S1

### R: Mechanosynthetic donation with sensing by imaging: C2 units (two-carbon pieces) are transferred from a surface-deposited tool molecule (germanium-substituted adamantane carrying C2 and an iodine cap) to pre-patterned silicon dangling-bond sites on hydrogen-passivated silicon (100), by depth-sampling approach cycles in 50 picometre increments until the STM imaging contrast, which reflects the tool's termination, changes; single sites, nine C2 units in an X pattern (18 carbon atoms) and stepwise assembly of two-carbon polyyne chains were achieved, and the patterned C2 is stable for days to weeks at 4 kelvin.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: proven
- detail: Cowie and others 2026 (S2); an experimental result, not a theorem. The change of imaging modality is the in-process sensor for tool state; the per-site yields (84 to 97 percent) were taken in an earlier pass from the same paper and are not rechecked here.
- type: demonstrated construction
- used: not used
- mark: in source
- source: S2

### R: Open: observability of the build state. Each tool termination gives a distinct imaging contrast and the build state is inferred from the sequence of contrasts; a finite-state model of tool states and reaction outcomes, with a proof that the observed contrast sequence determines whether the intended bond was formed (and a bound on the probability of a mistaken inference), is not given.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: motivated by S2's four lines of evidence for assigning the product (modalities, simulated images, exclusion of alternatives, independent synthesis), which are evidence rather than a decision rule. Formulation mine.
- type: observer design with error bound
- used: not used
- mark: own
- source: S2

### R: Closure of a tool set as an autocatalytic set: given molecules, allowed reactions, a catalysis relation and a food set, the closure of the food set under a subset of reactions is the least set containing the food and all products of reactions whose inputs lie in it; the subset is autocatalytic if every reaction in it has its inputs in the closure and a catalyst in the closure; a maximal such subset exists and is unique (the union of all autocatalytic subsets), and a random reaction system becomes autocatalytic with high probability as the number of molecules grows.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: proven
- detail: S3 (formal definition, a six-molecule example, the statement about random systems, without proofs). The page itself says the formal treatment is limited to unstructured molecules and that polymers of unbounded length cannot yet be treated; it notes the same notion in non-autonomous settings such as compiler bootstrapping and tool chains.
- type: closure property of a reaction system
- used: used in origin-of-life modelling and bootstrapping of compilers; not used for mechanosynthesis
- mark: in source
- source: S3

### R: Algorithms for closed tool sets: the maximal autocatalytic subset of a reaction system is found in polynomial time by repeatedly deleting reactions that lack a reachable catalyst or reactant until nothing changes; finding a smallest autocatalytic subset is hard (NP-complete, as I recall); the corresponding statement for a mechanosynthetic tool set (tools consumed and recharged, reactions with yields) has not been formulated with proofs.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: partial
- detail: from memory of Hordijk and Steel's work on catalytic reaction sets (S4, no page read). The computed nine-tool set that makes and recharges itself, mentioned in the earlier pass (value note), is the case that a formal closure theorem with per-step yields should cover.
- type: algorithm and hardness for closure
- used: not used
- mark: own
- source: S4

### R: Self-reproduction needs a description, a universal constructor and a copier: a generalised self-reproducing system consists of a universal constructor u (from the description of a thing to the thing) and a copy function c (from a description to a description), with their own descriptions inside the description; the copy function is necessary because the description the constructor works from is in general longer than the thing it builds, so without copying the system could not rebuild its own description; von Neumann argued a self-description is necessary for any non-trivial self-reproducing system.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: proven
- detail: S3 (the section on linguistic aspects) states it as von Neumann's result; the construction of such a constructor inside a cellular automaton is known (von Neumann) and was not read here. An open question is the physical-chemistry version with a stated error rate and a proof that fidelity survives many generations.
- type: universal construction
- used: not used outside theory of automata
- mark: in source
- source: S3

### R: Open: hierarchical assembly of precise parts with non-accumulating error. If atomically precise parts of side about 10 nm are assembled into larger precise parts, the capture of a part needs about 0.1 nm positional accuracy in three degrees of freedom; a theorem that, with self-centring binding (a kinematic joint whose final position depends only on the joint's own geometry), the position error of a part at level L does not grow with the number of levels, and the number of simultaneous precision stages needed, is not known for this setting.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: S1 section 5.5 states the accuracy requirement and says assembly should become possible "with suitably accurate mechatronics and possibly self-centring" joints; the error-accumulation statement is my formulation. Compare self-assembly of trusses by local error correction (V-410).
- type: tolerance analysis for hierarchical construction
- used: not used
- mark: in source
- source: S1

### R: Tip path planning: choosing the order in which a probe visits the sites to write, remove or replace is a travelling salesman problem (plus a precedence structure when some steps must follow others); for Euclidean instances there is a polynomial-time approximation scheme (Arora, Mitchell, 1996 to 1998) and a constant-factor algorithm better than 1.5 (Karlin, Klein and Oveis Gharan, 2021); but for tips with drift, wear and shared control the cost of moving is not Euclidean and no guarantee is known.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: partial
- detail: from memory (S4); I did not read pages on these results and did not verify the numerical constant. The restriction to real probes with changing cost is my remark.
- type: planning algorithm with approximation guarantee
- used: used in general path planning; not known to be used in probe lithography
- mark: own
- source: S4

### R: Sensitivity of atom-scale devices to placement error: the exchange coupling between two donor atoms in silicon oscillates with their separation (valley interference), so a one-lattice-site placement error, which is the best current placement precision (plus or minus one atomic spacing for hydrogen depassivation lithography), can change a coupling by a large factor; whether a donor-array architecture can be designed whose gate operations tolerate such variation (or are compensated by calibration), with a stated threshold on the placement error distribution, is not settled.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: the placement precision is from S1 section 5.4; the valley-oscillation fact is from memory (physics of silicon donors, a section of S1 I did not read), and the open question is my formulation.
- type: tolerance threshold for an atom-scale design
- used: not used
- mark: own
- source: S1

## Link hints
- Throughput limit of serial probe writing with V-043: scheduling guarantees for many-probe writing.
- No-crash controller with V-043: wear and drift of probes, control at speed.
- Write-and-repair reliability with V-038: a reliable build sequence for a chosen structure.
- Write-and-repair reliability with V-526: molecular machines made from DNA assembled correctly, via detection and repair.
- Digital atomic-scale fabrication with V-194: compile a layout into a fabrication sequence tested in simulation, since the grid and operation set is a language.
- Closure of tool sets with V-038: a build sequence needs a tool set that can recharge itself.
- Self-reproduction theorem with V-558: replicators that copy faithfully.
- Hierarchical assembly with non-accumulating error with V-410: large trusses assembled with local error correction.
- Hierarchical assembly with V-189: large devices from many self-assembling parts by designing the pathway.
- Tip path planning with V-043: path planning and error compensation.
- Beam-induced placement policy with V-193: placing components at scale with positions checked by design.
- Placement-error sensitivity with V-009: structures below lithography reach need tolerance theorems.

## Impressions
This unit is the thinnest in theory. Its most transferable statements are definitions (digital fabrication) and borrowed theorems about closure and reliability: the first is a specification that would let a machine-checked statement about error correction be written, and the second connects to formal reaction systems. Every substantive hole is a planning, scheduling or control statement with a proved guarantee, none of which any page claimed. Care: statements about reaction yields of the first mechanosynthesis experiment come from a single group's 2026 preprint.

## Not covered
Quantum-device physics (donor exchange, valley splitting, error rates of qubits), atomic layer deposition and etching theory, molecular dynamics models of tool tips, ion implantation, and the theory of self-assembled monolayers. Sections of the roadmap on dopant incorporation chemistry and halogen resists were not opened in this pass.
