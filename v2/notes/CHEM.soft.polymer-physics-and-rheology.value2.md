# CHEM.soft.polymer-physics-and-rheology: Polymer physics and rheology (value pass)

## Before reading
Polymer physics and rheology is the study of how long chain molecules, tangled together in a melt, flow and stretch. What it builds are models: equations for the stress in a flowing melt, in the family of the "tube model" (each chain is imagined to be confined to a tube made by its neighbours, and to slither out along it), plus simulation codes that put those equations into computer models of extruders, dies, fibre spinning and 3D printers. The models are designed, not fitted from scratch, so exact statements about them carry over to what is simulated. I expected the following stalled or laboratory-only capabilities before reading: (1) one flow law that works in shear, in stretching and in reversing flow for the same melt; (2) the same for branched chains, which are the ones that matter for processing; (3) a way to say in advance when a simplified model will fail; (4) a simulation of high elastic flow that is both stable and physically right (the "high Weissenberg number problem": simulations break down once elastic effects dominate); (5) a rigorous definition of what an entanglement is, so that the plateau stiffness can be computed from the chain shapes; (6) prediction of whether a given melt will form flow bands or fracture at its edge; (7) learned flow laws from data that are unique and safe to extrapolate. Reading brought out that the field itself calls (1), (2), (5) and (6) open, and brought the "positive but still unphysical" result for (4), which I had believed was largely solved by the log-conformation trick. Worth is not judged by market size.

## Sources
- S1 | https://arxiv.org/pdf/1505.02673 (Snijkers, Pasquino, Olmsted, Vlassopoulos, "Perspectives on the viscoelasticity and flow behavior of entangled linear and branched polymers", 2015) | read in full: partly (abstract, introduction 1.1 and 1.2, section 2 opening and 2.1, section 3.1, 3.5, 3.6 end, section 4 summary and outlook; not read: 2.2, 3.2 to 3.4 shear-banding detail, most of 3.3 and 3.6) | the authors say the nonlinear flow of entangled melts is a "widely open field"; the tube model is the standard framework but shear banding is "controversial and ill-understood even for the simplest" polymers; extending nonlinear models to branched polymers is "an outstanding challenge"; the physics of entanglement "remains elusive"; the wanted aim is the "link of molecular design, reaction engineering, polymer processing and final properties". These are model questions with an experimental side (instabilities make measurements hard). | new leaves: 4
- S2 | https://arxiv.org/pdf/2410.18306 (Chen, Wang, Peterson, "Pathological rheology of non-stretching entangled polymers: finite-time blow-up predictions", 2024) | read in full: yes except the reference list and the middle derivation of section 3.1 | the authors say the usual simplification of the model (assume chains do not stretch) makes the shear rate go infinite in finite time in two simple flows, that this cannot be predicted beforehand, and that the fix is a second-order version of the approximation. A design question about the model. | new leaves: 2
- S3 | https://arxiv.org/pdf/2511.22200 (Wang, Wu, Shao, Wang, "Entangled-to-packed crossover in nonlinear extensional rheology of entangled polymers", Nov 2025) | read in full: partly (abstract, introduction, first results pages, the summary paragraph; not read: end matter and most figure discussion) | the authors say the tube model has been "widely questioned in the past two decades" for stretching flows, that melts and solutions with the same number of entanglements per chain show opposite trends in steady stretching viscosity, and that after a critical strain the chains massively disentangle and pack like rods, where the tube model fails. A model question, found by simulation, not yet checked in experiments. | new leaves: 2
- S4 | https://arxiv.org/html/2609.38470 (Das, King, Azizan, McKinley, "Stable and interpretable multi-mode rheological universal differential equations", Sept 2026) | read in full: partly (abstract, significance statement, introduction, conclusions; not read: methods, appendices) | the authors say learned flow laws are "numerically stiff", "non-unique" and "extrapolate poorly", that data are "sparse and expensive", and that "no single model thus far is able to capture the behavior of a complex fluid in all possible flows". Mostly a design and data-choice question. | new leaves: 2
- S5 | https://arxiv.org/html/2606.04005 (Peng, "Entropy-compatible reconstruction for high-Weissenberg viscoelastic flow", May 2026) | read in full: partly (abstract, introduction, section 7 implications, section 8 conclusion; proofs and diagnostics not read) | the author says the high Weissenberg number problem "remains a central obstacle", and that keeping the stress tensor positive does not stop non-physical energy gain; positivity, entropy and work terms must be consistent. Design question about the solver. Contradicted my belief that log-conformation methods settled the stability problem. | new leaves: 1
- S6 | https://arxiv.org/abs/2604.03424 (Shear banding in simulations of polymer melts, Apr 2026) | read in full: abstract only (abstract page) | simulations roughly agree with a model that predicts banding above a critical entanglement number, with deviations the authors blame on "the inadequacy of tube models to describe partially-disentangled liquids in strong flow". | new leaves: 1 (shared)

