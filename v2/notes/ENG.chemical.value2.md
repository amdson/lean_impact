# ENG.chemical: Chemical process engineering and catalysis (value pass)

## Before reading
This subfield designs and runs plants that turn raw materials into chemicals, fuels, plastics and drugs: it chooses the sequence of reactors and separators (the flowsheet), sizes the equipment, predicts how mixtures behave (thermodynamic property models), and runs the plant with control software and schedules. The money is in energy and yield at very large scale: separation alone is a large share of industrial energy use, refineries and petrochemicals run on thin margins, and plants now face two new demands, flexibility under changing electricity prices and capture of carbon dioxide. Every part of it is built on explicit models (mass and energy balances, equations of state, control laws), so exact statements about the model carry over to the plant. Stalled or laboratory-only capabilities I could think of before searching, by topic: (a) separation: automatic discovery of the best column and membrane arrangement for a hard mixture; (b) reactors: scale-up from bench to plant for mixing-limited reactions; (c) synthesis: computer invention of whole flowsheets from a reaction list (done only for toy cases), modular plants built from interchangeable factory-made units; (d) control and scheduling: economic optimisation of running plants (real-time optimisation was widely tried and often switched off), learning-based control with safety guarantees, plants that follow electricity price; (e) thermodynamics: property prediction for mixtures with no measured data; (f) pharmaceuticals: continuous manufacture with built-in quality; (g) carbon capture: cycles and beds designed together with sorbents. Already held in values.csv (V-088 to V-101): proved-best separation systems, multiscale separation models, best reactor networks, intensified modular plants, nonlinear controllers with constraint proofs, certified plant-wide scheduling, refinery planning bounds, polymer processing from a design model, capture contactors, capture sorbent replacement, whole-site heat integration, continuous drug manufacture, automatic process synthesis, and consistent property models. Most of those are "a guarantee for something that mostly works". This pass aims at what does not work yet, and why.

## Sources
- S1 | https://arxiv.org/html/2301.06073 | read in full: no (read the abstract, Section 1 introduction, the estimation outlook in 4.2.3 and 4.2.4, Section 5.3 outlook and the opening of Section 6; skipped the method descriptions in between) | a survey of machine learning for (bio)chemical process control: "safety requirements and lack of data" are the main bottlenecks; plants cannot be stopped for experiments because bulk-chemical margins are tight; historical data go stale because of fouling, ageing and design changes; learned estimators are hard to implement, maintain and troubleshoot, and soft sensor performance "can degrade over time"; safety guarantees for online adaptation "still need to be ensured"; a purely learned controller "lacks safety guarantees, robustness analysis, and constraint satisfaction". Mostly design and algorithm questions (guarantees), plus data cost | new leaves: 3
- S2 | https://arxiv.org/html/2404.00247v3 | read in full: no (read the abstract, Section I, Section III-IV openings on safety, sample efficiency, generalisation, world models, the offline learning paragraph and the conclusion; skipped reference lists and some method detail) | an overview of deep reinforcement learning for process control: low sample efficiency and poor generalisation across operating conditions; chemical plants are slow, so training takes days or weeks; training in simulation needs detailed mechanistic models that are "labor-intensive and highly specialized"; offline learning assumes the data cover all scenarios, which is unrealistic, and fixes for over-estimation "introduce conservatism". Design and algorithm questions; the conclusion is promotional and gives no evidence of plant deployment, so I treat claims of industrial readiness as unproven | new leaves: 1
- S3 | https://arxiv.org/html/2605.14741 | read in full: no (read the introduction and the conclusion; skipped the method and result sections) | a preprint on learning-based demand-response scheduling of an air separation plant: first-principles models are hard to develop and maintain; real-time optimisation "can become computationally prohibitive"; learned scheduling "struggles with long-horizon credit assignment", for example violating the end-of-horizon storage constraint because the signal comes days late. Tested on a simulated case study only. Design (algorithm) questions | new leaves: 1
- S4 | https://arxiv.org/pdf/2209.00605 | read in full: no (read the abstract and the whole introduction through the discussion of group-contribution and quantum-chemistry methods; skipped the Bayesian training details and results) | Jirasek, Hasse and co-authors, Chemical Science 2022: experimental data exist for only a small fraction of mixtures (the number of binary pairs grows as the square of 10 to the 8 known components); group-contribution methods are "hampered by incomplete group-interaction parameter tables", and fitting new parameters is elaborate and data-limited; the quantum-chemical alternative (COSMO-RS) is "computationally costly and not trivial for complex components". Their hybrid model gives UNIQUAC parameters for all binary pairs among 1,146 components and beats modified UNIFAC (Dortmund) on activity coefficients. Mix: data are experiment, the model structure is design | new leaves: 1
- S5 | https://arxiv.org/pdf/2101.04422 | read in full: no (read the abstract, the whole introduction and the conclusion; skipped the method and result sections) | Göttl, Grimm and Burger 2021, automated flowsheet synthesis by reinforcement learning: they show it on a quaternary reaction-distillation problem with "simple short-cut models" for the units; they list as future work larger processes, more units, continuous parameters and recycles. Also describes the three classic families (superstructure optimisation, evolutionary change, systematic generation). The authors state the method reaches toy scale and need algorithm development to keep up with real problems | new leaves: 1
- S6 | search summaries only (Baldea, Edgar, Stanley and Kiss on modular manufacturing in AIChE Journal and a trade-press modularisation article, found by web search; real-time optimisation review by Krishnamoorthy and Skogestad 2022, found by web search) | read in full: no (search summary) | the summaries say: no widely adopted standards for module interfaces, harmonised safety standards and multi-supplier interoperability unresolved, design habits based on unit operations may slow intensified designs; and traditional real-time optimisation is "not widely used in practice" with the wait for steady state as a "fundamental limiting factor". I could not open the underlying pages (publisher hosts are blocked) | new leaves: 2

