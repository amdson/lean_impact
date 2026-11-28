# CHEM.materials: Materials science (value pass)

## Before reading
This subfield designs, predicts, makes and qualifies solid materials: alloys, ceramics and glasses, battery materials, semiconductors, catalysts and their surfaces, composites, and porous frameworks and membranes. Its tools are quantum-mechanical calculation, crystal structure prediction, machine-learned atomic potentials, high-throughput screening, and increasingly self-driving laboratories. The money is in batteries, structural parts (aerospace, automotive, additive manufacturing), catalysts for chemicals and energy, semiconductors, and separation membranes. Unlike the process or soft-matter subfields, many materials problems are set by physics and chemistry that no design can change, so I looked for places where a designed object (a protocol, an interface layer, a process map, a planner) is the missing thing. Stalled or laboratory-only capabilities I could think of before searching, by topic: (a) discovery and informatics: the flood of computer-predicted compounds that nobody synthesises, and self-driving laboratories whose claims have been disputed; (b) crystal structure prediction: predicting drug crystal forms and the "late-appearing polymorph" that has twice ruined marketed drugs; (c) batteries: solid-state lithium-metal cells that die after about a hundred cycles; (d) alloys and additive manufacturing: metal printing whose quality varies from machine to machine and powder to powder; (e) porous materials: framework materials (MOFs and COFs) that are not stable in humid gas or made beyond gram scale; (f) catalysts: predicting selectivity under working conditions; (g) composites and lattices: already covered by held leaves. Already held in values.csv (V-020 to V-031): defect-tolerant lattices, scale-independent metamaterial behaviour, metasurface performance floors, composite layup bounds and certification, optimal fibre paths, solid-state battery contact at low pressure, membranes from specification, a rule for which predicted materials can be made, alloy heat treatment schedules, ceramic strength design, and short-path printing of lattices.