## Value leaves
### V: One flow law for a given entangled melt that gets shear, stretching and reversing flows right together, including the strain at which chains disentangle and pack
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: process engineers and simulators of fibre spinning, film blowing, foaming and 3D printing, who today refit a different law per flow type
- state: stalled
- worth: speculative: processes dominated by stretching flow (fibres, films, foam) could be simulated from one set of parameters instead of one per flow
- model: designed
- obstacles: S3 says melts and solutions with the same number of entanglements per chain have opposite steady stretching trends, so the tube-model universality is false in stretching; the authors of S3 attribute this to a crossover to a disentangled, packed state that tube models do not contain (model question, found in simulation, not tested against melts). S1 lists the same open problem and notes that the filament stretching rheometer and its stress overshoot are not explained. Experiments are hard (edge fracture, rupture) but the main block is the model.
- practice: separate fits per flow type; the GLaMM model (S1) covers many shear and stretching cases for linear chains but not this regime
- math: a continuum closure with a second state variable for the degree of entanglement (or packing) and a proved free-energy balance, whose parameters are fixed by the linear data alone
- mark: in source
- source: S3

### V: A nonlinear flow law for branched chains of a chosen architecture (combs, trees, long-chain-branched mixtures) that is built from the topology and not fitted
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: polymer producers who choose a branching level to get stretching hardening and good processing
- state: stalled
- worth: speculative: branching is the main knob for processability of polyolefins; a topology-to-flow-law map would turn that knob by calculation
- model: designed
- obstacles: S1 says extension of the nonlinear models to branched polymers "is an outstanding challenge"; the role of branches in banding is "unknown"; branch-point friction, hierarchical relaxation and dynamic dilution make the stretch time hard to define (model question). Linear response of branched melts is already handled by tube-based codes (hierarchical model, branch-on-branch, time-marching algorithm) in S1. Only milligram amounts of well-made test polymers exist (experiment).
- practice: linear viscoelastic prediction from topology works for many cases; nonlinear behaviour is measured per grade
- math: a coarse-grained nonlinear model on a tree with branch points as friction nodes and a proved consistent reduction to the linear hierarchical model
- mark: in source
- source: S1

### V: Inverse design: given a wanted stress response in processing (a hardening curve in stretching, a relaxation spectrum), compute the chain architecture or blend that gives it
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: materials designers for fibres, adhesives, damping layers and printable inks
- state: works at toy scale
- worth: speculative: replaces blending trials with a computed recipe
- model: designed
- obstacles: needs the forward model of the two leaves above for nonlinear targets (design question); in the linear regime the forward codes exist (S1) but the inverse (many recipes give the same curve, some not makeable) is not set up as an optimisation with makeability limits (design question). Being able to make the recommended molecule is a synthesis question.
- practice: trial blending of grades by experts
- math: an inverse problem on the space of tree architectures with a constraint set of reaction-makeable distributions, with uniqueness or a stated set of equivalent answers
- mark: own
- source: prior

