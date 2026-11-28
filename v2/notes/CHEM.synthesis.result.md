# CHEM.synthesis: Synthesis and reaction engineering (result pass)

## Before reading
Theory around chemical synthesis is thin and scattered, because the field runs on experiment. The provable results come from neighbouring areas and fall into five groups. (1) Search and complexity: retrosynthesis as search in an AND-OR tree (optimal search with admissible estimates), the complexity of finding mass-conserving routes, molecule identity as graph isomorphism, and the convexity of equilibrium composition. (2) Kinetic principles with exact statements: Curtin-Hammett (what fixes selectivity when conformers interconvert), error propagation from energy to selectivity, the Sabatier principle and its limits. (3) Reactor theory: dispersion and residence-time distribution, bounds on conversion given only the residence-time distribution, flow distribution in manifolds, blocking by particles. (4) Experimental design and optimisation: regret bounds for Bayesian optimisation, optimal design theory, best-arm identification, group testing, transfer between related problems. (5) Solid-state formation: parabolic growth laws, nucleation theory, the competing-phase picture. The honest summary is that the strongest results concern how to search and how much data is needed, and the weakest concern predicting which reaction succeeds. Note on method: the shared web search budget ran out before this unit began, so no pages were found by search. I read seven pages directly from addresses I already knew (two arXiv papers, five Wikipedia pages). Leaves marked "from memory" were not checked. Already held and not repeated: cheapest synthesis route as hypergraph shortest path (RP-385), conformal prediction (RP-355), Bayesian experimental design (RP-358), Michaelis-Menten-type steady-state results in RP-335 family, online algorithms (RP-297 and neighbours).

## Sources
- S1 | https://arxiv.org/pdf/2006.15820 (Chen, Li, Dai, Song, "Retro*: Learning retrosynthetic planning with neural guided A* search", ICML 2020) | read in full: partly. Read: abstract, introduction, problem statement, the design of the value function (section 3.2), the section on guarantees (3.4) and the appendix statement of Theorem 1. Not read: experiments | AND-OR search for multi-step retrosynthesis, optimality guarantee | new leaves: 1
- S2 | https://arxiv.org/pdf/0912.3995 (Srinivas, Krause, Kakade, Seeger, "Gaussian process optimization in the bandit setting: no regret and experimental design") | read in full: partly. Read: abstract, introduction, statements of Theorems 1, 2 and 3 with the discussion after each. Not read: proofs, experiments, kernel-specific bounds in detail | regret of Bayesian optimisation | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Taylor_dispersion | read in full: yes, up to the start of the derivation | effective diffusivity in laminar flow | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Curtin%E2%80%93Hammett_principle | read in full: partly. Read: introduction, definition, the formula for the product ratio. Not read: examples | selectivity under fast interconversion | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Graph_isomorphism_problem | read in full: partly. Read: introduction, algorithms history, list of special cases with efficient algorithms | molecule identity as graph isomorphism | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Optimal_experimental_design | read in full: partly. Read: definitions of D- and G-optimality, the convexity paragraph and the Kiefer-Wolfowitz statement | experimental design theory | new leaves: 1
- S7 | https://en.wikipedia.org/wiki/Sabatier_principle | read in full: yes | volcano plots | new leaves: 1
- S8 | no search pages (budget exhausted) | read in full: not applicable | all other leaves are from memory and are marked | new leaves: 13

Overturned by pages: (a) S1 says the optimality guarantee of the neural A* planner holds only if the true cost of making each encountered molecule, or a lower bound on it, is known; with learned cost estimates the guarantee is not available, and the authors note repeated molecules in the tree can make the result suboptimal. I had thought the learned planner was guaranteed. (b) S5: the quasi-polynomial algorithm for general graph isomorphism was announced in 2015, withdrawn in January 2017 after a flaw was found, then restored a week later with the fix; the page says the full canonization version remained unpublished as of 2025. (c) S4: a common false belief is that Curtin-Hammett selectivity does not depend on the relative energies of the substrates; the page states it depends on the transition-state energy difference, which equals the difference of activation barriers plus the substrate energy difference.

