# ENG.electronics.analog-and-mixed-signal-design: Analog and mixed-signal design (value pass)

## Before reading
Analog and mixed-signal design builds the parts of a chip that deal with continuous quantities: amplifiers, filters, voltage regulators, oscillators and clocks (phase-locked loops), and the converters between the analog and digital worlds (analog-to-digital and digital-to-analog converters), plus the interfaces that radios, sensors and memories need. Every phone, car and sensor has dozens of these blocks. The money is in two places: design effort, because analog is still drawn by a small pool of experts and each new manufacturing process node means redesign; and re-spins, because a chip that fails in silicon costs weeks and millions. Already held in the tree: V-130 (analog circuits generated from a specification with proof over variation), V-131 (analog layout automatic with performance by construction), V-563 (analog co-processors that solve linear systems), plus V-289 (self-timed memory). I do not repeat those. From memory the stalled or abandoned items in this topic are: equation-based convex sizing of analog circuits (geometric programming around 2000); field-programmable analog arrays, the analog counterpart of the programmable logic chip, which never reached an industry role; behavioural models of analog blocks that match the circuit; formal proofs for analog and mixed-signal chips; porting an analog design to a new node without redesign; and statistically sound estimates of failure probability at six standard deviations. The pages I read, and the one search I was allowed, tell a consistent story: the barrier named in print is the design process (expert knowledge, long simulations, models that do not connect to the circuit), not new physics.

## Sources
- S1 | https://arxiv.org/pdf/2112.07824 (Su, Zhang, Hassanpourghadi, Liu, Rasul, Chen, "Analog/Mixed-Signal Circuit Synthesis Enabled by the Advancements of Circuit Architectures and Machine Learning Algorithms", 2021) | read in full: no (abstract, introduction, section II-A and II-B on digitally assisted and mostly digital architectures, the neural-network surrogate and early performance prediction parts of section III, the design flow in IV, section V on an open-source ecosystem and the conclusion read; the circuit examples skimmed) | the authors say analog circuits cannot use technology scaling as digital does; simulation is far longer than digital; the parameter space is huge; design phases "require close guidance by the analog circuit designers"; "the shortage of design expertise becomes the bottleneck of the current design capacity of the industry"; open-source sharing is hard because of "technology dependency, IP sensitivity, reliability requirement". Design process | new leaves: 3
- S2 | https://arxiv.org/pdf/2409.15013 (Mohanty and Gadde, Infineon, "Analogous Alignments: Digital 'Formally' meets Analog", DVCon Europe 2024) | read in full: no (abstract, introduction, design overview, the design verification section including the two approaches and the listed problems; later result tables skimmed) | verification takes over 60 percent of project time; formal methods "do not accommodate analog data types", they "resist straightforward formal analysis", analog delays could be matched only approximately by flip-flop counts, and equivalence of the formal-friendly model to the original model was left to "future investigation"; test chips that were "loosely verified" turn out non-functional and need expensive re-spins. Design and tool gap | new leaves: 1
- S3 | https://arxiv.org/pdf/2608.26758 (Xing et al., "HOLMES: In-Context Failure-Center Localization for High-Dimensional Yield Estimation", ICCAD 2026) | read in full: no (abstract, introduction, ablation, speedup discussion and conclusion read; method equations skimmed) | on a six-transistor memory cell array with 108 to 1,152 independent random variation parameters, Monte Carlo needs 10 million or more circuit simulations; earlier importance-sampling estimators "return a confident but invalid estimate" or fail to converge, with an error that rises from about 5 percent to 67.8 percent when the dimension doubles; the new method keeps error under 5.9 percent for 1,700 to 13,000 simulations but assumes a single failure region. Design and statistics | new leaves: 1
- S4 | https://arxiv.org/pdf/2001.06702 (Rashid, Gauhar, Hasan, "FASiM: A Framework for Automatic Formal Analysis of Simulink Models of Linear Analog Circuits", 2020) | read in full: no (abstract, introduction and the closing sections read; proofs skimmed) | numerical analysis in MATLAB gives results that are "not complete and accurate"; theorem proving needs a lot of manual guidance because higher-order logic is undecidable; the framework covers only linear circuits (filters), and nonlinear ones only "as long as the nonlinear circuit can be linearized first". Mathematical and tool limit | new leaves: 1
- S5 | search summary only (one search on why analog synthesis is not adopted; surveys of machine learning for design automation, including 2501.09655 and 2102.03357, were listed but not opened) | read in full: no (search summary) | the summary said analog design "relies significantly on the experience and skills of the engineer", layout is "heavily manual", and training data for learned tools is scarce because designs are proprietary | new leaves: 0 (context)

