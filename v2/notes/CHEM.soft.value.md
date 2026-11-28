# CHEM.soft: Polymers and soft matter (value pass)

## Before reading
This subfield designs and makes long-chain molecules (plastics, rubbers, gels), particles suspended in fluids, liquid crystals, foams and emulsions, and the processes that shape or recycle them. The money lies in: plastics (about 400 million tonnes a year, with recycling under 10 percent), chip patterning with self-assembling polymers, consumer formulations (paint, food, cosmetics, detergents), polymer melt processing (extrusion, moulding, 3D printing), and displays. The designed parts are sequences of monomers, patterns that guide assembly, particle interaction rules, and flow-model equations that processing simulation runs on. Leaves I thought of before searching, by topic: (rheology) a flow law for entangled melts that stays correct in strong stretching, so moulding and filament printing can be simulated without trial and error; (synthesis) sequence-exact polymers made at bulk scale; (assembly) block copolymer patterns with a proved defect bound; guide patterns from a layout that are guaranteed defect-free; (colloids) particle interactions that provably assemble one target crystal and not its polymorphs, for example a diamond-lattice photonic crystal; (liquid crystals) programmed alignment fields for shape-changing elastomers; (gels, foams) microstructure-to-property rules and stable emulsion design; (recycling) polymers designed so they depolymerize cleanly, and blend compatibilizers for mixed waste.

## Sources
- S1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9516710 and NSF 2016 polymer decadal report | field roadmaps and perspectives on sequence-defined polymers and recycling | new leaves: 3
- S2 | https://link.springer.com/article/10.1557/s43579-025-00841-7 | directed self-assembly defectivity and why it has not displaced extreme-ultraviolet lithography | new leaves: 2
- S3 | https://pubs.rsc.org/en/content/articlehtml/2019/sm/c9sm01500k | inverse design of colloidal diamond, polymorph competition | new leaves: 1
- S4 | https://arxiv.org/pdf/2203.06533 and tube-model literature | entangled melt constitutive models fail in strong elongational flow | new leaves: 2
- S5 | https://www.cambridge.org/core/product/A42C92F97DB57D773FBB7D8B02CCBF7E | liquid crystal elastomer actuators: no commercial devices | new leaves: 1
- S6 | https://pubs.rsc.org/en/content/articlehtml/2025/gc/d5gc01872b | vitrimer and closed-loop recycling, monomer recovery bottleneck | new leaves: 1

## Value leaves
### V: A flow law (constitutive equation) for entangled polymer melts that is thermodynamically consistent and stable in strong stretching, so moulding, fibre spinning and filament 3D printing are simulated reliably
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: plastics processors, 3D printing makers, simulation software vendors
- state: stalled
- worth: speculative: processing is a trillion-dollar-scale industry; even a few percent less scrap and tooling iteration is billions
- model: fitted
- obstacles: no tube-model generalisation predicts strong elongational flow (design question); some models give anomalous results in numerical simulation (design question: well-posedness)
- practice: rheometer fits, trial moulding, safety factors
- math: a model class proved well-posed, entropy-consistent and numerically stable, with a derivation from chain dynamics
- mark: in source
- source: S4

### V: Sequence-exact synthetic polymers at bulk scale with a designed sequence-to-property map
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- wants: materials and drug-delivery makers
- state: works at toy scale
- worth: speculative: enables protein-like function from cheap synthetic chains
- model: designed
- obstacles: scalable synthesis (chemistry/experiment); knowing which sequence gives which property (design question)
- practice: iterative synthesis and screening, machine-learning guesses
- math: a sequence-design theory with provable property classes; error-correcting-like coding of sequences that tolerate synthesis errors
- mark: in source
- source: S1

### V: Sequence-controlled copolymers made with a proved bound on sequence drift in one-pot reactions
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- wants: specialty polymer producers
- state: stalled
- worth: speculative: tighter product spec cuts batch rejection
- model: designed
- obstacles: reaction rate ratios are fixed by chemistry (physics); choosing feed schedules to hit a target sequence distribution is a design question
- practice: feed-profile tuning by trial
- math: optimal-control result giving feed schedules for a target monomer sequence distribution
- mark: own
- source: prior

### V: Block copolymer directed self-assembly with a guide pattern that provably yields defect-free lines and holes at chip scale
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: chip makers
- state: stalled
- worth: speculative: patterning is a large share of a roughly 500 billion dollar chip industry; cheaper pitch multiplication and pattern repair
- model: fitted
- obstacles: bridge and cluster defects depend on guide geometry (design question); anneal time versus defect density (physics/experiment)
- practice: test wafers and defect inspection, tuning guides by trial
- math: a defect-free guarantee as a function of guide geometry from a free-energy model; layout-to-guide synthesis algorithm
- mark: in source
- source: S2

### V: Block copolymer architecture and blend design for target nanostructures (including rare phases) from the chain model, without trial
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: membrane, battery electrolyte and photonics makers
- state: works at toy scale
- worth: speculative: nanostructured membranes and solid electrolytes
- model: designed
- obstacles: many near-equal-energy competing phases (design question); kinetic access (experiment)
- practice: phase diagram scans by simulation and experiment
- math: certified free-energy ordering of competing phases
- mark: own
- source: prior

### V: Particle interaction rules that assemble a single target crystal (such as diamond for photonics) with polymorph selection proved
- topic: CHEM.soft.colloids-and-suspensions
- wants: photonics and sensor makers
- state: works at toy scale
- worth: speculative: photonic band-gap materials for optical computing and light filtering
- model: designed
- obstacles: competing polymorphs such as hexagonal versus cubic diamond (design question); particle fabrication precision (experiment)
- practice: simulation search over patch designs, small experiments
- math: designs with proved ground-state uniqueness and a nucleation pathway
- mark: in source
- source: S3