### V: A simplified (non-stretching) entangled-melt model that comes with a rule telling you beforehand whether its answers can be trusted in your flow
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: simulators who use fast reduced models for highly entangled melts
- state: works at toy scale
- worth: speculative: fast reduced models for long chains are the only practical option, but today they can silently blow up
- model: designed
- obstacles: S2 shows the non-stretching version of a standard model gives infinite shear rate in finite time in two plain flows, and says this cannot be predicted beforehand; the authors blame the missing chain stretching (design question). They propose a second-order version that avoids the blow-up in the two flows tested; whether it holds in all flows is not shown.
- practice: run the stiff full model alongside to check; or notice a blow-up when it happens
- math: a-priori bound on the shear rate in terms of the model state, or a proved domain of validity of each order of the approximation
- mark: in source
- source: S2

### V: A continuum model of highly entangled melts derived from the chain model with a stated error, so computation does not get harder as chains get longer
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: simulators of long-chain materials (high molecular weight polyethylene, rubbers)
- state: stalled
- worth: speculative: the cost of every method grows with chain length through "stiffness"; a closure that removes it would make long-chain flows routine
- model: designed
- obstacles: S2 states that for particle models, slip-link models and continuum theories alike, cost grows with the number of entanglements because slow and fast modes separate, and each coarse-graining step stops where some part cannot be treated as equilibrated. A closure question.
- practice: single-mode models like Rolie-Poly, with the non-stretching shortcut (see above)
- math: a systematic reduction hierarchy (like a Chapman-Enskog expansion) for chain models, with error terms and a proved entropy inequality at each order
- mark: in source
- source: S2

### V: A computable definition of an entanglement, from the chain shapes, that predicts the plateau stiffness and the loss of entanglements under strong flow
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: polymer physicists and anyone building coarse models from atoms; makes the tube model a theorem-grade object
- state: stalled
- worth: speculative: entanglement count is the single input to every tube model; a rigorous version would let it be computed from the molecule
- model: designed
- obstacles: S1 says "a fundamental understanding of the physics of entanglements remains elusive", with concatenated or knotted rings used as a vehicle to count entanglements as a promising route; S3 says entanglement microscopic dynamics "remain poorly understood". Primitive-path algorithms such as Z1+ give counts but no proof they correspond to stress. A definition and mathematical question, not an experimental one.
- practice: primitive-path analysis in simulation; fit the entanglement molar mass from the plateau modulus
- math: a topological or geometric invariant of many-chain configurations (linking, Gauss integrals, minimal paths) that is shown to give the plateau modulus and its change under strain
- mark: in source
- source: S1

### V: A test, from the molecule and the flow geometry, of whether a melt will form flow bands or fracture at its edge
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: rheometer users and processors who see unexplained instabilities (edge fracture, banding, extrusion defects)
- state: stalled
- worth: speculative: tells which grades and settings are safe before running them
- model: designed
- obstacles: S1 says shear banding "remains controversial and ill-understood even for the simplest" melts; S6 finds a model predicts banding above a critical entanglement number only semi-quantitatively and blames "the inadequacy of tube models to describe partially-disentangled liquids in strong flow"; S2 shows that startup shear stress overshoots give infinite shear rate in the non-stretching model, so the banding literature rested on non-rigorous analysis (design question). Experiments are hard, as the instabilities spoil the measurement itself.
- practice: observe in a rheometer with cone-partitioned-plate geometry; use polystyrene because it avoids slip
- math: a stability criterion (Lyapunov-type) for the flow law in terms of its stress-strain curve and relaxation times, valid with and without chain stretch
- mark: in source
- source: S1, S2, S6

### V: A flow solver for elastic liquids that stays stable at any elasticity and never gains energy by itself, in full three-dimensional industrial geometries
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: designers of dies, mixers and moulds
- state: works at toy scale
- worth: speculative: the "high Weissenberg number problem" has limited predictive simulation of viscoelastic processing for decades
- model: designed
- obstacles: S5 says it "remains a central obstacle" and that positive-definite reconstruction (log-conformation, square root) is not enough: three mechanisms still inject non-physical energy; proposed fix tested only in small diagnostic problems. Corrects my belief that log-conformation had largely solved it. Design question about the solver. From the search summary only: some lattice Boltzmann work reports stability up to Wi = 10,000, but stable is not the same as correct.
- practice: log-conformation solvers give usable answers up to moderate elasticity; engineers tune meshes and time steps
- math: a discretisation with a proved discrete free-energy inequality that includes the stress work, for the multi-mode and non-Oldroyd models used for real melts
- mark: in source
- source: S5