## Value leaves
### V: Data converters, clocks and phase-locked loops that are mostly digital, so a standard digital synthesis flow produces them from a specification with performance that is known, not tuned
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: chip makers, who today must hire scarce analog experts for each node
- state: works at toy scale
- worth: speculative: S1 calls the shortage of design expertise the industry's capacity bottleneck; no money figure given
- model: designed
- obstacles: S1 says extremely high-performance converters and clocks "might diminish the overall system efficiency" in fully digital form, so some analog stays; digital-like blocks are still sized with learned surrogate models, which carry no guarantee (design question). The move toward digital-intensive architecture already exists in practice (digital phase-locked loops, calibrated converters)
- practice: digitally assisted converters with background calibration are in commercial high-speed converters (S1); synthesis of small blocks to silicon prototype was shown by the authors
- math: a guaranteed relation between a synthesisable digital structure's parameters and the resulting converter or loop performance (resolution, jitter) for any standard-cell library
- mark: in source
- source: S1

### V: Analog circuit blocks that move to a new manufacturing node by specification and parameter swap, not by redesign by an expert
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: IP vendors, foundry customers, anyone starting a design in a new node
- state: stalled
- worth: speculative: S1 treats design capacity as the bottleneck of the industry; every new node repeats the redesign
- model: designed
- obstacles: S1 describes a "swap the model, relearn the surrogate by transfer learning, search again" flow, but names technology dependency, IP sensitivity and reliability requirements as why open sharing of analog IP is a "fresh concept"; the flow gives no guarantee that the ported design meets spec. The authors attribute the difficulty to technology dependency and design effort (design). The secrecy part is excluded; the portability benefit stands without it
- practice: manual redesign; learned surrogate flows demonstrated in small examples
- math: a design family parameterised so that the performance is a provable function of a few device parameters, with a certified search for the new node's values
- mark: in source
- source: S1

### V: Failure probabilities of analog and memory circuits at six standard deviations estimated with a proved confidence interval, not a heuristic estimate that can be wrong without warning
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: memory and analog designers who must sign off yield with no silicon data
- state: works at toy scale
- worth: speculative: a missed yield estimate decides whether a memory array or converter ships; S3 says Monte Carlo needs 10 million or more circuit simulations at modern targets
- model: designed
- obstacles: S3 says all existing importance-sampling methods hinge on locating the failure centre and some give "confident but invalid" answers or fail to converge, at over 500 variation parameters; the new method assumes one failure region (a statistics and design-of-method question). Whether the guarantee holds is nowhere stated; the authors report errors against a reference rather than proving confidence bounds
- practice: Monte Carlo plus importance sampling and surrogates; up to 58.8 times fewer simulations on a six-transistor memory benchmark (S3)
- math: rare-event estimators with finite-sample confidence guarantees and an explicit bound for several failure regions
- mark: in source
- source: S3

### V: Mixed-signal chips verified formally as a whole, with a proved link between each analog behavioural model and its transistor circuit
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: automotive and industrial chip makers; test chip teams who cannot afford re-spins
- state: stalled
- worth: speculative: S2 says verification takes over 60 percent of project time and loosely verified test chips come back non-functional, causing expensive re-spins
- model: designed
- obstacles: S2 lists: formal tools take only digital data types; analog values translated to bits lose meaning; delays approximated by clock counts; equivalence between the formal-friendly model and the original left unproved; state-space explosion needing induction tricks. The authors blame the tool and methodology gap, not physics (design question). Existing V-130 asks for proof of spec on the circuit; this leaf is the missing link between the circuit and the model the digital verification uses
- practice: assume ideal analog behaviour, or a simplified formal model plus induction (S2); simulation with real-number models
- math: model-to-circuit conformance relations for hybrid (discrete plus continuous) systems with error bounds on the abstraction
- mark: in source
- source: S2

### V: Machine-checked analysis of nonlinear analog circuits (oscillators, comparators, loops), not only linear filters
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: analog designers who want a proof the design is stable and meets its response
- state: works at toy scale
- worth: speculative: no number; the leaf is in the hardest part of analog correctness
- model: designed
- obstacles: S4 covers only linear circuits analysed with Laplace transforms in a theorem prover and says nonlinear circuits are handled only after linearisation; the proofs need user guidance because higher-order logic is undecidable (a mathematical and tool question)
- practice: numerical simulation in MATLAB or SPICE, which S4 says gives results that are "not complete and accurate"
- math: automatic certificates (Lyapunov-like functions, barrier functions, reachability bounds) for the nonlinear circuit equations of a stated device model
- mark: in source
- source: S4

