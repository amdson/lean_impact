# ENG.electronics.device-physics-and-transistor-design: Device physics and transistor design (value pass)

## Before reading
This topic is the transistor itself: how a switch is built, modelled and simulated. Industry money is enormous but concentrated: a handful of manufacturers spend tens of billions of dollars per node, and each year's gains in speed per watt come from changes in transistor shape (planar, fin, gate-all-around nanosheet, stacked complementary devices) and materials. What the "design to a model" angle offers here is mostly in the tools: device simulators, compact models (the equations a circuit simulator uses for a transistor), and co-optimisation of device and circuit before a fab run. Already held in the tree: V-287 (carbon nanotube logic by layout that survives wrong tubes). From memory, the stalled or abandoned programmes are: the steep-slope switches meant to beat the room-temperature limit of 60 millivolts of gate voltage per tenfold change in current (tunnel transistors, negative-capacitance ferroelectric transistors, nano-mechanical relays, spin and phase-change switches), none of which reached products; two-dimensional-material channels (molybdenum disulphide) that have not reached wafer scale logic; and standard models for the new devices. I expected the blockers to be physics and materials. The pages bear this out for the steep-slope switches, where the field itself says the models are not self-consistent; the clearer design-side gaps are in compact models for new devices and in quantum-transport simulation speed.

## Sources
- S1 | https://arxiv.org/pdf/1903.03884 (Alam, Si, Ye, "A Critical Review of Recent Progress on Negative Capacitance Field-Effect Transistors", 2019) | read in full: no (introduction, the three questions with their answers, the reliability and speed discussion and the closing recommendations read; the supplementary model comparison tables not read) | the authors say experimental data show "a relatively broad scatter" after hundreds of papers; multi-domain models "have so far not been able to explain" the observed hysteresis-free sub-60 slope self-consistently; charge trapping explanations fail; an NC-FET "will always switch slower" than the matching ferroelectric transistor according to one analysis; reliability (breakdown, bias-temperature instability, hot carriers) "urgently needed"; a reporting protocol is proposed to stop a "fragmented approach". The authors call the quasi-static effect "still debated". Physics and models | new leaves: 2
- S2 | https://arxiv.org/pdf/2608.27528 (Tung, "Compact Modeling of Oxide-Semiconductor, 2D Material, Carbon Nanotube, and Cryogenic Transistors with Experiment Verification", 2026) | read in full: no (abstract, introduction, the model overview, the ring-oscillator performance section and the conclusion read; the derivation equations skimmed) | oxide, two-dimensional and nanotube transistors "have not yet delivered the promised ideal electrostatic behavior and are unlikely to replace silicon in the near term"; "no industry-standard compact model has yet been established" for them, "hindering technology pathfinding and design-technology co-optimization"; the proposed model is fitted to measurements of a few devices and published data. Models and tools | new leaves: 2
- S3 | https://arxiv.org/pdf/2605.26536 (Ravindran, Ravikumar, Khan, "Conditions for domain-free negative capacitance", 2026) | read in full: no (abstract, introduction, the single-domain section start and the conclusion read; the numerical results section skimmed) | an ideal domain-free negative capacitance state "has neither been experimentally demonstrated nor been studied theoretically in sufficient detail"; the standard ferroelectric theory combined with electrostatics "is known for mathematical inconsistencies stemming from models not being self-consistent"; the authors find a critical value of the domain wall energy above which the state is stable and say effort should go into controlling domain wall energy through high-throughput materials design. Physics, materials and mathematics | new leaves: 1
- S4 | https://arxiv.org/pdf/2602.03438 (Luisier et al. of ETH Zurich, "Acceleration of Atomistic NEGF: Algorithms, Parallelization, and Machine Learning", 2026) | read in full: no (abstract, introduction, the part on algorithms and the outlook on machine learning read; one worked example skimmed) | atomistic quantum-transport device simulation handles "a few thousands" of atoms; most ab initio simulations are "still restricted to the ballistic limit" with scattering left out; building the density-functional Hamiltonian scales as the cube of atom count, and machine-learned Hamiltonians exist for small structures (under 150 atoms in most implementations) with an error of about 2 millielectronvolts "not yet accurate enough" to reproduce the transmission function of a resistive memory cell. Computation, algorithm | new leaves: 2
- S5 | search summary only (reviews of tunnel transistors and negative-capacitance transistors, found by the one allowed search; publisher and PubMed Central hosts not opened) | read in full: no (search summary) | the summary said tunnel transistors suffer "relatively low Ion" from tunnelling transport, source and drain asymmetry and complicated materials and processes, and that interface defects and charge trapping can limit hafnium oxide negative-capacitance devices | new leaves: 1

