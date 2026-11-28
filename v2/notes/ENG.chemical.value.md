# ENG.chemical: Chemical and process engineering (value pass)

## Before reading
Chemical and process engineering designs and runs plants that turn raw materials into fuels, plastics, fertiliser, medicines and clean gas streams: distillation columns, reactors, heat-exchanger networks, control systems, batch schedules. Money lies in energy (separation alone is roughly 10 to 15 percent of world energy use), in yield and uptime of very large plants, in time to market for medicines, and in the new decarbonisation processes (carbon capture, green hydrogen, recycling) that do not yet work cheaply. Most design rests on fitted property models, rules of thumb and local optimisation, and most plants run with safety margins and human operators. Unaided leaves, topic by topic: (separation) guaranteed-optimal column and membrane sequences; separation with provably minimal energy; (reactor) reactor networks with a proved best structure; continuous reactors for slow multiphase chemistry; (flowsheet) global optimisation of flowsheets with discrete choices (held already as V-003, not repeated); automatic synthesis of whole processes from a reaction list; (control and scheduling) controllers with proved constraint satisfaction for nonlinear plants; plant-wide scheduling with certified optimality gaps; (refining) refinery-wide planning with proved bounds; (polymer) processing with guaranteed properties; (carbon capture) contactor shapes and cycles for sorbents with provably minimal pressure drop and energy; heat integration across whole sites; (pharma) continuous, modular drug manufacture with guaranteed quality; (thermodynamics) property models that are provably thermodynamically consistent and extrapolate.

## Sources
- S1 | https://www.frontiersin.org/articles/10.3389/fceng.2020.00001 | Grand challenge article on separation processes: multiscale modelling still far from achieved for complex fluids and porous or reacting systems | new leaves: 1
- S2 | https://www.chemicalprocessing.com/automation/automation-it/article/33011895/modularization-standards-and-adoption-make-strides | Modular plants and process intensification: barriers are unproven scale-up, missing design tools, lack of standards | new leaves: 2
- S3 | https://pubs.rsc.org/en/content/articlepdf/2024/ee/d4ee00616j | Direct air capture economic models ignore sorbent decay; replacement timing matters | new leaves: 1
- S4 | https://arxiv.org/pdf/2411.15369 | Direct air capture cost driven by contactor design with low pressure drop, not air-moving energy | new leaves: 1
- S5 | https://stephanopoulos-symposium.mit.edu/wp-content/uploads/sites/30/2017/06/11-Process-Operations-A-Roadmap-from-the-Present-to-a-Hyper-connected-Future-Henning.pdf | Process operations roadmap: from steady, lumped models to dynamic, spatially distributed optimisation | new leaves: 1

Only three searches were run; the rest came from prior knowledge.

## Value leaves
### V: Provably minimum-energy separation systems (choice of columns, membranes, heat coupling) for a given mixture
- topic: ENG.chemical.separation-processes-and-distillation
- wants: commodity chemical and refining operators, energy regulators
- state: works at toy scale
- worth: speculative: separation is a double-digit share of industrial energy, so a few percent saved is billions of dollars a year
- model: fitted
- obstacles: tight lower bounds for multi-component, non-ideal mixtures are unknown (design question); property models carry measurement error (experiment)
- practice: simulation with heuristic sequences, then local optimisation
- math: lower bounds on energy for multi-component separation networks, with a constructive design that meets them
- mark: own
- source: prior

### V: Multiscale models of separation in porous, reacting or polymer-containing systems with controlled error
- topic: ENG.chemical.separation-processes-and-distillation
- wants: membrane and adsorbent designers
- state: stalled
- worth: speculative: lets membranes and sorbents be designed on screen instead of by years of lab work
- model: fitted
- obstacles: error bounds when passing from molecules to equipment scale (design question); force-field accuracy (physics)
- practice: lab screening of many materials
- math: error-controlled coupling theorems between molecular and continuum models
- mark: in source
- source: S1

### V: Reactor networks with a proved best structure and operating profile
- topic: ENG.chemical.reactor-design
- wants: bulk chemical makers, fine chemical makers
- state: works at toy scale
- worth: speculative: yield gains of a percent or two on million-tonne products are worth hundreds of millions of dollars a year
- model: fitted
- obstacles: non-convex search over structures (design question); rate laws are fitted (experiment)
- practice: engineers pick a standard reactor and tune it
- math: global optimality certificates for reactor network synthesis, for example attainable-region constructions beyond two dimensions
- mark: own
- source: prior

### V: Intensified and modular plants (several steps fused in one device, built in factories) designed with guaranteed behaviour
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- wants: chemical makers wanting small, distributed, fast-built plants
- state: stalled
- worth: speculative: construction cost and time are a large share of plant cost; standard modular designs could cut both
- model: designed
- obstacles: scale-up behaviour unproven and design tools missing (design question); business caution, existing plant not compatible (not mathematical)
- practice: pilot plants, then conservative large builds
- math: design rules that preserve behaviour under scaling, with proved dynamic stability of coupled units
- mark: in source
- source: S2