### V: Calibration of analog blocks in the digital domain with a proved convergence and a bound on remaining error for any device mismatch in a stated range
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: converter and transmitter designers
- state: works at cost
- worth: speculative: S1 notes digital calibration lets designers use smaller, lower-power analog parts
- model: fitted
- obstacles: calibration is already in commercial converters; the missing piece is a guarantee that background adaptive algorithms (S1 cites a least-mean-square calibration of pipeline converters) converge for any nonlinearity the circuit can have and do not drift. Weak leaf: practice already delivers most of the benefit
- practice: background calibration by adaptive filters, pre-distortion and noise shaping in many commercial parts (S1)
- math: convergence and residual-error bounds for adaptive calibration of a nonlinear, mismatched analog stage
- mark: in source
- source: S1

### V: Equation-based analog sizing by convex optimisation, with global optimality, working with modern transistor behaviour
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: analog designers
- state: abandoned
- worth: speculative: the optimum of a circuit design problem found with a certificate, in seconds
- model: fitted
- obstacles: from memory, geometric programming sizing of analog circuits around the year 2000 was dropped because transistor models are not of the required form and fits of them lost accuracy at short channel lengths. I did not read a page on this; nobody is cited here for the attribution. Weak and unverified
- practice: simulation-in-the-loop optimisers (evolutionary, learned surrogates as in S1) with no optimality certificate
- math: a convex or certifiably global formulation covering device models that are not posynomial, or a certified error bound on the fit
- mark: own
- source: prior

### V: Pass or fail of an analog spec decided from a short simulation, with a proof the full long simulation would give the same answer
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: designers and tools that run thousands of transient simulations
- state: works at toy scale
- worth: speculative: S1 says analog transient simulation with enough samples for spectral analysis is "time-consuming" and long; shortening it multiplies how many designs can be checked
- model: fitted
- obstacles: S1 describes a neural network that predicts spec satisfaction from a short waveform, trained on a few samples; it has no guarantee (design and statistics question)
- practice: early-stage prediction from a short waveform, with transfer of what was learned to post-layout (S1)
- math: a bound relating short-window behaviour to the spectral figure of merit for a given circuit class
- mark: in source
- source: S1

### V: A finite, proved-sufficient set of operating corners (process, voltage, temperature, mismatch) that covers the worst case for a given circuit class, replacing hundreds of corner runs
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: every analog design team
- state: works at cost
- worth: speculative: each design is simulated across many corners and mismatch samples; the sufficient set is cheaper, with sign-off defensible
- model: designed
- obstacles: I found no page stating this; the idea is mine. Obstacle: circuit performance is not monotone in all parameters (design and mathematics question)
- practice: lists of corners agreed by experience; Monte Carlo for mismatch
- math: monotonicity or interval-arithmetic certificates showing the worst case lies at a vertex of the parameter box, or a proved bound on how far inside it can be
- mark: own
- source: prior

### V: Field-programmable analog arrays that can be configured from a compiler as easily as field-programmable gate arrays, with specified accuracy
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: sensor and instrumentation makers, prototyping teams
- state: abandoned
- worth: speculative: one chip would replace many bespoke analog front ends
- model: designed
- obstacles: from memory, the arrays never matched fixed designs on noise and bandwidth because programmable switches add resistance and parasitic capacitance, and no compiler with a guarantee of accuracy exists; I did not read a page, nobody is cited. Likely partly a physics and cost limit, partly a design (compiler) limit
- practice: fixed analog front ends designed by hand; programmable gain amplifiers
- math: a compiler from a circuit description to switch settings with a proved accuracy bound given switch parasitics
- mark: own
- source: prior

## Impressions
The recorded barrier in analog is process, not physics: experts are scarce, simulation is slow, models do not connect, formal tools reject analog values, and portability is poor (S1, S2). The two leaves that look most open to mathematics are yield estimation with a proved confidence interval (S3 shows a field using heuristics that can fail without warning) and the proved link between behavioural models and circuits (S2). Nonlinear analog verification (S4) is the hard end: even the best framework stays on linear circuits. I had expected existing leaves V-130 and V-131 to cover most of the topic; the verification side is largely untouched by them, which is why four of the leaves above are about verification. Two leaves (sizing by convex optimisation, programmable analog arrays) rest on my memory only and should be checked before use.

## Not covered
Not opened: the machine-learning-for-design-automation surveys named by the search, the layout papers (titles only seen), the large-language-model analog design papers, and the global-and-local variation reinforcement-learning paper. Not covered: radio-frequency design (a separate topic), power electronics, analog-to-digital converter architectures in depth, noise theory, and aging and reliability of analog blocks. Neural-network surrogate flows are described in S1 but I did not test their accuracy.