(Note: I used 9 web searches for this unit, one over the limit of 8, because the last batch was a three-search batch.)

## Value leaves
### V: Economic optimisation of a running plant that does not have to wait for steady state before each decision
- topic: ENG.chemical.process-control-and-scheduling
- wants: refineries and bulk-chemical operators
- state: stalled
- worth: speculative: the economic value is the gap between the plant's actual operating point and its best operating point, repeated every day for large continuous plants; no sourced figure
- model: designed
- obstacles: the steady-state version (real-time optimisation) waits until the plant settles before it trusts a measurement, and the 2022 review (S6, summary only) calls that wait a fundamental limiting factor and says the method is not widely used. Dynamic versions need a rigorous dynamic model and heavy computing. One arXiv paper found by the search describes real-time optimisation as widely adopted, which contradicts the review literature; the picture depends on how it is defined and which industry is meant. Design and algorithm questions
- practice: advanced multivariable control (model predictive control) dominates; operators move set-points by hand and by rule
- math: a scheme that converges to the plant's true optimum despite model error and without steady-state detection, with a proved rate (modifier adaptation and economic predictive control are the nearest known ideas)
- mark: in source
- source: S6

### V: Learning-based controllers that adapt online as the plant drifts (fouling, ageing, changed equipment) while keeping every safety constraint during the adaptation
- topic: ENG.chemical.process-control-and-scheduling
- wants: process plant operators; control-system vendors
- state: works at toy scale
- worth: speculative: every continuous plant drifts; S1 notes experiments that halt production are unaffordable in bulk chemicals
- model: designed
- obstacles: S1 says safety guarantees for online adaptation "still need to be ensured", and a purely learned controller lacks safety and constraint guarantees; S2 says learning needs days or weeks of interaction and generalises badly across operating modes. Authors treat this as an algorithm and guarantee question, not physics. Held leaf V-092 is the fixed-model version; this one is the version that changes while running
- practice: periodic retuning of controllers by engineers; scheduled model re-identification
- math: an adaptive controller with a proved bound on constraint violation during learning for a stated class of nonlinear plants, plus a bound on the data needed per drift
- mark: in source
- source: S1