## Result leaves
### R: Optimal multi-step retrosynthesis search: a best-first (A*-like) search over an AND-OR tree (molecules as OR nodes, reactions as AND nodes), ranked by cost so far plus an estimate of cost still needed, returns a minimum-cost route if the estimate never overestimates (admissibility), by the classical A* argument. With a known true cost, or a known lower bound on the cost, of making each molecule met, the algorithm returns an optimal route once the stopping rule is changed to "the cost of a route already found is no larger than the best estimate on the frontier".
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: partial
- detail: Chen, Li, Dai, Song 2020, Theorem 1 (S1), proved by reduction to Hart, Nilsson, Raphael 1968. Missing: any admissible lower bound on the cost of synthesising an arbitrary molecule (learned estimates carry no guarantee), and a treatment of molecules that recur in a route (the tree version may return a suboptimal answer).
- type: optimality theorem conditional on a lower bound
- used: the algorithm is used on benchmark data from patent reactions
- mark: in source
- source: S1

### R: Mass-conserving synthesis routes: deciding whether a set of reactions can produce a target in the required amounts from available feedstock, with every by-product accounted for and no species created from nothing (an integer flow in the reaction hypergraph), and maximising the output of a target in such a network, are NP-complete; recognising autocatalysis in a reaction network is also NP-complete. Reachability without conservation (forward closure from building blocks) is linear time.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: Andersen, Flamm, Merkle, Stadler 2012 (from memory, not read). The cheapest-route problem without conservation is RP-385. Missing: parameterised tractability (for example when each route uses few by-products) and approximation guarantees.
- type: hardness
- used: used in network analysis of chemistry
- mark: own
- source: prior

### R: Molecule identity as graph isomorphism: molecular graphs have bounded valence, so isomorphism (and canonical naming) is polynomial time for them (Luks 1982, from the list of efficiently solvable special cases on S5: graphs of bounded degree, bounded genus, bounded treewidth). General graph isomorphism has a quasi-polynomial algorithm (Babai 2015, claim withdrawn and restored in January 2017 with a fix; full canonisation version unpublished as of the page's date) and is not known to be in P or NP-complete.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: S5. Stereochemistry adds labels on the graph but keeps the result. Missing: nothing mathematical for molecules; the interest is as a guarantee that a database of reactions can be deduplicated and matched exactly.
- type: tractable special case
- used: yes, canonical SMILES and structure search
- mark: in source
- source: S5

### R: Equilibrium composition is a convex problem: for an ideal mixture the Gibbs free energy is a convex function of the amounts of species, so the equilibrium composition under atom-balance constraints is the unique solution of a convex programme (White, Johnson, Dantzig 1958), and gives the exact thermodynamic upper bound on the yield of any reaction at a given temperature and pressure. For non-ideal or multi-phase systems convexity can fail and the global minimum is hard to certify.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: From memory. Missing: certified equilibrium bounds with realistic solvent models and ionic species; the yield bound ignores kinetics.
- type: convex formulation, exact bound
- used: used in process simulation
- mark: own
- source: prior

### R: A planner that returns a route with a stated probability that every step works on the actual substrates is not available. Conformal prediction gives a marginal coverage guarantee for single predictions under exchangeability of calibration data; for a route of k steps, with dependent errors and substrate-specific effects, the guarantee compounds with unknown dependence.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: open
- detail: From memory; S1 notes there is no agreed measure of route quality and builds a benchmark of routes from patent data instead. Missing: a calibration method and a theorem giving a route-level success guarantee, and data that match the distribution of new targets.
- type: missing guarantee
- used: not used outside the field
- mark: own
- source: S1

### R: Curtin-Hammett principle: when two species (conformers, stereoisomers, isomers) interconvert much faster than either reacts, and each goes irreversibly to its own product, the product ratio equals exp(-delta delta G double-dagger over RT), where delta delta G double-dagger is the free-energy difference of the two transition states, equal to the difference of activation barriers plus the free-energy difference of the starting forms; it is not the ratio of starting species. At 298 K a difference of 1 kcal/mol gives a ratio of about 5.4 to 1, 2 kcal/mol about 29 to 1.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: S4 for the statement; the numerical conversion is my arithmetic (exp(1/0.593)). Consequence for computer design of catalysts: predicting an enantiomer ratio within a factor of two needs transition-state energy differences accurate to about 0.4 kcal/mol, smaller than typical errors of density functional calculations (1 to 3 kcal/mol; from memory). Missing: a computational method with that accuracy for transition-metal catalysts (see V-004).
- type: exact kinetic principle with error propagation
- used: yes
- mark: in source
- source: S4