### V: Learned flow laws from a short set of rheometer tests that are unique, thermodynamically legal and safe far outside the tested range
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: formulators and process engineers who want a "digital twin" of their material from days, not months, of measurement
- state: works at toy scale
- worth: speculative: a fitted but reliable law for an unknown melt, usable in simulation
- model: fitted
- obstacles: S4 says learned laws are stiff in training, non-unique, and extrapolate poorly; its proposed fixes (projection layer enforcing the second law; log compression of invariants; split network) were shown on synthetic data and one silicone melt. Which tests suffice is not decided; many forms fit shear data and predict differently elsewhere (a data-choice question).
- practice: classical laws (Giesekus, Phan-Thien-Tanner, FENE) fitted by hand; large-amplitude oscillatory shear as training data in S4
- math: an identifiability theorem: which finite set of flow protocols pins down the tensor-basis law up to a stated equivalence
- mark: in source
- source: S4

### V: A shortest set of flow experiments (a design of experiments) that tells a rheologist which of the competing flow laws a melt obeys
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: rheology labs and instrument makers
- state: stalled
- worth: speculative: turns rheometer time into proofs between models, not a pile of curves
- model: fitted
- obstacles: S4 says no single model captures a complex fluid in every flow and data are sparse; S1 lists many unresolved findings (multiple stress overshoots, failure of the Cox-Merz rule for branched chains, enhanced stretching viscosity in solutions) that each could be settled by a decisive protocol. Choosing the protocol is a design question; running it is lab work.
- practice: standard shear and oscillation tests plus a stretching test on a filament rheometer, chosen by habit
- math: optimal experimental design for model discrimination over flow histories
- mark: own
- source: S1, S4

### V: Predict where a spun fibre or blown film will rupture, from molecular features and not only the geometric thinning criterion
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: fibre, film and foam makers
- state: stalled
- worth: speculative: gives a processing window computed in advance
- model: designed
- obstacles: S1 notes that stretching rupture is explained by the Considere criterion (geometry) in part and by a constitutive instability in part, that Fielding's calculations suggest a joint criterion, and that "the detailed mechanism of rupture" is an outstanding challenge; S3's disentanglement crossover suggests a molecular cause at the packed state. Model question with an experimental one (rupture is violent and hard to resolve).
- practice: find the draw ratio limit by trial on the line
- math: a combined stability criterion (geometry plus constitutive) with a computable limit strain from the flow law
- mark: in source
- source: S1, S3

## Impressions
The field is sure about the tube model for small deformations and unsure about almost everything in strong flow. Three of the strongest items (the entanglement definition, the model-validity rule, the energy-consistent solver) are mathematical in nature: a definition, a bound, a discrete inequality. The two items that need the real melt (branched nonlinear law, extensional crossover) depend on molecules and experiments that few labs can supply, so mathematics alone would not close them but would make the simulation side reliable. One surprise: in S2, a field-standard simplification has been used for years while its blow-up could not be predicted; and in S5, the "stable" solver trick was not enough. Weaker leaves: the two measurement-design and rupture leaves, where the obstacle is mixed between model and lab. The learned-model leaf is weak by the owner's measure (fitted, not designed).

## Not covered
Glass transition and glassy polymer dynamics; polymer solutions and the coil-stretch transition; supramolecular and vitrimer networks (S1 says it is a huge area, not read); ring polymers; polymer nanocomposites; simulation of 3D printing as a whole. Section 2.2, 3.2 to 3.4 and most of 3.6 of S1 were not read, and the proofs of S2, S4 and S5 were not checked. Searches used: 2 of 4; the remaining ones were not needed.