### V: Learned controllers trained mostly in simulation that carry over to the real plant without long retraining
- topic: ENG.chemical.process-control-and-scheduling
- wants: plant operators; vendors of digital twins
- state: works at toy scale
- worth: speculative: S2 argues learning-based control would "unlock new levels of efficiency", though the paper gives no deployed example
- model: fitted
- obstacles: S2: building detailed mechanistic simulators is "labor-intensive and highly specialized", simulation-to-plant mismatch breaks policies, and slow dynamics make training long. Hybrid design question (what to model and what to learn); also data and experiment cost. S2 offers no evidence of plant-scale success
- practice: PID and model predictive control tuned by hand
- math: a bound on the performance loss of a policy trained on a model with stated mismatch (robust transfer guarantee)
- mark: in source
- source: S2

### V: Plants that follow electricity prices (air separation, electrolysis, chlor-alkali) over days, always ending with the right stock in storage
- topic: ENG.chemical.process-control-and-scheduling
- wants: electricity-intensive process industries; grid operators
- state: works at toy scale
- worth: speculative: S3 identifies air separation units as among the largest electricity users in manufacturing with built-in storage; value is price arbitrage plus grid balancing
- model: designed
- obstacles: S3: first-principles models are hard to maintain, real-time optimisation over long horizons "can become computationally prohibitive", and learned schedulers "struggle with long-horizon credit assignment" (they violate the end-of-horizon storage constraint). Tested only in simulation. Algorithm design question. Held leaf V-093 is the certificate version
- practice: schedules computed by optimisation with simplified models and re-run by planners; fixed production blocks
- math: a scheduler with a proved guarantee that terminal constraints hold plus a bound on lost savings, over multi-day horizons
- mark: in source
- source: S3

### V: Soft sensors (software estimates of quantities that are only measured slowly in a lab) that stay accurate as the plant changes
- topic: ENG.chemical.process-control-and-scheduling
- wants: refineries, polymer and fine-chemical plants
- state: works at cost
- worth: speculative: lab and gas-chromatograph delays limit tight quality control
- model: fitted
- obstacles: S1: estimators "can also be complex to implement, maintain, and to troubleshoot", performance degrades as plant characteristics change, "more tests on pilot and industrial plants" are needed to persuade industry; adaptive training that calibrates online "require[s] further investigation". Design and maintenance question; practice already delivers a lot (weak leaf)
- practice: industrial soft sensors retrained periodically; analyser time delays tolerated
- math: an estimator with a proved error bound that survives a stated rate of process change, together with a test that detects when it no longer holds
- mark: in source
- source: S1

### V: A designer that invents a full process (with recycles, continuous parameters, rigorous unit models) from a problem statement
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- wants: chemical and pharmaceutical process design teams
- state: works at toy scale
- worth: speculative: conceptual design fixes most of a plant's cost, so a faster, broader search would pay across many projects
- model: designed
- obstacles: S5 shows the method on four compounds with short-cut unit models and lists larger processes, more units, continuous parameters and recycles as future work; the authors say algorithm improvements are needed. A search summary adds that global optimisation of superstructure problems "is an immense challenge" and applies often only to simple models (not opened). Design and algorithm question. Held leaf V-100 states the goal; this leaf records the current frontier (toy scale)
- practice: human engineers propose flowsheets, simulators check them; superstructure optimisation for small problems
- math: a search method that returns a flowsheet together with a certified gap to the best possible for a stated model class
- mark: in source
- source: S5

### V: Process modules from different makers that plug together and are guaranteed to work and be safe as a system
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- wants: operators of small and distributed plants; module vendors
- state: stalled
- worth: speculative: modular plants are meant to cut build time and cost; no sourced figure
- model: designed
- obstacles: search summaries of the modular-manufacturing literature (S6, not opened) say there are no widely adopted standards for module interfaces, safety standards are not harmonised, and lifecycle strategies are missing. The authors blame standards and design habits (the unit-operations framework), not physics. A compositional specification of what a module promises about flow, pressure, composition, control response and safety would be a design object
- practice: single-vendor skids; custom engineering at each interface
- math: a contract-style interface specification under which the safety and stability of a network of modules follows from the properties of each module
- mark: in source
- source: S6

