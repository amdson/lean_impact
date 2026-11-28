# PHYS.particle: Particle and nuclear physics (value pass)

## Before reading
This subfield builds three kinds of designed objects: calculation methods (lattice field theory, which puts the strong force on a four-dimensional grid and samples it by random numbers; event generators, programs that simulate what a proton-proton collision produces; many-body codes for atomic nuclei), machines (particle accelerators and their control and beam-optics design), and instruments with their data pipelines (detectors, triggers that decide in microseconds what to keep, reconstruction, neutrino and dark-matter experiments). Direct economic value is thin compared with other subfields: the money is the cost of the compute the field consumes (the LHC experiments spend a large share of their computing on simulation), the cost of accelerator operation and tuning (accelerators are also used in medicine and industry), and spin-offs such as nuclear data for reactors and medical isotopes. Before searching, this is what I thought was promised and stalled or toy-scale. Lattice field theory: simulating QCD at non-zero baryon density (the interior of neutron stars, the QCD phase diagram) is blocked by the "sign problem"; real-time dynamics (scattering, hadronisation) cannot be done on the lattice at all; sampling slows down badly near the continuum limit (critical slowing down and topological freezing). Event generators: accuracy beyond next-to-leading order that is cheap enough for the high-luminosity LHC; negative-weight events that waste compute. Accelerators: control that tunes itself and transfers from one machine to the next, instead of experts tuning by hand. Detectors: fast simulation that generalises to a new detector geometry. Nuclear: reliable predictions with error bars for medium and heavy nuclei. Neutrino experiments: I had no concrete stalled capability in mind. The note rests on four pages I opened and read in part (S1 to S4) and two search summaries (S5, S6).

## Sources
- S1 | https://arxiv.org/pdf/2604.24290 (Aarts and Sexty, "Lattice field theories with a sign problem", 2026 review) | read in full: abstract, introduction, section 8 (outlook); sections 3 to 7 (methods) not read | authors say the sign problem makes importance sampling fail when the Boltzmann weight is complex, is "very hard, some may say NP-hard", and is severest at low temperature; contour-deformation methods are limited by Jacobian cost, multi-modal structure and extension to four dimensions; complex Langevin dynamics is the only method applied to full QCD at high baryon density, only at high temperature for physical quark masses, and can converge to wrong answers though failure modes are now diagnosed; dual formulations and tensor networks remove the problem only for specific theories; real-time dynamics is "the ultimate sign problem" (pure phase weight); quantum algorithms avoid it but need fault-tolerant scale. Design and algorithmic question | new leaves: 3
- S2 | https://arxiv.org/html/2004.13687.pdf (HEP Software Foundation Physics Event Generator Working Group, "Challenges in Monte Carlo event generator software for High-Luminosity LHC", 2021) | read in full: abstract, introduction, section 4.2 (inefficiencies, including the negative-weights passage), start of section 5 (physics challenges), section 6 (conclusions and five priorities); sections 3, 4.1, 4.3, 4.4 skimmed or not read | authors say precision generators are a compute bottleneck; phase-space sampling relies on techniques more than 40 years old (VEGAS and relatives); matching to next-to-leading order can produce events with weight minus one, so a negative fraction of 25 percent needs 4 times as many events and 40 percent needs 25 times; alternatives that avoid negative weights (POWHEG, KrkNLO) cover few processes; next-to-next-to-leading order matching is more complex; progress "can only be achieved by theorists". Mixed software and theory | new leaves: 2
- S3 | https://arxiv.org/pdf/2611.02049 (survey of reinforcement learning in high-energy physics) | read in full: abstract, introduction (part), start of the accelerator chapter (section 3.1 to 3.2 start), section 3.6 open problems; chapters on detectors, theory and the conclusions not read | authors say accelerator control embeds nearly all hard real-world RL problems; all deployments handle safety with reward penalties, resets or action clipping and "none provides formal safety guarantees"; robust constraint satisfaction under surrogate-model error is "an open theoretical problem"; policies are trained for one beamline and generalise across facilities only in simulation so far; a first few-shot adaptation was done at CERN's AWAKE electron line. Design and mathematics | new leaves: 2
- S4 | https://arxiv.org/html/1912.02227 (Ekström, "Ab initio models of atomic nuclei: challenges and new ideas", 2019) | read in full: abstract, introduction start, section 6 (summary and outlook, computational challenge); sections 3 to 5 (calibration, Bayesian inference) not read | author says zero model discrepancy is "an extreme position", most analyses ignore uncertainty propagation, evaluating medium and heavy nuclei needs vast supercomputing resources so Bayesian calibration is infeasible without fast emulators; eigenvector continuation emulated more than a million solutions for oxygen-16 in an hour on a laptop against 20 years for exact coupled-cluster runs (to 1 percent error). Mixed physics model and computation | new leaves: 2
- S5 | search summaries only (Geant4 cost and fast simulation: arXiv 2303.11428, 2210.05822, 2203.08806) | read in full: no (search summary) | summaries say Geant4 used about 40 percent of all CMS and ATLAS computing in Run 2 (about 70 percent for LHCb), only 14 to 20 percent of CMS computing is expected for simulation at the high-luminosity LHC, learned surrogates stay bound to the geometry they were trained on, and parametrised fast simulators lose fidelity | new leaves: 1
- S6 | search summaries only (nuclear: arXiv 2002.09548, 2606.21032, 2211.16262) | read in full: no (search summary) | summaries say three-nucleon operators are a storage bottleneck for medium-mass nuclei, different many-body methods agree for a given interaction so the doubt lies in the interaction and its uncertainty, and nuclear-force uncertainty is a leading part of the error budget for dark-matter scattering predictions | new leaves: 0 (supports the nuclear leaf)
- One leaf (critical slowing down) is my own with no page read on it.

