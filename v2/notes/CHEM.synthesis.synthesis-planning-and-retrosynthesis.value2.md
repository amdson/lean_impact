# CHEM.synthesis.synthesis-planning-and-retrosynthesis: Synthesis planning and retrosynthesis (value pass)

## Before reading
Synthesis planning is the work of choosing a sequence of chemical reactions that turns purchasable starting materials into a target molecule, usually a drug candidate, crop chemical or material building block. Software for this ("computer-aided synthesis planning") has been built since the 1960s (Corey's LHASA) and now runs on neural networks that propose one reaction step backwards (single-step retrosynthesis) plus a search procedure that chains steps until purchasable molecules are reached. The held leaves (V-209, V-210) already cover "whole routes a chemist can run without rework" and "routes that fit robots". This pass goes inside those: what exactly is missing in the design of the planner. From memory before reading: (1) planners are scored by "did the search reach purchasable material", which says little about whether each step would work; (2) functional-group conflicts (a reagent that attacks two sites) and protecting groups are handled by learned habit, not by an explicit model; (3) planners return one route, not a set of routes that fail independently; (4) the reaction step models are trained on patent data that hold only successes; (5) nothing plans purification or telescoping (running steps without isolating the intermediate); (6) new reaction types cannot be proposed by template or pattern-copy models; the quantum-chemistry route (automatic exploration of reaction networks, Reiher's SCINE/Chemoton) exists but is too costly; (7) no planner has an optimality or completeness statement relative to a stated reaction rule set. Stalled programmes I recall: Chematica/Synthia (expert-coded rules, works but needs hand-written rules), DARPA Make-It (route planning linked to a flow robot, ended), Reiher's automated mechanism exploration (toy scale).

## Sources
- S1 | https://arxiv.org/html/2306.15890v1 (Zhao et al. survey of deep learning for reaction and retrosynthesis prediction) | read in full: partly (abstract, introduction, section 4 limitations and challenges, section 5 future directions; method sections skimmed only) | authors blame dataset gaps (missing side products, 50k-reaction benchmark, one-edit bias), exact-match scoring that punishes valid alternatives, and weak generalisation to rare reaction types; mostly data and evaluation, partly model design | new leaves: 1
- S2 | https://arxiv.org/html/2607.04688v2 (URSA benchmark, Insilico Medicine, 2026) | read in full: partly (abstract, introduction, related work, the Solv-N definitions, section 6.2, limitations, conclusion; appendices skipped) | stock-termination ("reached purchasable material") overstates ability: one system scores 99% on that but 28% on step-by-step chemical plausibility, another drops from 95% to 7%; best of all systems reaches 31% on hard prospective targets; plausibility of the whole route is not the sum of plausible steps; executability (conditions, purification, yield) is not scored at all | new leaves: 3
- S3 | https://arxiv.org/pdf/2301.05864 (Zhejiang review of AI-based retrosynthesis) | read in full: partly (the "Challenges and Opportunities" and "Conclusion" sections; the rest searched by keyword) | blames a search value function that targets the shortest path and so loses necessary longer routes with protection and deprotection; no reaction conditions in current methods; failed-reaction data missing; models may copy literature popularity; says no brand-new route found entirely by AI and made in a lab has been reported (as of 2023) | new leaves: 2
- S4 | https://arxiv.org/html/2501.01835v1 (ASKCOS open-source planning suite, Coley group) | read in full: partly (sections on pathway evaluation, utilities, the Discussion, and the supplementary section on targets where planning fails) | planners assist and do not replace chemists; "assessing purification/isolation requirements in a robust manner remains elusive"; models "recapitulate popular patterns without understanding the underlying physical sciences"; five recent drugs (casimersen, elacestrant, lemborexant, serdexmethylphenidate, ubrogepant) got no route to buyable material in four automatic runs | new leaves: 2
- S5 | https://arxiv.org/html/2310.09270v3 (Retro-fallback, Tripp et al.) | read in full: partly (introduction, section 7 discussion and limitations) | reaction models hallucinate; the authors think infeasible steps will never be eliminated, so planners should return backup plans that do not share failure points; their algorithm is slower and ignores route length; "most important future work is better models of reaction feasibility" | new leaves: 1
- S6 | https://arxiv.org/html/2609.05450v1 (SureRoute, 2026) | read in full: no (conclusion only, plus abstract-level listing) | says the open problem "has shifted from generation capability to verification capability"; its rule-based checker for functional-group competition cuts claimed hallucinations to 4.6% on an internal 350-molecule set (not independently checked) | new leaves: 1
- S7 | https://arxiv.org/html/2109.05887v2 (Reiher group, autonomous reaction network exploration for catalysis) | read in full: partly (introduction, section on challenges of structure comparison, workflow section on conformers and transition states, conclusions) | brute-force exploration of a reference network of 10^6 structures is "not feasible" by density functional theory (about 10^9 single calculations); no transition-state search will "ever" work for all cases, so software must detect failure and hand over to a person; no general package for any catalytic system exists | new leaves: 1