## Sources
- S1 | https://arxiv.org/pdf/2608.15928 | read in full: no (read the abstract, the whole introduction, the discussion and limitations section; skipped the methods and result figures) | Sheng, Torrisi, Buonassisi and co-authors: "Most computationally predicted materials are never synthesized because conventional synthesis optimization is slow, expertise-dependent, and iterative"; expert chemists work iteratively and use tacit knowledge, but unsuccessful experiments and the reasoning behind adjustments "are rarely reported", so there is little training data. They demonstrate a loop (language model for initial conditions, hyperspectral film imaging, Bayesian optimisation) on one new thin-film compound, Rb3BiI6, with a small local model; the discussion lists limitations. Obstacle is data and experiment more than design | new leaves: 1
- S2 | https://arxiv.org/pdf/2610.12739 | read in full: no (read the abstract, the introduction and the whole section "Remaining Unknowns and Emerging Opportunities"; skipped the tables of algorithms and the middle sections) | Feng, Zheng and co-authors, a perspective on predictive synthesis of MOFs and COFs: models are valid "within a familiar synthesis space" but the limiting unknown is whether they hold beyond it; they propose "synthesis invariants" tested on unseen building units, other laboratories and other scales; interlaboratory variation means a condition set "may appear reliable within one record while remaining fragile"; mixing, heat transfer and reactor geometry become part of the synthesis at scale; failed outcomes (no precipitate, amorphous, competing phase) carry different information but are treated alike; how topology is represented to a model is a "more fundamental" unknown; the long-term goal is multi-step inverse synthesis from target framework back to precursors and forward again to a lab procedure. Mix of data, representation (design) and experiment | new leaves: 2
- S3 | https://arxiv.org/html/2408.03175v1 | read in full: no (read the abstract, significance statement, the whole introduction and the whole discussion; skipped the model derivation and reference list) | Mosleh, Annevelink, Viswanathan, Mahadevan (one author is a technical consultant at a solid-state battery company): all-solid-state lithium-metal batteries "can rarely cycle more than 100 times before the solid-solid interfaces significantly degrade"; stack pressure alone cannot stabilise lithium deposition and may worsen dendrites; artificial interface layers have mixed effects; improvements in electrochemical stability did not automatically improve cycle life. Their reduced-order model finds "long-range feedback is required to achieve true interface stability, while approaches based on local feedback always eventually grow into rough interfaces", and proposes self-regulating interface materials with sensing inclusions. A phenomenological model, not fitted to a specific cell. Design (feedback) plus material discovery | new leaves: 1
- S4 | https://arxiv.org/pdf/2401.00065 | read in full: no (read the abstract, the introduction and the opening of the discussion; skipped the model and dataset sections) | Guirguis, Tucker and Beuth, Carnegie Mellon: in laser powder bed fusion metal printing "the variability problem is the main obstacle that hinders the reliability of the quality of printed parts"; properties vary with powder, machine, scan strategy and conditions; process development is "typically performed by trained laboratory technicians" printing and examining tracks; their video-based classifier of melt-pool defects reports over 98 percent accuracy including on alloys not seen in training. Obstacle is variability (a process-control design question) and qualification effort | new leaves: 1
- S5 | https://arxiv.org/pdf/1803.07503 | read in full: no (read the abstract, the introduction, the sampling and ranking discussion in the middle, and the concluding summary; skipped the numerical tables) | Hoja, Tkatchenko and co-authors: predicting molecular crystal polymorphs is hard "due to the high dimensionality of conformational and crystallographic space accompanied by the need for relative (free) energies to within about 1 kJ/mol per molecule"; their combined procedure succeeded on five blind-test molecules and predicted polymorphs not yet observed, at "massive computational cost" for the hybrid-functional step; they state that late-appearing polymorphs carry "devastating public health and economic repercussions". Obstacle is physics-accuracy and computing cost, not design of a model-obeying system | new leaves: 1
- S6 | search summaries only: arXiv 2412.16551 and 2405.07105 (universal machine-learned potentials soften the energy curvature and fail for some phonons), arXiv 1904.12474 review of MOFs in Germany (scale and water stability), arXiv papers on metal additive manufacturing qualification, and an arXiv statement that automated powder-diffraction refinement can give "confident but incorrect" phase assignments | read in full: no (search summary) | the summaries say: universal potentials are trained on near-equilibrium data which underestimates curvature, and a single added data point in fine-tuning largely corrects it; some models give imaginary phonons because their forces are not conservative; MOFs above a few grams are rare and humid stability is a problem; powder-diffraction phase labels are unreliable when assigned automatically | new leaves: 2

## Value leaves
### V: A lithium-metal solid-state battery cell whose interface regulates itself and survives thousands of cycles
- topic: CHEM.materials.battery-and-energy-materials
- wants: electric vehicle and aircraft battery makers; battery startups
- state: stalled
- worth: speculative: S3 says solid-state lithium-metal cells promise higher energy, power and safety for electrified transport; cycling beyond 100 cycles is the missing step
- model: designed
- obstacles: S3: interface instability gives voids and dendrites, stack pressure does not stabilise it alone, and improved electrochemistry did not translate to cycle life; the authors' reduced model says only long-range feedback gives true stability and local feedback "always eventually" gives rough interfaces. They treat it as a design (feedback) and materials-discovery question; whether materials with the required sensing and actuation exist is experiment. Held leaf V-026 asks for contact at low pressure; this leaf names the control structure
- practice: stack pressure, artificial interface layers (alloy coatings, silver-carbon, tungsten), ball-milled electrolytes
- math: a stability theorem for coupled interface growth with feedback of stated range, with a condition on layer properties that guarantees a flat interface; and a bound on how much lithium can be cycled before roughness grows
- mark: in source
- source: S3