## Value leaves
### V: A self-consistent theory of ferroelectric and dielectric gate stacks that predicts, before fabrication, whether a transistor will switch below 60 millivolts per tenfold change in current without hysteresis
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: transistor developers looking for lower supply voltage (supply voltage sets switching energy); research funders
- state: stalled
- worth: speculative: lower operating voltage cuts switching power roughly with its square; S1 notes the idea attracted "hundreds of papers" since 2008, so the scale of effort is large
- model: fitted
- obstacles: S1: data scatter, models that cannot explain the hysteresis-free sub-60 behaviour self-consistently, no unambiguous experiment, speed limits, reliability untested. S3 (2026): the standard ferroelectric theory combined with electrostatics has mathematical inconsistencies, and an ideal domain-free state "has neither been experimentally demonstrated" nor adequately studied; it finds a critical domain wall energy as the condition. Authors blame partly the model (a mathematics question) and mostly materials physics and experiment, so only the model part is a target. The MEM-switch counterpart does show unambiguous negative capacitance but is impractical (S1)
- practice: scatter of published sub-threshold slopes; one report of improved ring-oscillator slope in a 14 nanometre fin node (S1); trial and error on materials
- math: a thermodynamically consistent theory of ferroelectric-dielectric stacks with domain walls that gives stability conditions as inequalities on thickness, wall energy and temperature, checkable without fabrication
- mark: in source
- source: S1, S3

### V: Any steep-slope switch (tunnel transistor, nano-mechanical relay, spin or phase switch) that gives useful current and lifetime at a lower voltage than silicon
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: low-power chip makers
- state: abandoned
- worth: speculative: the same voltage-squared argument as the negative-capacitance leaf
- model: fitted
- obstacles: S1 lists these candidates (tunnel, nano-electro-mechanical, spin, phase transistors) as earlier entries in a long search; S5, a search summary only, says tunnel transistors suffer low on-current, source-drain asymmetry and complicated material and process needs. This is physics and materials, not a model question; recorded for completeness
- practice: none of these is in a product; silicon scaling continues
- math: none seen
- mark: in source
- source: S1, S5

### V: A standard compact model for oxide, two-dimensional and nanotube transistors that is predictive from a few measured parameters, so chip designers can estimate a technology years before it works well
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: device-technology co-optimisation teams, foundries judging back-end-of-line transistors for 3D stacking
- state: works at toy scale
- worth: speculative: S2 says the lack of a standard model hinders technology pathfinding for these devices; no figure
- model: fitted
- obstacles: S2 reports no industry-standard compact model exists for any of the three device classes; its own model is fitted to fabricated indium oxide devices and published data, with parameters constrained to measured or theoretical values; what remains is a model whose form is derived and checked, not fitted to each device (a design and modelling question). The devices themselves "have not yet delivered the promised ideal electrostatic behavior"
- practice: per-device fits; ring-oscillator delay predictions from a fitted model (S2: 17-stage ring at 0.6 volts)
- math: a charge-conserving, smooth, physics-derived compact model family with proved well-posedness for 1D, 2D and 3D channels, including trap and band-tail terms
- mark: in source
- source: S2

### V: Predictive atomistic device simulation of whole transistors with scattering included, at design-cycle speed
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: transistor developers at sub-nanometre channel sizes; memory-cell designers
- state: works at toy scale
- worth: speculative: no figure; today's simulators cover a few thousand atoms at most and mostly without scattering (S4)
- model: designed
- obstacles: S4 names the computing cost of building the Hamiltonian (cubic in atom count for density-functional theory), the need to include electron-phonon and electron-electron scattering, and limits on parallel scaling; the solvers use block-tridiagonal matrix methods (selected inversion by Schur complement on many processors) that are already heavily tuned. A mathematics and algorithms question
- practice: ballistic-limit simulations on supercomputers; a new open package (QuaTrEx) for scattering (S4)
- math: near-linear-time selected-inverse algorithms for the non-equilibrium Green's function equations with scattering, with proved error control
- mark: in source
- source: S4