### V: Controllers for nonlinear plants with proved constraint satisfaction and economic performance
- topic: ENG.chemical.process-control-and-scheduling
- wants: refineries, chemical plants, operators of large continuous units
- state: works at cost
- worth: speculative: plants run with margins that cost a few percent of throughput; tighter, certified operation recovers part of that
- model: designed
- obstacles: proofs for economic model-predictive control with model mismatch (design question); sensor noise (experiment)
- practice: tuned classical controllers with an optimiser on top, human supervision
- math: stability and constraint guarantees for economic predictive control under bounded model error
- mark: own
- source: prior

### V: Dynamic, plant-wide operation and scheduling with certified optimality gaps
- topic: ENG.chemical.process-control-and-scheduling
- wants: multi-product plants, batch and pharmaceutical sites
- state: stalled
- worth: speculative: scheduling gains of a few percent of operating margin across a large sector
- model: designed
- obstacles: scheduling with discrete decisions is too large to solve exactly (design question); demand uncertainty (outside model)
- practice: planners with spreadsheets and rules; commercial solvers on cut-down problems
- math: tight relaxations and decomposition with proved gaps for coupled scheduling and control
- mark: in source
- source: S5

### V: Refinery-wide planning and blending with provable bounds on lost profit
- topic: ENG.chemical.refining-and-petrochemicals
- wants: refiners
- state: works at cost
- worth: speculative: refining margins are very large, so a fraction of a percent is hundreds of millions of dollars a year
- model: fitted
- obstacles: non-convex blending and fitted yield models (design question mostly)
- practice: linear programming with local corrections
- math: convex relaxations with proved gaps for blending networks
- mark: own
- source: prior

### V: Polymer processing (extrusion, moulding) with product properties guaranteed from a design model
- topic: ENG.chemical.polymer-processing
- wants: plastics and recycling industries
- state: works at toy scale
- worth: speculative: recycled plastic of reliable quality would open a large resin market
- model: fitted
- obstacles: material variability (experiment); model of flow and chain structure (design question)
- practice: trial runs and quality testing
- math: none seen
- mark: own
- source: prior

### V: Carbon capture contactors and cycles (shape, flow, timing) designed for provably minimal pressure drop and energy
- topic: ENG.chemical.carbon-capture-processes
- wants: carbon removal buyers and operators, power and cement plants
- state: works at toy scale
- worth: speculative: capture costs several hundred dollars per tonne for direct air capture; gigatonne goals make a factor of two worth billions a year
- model: designed
- obstacles: contactor geometry optimisation with flow constraints (design question); sorbent chemistry (physics)
- practice: pilot plants and cost models
- math: shape-optimisation results for flow-through structures with proved bounds
- mark: in source
- source: S4

### V: Capture plants whose sorbent replacement and degradation are optimised with guarantees
- topic: ENG.chemical.carbon-capture-processes
- wants: direct air capture operators
- state: works at toy scale
- worth: speculative: a plant that decays past breakeven emits more than it removes; timing rules protect the whole business
- model: fitted
- obstacles: decay model is fitted (experiment); replacement schedule optimisation (design question)
- practice: fixed replacement schedules
- math: optimal replacement policies with proved robustness to decay-model error
- mark: in source
- source: S3

### V: Whole-site heat integration and utility networks proved optimal
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- wants: large industrial sites, decarbonisation planners
- state: works at cost
- worth: speculative: industrial heat is a large share of energy use
- model: designed
- obstacles: mixed discrete-continuous optimisation at site scale (design question)
- practice: pinch analysis plus manual tuning
- math: exact or tightly bounded network synthesis
- mark: own
- source: prior

### V: Continuous, modular small-molecule drug manufacture with quality guaranteed by design
- topic: ENG.chemical.pharmaceutical-and-fine-chemical-manufac
- wants: drug makers, regulators, patients wanting resilient supply
- state: works at toy scale
- worth: speculative: faster, shortage-resistant drug supply; batch plants run at low utilisation
- model: designed
- obstacles: proving quality bounds for coupled continuous steps (design question); regulation (not mathematical)
- practice: batch testing of every lot
- math: guaranteed quality envelopes for coupled units under disturbance
- mark: own
- source: prior

### V: Automatic synthesis of a complete process, route to flowsheet, from a reaction list
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- wants: chemical makers, new-fuel and recycling developers
- state: stalled
- worth: speculative: new processes (green hydrogen, plastics recycling) are built one slow case at a time
- model: designed
- obstacles: search space grows too fast; need for efficient bounds (design question)
- practice: expert design with simulators
- math: structural theorems that prune the space of flowsheets
- mark: own
- source: prior

### V: Thermodynamic property models that are provably consistent and extrapolate safely
- topic: ENG.chemical.thermodynamic-property-models
- wants: everyone designing a process
- state: works at cost
- worth: speculative: errors in fitted properties set the safety margins of every design
- model: fitted
- obstacles: fitting data and form of the model (experiment and design)
- practice: fit to measurements, add margin
- math: model classes that always satisfy thermodynamic laws with error bounds outside the fit range
- mark: own
- source: prior

## Impressions
This subfield is thin on leaves where a theorem is decisive, because most models are fitted and the real failures are scale-up and business risk. Strongest mathematical fits are global optimality certificates for discrete design problems (V-003 already holds the main one), certified predictive control, and contactor shape design for carbon capture. Modular and intensified plants fail mostly for non-mathematical reasons.

## Not covered
Catalysis chemistry, process safety and explosion prevention, biochemical and food processing, water treatment, electrochemical plants, and economic or policy questions.