### V: A synthesis recipe for any predicted inorganic or framework material that works in another laboratory and at 1000 times the scale
- topic: CHEM.materials.porous-materials-and-membranes
- wants: materials discovery programmes; industrial users of adsorbents and catalysts
- state: works at toy scale
- worth: speculative: S2 notes that scale-up beyond gram quantities is a key obstacle for commercial framework materials, and S1 that most predicted materials are never made
- model: fitted
- obstacles: S2: predictive models hold only within the conditions they came from; interlaboratory variation and scarce independent repeats make records fragile; mixing and heat transfer at scale change the chemistry; failure outcomes are not recorded in a usable way. Largely data and experiment, with a design element in how to represent and test "synthesis invariants". S2 gives no solution
- practice: chemists' intuition, design-of-experiments campaigns, literature analogy, self-driving lab loops on single compounds
- math: none seen (a causal or invariance formulation that says which recipe variables transfer across scale and laboratory, with a test that detects failure, would be the object)
- mark: in source
- source: S2

### V: A planner that goes backward from a target crystal to precursors and forward again to a laboratory procedure, with failures as informative outcomes
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: materials discovery labs; self-driving laboratories
- state: works at toy scale
- worth: speculative: S1 says the capability to propose compounds has outrun the capability to make them; held leaf V-028 is the rule that decides which compounds are makeable; this is the route planner
- model: fitted
- obstacles: S2 (long-horizon passage): the problem is many-to-many (one topology from several building-unit combinations, one set of building units giving several topologies as kinetics change), and it needs a link from periodic graph to units to precursors to operations; S1: iterative feedback loops have been shown on one thin-film compound with a small language model, so the evidence is thin. Part representation (design), part data
- practice: one-shot literature-based recipes; Bayesian optimisation loops on a single target; chemists' judgement
- math: a model of nucleation and crystal-phase competition that gives a decidable condition for reaching a stated phase, which a planner could search against
- mark: in source
- source: S2

### V: Automated identification of the phases in a powder diffraction pattern with honest error rates
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: self-driving laboratories; reviewers of materials discovery claims
- state: works at cost
- worth: speculative: autonomous synthesis campaigns rely on automatic phase labels to decide the next experiment
- model: fitted
- obstacles: search summary S6: automated whole-pattern refinement returned "confident but incorrect" phase assignments at scale in autonomous campaigns; for targets with no experimental report, patterns were simulated. I also recall, from memory only and unverified here, that the 2023 autonomous-laboratory paper drew published critiques about phase identification. A statistical and algorithmic design question (calibration and ambiguity), plus the physics of disorder
- practice: Rietveld refinement by experts; tools that keep several hypotheses
- math: an identification procedure that returns the set of candidate phase mixtures consistent with the data, with a guaranteed coverage probability
- mark: own
- source: S6

### V: Metal printing in which a new alloy on a new machine reaches defect-free parts without a technician-run campaign
- topic: CHEM.materials.alloys-and-metallurgy
- wants: aerospace, medical and energy part makers using metal additive manufacturing
- state: works at cost
- worth: speculative: S4 identifies variability as the main obstacle to full production; no sourced figure for the cost of qualification
- model: fitted
- obstacles: S4: quality varies with powder, machine, scan strategy and conditions; process development means trained technicians printing and examining single tracks; real-time monitoring needs complex setups, though their video approach classifies melt-pool defects above 98 percent accuracy on unseen alloys. Variability and qualification are partly design (control of melt-pool stability) and partly physics (powder and machine differences). Held leaf V-029 covers heat treatment; V-031 lattice paths
- practice: process maps from test campaigns, in-situ monitoring with trained classifiers, post-print inspection
- math: a process window with a proved margin against lack-of-fusion and keyhole defects for a stated melt-pool model and variability level; or a feedback law that holds melt-pool state in the safe region
- mark: in source
- source: S4