### V: Predictive simulation of resistive-switching memory cells (moving atoms and changing resistance) from atomistic physics, with machine-learned Hamiltonians accurate enough to reproduce the current-voltage curve
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: memory developers (valence-change and similar memories)
- state: works at toy scale
- worth: speculative: reduces fabrication trials for new memory cells
- model: fitted
- obstacles: S4: a Hamiltonian must be recomputed at every applied voltage because oxygen vacancies move; a learned model of thousands of atoms had about 2 millielectronvolts of error, "not yet accurate enough" to reproduce the transmission function; most learned methods handle fewer than 150 atoms; training is costly. Machine-learning accuracy question; fitted to density-functional data
- practice: occasional full density-functional runs of single configurations
- math: error-controlled equivariant models with a bound on transmission-function error from Hamiltonian error
- mark: in source
- source: S4

### V: Reliability (breakdown, bias-temperature drift, hot carriers) of a new gate stack predicted from device physics, instead of months of stress tests
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: transistor developers adopting new gate materials
- state: stalled
- worth: speculative: reliability is the usual reason a promising device does not ship; S1 calls reliability studies of the negative-capacitance transistor "urgently needed"
- model: fitted
- obstacles: S1 says breakdown restricts operation at the same on-current with a lower voltage, a V-shaped field profile may worsen bias-temperature instability, but overall the authors argue the effect may help; data does not exist yet (experiment). Physics models for ferroelectric-oxide stacks are not settled (S3)
- practice: accelerated stress tests per device
- math: lifetime models derived from defect physics with a stated validity range
- mark: in source
- source: S1

### V: Cryogenic transistor models (4 kelvin to 77 kelvin) good enough for foundry-grade design of control chips for quantum computers
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: quantum-computer builders who need control electronics near the qubits
- state: works at toy scale
- worth: speculative: scaling quantum computers needs thousands of control lines; control chips in the cold stage remove wiring
- model: fitted
- obstacles: S2's model includes band-tail states and temperature-dependent mobility and threshold to describe cryogenic silicon transistors and was validated against published data; no standard exists (the page says so for the new device classes, and for cryogenic silicon it only says the model has been validated). The need itself is from my memory; titles seen on arXiv suggest a surrogate method for model extraction at 77 kelvin and cryogenic characterisation of commercial nodes (titles only, not read). Model and measurement
- practice: measure a node at cold temperature, fit a model by hand
- math: a model whose parameters follow from a few measurements with a proved range of validity across temperature
- mark: own
- source: S2

### V: Oxide-semiconductor transistors (indium oxide, IGZO) on top of the wiring layers of a chip, enabling logic and memory stacked above silicon at low temperature
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: chip makers pursuing monolithic 3D stacking (see held V-286)
- state: works at toy scale
- worth: speculative: S2 says these devices have low series resistance, high mobility and good short-channel control, and a promising role in back-end-of-line stacking
- model: fitted
- obstacles: the devices "have not yet delivered the promised ideal electrostatic behavior" and "are unlikely to replace silicon in the near term" (S2); materials and process question first; models second (see compact-model leaf). Weak leaf for this project
- practice: display backplanes and gain-cell memories use amorphous oxides today (S2)
- math: none seen
- mark: in source
- source: S2

## Impressions
This topic is where the physical limits are most real, and the pages say so: the steep-slope transistor programme is a physics and materials question, with the models in S1 and S3 not even self-consistent, so a theorem about the model is a precondition, not a cure. The cleaner design-side targets are the standard predictive compact models for new devices (S2) and the fast, error-controlled atomistic simulators (S4). In both, mathematics (well-posed, derived model families; selected-inverse algorithms; error bounds on learned Hamiltonians) can move things without any new experiment. Quantum-transport simulation is the sole leaf that would also help the memory and sensor topics. What this field has given up on is the idea that a new switch will replace silicon in the near term: both S1 and S2 say so in different words. I could not find in a page a clear statement of which tunnel-transistor obstacle is design and which is physics (the one search returned only reviews on publisher sites, which are blocked).

## Not covered
Not read: the tunnel transistor reviews, the hafnium oxide ferroelectric transistor literature, the Islam 2023 and Cao 2020 papers found by the search, random variability (dopants, line-edge roughness) in nanosheets, cell-library characterisation by graph networks and stacked complementary transistors (titles only seen), device self-heating, backside power, and wide-bandgap power devices. V-287 (carbon nanotube logic) was not re-examined. The cryogenic leaf rests on my memory plus one page.