### R: Sabatier principle and volcano plots: catalytic rate against binding strength of a key intermediate rises, peaks and falls, because binding that is too weak fails to bind reactant and binding that is too strong fails to release product. When the binding energies of several intermediates are linked by linear scaling relations, the best achievable rate is limited by a single peak; oscillating the binding strength in time (programmable catalysis) can exceed the static peak in models.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: partial
- detail: S7 states the qualitative principle and shows a volcano for formic acid decomposition. The scaling-relation limit and the oscillation result are from memory (Norskov and coauthors; Dauenhauer and coauthors 2019), not read. Missing: a proof, in a general microkinetic model, of a bound on rate under scaling relations, and a proof of the gain from oscillation; for homogeneous (molecular) catalysts the corresponding scaling relations are less studied.
- type: optimum-of-trade-off plus escape route
- used: used in computational catalyst screening
- mark: in source
- source: S7

### R: Taylor-Aris dispersion: in laminar flow through a circular pipe of radius a at mean speed U, a dissolved species spreads along the pipe with effective diffusivity D(1 + Pe squared / 48), where Pe = aU/D, valid when the length scale along the pipe is much larger than a times Pe; for large Pe the effective diffusivity falls as molecular diffusivity rises. Between infinite flat plates and a very thin rectangular channel the value differs by about 8.75 times.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: S3 (Taylor 1953, Aris 1956). Missing: dispersion with reaction, with non-Newtonian fluids, and in segmented (gas-liquid) flow, with proved error bounds; and a design rule that picks tube geometry to guarantee a stated residence-time spread for a multistep line.
- type: exact effective-diffusion law
- used: used in flow reactor design
- mark: in source
- source: S3

### R: Residence-time distribution bounds: for a first-order reaction the conversion of any reactor is fixed exactly by its residence-time distribution; for a reaction of order greater than one, conversion lies between that of the segregated flow model and of the maximum-mixedness model for the same distribution (Zwietering 1959).
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: From memory, not read. Missing: bounds that include temperature gradients and multi-step networks, to give a guaranteed yield for a scaled-up line from measured residence times.
- type: bounds from partial information
- used: used in reactor engineering
- mark: own
- source: prior

### R: Numbering-up by manifolds: for a bank of identical parallel channels fed by a manifold, the maldistribution of flow between channels is controlled by the ratio of manifold resistance to channel resistance, so equal flow in every copy follows if the manifold resistance is small enough compared with the channels (Bajura and Jones 1976, Bassiouny and Martin 1984); symmetric binary-tree distributors give equal flow in laminar flow for Newtonian fluids.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: From memory, not read. Missing: guarantee of equal flow when viscosity changes with conversion or when channels foul (sub-sets of channels block and shift flow to others), and an efficient design with equal residence times and heat transfer.
- type: design inequality
- used: used in numbered-up microreactors
- mark: own
- source: prior

### R: Blocking by solids in flow: a guarantee that a channel of stated size carries a slurry or crystallising solution for a stated run time without blocking is not available. Empirical rules relate blocking to the ratio of channel width to particle size (arches form for ratios below a few), but there is no theorem and the effect of nucleation on the walls is not covered.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: open
- detail: From memory. Missing: a probabilistic model of arch formation with a proved bound on blocking probability per unit volume, and a coupling with crystal growth.
- type: missing guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Chemical no-wait scheduling: sequencing steps on a shared automated platform where an intermediate must move to the next unit immediately (unstable intermediates) is a no-wait flow shop or job shop problem; the no-wait flow shop with three or more machines is NP-hard (Roeck 1984), and no polynomial algorithm with a constant approximation guarantee is known for general job shops with no-wait constraints.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: From memory. Missing: tractable special cases that match chemistry (a small set of recurring unit types) and certified optimal schedules for batches of routes.
- type: hardness with open approximation
- used: not used outside scheduling theory
- mark: own
- source: prior