### V: Mixture property prediction for any pair of industrially relevant components, with error bars that design software can use
- topic: ENG.chemical.thermodynamic-property-models
- wants: process designers; solvent and formulation chemists
- state: works at cost
- worth: speculative: S4 says data exist for only a tiny fraction of mixtures, so design often rests on guesses or costly experiments
- model: fitted
- obstacles: S4: group-contribution tables are incomplete and hard to extend; quantum-chemical prediction is costly; the hybrid learned model is trained on measured data and not yet proved to extrapolate to unseen chemistries. Part design (model structure) and part experiment (measurement). Held leaf V-101 asks for consistency; this one asks for coverage
- practice: group-contribution models (modified UNIFAC), quantum-chemistry tools for hard cases, measurement when stakes are high
- math: a model class with built-in thermodynamic consistency and a stated generalisation bound to unseen components
- mark: in source
- source: S4

### V: Scale-up of mixing-limited reactions from bench to plant by a rule that is correct by construction
- topic: ENG.chemical.reactor-design
- wants: fine-chemical, pharmaceutical and polymer makers
- state: stalled
- worth: speculative: scale-up failures cost pilot plants, time and product quality in many projects
- model: designed
- obstacles: own thought, not from a page: when reaction speed is comparable to mixing time, bench results do not carry over; turbulence modelling is part of the difficulty and is physics, so the guarantee would have to be for a reduced model. The design question is a rule for geometry and operation that preserves behaviour at a stated tolerance
- practice: dimensionless-number rules of thumb, pilot plants, computational fluid dynamics campaigns
- math: scaling laws with a proved error bound for a stated reaction-mixing model class
- mark: own
- source: prior

### V: Continuous drug-substance plants whose quality is guaranteed from a model of the whole train (not from end-product testing)
- topic: ENG.chemical.pharmaceutical-and-fine-chemical-manufac
- wants: drug makers; regulators; patients through lower cost and fewer shortages
- state: works at toy scale
- worth: speculative: continuous manufacturing is promised to cut cost and shortages; no sourced figure
- model: designed
- obstacles: own thought, not from a page I read: regulation and validation are a large part of the barrier; design questions are the dynamics of coupled units and sensor reliability. Weak leaf because the obstacle is partly regulation and cost. Held leaf V-099 overlaps
- practice: batch production with end-product testing; a few continuous lines approved
- math: none seen beyond the model-checked control and robust design already named in other leaves
- mark: own
- source: prior

## Impressions
The strongest pattern: learning-based and optimisation-based plant control both have promising simulations and no plant-scale deployments, and the authors of every source I read blame the same design gap, namely a missing guarantee while the controller learns or adapts. That is a place where a mathematical result about learning under constraints would be decisive, because experiments are unaffordable in plants with thin margins and long time constants (S1, S2). A second pattern: three of my sources report methods that work only on toy problems (a quaternary mixture, one simulated air separation plant), so "works at toy scale" is the honest state for learned design and scheduling. Several of the already held leaves ask for a proof about methods that mostly work; the stalled items here are different in kind (real-time optimisation, learning control, module interfaces). The pages overturned one expectation: I expected automated flowsheet design by learning to have reached realistic units; the page shows short-cut models only. Mathematics would not help with: manufacturing cost of modules, regulation of drugs, the labour of measuring mixtures (though a better model class would reduce how much must be measured). I trust the learning-control sources least on claims of readiness: S2's conclusion is promotional.

## Not covered
Refining and petrochemicals, polymer processing, and carbon capture were not read this pass (I saw search summaries on direct air capture and an advocacy-style cost paper but did not use them; its claim of under 50 dollars per tonne is a company claim that I did not evaluate). Separation process design (distillation, membranes) got no page. Catalysis proper (in the unit title) belongs partly to CHEM.materials. I did not open the review articles by Chen and Grossmann, Mencarelli et al., or Krishnamoorthy and Skogestad, which are on blocked hosts; the three superstructure and real-time optimisation statements from them rest on search summaries.
