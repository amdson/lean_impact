# CHEM.nano.molecular-machines-and-motors: Molecular machines and motors (value pass)

## Before reading
This topic builds single molecules and small assemblies that move on purpose: rings that slide along an axle (rotaxanes), light-driven rotors (overcrowded-alkene motors), pumps that collect rings on a chain, walkers made of DNA that step along a track, DNA-origami robots that pick up cargo, and gels, crystals or liquid-crystal films in which millions of such units work together. The prize is nanoscale transport, pumping, actuation and (speculatively) molecular-scale manufacturing, a field marked by the 2016 chemistry Nobel prize. Money and welfare lie in smart materials and actuators first, in programmable chemical synthesis and drug-delivery machines much later. What is already held in the tree for the parent subfield: motors that follow a designed cycle without stalling (V-040), robots that sort cargo by a stated rule (V-041), matter that changes shape on command (V-191), and a self-clocked molecular circuit (V-562). I did not repeat these. Capabilities I could think of before reading, topic by topic: (1) a synthetic motor that pushes against a real load in solution and keeps doing so; (2) rotaxane muscle arrays on surfaces (reported to have stalled); (3) light motors that stop at the photostationary state (the mixture of forms where light drives the reaction both ways equally); (4) gels wound by motors that cannot be unwound; (5) DNA walkers that are far slower and shorter-ranged than kinesin; (6) DNA robots that do several tasks in sequence without error build-up; (7) swarms with addressable delivery; (8) pumps that actually build a gradient across a membrane; (9) machines that build a chosen sequence of building blocks (a molecular assembler); (10) predicting a motor's power and efficiency before it is made.