## Value leaves
### V: Lattice simulation of QCD (the strong force) at non-zero baryon density and low temperature, to map the phase diagram of nuclear matter and the interior of neutron stars
- topic: PHYS.particle.lattice-field-theory
- wants: heavy-ion collision experiments, neutron-star and nuclear-matter modellers
- state: stalled
- worth: speculative: the equation of state of dense matter is needed to interpret neutron-star mergers and heavy-ion data; no economic figure
- model: designed
- obstacles: S1: the Boltzmann weight is complex so importance sampling fails; no method works for full QCD at low temperature; the one method applied to full QCD at high density (complex Langevin) is limited to high temperature and can converge to the wrong answer; contour methods cost too much in four dimensions; dual and tensor-network reformulations that remove the sign problem exist only for specific theories. The authors present it as a hard algorithmic and mathematical problem and say it may be NP-hard in general. It is a design question (the algorithm), not physics or experiment.
- practice: reweighting, imaginary chemical potential and Taylor expansion give results only at small chemical potential (from S1's framing; I did not read those sections)
- math: a reformulation of the QCD path integral with positive weights (a dual or tensor-network form valid for gauge theory with quarks), or a contour with a proved bound on the average phase
- mark: in source
- source: S1

### V: Real-time lattice calculations of collisions and particle production from the fundamental theory
- topic: PHYS.particle.lattice-field-theory
- wants: theorists computing scattering, hadronisation and thermalisation; collider and heavy-ion physics
- state: stalled
- worth: speculative: would replace models tuned to data (such as the hadronisation models inside event generators) by first-principles computation
- model: designed
- obstacles: S1: real-time path integrals have a pure phase weight ("ultimate sign problem"); large real times are inaccessible. Quantum algorithms evolve states in real time without the sign problem but need fault-tolerant qubits and gates at scale, which do not yet exist (a hardware obstacle). The classical algorithmic part is a design question.
- practice: Euclidean lattice calculations give static quantities (masses, matrix elements) only
- math: a classical sampling scheme with bounded phase cancellation for real time, or quantum circuits with proved resource counts for lattice gauge theory
- mark: in source
- source: S1

### V: Lattice sampling that does not slow down as the grid spacing shrinks (no critical slowing down or topological freezing)
- topic: PHYS.particle.lattice-field-theory
- wants: lattice QCD collaborations computing precision inputs for flavour physics and the muon magnetic moment
- state: works at cost
- worth: speculative: lattice QCD uses a large share of national supercomputer time; a sampler whose cost does not grow rapidly toward the continuum would cut that cost; no figure
- model: designed
- obstacles: from my own knowledge, not from a page read here: the autocorrelation time of standard hybrid Monte Carlo grows steeply as the spacing shrinks, and the topological charge freezes; S1's reference list mentions machine-learning samplers (normalising flows) but I did not read them, so I do not know how far they have scaled to four-dimensional QCD. Design question.
- practice: open boundary conditions, multi-scale updates and brute-force compute
- math: a sampler with a proved bound on autocorrelation time independent of spacing for gauge theories
- mark: own
- source: prior

### V: Event generators that deliver next-to-next-to-leading-order accuracy at the cost of today's leading-order simulations, without negative-weight events
- topic: PHYS.particle.collider-physics-and-event-simulation
- wants: ATLAS and CMS experiments, theorists comparing with LHC data
- state: works at cost
- worth: S2: a negative-weight fraction of 25 percent means 4 times as many events and 40 percent means 25 times as many; precision generators are "a bottleneck" for simulation campaigns; I found no total compute budget in the parts read
- model: designed
- obstacles: S2: the common matching method (MC@NLO) produces negative weights; methods avoiding them (POWHEG, KrkNLO) cover few processes; matching at next-to-next-to-leading order is technically more complex; progress at the theory level "can only be achieved by theorists". Design and theory question (a matching scheme), not physics outside the model.
- practice: generate several times more events; use reweighting to avoid repeating detector simulation; add GPUs (S2's priorities)
- math: a matching and merging prescription at next-to-next-to-leading order with positive weights and a proved accuracy, or a sampling method that cancels negative weights exactly
- mark: in source
- source: S2

### V: Phase-space sampling for many-particle final states that is efficient enough that unweighted events are cheap, replacing algorithms that are over 40 years old
- topic: PHYS.particle.collider-physics-and-event-simulation
- wants: event-generator developers; LHC experiments
- state: works at cost
- worth: speculative: S2 says phase-space sampling "is the most critical ingredient for efficient unweighted event generation"; no figure
- model: designed
- obstacles: S2: stratified and importance sampling and adaptive VEGAS-type methods date back more than 40 years; adaptive multichannel methods are the state of the art; machine learning is a priority but results not given in what I read. Design question.
- practice: adaptive multi-channel integration with hand-built channels; neural-network samplers under development (S2 priority 3)
- math: an importance-sampling scheme with a provable bound on the variance for integrands with the singular structure of collider matrix elements
- mark: in source
- source: S2

### V: Accelerator control that tunes beam steering and focusing by itself and transfers to a new machine without experts retuning
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- wants: accelerator laboratories (CERN, Fermilab, light sources) and the hospitals and industries that run smaller machines
- state: works at toy scale
- worth: speculative: S3 gives no figure; the benefit is beam-hours that are now used for manual tuning, and faster commissioning of new machines
- model: designed
- obstacles: S3: each control module is designed for one accelerator; model-based control degrades as the model goes stale from drift (from the search summary of the same survey); policies generalise across lattices only in simulation, with first few-shot adaptation at one electron line; hardware real-time deployment is still being worked out. Design question mainly; the beam physics is well known.
- practice: expert operators with optics models and hand-built feedback; Bayesian optimisation and reinforcement-learning trials at CERN facilities (AWAKE, LINAC4) and others; one study the summary cites said a learned policy rivalled commissioning engineers on orbit correction
- math: a policy class with a proof of transfer across a family of lattices given measured response matrices; learned control that provably adapts to drift
- mark: in source
- source: S3

### V: Learned accelerator controllers with a certificate that the beam stays inside the safe region (no quench, no beam-loss damage) at every step
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- wants: operators of superconducting machines and high-power beams, where a mistake costs magnets or downtime
- state: stalled
- worth: speculative: S3 gives no figure; a quench or damaged component costs days of downtime; this is general knowledge, not from S3
- model: designed
- obstacles: S3: no deployment has formal safety guarantees; constrained and Lyapunov-based methods exist with Gaussian-process models but the question is whether certificates survive with a high-dimensional neural-network model; robust constraint satisfaction under surrogate error is "an open theoretical problem". Design and mathematics.
- practice: reward penalties, resets, action clipping
- math: safe-exploration certificates (Lyapunov or barrier functions) with calibrated uncertainty for neural-network beam models
- mark: in source
- source: S3

### V: Ab initio predictions for medium and heavy atomic nuclei with honest error bars, usable for dark-matter detector cross sections and nuclear data
- topic: PHYS.particle.nuclear-structure-and-reactions
- wants: dark-matter direct-detection experiments, reactor and nuclear-data evaluators, astrophysicists studying heavy-element production
- state: works at toy scale
- worth: speculative: S6 summary says nuclear-force uncertainty is a leading part of the error budget in dark-matter scattering predictions; no money figure
- model: fitted
- obstacles: S4: model discrepancy is mostly ignored, evaluating heavy nuclei needs vast supercomputer time, so full Bayesian calibration is infeasible without fast emulators; S6 summary: storing three-nucleon operators is a basic bottleneck for medium-mass nuclei and different many-body methods agree for a given interaction so the uncertainty is in the interaction. The interaction is fitted to data, so part of the problem is a modelling and data matter, and part is a computational design question.
- practice: calibrate a potential to data, run the code at one parameter set, estimate the effective-theory truncation error from a series of orders; eigenvector continuation emulated more than a million solutions for oxygen-16 in an hour on a laptop against about 20 years for exact runs (S4, to 1 percent)
- math: emulators with rigorous error bounds for ab initio many-body solutions, and a theory of the truncation error that holds for correlated observables
- mark: in source
- source: S4

### V: Fast detector simulation that works for a new detector geometry without regenerating a huge training set
- topic: PHYS.particle.detectors-triggers-and-reconstruction
- wants: LHC experiments and future colliders; designers of new detectors
- state: works at toy scale
- worth: S5 summary: Geant4 used about 40 percent of all CMS and ATLAS computing in Run 2 (about 70 percent for LHCb) and only 14 to 20 percent of CMS computing is expected to be available for simulation at the high-luminosity LHC; I did not read the source pages
- model: fitted
- obstacles: S5 summary says learned surrogates stay bound to the geometry they were trained on and parametrised simulators lose fidelity; this is a design question for surrogate models, with an experimental part (validation against test beams).
- practice: LHCb's fast simulation cuts cost by up to a factor of 20 (S5 summary); full simulation is kept for many analyses
- math: surrogates with proved error bounds that transfer across geometry, for example operator-learning with geometry as input
- mark: in source
- source: S5

## Impressions
- The strongest leaves are the two sign-problem leaves (lattice at finite density and in real time). They are stalled for decades, the authors blame the algorithm and say the mathematics could remove the obstacle, and exact results (a positive-weight reformulation) would be decisive. Their economic value is scientific, not monetary: this subfield has few leaves with direct welfare value. I would say so plainly to the owner.
- A claim I would have made from memory, that complex Langevin and thimble methods were nearly abandoned, was overturned: S1 (2026) says complex Langevin is the only method to have solved QCD at high baryon density, though only at high temperature, and its failure modes are now well understood.
- Event generator cost is a cost-of-compute problem where a theoretical advance (positive-weight matching) is decisive; the rest (GPU porting, profiling) is engineering.
- Accelerator control is the one leaf here about a designed system obeying a model with a real safety guarantee missing.
- Neutrino and astroparticle experiments, and detector trigger design, yielded no leaves because I did not find a page; search returned nothing on triggers.

## Not covered
Neutrino and astroparticle experiments, trigger design, reconstruction (tracking), nuclear reactions and fusion cross sections, nuclear data evaluation, beam-physics design of future colliders, cost of magnets. The methods sections of S1 and S4 were not read, nor the detector and theory chapters of S3.