### R: Regret of Bayesian optimisation with Gaussian processes: GP-UCB (choose the point with the largest mean plus beta times standard deviation) has cumulative regret at most C1 sqrt(T beta_T gamma_T) with probability at least 1 - delta, where gamma_T is the maximum information gain from T observations; this gives sublinear regret for squared-exponential and Matern kernels with smoothness above 2, also for an arbitrary function in the kernel's function space with a bounded noise sequence, but is conjectured not to hold for the rough Ornstein-Uhlenbeck kernel.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Srinivas, Krause, Kakade, Seeger 2010 (S2, theorem statements read). Missing for chemistry: bounds for mixed spaces with categorical choices (solvent, ligand, base), kernels that reflect molecular structure, batch experiments, and the case where the yield surface has sharp cliffs.
- type: regret theorem
- used: Bayesian optimisation of reactions is used in practice without these bounds
- mark: in source
- source: S2

### R: Kiefer-Wolfowitz equivalence theorem: for convex optimality criteria, a design is globally optimal exactly when a simple condition on the variance of predictions holds (for D-optimality, the largest prediction variance equals the number of parameters), which allows an experimenter to verify that a given set of experiments is optimal; optimal designs for quadratic response surfaces have a finite set of support points (Kono and Kiefer).
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: S6 states the equivalence theorem as the tool to verify global optimality of a design for convex criteria, and the finite support result. Missing: designs that are sequential and robust to model error, and tailored to reaction spaces with constraints (solvent miscibility, boiling points).
- type: optimality certificate
- used: used in design of experiments for process development
- mark: in source
- source: S6

### R: Best-arm identification among K discrete choices (for example K ligands): finding the best with probability 1 - delta needs of order (K / gap squared) times log(1/delta) experiments and this is tight, where gap is the margin between best and second best (Mannor and Tsitsiklis 2004); regret for K arms over T rounds cannot be below order sqrt(K T) (Auer and coauthors).
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: From memory, not read. Missing: versions that exploit similarity among ligands (structured arms) with a proved gain, and how many experiments are needed to transfer a result to a new substrate.
- type: sample-complexity lower bound
- used: not used by chemists explicitly
- mark: own
- source: prior

### R: Transfer between related problems: error on a new problem class is at most the error on the old one plus a divergence between the two input distributions plus the best joint error (Ben-David and coauthors 2010); applied to reaction conditions, it says conditions learned on one substrate set carry over only as far as the substrate distributions are close in the divergence that the model class can detect, and that the joint-error term cannot be measured without labels from the new set.
- topic: CHEM.synthesis.reaction-optimisation
- status: partial
- detail: From memory, not read. Missing: a measurable proxy for the divergence in chemical space, and a theorem tailored to reaction yield with a stated number of new experiments needed to certify transfer.
- type: transfer bound
- used: not used outside machine learning
- mark: own
- source: prior

### R: Pooled screening of reactions by group testing: finding d reactive combinations among n candidate combinations with pooled mixtures read by mass spectrometry needs of order d log n pooled tests (combinatorial group testing, Du and Hwang), if each pool reports whether any member reacts; with additive readouts fewer.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: From memory, not read. Missing: a model with interference between pooled reactants (cross-reactions) and with graded rather than yes/no outcomes, and a use of the bound for reaction discovery.
- type: test-count bound
- used: used in pooled reaction discovery experiments
- mark: own
- source: prior

### R: Parabolic growth law: for a solid-state reaction in which a planar product layer grows between two reactants and the rate is limited by diffusion through the layer, the layer thickness grows like the square root of time (x squared proportional to t, Wagner 1933; spherical-particle form by Jander), with rate constant set by diffusion coefficients and thermodynamic driving force.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: From memory, not read. Missing: laws for reactions with several competing products, nucleation-limited starts, and non-planar mixtures of powders, which is the case in practice; so no rule gives reaction time to completion for a powder mixture with a bound.
- type: scaling law
- used: used in ceramics processing
- mark: own
- source: prior

### R: Classical nucleation theory: the barrier to form a nucleus of a new phase is 16 pi gamma cubed over 3 (delta g) squared, where gamma is the interfacial energy and delta g the free-energy gain per volume, so the first phase to form from a mixture need not be the most stable: a phase with smaller interfacial energy can win despite a smaller driving force (Ostwald's step rule). A rule that predicts from the composition and temperature which phase forms first from a given set of precursors, with a stated confidence, is not known.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: open
- detail: Formula from memory (Volmer, Weber, Becker, Doring); the open statement is mine and is the target of V-028. Missing: interfacial energies from the chemistry, and a way to combine nucleation with diffusion-limited growth to predict a phase sequence; a convex-hull competing-phase picture (largest driving force to target and smallest to competitors) is used as a heuristic without proof.
- type: open prediction rule
- used: heuristics used in solid-state recipe selection
- mark: own
- source: prior