### V: Predicting the stable crystal forms of a drug before it is sold, with a computed certificate that the known form is the most stable
- topic: CHEM.materials.crystal-structure-prediction
- wants: drug makers; regulators; patients (late-appearing polymorphs have forced withdrawals and reformulation)
- state: works at cost
- worth: S5 states the economic and public-health repercussions of late-appearing polymorphs are severe; no figure given
- model: designed
- obstacles: S5: relative energies are needed to within about 1 kJ per mole; high-dimensional search; hybrid-functional calculations at "massive computational cost". These are physics-accuracy and computing limits, not a design obstacle in a model-obeying system; so this is a weak leaf for this project. A search-completeness certificate (that no lower-energy form was missed) is the one mathematical object I can see
- practice: experimental polymorph screening plus DFT-based ranking in blind-test style
- math: a sampling procedure with a proved bound on the chance of missing a lower-energy form for a stated energy landscape model
- mark: in source
- source: S5

### V: Machine-learned atomic potentials, usable for any material, with guaranteed accuracy on the curvature of the energy surface (vibrations, elastic response)
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: materials simulation users; screening pipelines
- state: works at cost
- worth: speculative: cheap quantum-accuracy simulation of any material would speed discovery of everything else
- model: fitted
- obstacles: search summary S6 (not opened): universal potentials show "systematic softening" because training data are mostly near equilibrium; some give imaginary phonon frequencies, attributed to non-conservative force definitions; one summary says a single added data point in fine-tuning largely corrects softening. Training-data and architecture questions. Weak leaf: a guarantee added to something that mostly works
- practice: fine-tuning on a few extra calculations; benchmark checks against DFT phonons
- math: an error bound on second derivatives given coverage of the training set
- mark: in source
- source: S6

### V: Framework materials (MOFs and COFs) designed to stay stable in humid flue gas
- topic: CHEM.materials.porous-materials-and-membranes
- wants: carbon capture and gas separation plants
- state: stalled
- worth: speculative: search summary (2019 review) says availability beyond a few grams is limited and commercial exploitation "in its infancy", with water stability "a problem"
- model: fitted
- obstacles: search summary S6: humid-condition stability "is not fully understood", conventional stability metrics do not always apply, scale-up is a challenge; S2 adds that scale-up depends on the framework's chemistry and process. Hydrolysis chemistry is physics and chemistry; a predictive stability model is the design object. Held leaf V-027 covers pore design from specification
- practice: screening by experiment in humid cycles; machine learning on extracted stability data of about 3,000 frameworks (a titled paper in the search results, not read)
- math: none seen
- mark: in source
- source: S6

## Impressions
Two strong themes. First, the battery paper (S3) is the clearest case of a stalled capability with a mathematical obstacle: the authors argue that local fixes (pressure, coatings) cannot work in principle and only long-range feedback can, which is a statement a theorem could sharpen. Second, "predicted but never made" (S1, S2): every source agrees the bottleneck is synthesis, but the cause is mostly scarce, unreliable data and the physics of nucleation, not a designed system disobeying its model, so I rate the planner leaves as moderate. A pattern worth flagging for the project: much of materials science sits outside the owner's target class because the model is the physics itself; the leaves above that fit best are the ones where a control or protocol (an interface feedback layer, a melt-pool process window) is the designed object. The polymorph and universal-potential leaves are weak on purpose: they are accuracy and cost limits. Unverified: the 2023 autonomous-laboratory critique rests on my memory plus a search summary. One page overturned an expectation: I had expected the additive-manufacturing page to say defects come mostly from the physics of melting; it instead places the main obstacle in variability across powder, machine and operator, i.e., a control and qualification question.

## Not covered
Catalysts and surfaces (no page read), semiconductors and electronic materials, ceramics and glasses, composites and lattices (held leaves already), alloy phase-diagram prediction and high-entropy alloys, perovskite solar cell stability. I did not open the autonomous-laboratory paper itself or any critique of it, the MOF review of 2019, or the universal-potential phonon benchmarks (search summaries only). Solid-state battery commercial status was not checked beyond S3, whose co-author has an industry affiliation.