### V: Programmable multi-step self-assembly of colloidal or DNA-coated particles into prescribed finite structures with provable yield
- topic: CHEM.soft.colloids-and-suspensions
- wants: nanofabrication, drug carrier makers
- state: works at toy scale
- worth: speculative: shifts bottom-up manufacturing from lab to process
- model: designed
- obstacles: kinetic traps and crosstalk between components (design question)
- practice: yield found by experiment
- math: interaction matrix design with proved trap-free pathways
- mark: own
- source: prior

### V: Suspension and paint formulation rules that guarantee stability and flow behaviour from particle specs
- topic: CHEM.soft.colloids-and-suspensions
- wants: coatings, food, battery slurry and cosmetics makers
- state: works at cost
- worth: speculative: formulation is a large consumer-goods cost in labour and iteration
- model: fitted
- obstacles: many ingredients interact (design question)
- practice: design-of-experiments screening
- math: rigorous bounds on viscosity and yield stress of dense suspensions
- mark: own
- source: prior

### V: Programmed alignment patterns in liquid crystal elastomers that produce a prescribed 3D shape change, with an exact inverse design
- topic: CHEM.soft.liquid-crystals
- wants: soft robotics, medical device makers
- state: stalled
- worth: speculative: new actuators; field reports no commercial devices yet
- model: designed
- obstacles: inverse problem from target shape to director field is only partly solved (design question); slow response, low power density, high transition temperature (physics)
- practice: finite-element trial and error, printing and testing
- math: existence and construction theorems for director fields realising a given surface via metric change
- mark: in source
- source: S5

### V: Topological defect layouts in liquid crystals designed to trap, route or sort particles and light
- topic: CHEM.soft.liquid-crystals
- wants: photonics, sensing makers
- state: works at toy scale
- worth: speculative: reconfigurable optics
- model: designed
- obstacles: defect metastability (physics and design)
- practice: patterned surface alignment, trial
- math: classification of stable defect configurations given boundary conditions
- mark: own
- source: prior

### V: Gel, foam and emulsion microstructure design with proved stability and a stiffness-from-structure rule
- topic: CHEM.soft.gels-foams-and-emulsions
- wants: food, pharmaceutical and personal-care makers
- state: works at toy scale
- worth: speculative: reduces ingredients and shelf-life tests
- model: fitted
- obstacles: coarsening and rupture are partly physics (physics); structure-property map (design question)
- practice: shelf-life tests, stabiliser screening
- math: bounds on moduli of random networks and foams
- mark: own
- source: prior

### V: Polymers designed for clean depolymerisation to monomer with proved retention of properties over repeated cycles
- topic: CHEM.soft.polymer-recycling-and-degradation
- wants: packaging, electronics, textile makers
- state: works at toy scale
- worth: plastics are about 400 million tonnes a year with recycling under 10 percent; value of recovered material is tens of billions
- model: designed
- obstacles: monomer recovery cost (design/process); property loss on cycling (design); limited monomer set (chemistry)
- practice: bench demonstrations, life-cycle analysis
- math: thermodynamic and kinetic design rules for ceiling temperature and exchange rate windows
- mark: in source
- source: S6

### V: Compatibilizer (blend glue) designs that make mixed or contaminated plastic waste give uniform material
- topic: CHEM.soft.polymer-recycling-and-degradation
- wants: recyclers
- state: stalled
- worth: speculative: avoids costly sorting; mixed waste is most of the stream
- model: designed
- obstacles: incompatibility and phase separation (design question)
- practice: trial blends and mechanical tests
- math: copolymer architecture optimal for interfacial strength given the blend pair
- mark: in source
- source: S1

### V: Recycling process planning for a mixed waste stream with chain-length distribution and branching tracked, giving a guaranteed product spec
- topic: CHEM.soft.polymer-recycling-and-degradation
- wants: chemical recyclers
- state: stalled
- worth: speculative: grade specification decides resale price
- model: fitted
- obstacles: tuned molecular weight distribution and branching limit chain-level recycling (design question)
- practice: batch testing
- math: population-balance models with proved distribution bounds
- mark: in source
- source: S1

### V: Polymer degradation lifetimes designed to a specified curve (compostable packaging, drug release, agricultural films)
- topic: CHEM.soft.polymer-recycling-and-degradation
- wants: packaging and pharma
- state: works at toy scale
- worth: speculative: avoids persistent microplastics
- model: fitted
- obstacles: environment varies (physics outside model)
- practice: accelerated ageing tests
- math: none seen
- mark: own
- source: prior

## Impressions
The strongest leaves have a designed model: directed self-assembly with a defect bound, colloid polymorph selection, liquid crystal elastomer shape inversion, and a well-posed melt flow law. Recycling has the most dollars but its obstacles are mostly chemistry and economics, so a theorem helps only in narrow places (compatibilizer architecture, depolymerisation design windows). Many soft-matter leaves are fitted models, which makes them weaker. Rheology is the one place where the failure is plainly in the equations rather than the experiments. Source summaries were only snippets; no pages were opened in full.

## Not covered
Biopolymers and protein-like design (belongs elsewhere), polymer electrolytes for batteries, adhesives and fracture of elastomers, tire and rubber compounding, active matter, drug-delivery micelles.