### R: Second-law minimum separation work: the minimum work to separate an ideal mixture into pure components at constant temperature and pressure is minus RT times the sum over components of n_i ln x_i, independent of the method; any real separation (distillation, membrane, extraction) needs more, and the ratio to this bound measures how far the process is from the best possible.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: From memory. Missing: a method with a guarantee that a designed separation train (columns, membranes, heat integration) is within a stated factor of the bound for non-ideal mixtures; this is the target of V-088. The bound is for ideal solutions; for non-ideal mixtures the same formula holds with activity coefficients in place of mole fractions.
- type: thermodynamic lower bound
- used: used in energy analysis
- mark: own
- source: prior

### R: Frank's model of symmetry breaking: a reaction in which each enantiomer catalyses its own formation and inhibits the formation of the other has an unstable racemic state, so a tiny initial imbalance grows towards one enantiomer; the stability analysis of the rate equations is exact for the model. No general design rule is known for building an amplifying reaction that works at preparative scale and for a chosen product class.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: partial
- detail: Frank 1953 (from memory, not read); experimentally realised for one reaction family (Soai reaction). Missing: a construction, with a proof of amplification from a stated small imbalance, in a reaction type that has use in manufacture.
- type: instability theorem as design principle
- used: not used industrially
- mark: own
- source: prior

## Link hints
- Neural A* optimality theorem with V-209: whole routes with conditions that a chemist can run need a cost lower bound to be certified optimal.
- Mass-conserving route NP-completeness with V-100 and V-209: automatic process synthesis from a reaction list is NP-hard once by-products are tracked; targets are tractable subclasses.
- Route-level confidence guarantee with V-209 and V-210: planners whose routes carry a calibrated chance of success, automatable steps and purification included.
- Curtin-Hammett error propagation with V-214 and V-204: a catalyst chosen on screen for a wanted yield and mirror-image selectivity needs transition-state energy differences better than 0.4 kcal/mol.
- Sabatier limit and oscillation with V-204: a computer-found catalyst for a new reaction faces the scaling-relation ceiling.
- Taylor dispersion with V-207: multistep synthesis in one continuous line with controlled residence-time spread.
- Residence-time distribution bounds with V-206 and V-099: scale-up by copying channels and quality guaranteed by design.
- Manifold maldistribution with V-206: equal flow in every copy.
- Blocking guarantee with V-205: flow reactors that move solids without blocking.
- GP-UCB regret and best-arm identification with V-213: conditions that carry over to new molecules without fresh optimisation.
- Kiefer-Wolfowitz certificate with V-213: verifiably optimal screening plates.
- Transfer bound with V-213: how far conditions learned on one substrate set carry.
- Nucleation theory and parabolic growth with V-028 and V-212: which predicted materials can be made and by what route.
- Minimum separation work with V-088 and V-559: provably minimum-energy separation systems and recovery processes.
- Group testing with V-195: mapping the reaction network of a new process by pooled screening.
- No-wait scheduling with V-207 and V-210: route planning that accounts for how the route will be run.

## Impressions
The most useful transfers are of two kinds. Results that certify (admissibility theorem, Kiefer-Wolfowitz verification, regret bounds, minimum separation work, equilibrium convexity) could be turned into guarantees on computed routes, designs and processes if their hypotheses can be met, and the hypotheses are exactly the open parts (admissible cost bounds, structured kernels, non-ideal thermodynamics). Results that state impossibility or cost (NP-hardness of mass-conserving routes, no-wait scheduling, error propagation from energy to selectivity) tell where a computer design target is out of reach as stated. Conspicuously absent are theorems predicting which reaction succeeds; the few precise open leaves (route-level success guarantee, first phase to form, blocking by solids) are possible targets.

## Not covered
Reaction mechanism elucidation (belongs to CHEM.physical); enzyme and biocatalytic routes (LIFE.synthetic); polymerisation kinetics (CHEM.soft); crystallisation and polymorph control (CHEM.materials and nano); process safety and thermal runaway; electrosynthesis (CHEM.physical); photoredox catalysis; mechanochemistry; chiral resolution algorithms beyond the Frank model.