## Value leaves
### V: A synthesis planner that checks, for every step, a written model of which parts of the molecule each reagent will attack, so that a route is accepted only if no step damages another part of the molecule
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: medicinal and process chemists planning routes to molecules with many reactive groups
- state: works at toy scale
- worth: speculative: the largest failure class named in S2 (steps that look legal but would not be selective) would move from a post-hoc score to a built-in constraint
- model: designed
- obstacles: no agreed formal model of chemoselectivity (compatibility of functional groups with reagent classes); existing checkers (the URSA scorer, SureRoute's rule layer in S6) are precedent lookups or hand-written rule sets, a design question; the rules themselves need chemical knowledge, partly experiment
- practice: expert chemists read routes; the scorer in S2 uses a patent-derived precedent database; best system solves 31% of hard targets at this level
- math: a calculus of reactive sites with a soundness statement (a route accepted by the checker has no listed conflict under the stated rule set) and a decidable fragment
- mark: in source
- source: S2

### V: A planner that decides where protecting groups go (and which longer route is worth taking) as part of the search itself
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: chemists making multi-functional natural products, peptides, sugars and drug candidates
- state: stalled
- worth: speculative: protection and deprotection steps are a large share of steps in complex syntheses; an explicit planner would shorten routes that today need expert insight
- model: designed
- obstacles: S3 attributes it to the design of the search value function, which minimises route length and so cannot value a step that lengthens the route but is needed; a design question. The compatibility knowledge it needs is partly data
- practice: chemists decide by experience; template planners reproduce protecting-group steps only if seen in training data
- math: a search objective with constraints (a constraint-satisfaction or planning-with-resources formulation) with an optimality statement relative to a rule set
- mark: in source
- source: S3

### V: Synthesis plans that come with backup plans which fail independently, so that a plan survives when a step turns out not to work
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: groups that run the plans in the laboratory or on a robot, where a failed step costs weeks
- state: works at toy scale
- worth: speculative: avoids repeated redesign; benefit measured only on simulated feasibility so far
- model: fitted
- obstacles: the feasibility estimates it relies on are fitted to data and unreliable (S5: better feasibility models are the most important need); the algorithm is slower and ignores route length and quality (S5), a design question; failures of steps are not independent in reality (shared reagents, shared protecting groups), which the model does not capture
- practice: a chemist picks a second route by hand after the first fails
- math: a bound or approximation guarantee for maximising the chance that at least one route works, under a model with correlated failures
- mark: in source
- source: S5

### V: Planning of purification and isolation: knowing, before any step is run, whether each intermediate can be separated from its by-products
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: process chemists; builders of automated synthesis machines
- state: stalled
- worth: speculative: purification is the commonest reason a machine-made route yields nothing, and nothing in the planner sees it
- model: fitted
- obstacles: S4 says assessing purification robustly "remains elusive" and S2 leaves it unscored; it needs a model of mixtures (solubility, volatility, polarity) that is partly fitted and partly physics; no formal route-level notion exists, a design question
- practice: chemists judge by eye; separation tuned by trial
- math: none seen; a formal definition of "separable by the available unit operations" would be the first step
- mark: in source
- source: S4

### V: Route design for telescoped (one-pot, no isolation) sequences, where the planner picks reagents and solvents so that each step's leftovers do not harm the next
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: groups building continuous or one-pot syntheses
- state: stalled
- worth: speculative: removes the isolation steps that dominate time and waste in multistep syntheses
- model: designed
- obstacles: planners do not model leftover reagents and by-products as part of the next step's starting mixture; S2 says conditions are outside current scoring; a design question, as the compatibility knowledge is only partly missing data
- practice: chemists telescope by hand after trial and error
- math: a formal "mixture state" along a route with a compatibility relation; existence results for telescoped schedules
- mark: own
- source: prior

### V: A planner for targets built from repeated or sequence-defined units (oligonucleotide analogues, macrocyclic peptides) where today's tools find no route at all
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: drug makers using these newer drug types
- state: stalled
- worth: speculative: several recent approved drugs, including casimersen, an oligonucleotide analogue, got no route in S4's four automatic runs
- model: designed
- obstacles: general disconnection models are trained on small-molecule patents; S4 names missing chemistry, missing building blocks or search time without saying which dominates; the problem is partly a design question (planning over repeated units uses a different algorithm, such as sequence assembly with protecting groups)
- practice: handled by dedicated solid-phase protocols written by experts
- math: planning over strings of units with side-chain protection constraints; known as a restricted case that may admit exact algorithms
- mark: in source
- source: S4

### V: A planner that proposes reaction types nobody has recorded, working from the electronic structure of the molecules instead of from past examples
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: groups who want routes outside known chemistry
- state: works at toy scale
- worth: speculative: S3 notes that no route found wholly by AI and made in a lab had been reported as of its writing; a first-principles planner is one way to produce one
- model: designed
- obstacles: S7 estimates brute-force exploration of a network of a million structures needs about a billion density-functional calculations; no transition-state search is universal; the pruning schemes that make it affordable (reactivity descriptors) have no statement of what they might miss: a design question for the pruning, physics and cost for the rest
- practice: expert intuition and trial; template planners cannot leave their template set
- math: a pruned exploration with a stated completeness guarantee (all elementary steps below a barrier are found) under a descriptor model
- mark: in source
- source: S7

### V: A checker for a single reaction step that can be audited: it either confirms the step from written mechanism rules or says what is unproven, and it never confirms a step that breaks a rule
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: anyone who uses AI-generated routes, including automated labs
- state: works at toy scale
- worth: speculative: S6 argues the bottleneck has moved from generating routes to verifying them
- model: designed
- obstacles: the leading verifiers are either fitted scorers (whose errors are not bounded) or hand-written rule sets whose coverage is not stated (S6, and the ChemCensor scorer in S2); S6's results are on its own internal set and unchecked. Design question: the rule language and a soundness statement are lacking
- practice: expert review is "too slow and expensive" for routine use (S2)
- math: soundness of a rule-based mechanism checker over a stated reaction rule set; a formal language for electron-pushing mechanisms
- mark: in source
- source: S6

### V: A planner with a certificate that no shorter or cheaper route exists within a stated set of allowed reactions and starting materials
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: process chemists who must choose a route for manufacturing
- state: works at toy scale
- worth: speculative: lets route choice be justified instead of a best guess; weak because the rule set would be much narrower than real chemistry
- model: designed
- obstacles: current search is heuristic and its output ranking is not checked for optimality; the result is only as good as the rule set; mostly a guarantee added to something that works, hence weaker
- practice: chemists compare a handful of candidate routes by hand
- math: exact search on AND/OR trees with admissible bounds and a proof of optimality
- mark: own
- source: prior

### V: Planning scored on whole-route chemical soundness, not on reaching purchasable material, with a metric that is not fooled by valid but unusual alternatives
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: people who compare and improve planners
- state: works at toy scale
- worth: speculative: without it, progress claims are unreliable (S2: 99% versus 28%)
- model: fitted
- obstacles: S1 and S2 both name exact-match scoring and the stock-reach metric as flaws; the scorer depends on a patent-derived precedent database; S2 says route-level plausibility is not the sum of step-level plausibility; mostly a data and measurement obstacle, so weak
- practice: benchmarks such as USPTO-190 and PaRoutes; expert review
- math: none seen
- mark: in source
- source: S2

### V: Training data that include failed reactions, so that planners learn what does not work
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: planner builders
- state: stalled
- worth: speculative: S1 notes public data omit side products and S3 notes failed-reaction data are missing, so models cannot learn limits
- model: fitted
- obstacles: experiments, publishing habits and cost, not design; recorded as a weak leaf
- practice: companies keep unpublished failed-reaction records internally
- math: none seen
- mark: in source
- source: S3

## Impressions
The 2026 benchmark paper (S2) is the most useful finding: it shows by number that the field's headline score (route reaches purchasable material) is far above chemical plausibility, and its own hierarchy (Solv-0 to Solv-3) lists exactly the layers still missing: selectivity (2) and executability with conditions, purification and yield (3). Several leaves above are single rungs of that hierarchy. The most design-flavoured gaps are the formal ones: a written model of selectivity, planning with protecting groups, route-level verification, purification as a planned quantity. The quantum-chemistry route to new reaction types (S7) is limited by cost and by pruning without guarantees. A mathematical result looks decisive for the verifier and selectivity leaves (a rule calculus with soundness) and for pruned exploration with completeness; it clearly does not help with missing failed-reaction data. I changed one belief: I expected learned planners to be bottlenecked by search; S2 and S6 say the bottleneck is now verification.

## Not covered
Computer-designed enzymatic and biocatalytic cascade planning; planning for polymers and materials (separate topics); the Chematica/Synthia expert-rule line (only recalled, no page read); the Make-It programme post-mortem (not found in an allowed host); stereochemistry-specific planning (held under the stereochemistry topic). Appendices of S2 and S6 and the model-description sections of S1 and S3 were not read.