## Sources
- S1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7099591 (Aprahamian, "The Future of Molecular Machines", ACS Central Science 2020; fetched through Europe PMC full text) | read in full: yes (all body text from introduction through conclusion, not the reference list) | Authors say: in solution disorder makes useful work very hard and "a rudimentary artificial cell needs to be designed"; chemical fuels are limited by microscopic reversibility, so most work-producing systems use light and external pumping; the pumps and the ring-on-track motor "need to be coupled with a load" and none has yet done useful work; the Stoddart cantilever work "seems to have stalled"; photostationary state, light penetration depth and photodegradation limit bulk systems; no general method to add a new photoswitch to a liquid-crystal polymer without re-optimising. Mix of design (coupling, organisation) and chemistry (synthesis is "rarely talked about" bottleneck). | new leaves: 6
- S2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10948734 (Wang and Lu, "Collective Molecular Machines: Multidimensionality and Reconfigurability", Nano-Micro Letters 2024; Europe PMC full text) | read in full: no (read introduction, the Challenges section on control, and the conclusion; middle survey of examples skimmed only by headings) | Authors say: control dimension is limited by the design of the machines (light's space and time programmability is not exploited), inhomogeneous distribution of machines gives imprecise deformation, microtubule swarms have no exact direction so cargo cannot be delivered to an address, collective mechanical strength and modularity "have not yet matured". Mostly design. | new leaves: 2
- S3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10207102 (Corra, Curcio, Credi, "Photoactivated Artificial Molecular Motors", JACS Au 2023; Europe PMC full text) | read in full: no (read introduction, working principles opening, and Outlook) | Authors say: light motors need a closed cycle of a photochemical step plus a thermal step; only a few reaction types are fatigue-resistant; future needs operation in water or membranes, coupling of stored energy to a second process, active transport beyond the motor's own size, and lower-energy light. | new leaves: 1
- S4 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11923261 (Ogieva, Pfeifer, Sensale, "Enhancing the speed of DNA walkers through soft confinement", Scientific Reports 2025; Europe PMC full text) | read in full: no (abstract, introduction and end matter; the simulation method and results sections only skimmed) | Authors say: DNA walker speed is "far below natural motors"; the fastest cartwheeling walker is capped at seconds per step by reaction-limited strand exchange; a tail on the foothold gives a fourfold gain in simulation. Design (track geometry), by simulation only. | new leaves: 1
- S5 | https://ar5iv.labs.arxiv.org/html/1701.04868 (Brown and Sivak, "Toward the design principles of molecular machines", arXiv 1701.04868) | read in full: yes (whole page except references) | Authors say: nanoscale machines are overdamped and noisy so only average motion is directed; operation requires paying free energy for irreversibility; a protocol that slows where the system resists rapidly can dissipate less than half the energy of a constant-speed protocol; autonomous (not externally scheduled) driving is the open theory frontier. | new leaves: 1
- S6 | https://ar5iv.labs.arxiv.org/html/1801.09758 (Tu and Cao, "Design principles and optimal performance for molecular motors under realistic constraints") | read in full: no (abstract and introduction only) | Authors say: a gating rule that allows forward steps in a narrow window is needed for power; strong motor-track interaction gives power but also wasteful back steps; this tradeoff caps efficiency and balancing it gives the optimum. Design question, exact theory. Written for biological motors. | new leaves: 1
- Search summaries only (read in full: no (search summary)): the 2017 cargo-sorting DNA robot (about 300 steps, 24 hours, press coverage of the Caltech work) and a Nature Chemistry paper on information thermodynamics of a chemically fuelled motor.

## Value leaves
### V: A synthetic molecular motor that keeps pulling a real load in solution (pushing a chemical gradient or a mechanical load) for many cycles, not only turning freely
- topic: CHEM.nano.molecular-machines-and-motors
- wants: nanotechnology and chemical engineering; molecular pumps, active transport, fuel-driven materials
- state: works at toy scale
- worth: speculative: the working component for any engineered molecular pumping, transport or synthesis; no market figure exists because no product exists yet
- model: designed
- obstacles: Aprahamian (S1) says the ring-collecting pumps and the ring-on-track motor are driving themselves out of equilibrium but "no work is being produced" because nothing is coupled to a load; chemical fuel in solution is limited by microscopic reversibility so it needs an information ratchet (kinetic asymmetry), which people have only for a few molecules. Design question (coupling, compartment organisation), plus synthesis effort.
- practice: motors are characterised by spectroscopy of the cycle; efficiency against load is rarely measured at all
- math: a design rule saying which kinetic asymmetries and load couplings give a net uphill flux at a given efficiency (information-ratchet theory); none seen as complete
- mark: in source
- source: S1

### V: Rotaxane or motor layers on a surface that give a large, repeatable force (artificial muscle fibres), stalled after the first cantilever demonstration
- topic: CHEM.nano.molecular-machines-and-motors
- wants: sensors, micro-actuators, soft robots
- state: stalled
- worth: speculative: micro-actuators without wires or electrolytes; light-driven muscles for micro-robots
- model: designed
- obstacles: S1 reports the Stoddart gold-cantilever work (35 nm bending chemically, 550 nm electrically) "seems to have stalled" though authors had named fixes (stiffer axles, better assembly control, cooperativity). Attributed by Aprahamian to missing control of assembly and cooperation on the surface, a design problem; not to physics.
- practice: bulk liquid-crystal polymer films with azobenzene already lift weights, so the surface route competes with a cheaper working route
- math: model of cooperativity in a layer of coupled bistable units and how much force it can add up to; none seen
- mark: in source
- source: S1

### V: Light-driven machines that run continuously in bulk without being stopped by the photostationary state or by light that cannot penetrate
- topic: CHEM.nano.molecular-machines-and-motors
- wants: smart materials, light-powered actuators and pumps
- state: works at toy scale
- worth: speculative: continuous solar or lamp-powered actuation; ties to the liquid-crystal actuators the author thinks will give the first real application (S1)
- model: designed
- obstacles: S1: every light motor stops at the photostationary state unless light is spatially split (pulley belt with different lights), moved by asymmetric diffusion, or similar tricks; light penetration limits thickness; slow switching leads to photodegradation. S3: only a few photochemical reactions are fatigue-free. Design question for the first (cycle layout and geometry), chemistry for the last.
- practice: tricks found by hand case by case (two-light pulley, self-shadowing oscillators)
- math: a design theory of how a spatially driven reaction-diffusion cycle can avoid the stationary state and what output it can reach; none seen
- mark: in source
- source: S1

### V: Motor-driven gels and polymers that store work reversibly and give it back against a load, not just a one-way contraction
- topic: CHEM.nano.molecular-machines-and-motors
- wants: soft actuators, energy-storing materials
- state: works at toy scale
- worth: speculative: muscle-like material without moving parts
- model: designed
- obstacles: S1: Giuseppone's motor-braided gel contracted but entanglement could not be undone, so the second generation added a second molecule (diarylethene) to release tension, yet "no useful work was performed" since no load was attached and energy dissipated. Design question (how to couple, release and load); also slow switching and solution-only operation.
- practice: the two-molecule release trick works only by hand-tuned wavelengths
- math: none seen
- mark: in source
- source: S1

### V: DNA walkers that step as fast as the weakest natural motors and travel micrometres without falling off
- topic: CHEM.nano.molecular-machines-and-motors
- wants: sensing, molecular computing, DNA-built transport lines
- state: works at toy scale
- worth: speculative: needed for any DNA-built conveyor or signal relay in reaction-diffusion systems
- model: designed
- obstacles: S4: fastest walkers need seconds per step, capped by strand exchange kinetics, far below kinesin; a patent summary I saw says typical walkers travel up to about 1 micrometre; search results (not read) state that speed and processivity trade off. Design question (foothold and track geometry; simulation suggests tails on footholds give 4x), not physics outside the model. Fitted coarse-grained model.
- practice: tuning foothold strength and spacing experimentally; each design is hand-optimised
- math: first-passage-time bound on stepping time versus binding strength for a tethered walker, giving the speed-processivity frontier
- mark: in source
- source: S4

### V: DNA robots that perform a long sequence of different tasks (walk, pick up, put down, decide) with a stated error rate and in minutes, not a day
- topic: CHEM.nano.molecular-machines-and-motors
- wants: molecular diagnostics, nanoscale assembly lines
- state: works at toy scale
- worth: speculative: programmable nanoscale assembly and sorting
- model: designed
- obstacles: from search summaries only (not read in full): the cargo-sorting robot needed about 24 hours and about 300 steps to sort six cargo molecules on a 58 nm board; it walks by random walk, so time grows quickly with board size. Whether errors accumulate over steps I could not confirm. S2 adds that collective systems have no addressable delivery. Design question (random-walk strategy, no directional bias).
- practice: tasks demonstrated on single small origami boards, success judged by fluorescence counts
- math: expected completion time and error probability of a random-walk sorting robot as board size grows, and designs with directed bias that beat it
- mark: in source
- source: S2 and search summary

### V: Swarms of molecular machines (microtubule gliding, DNA swarms) steered along chosen paths and delivered to chosen addresses
- topic: CHEM.nano.molecular-machines-and-motors
- wants: lab-on-a-chip, nanoscale cargo handling
- state: works at toy scale
- worth: speculative: sorting and delivery on chips
- model: designed
- obstacles: S2: direction depends on random force between motor and microtube so "there is no exact direction"; cargo should be addressable, not merely pushed; inhomogeneous distribution of machines gives imprecise deformation; limited control dimension. Design question mostly, with a materials-strength part.
- practice: guided with micro-patterned tracks or light, case by case
- math: path control of many overdamped self-propelled units from a few global inputs; none seen
- mark: in source
- source: S2

### V: A molecular pump built into a membrane that builds up a real chemical gradient, driven by repeated chemical or light cycles
- topic: CHEM.nano.molecular-machines-and-motors
- wants: artificial cells, separations, energy storage
- state: works at toy scale
- worth: speculative: first artificial machine that stores energy as a concentration difference
- model: designed
- obstacles: S1: rotaxane pumps collect rings on an axle by an energy ratchet but have not been put into membranes; "efforts underway ... might be just a matter of time". Design question (orientation in the membrane, waste from chemical fuel); an author's optimistic claim, not shown.
- practice: pumps shown in solution only, one ring at a time on a chain
- math: none seen
- mark: in source
- source: S1

### V: A machine that builds a molecule from a chosen sequence of building blocks by following a programmed track (a molecular assembler for any sequence)
- topic: CHEM.nano.molecular-machines-and-motors
- wants: pharmaceuticals, materials; programmable synthesis
- state: works at toy scale
- worth: speculative: sequence-defined polymers without a ribosome or a chemist at each step
- model: designed
- obstacles: no page read supports this beyond S1 noting that synthesis itself is often the bottleneck. From memory, only a few building blocks have been added by rotaxane machines, one by one. The unsolved part is a universal reading head and a feeding system, a design question.
- practice: sequence-defined polymers are made by automated solid-phase synthesis, which already works but with chemical waste and length limits
- math: a design that provably reads a track and adds the matching unit with an error rate; none seen
- mark: own
- source: prior

### V: Predicting a motor's power and efficiency from its design before it is synthesised
- topic: CHEM.nano.molecular-machines-and-motors
- wants: molecular-machine designers
- state: works at toy scale
- worth: speculative: avoids years of synthesis per candidate design (S1 notes synthesis is a bottleneck)
- model: fitted
- obstacles: S5 and S6 state general constraints (back-step tradeoff, gating, slowdown at barriers) but these were derived for biological motors with fitted rates; for synthetic ones, kinetic models "cannot fully explain" how design gives capacity for work (from a search summary, not read). Design question.
- practice: chemical intuition and trial synthesis
- math: an exact bound on work and efficiency of a given reaction network with given barriers, computable from the design
- mark: in source
- source: S5, S6

### V: A general rule for adding a new light switch to a liquid-crystal polymer actuator and predicting its response
- topic: CHEM.nano.molecular-machines-and-motors
- wants: soft robotics, light-driven actuators
- state: works at cost
- worth: speculative: could remove the formulation search for each actuator; the author bets the first application comes from here
- model: fitted
- obstacles: S1: "no general methodology" to insert a new photoswitch, mixture optimisation each time. Model is fitted; weak for exact results. Mostly experiment and simulation.
- practice: mixture optimisation by trial
- math: none seen
- mark: in source
- source: S1

## Impressions
Most obstacles are what the authors call design: coupling a machine to a load, organising many machines, and getting out of the stationary state. The leaves with the clearest design-to-math link are the load-coupling leaf and the DNA walker frontier. Several are weaker because they are chemistry or synthesis problems. A page overturned one belief: I thought the pumps already did work. S1 says explicitly that none has. The theory papers (S5, S6) are about biological motors, so they carry over only as templates. I did not find an author in these pages calling the whole field abandoned; the stalled item is the cantilever programme.

## Not covered
Molecular machines in metal-organic frameworks, redox-driven machines, molecular muscles of daisy chains in detail, natural motor proteins redesigned for new tasks, and the commercial question of cost of synthesis.
