# CHEM.physical.reaction-kinetics-and-mechanisms: Reaction kinetics and mechanisms (value pass)

## Before reading
Reaction kinetics is the study of how fast reactions go and by what sequence of elementary steps (the mechanism). What it builds and runs: rate laws and mechanism models (sets of differential equations, one per species), computer programs that generate or explore reaction networks, automated synthesis machines that execute a written recipe, and designed chemical networks that are supposed to show a chosen behaviour (an oscillation, a switch). Already held for this unit (V-195, V-204): a program that maps a whole reaction network automatically, and a computer-found catalyst that works when made. This pass looks for other things: (a) synthesis machines and recipe languages, where the design question is what the program means and what it can promise; (b) chemical networks built to realise a prescribed behaviour; (c) measurement schemes that fix a mechanism's rate constants uniquely; (d) closed-loop laboratories that settle between rival mechanisms or find new reactions rather than tune yield. Stalled or laboratory-only items I could think of before searching: the Burke-style "one cycle makes any molecule" machine (works for one family of building blocks only); Cronin's chemputer (universal in claim, about a hundred recipes in practice); designed chemical oscillators (most known ones were found by accident, from the Belousov-Zhabotinsky reaction onward); mechanism reduction for combustion (done by heuristics checked by testing); selectivity prediction for reactions whose product ratio is set after the transition state (dynamic effects; rate theory breaks down); self-driving laboratories (optimise yield for a known reaction, almost never choose between mechanisms); telescoped multi-step flow synthesis (the compatibility of consecutive steps is found by trial). Where the money or welfare lies: cheaper and faster making of any needed molecule (medicines, materials), and chemical control systems that need no electronics. I am not ranking by market size.

## Sources
- S1 | https://arxiv.org/pdf/2109.05887 (Steiner and Reiher, "Autonomous reaction network exploration in homogeneous and heterogeneous catalysis", review, 2021) | read in full: no (read abstract, introduction and section 2 start, all of 3.4 catalyst design, 4.4 requirements for predictive computational catalysis and the conclusions; skipped the resource estimates, the worked example and the appendix) | The authors say a general program that works on any catalytic system does not exist; exhaustive exploration with density functional theory is not feasible without pruning; completeness "is formally impossible" and can only be tested against reference networks that the community has not yet built; uncertainty must be passed between nodes by a Bayesian scheme; the step from desired function to structure is "mathematically ill-defined". Mostly design and method questions, plus computing cost. | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11457048/fullTextXML (Chen, Li et al., "Machine learning-guided strategies for reaction conditions design and optimization", Beilstein J. Org. Chem. 2024, review) | read in full: no (read introduction and the Outlook and Perspectives section; skimmed the rest only by searching headings) | The authors cite Coley et al. that choosing conditions for each step without a human is the key unsolved step toward self-driving synthesis, and say what is needed is larger, coherent open datasets, standard data platforms, transfer learning and international cooperation. That is a data and coordination obstacle, not a design one. | new leaves: 1
- S3 | https://arxiv.org/pdf/2408.09171 (Cronin and co-authors, "Chemputer and Chemputation, a universal chemical compound synthesis machine", 2024-2025 versions) | read in full: no (read abstract, introduction, section 9 on programs and unit-operation counts, section 10 "Practical limitations" and the conclusions; skimmed the formal axioms and the assembly-index section) | The authors say existing automation is "encoded from the hardware up", so no abstract programming of chemistry has been possible; hardware that can reconfigure for any process is hard; errors in multi-step syntheses "propagate, compounding and becoming more difficult to correct"; chemical knowledge is not exhaustive and emergent products are not predicted by models. Their universality claim holds only "considering finite constraints on hardware, reagents, steps, time and detectable amount". Mixed: formal model is design, error propagation is a design question, unknown chemistry is experiment. | new leaves: 3
- S4 | https://arxiv.org/pdf/2406.03473 (Plesa, "Mapping dynamical systems into chemical reactions", 2024, mathematics paper) | read in full: no (read abstract, introduction, the Discussion section and the statement of Theorem 6.1; skipped the proofs and appendices) | The author says that turning a desired dynamical system into mass-action chemistry keeps its behaviour only after large translations of variables and a small parameter, "which may pose some experimental challenges"; the time-warp map distorts time scales and raises the polynomial degree, and the simpler x-factorable map can fail to keep even simple equilibria. Open problem stated: find classes of dynamical systems mappable to chemical ones with the same dimension and degree. A design and mathematics question. | new leaves: 2
- S5 | https://arxiv.org/pdf/2609.14569 (Ashu et al., "Evaluation of optimisation and Bayesian inference methods for reaction rates in atmospheric chemical mechanisms", Sept 2026) | read in full: no (read abstract, introduction and conclusion; skipped methods and results tables) | The authors say estimating rate coefficients of autoxidation mechanisms from mass spectra is "severely ill-posed": species of the same nominal mass are summed into one channel, so many rate coefficients become weakly identifiable even at low noise, while the observable spectrum is still reproduced. Their remedy is to run a Bayesian sampler after the fit. Test was on a toy mechanism with synthetic data only. Design of the measurement, not physics. | new leaves: 2

## Value leaves
### V: A synthesis machine whose single repeating cycle (couple, clean, release) builds any drug-like small molecule from a small kit of building blocks, as peptide and DNA machines do for their families
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: chemists who need new small molecules quickly; any group without a synthesis team
- state: works at toy scale
- worth: speculative: if one cycle covered most molecules, making a new compound would take a day of machine time instead of weeks of planning; the effect is on research speed everywhere that molecules are made
- model: designed
- obstacles: peptide and DNA machines work because every step is the same reaction with protecting groups that are built in; for general small molecules the known iterative machine (boron-based building blocks coupled one after another, from memory of Burke's work) covers mostly carbon-carbon couplings between flat fragments, and three-dimensional carbon centres, rings and varied functional groups need different reactions, so the cycle breaks. S3 says existing automation is "encoded from the hardware up" and the unit-operation language does not fix this. Design question (a missing reaction class or protecting scheme), with experiment to confirm.
- practice: chemists plan a route by hand or with route-planning software and run each step with its own conditions; machines repeat known cycles
- math: a covering result on which target families a fixed set of reactions with orthogonal protection can reach, and the minimal reaction set needed; none seen for the reaction chemistry itself
- mark: own
- source: prior

### V: A written synthesis procedure from a paper that runs unchanged on any machine and gives the same product, because the recipe language states what the experimenter judged by eye
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: laboratories that want to reproduce a published synthesis; builders of self-driving laboratories
- state: works at toy scale
- worth: speculative: reproducibility of reported syntheses is a long-standing complaint; a recipe language with exact meaning would let results be re-run without the author's hands
- model: designed
- obstacles: S3 reports more than a hundred recipes written in the authors' language and run on their machines, and calls the approach universal only within stated limits. Papers write "stir until clear" or "add dropwise"; the language must replace these by sensor-based conditions, and the meaning of each operation can differ between machines (mixing, heat transfer). Design question (what an operation promises across hardware) plus engineering.
- practice: one group's machines run the group's own recipes; moving a recipe between groups usually needs re-tuning
- math: a formal semantics for unit operations with a statement of which hardware differences cannot change the outcome (an equivalence or refinement result)
- mark: in source
- source: S3

### V: A multi-step automated synthesis that detects and corrects its own mistakes so that the loss of yield grows slowly with the number of steps
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: makers of long-route molecules (medicines, natural products, sequence-defined polymers)
- state: works at toy scale
- worth: speculative: overall yield of a route is the product of step yields, so a route of twenty steps at 90 percent per step gives about 12 percent; a scheme that holds step losses down would make long routes practical
- model: designed
- obstacles: S3 says errors in multi-step syntheses compound and become harder to correct, and that in-line sensing across all conditions is needed; their own 2022-era work shows sensors used for correction and optimisation on single steps. What is missing is a design rule for where to place checkpoints and what to do on a deviation so that errors are contained. Design question (a control or coding idea), with sensors an engineering matter.
- practice: purify and analyse after every step; chemists accept the loss
- math: a bound on error accumulation in a chain of noisy chemical steps with a sensing-and-repair policy, analogous to error-correcting codes for computation; none seen in the source (the paper states the aim, not such a bound)
- mark: in source
- source: S3

### V: Several consecutive reaction steps run in one vessel or one flow line without cleaning between them, with the order and conditions chosen by a program from the steps' known compatibilities
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: process chemists; automated synthesis platforms
- state: works at toy scale
- worth: speculative: purification between steps dominates time and solvent use in making many molecules; routes that skip it would cut both
- model: fitted
- obstacles: whether the leftover reagent, solvent or by-product of step k poisons step k+1 is found today by trial; no rule predicts it from the mechanisms. S2 names automatic choice of conditions per step as the key unsolved task and blames missing data. This is a mix: part data and experiment, part a missing design formalism (a compatibility relation between steps that can be searched).
- practice: chemists telescope two or three steps by trial and by experience; flow systems chain a few steps
- math: a compatibility graph over reaction steps and a path-search result with guarantees; none seen
- mark: own
- source: S2

### V: Rate constants and the mechanism's structure recovered from mass-spectrometer data, with the measurement scheme chosen beforehand so that every rate is uniquely determined
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: atmospheric and combustion chemists who build mechanisms with hundreds or thousands of steps
- state: works at toy scale
- worth: speculative: models of how vapours turn into aerosol are known to under-predict particle mass; a mechanism whose rates are pinned down would repair that
- model: fitted
- obstacles: S5 shows that when isomers of the same mass are summed into one channel, many rate coefficients are weakly identifiable even at low noise, and that fits reproduce the spectrum while the internal rates stay undetermined; their answer is to sample the posterior after the fact. The design question is which species, times and perturbations to measure so that identifiability holds. Test was synthetic; real-instrument error models were left as future work.
- practice: fit, then sample a Bayesian posterior to see which rates are constrained
- math: structural identifiability conditions for mass-action networks under aggregated outputs, and an experiment-design rule that guarantees them; known in parts for small networks, not for thousand-step networks
- mark: in source
- source: S5

### V: A chemical system built from real molecules that follows any chosen smooth dynamics (an oscillation of set period, a switch, a clock), using as few species and as low a reaction order as possible
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: designers of chemical controllers, timers and self-driven materials that need no electronics
- state: works at toy scale
- worth: speculative: a chemical clock or switch with a specified period would drive materials and sensors without power electronics
- model: designed
- obstacles: S4 gives a map from a polynomial dynamical system to a mass-action network that keeps robust features, but it needs large shifts of concentration and a small parameter, which the author says may be hard experimentally; the dimension-preserving, degree-preserving case is an open problem. Physical realisation (rate constants for real molecules) is a further step. Design and mathematics question first, experiment second.
- practice: oscillators and switches are built from known motifs and tuned by trial; DNA-based realisations exist for small networks
- math: a classification of which dynamical systems can be mapped to mass-action systems of the same dimension and degree with qualitative behaviour kept (stated open in S4)
- mark: in source
- source: S4

### V: Designed chemical oscillators in flow reactors that are found by a rule, not by accident, and that hold a chosen period and amplitude over days
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: builders of self-oscillating gels, pumps and soft robots; studies of rhythm in chemistry
- state: stalled
- worth: speculative: oscillating chemistry is the driver for gels that move without batteries
- model: designed
- obstacles: from memory (not from a page read here), most known chemical oscillators were found by accident and then explained; the 1980s recipe of coupling a bistable system in a stirred reactor to a slow feedback produced a handful of new ones, and the supply stopped. Who blames what: this is my reading, not a quoted source. Design question (a rule that says which reaction motifs with real reagents oscillate), plus experiment.
- practice: known oscillators (Belousov-Zhabotinsky and a few others) are tuned by flow rate and concentrations
- math: bifurcation analysis that returns, for a given list of reactions and species, whether an oscillation exists for some rate constants (structure-only conditions); partial results exist in reaction network theory
- mark: own
- source: prior

### V: Catalyst families compared by re-using one explored reaction network, so that screening a hundred ligand or metal variants costs little more than mapping one catalyst
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: catalyst designers in industry and academia
- state: works at toy scale
- worth: speculative: reduces the cost of design from many network searches to one search plus local updates
- model: designed
- obstacles: S1 says it is neither feasible nor sensible to explore a full network from scratch for many candidates, and proposes "network inheritance" (swap metal or substituent inside a generic network and re-evaluate nodes) but the paper only sketches it and warns that a wrong simplification of the catalyst can change the mechanism. Needed: a criterion for when inheritance is safe. Design question plus computing cost.
- practice: screen with descriptors and scaling relations, then do full mechanism studies on a few winners
- math: a stability result saying that if substitution changes barriers by less than a bound, the dominant path of the network does not change (a perturbation result for network rate-limiting paths)
- mark: in source
- source: S1

### V: A stopping rule for automated reaction exploration that gives a calibrated chance that a missed step would change the predicted rate or selectivity
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: users of automated mechanism exploration; catalyst designers
- state: works at toy scale
- worth: speculative: turns an open-ended search into one that can say "done" with a stated risk
- model: fitted
- obstacles: S1 states flatly that completeness cannot be guaranteed, that reference networks to test against do not yet exist, and that a Bayesian scheme for passing error estimates between nodes is required. This page contradicted my starting idea that a guarantee of completeness might be reachable: the authors treat it as impossible and settle for calibrated risk. Held leaf V-195 asks for the whole network; this one asks only for the stopping rule. Method question plus community effort (reference networks).
- practice: stop when the budget runs out or when new steps stop appearing; compare to known mechanisms by hand
- math: sequential estimation of unseen-event mass for network exploration (a species-discovery result with rates attached); none seen
- mark: in source
- source: S1

### V: Product ratios for reactions whose outcome is fixed after the transition state, predicted from a rate theory that follows the motion across a valley with two exits
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: synthetic chemists who want selectivity predicted before the experiment
- state: stalled
- worth: speculative: selectivity of many reactions of natural-product type is controlled by this effect
- model: designed
- obstacles: from memory (no page read on this): ordinary transition state theory assumes products are decided at the barrier top; for reactions where one barrier leads to two products, the ratio is set by trajectory dynamics and needs many trajectories per reaction. Practitioners treat it as a limit of the model, so the obstacle is a model gap, partly physics. Not strong for this search because it is model-extension work.
- practice: run many direct dynamics trajectories for single cases; rarely done at scale
- math: a rate theory for bifurcating pathways with a bound on error from fewer trajectories; none seen
- mark: own
- source: prior

### V: A laboratory loop that picks the next experiment to decide between rival mechanisms, not to raise yield
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: mechanistic chemists; self-driving laboratory builders
- state: works at toy scale
- worth: speculative: the aim is understanding that carries to new substrates, not one optimised result
- model: fitted
- obstacles: S2 describes loops that use Bayesian optimisation for yield; mechanism discrimination needs a model set to choose between and a design criterion. Design question (experiment design among structured model families) with cheap lab effort once designed.
- practice: reaction progress kinetic analysis by hand; yield optimisation by automated loops
- math: optimal experiment design for discriminating between mass-action models with bounded error; classical in statistics, not applied to mechanism families of this size
- mark: own
- source: S2

### V: An automated laboratory that finds reactions nobody has written down, by a reactivity score that does not need prior examples
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: reaction-discovery groups; synthetic chemistry in general
- state: works at toy scale
- worth: speculative: new reaction types are the source of new routes to molecules
- model: fitted
- obstacles: Cronin's group (from memory) showed a loop that mixes starting materials and reads reactivity from spectra; the idea missing is a goal function for "interesting new reaction" that is not circular. S1 notes the unexplored sections of networks are where "surprising in silico discoveries" arise, which is the computational mirror of this. Design question (objective) with experimental cost.
- practice: serendipity and manual screening
- math: none seen
- mark: own
- source: S1

### V: A program that chooses conditions for each reaction step of a planned route with no human, correct on first try for most steps
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: self-driving synthesis platforms
- state: works at toy scale
- worth: speculative: closes the last gap between route planning and a running machine
- model: fitted
- obstacles: S2 says the reaction outcome depends on catalysts, solvents, concentrations and temperature jointly and the authors blame lack of large coherent datasets and shared data platforms. The search summary I saw before reading also noted that some models fail to beat popularity baselines. This is mainly data and coordination, not a design idea, so it is a weak leaf for this search.
- practice: reuse literature conditions for similar reactions and run trials
- math: none seen
- mark: in source
- source: S2

## Impressions
The strongest items here are not about physics. They are about what a chemical program means (recipe semantics, compatibility of steps), about what a measurement can pin down (identifiability), and about which behaviours a small set of real reactions can be designed to show (the dynamical-system map). Pages differed on blame: the machine-learning review put the obstacle in data and community coordination, which makes its leaf weak, while the Chemputer and mapping papers put it in design and mathematics. The reaction-network review overturned my guess that completeness could be certified; its authors say it is impossible and want calibrated risk instead. The identifiability result is the most direct meeting point with mathematics: aggregated mass data cannot determine isomer-level rates, and no design rule exists for choosing measurements that can. Where mathematics would clearly not help: choosing conditions by learning from data, and selectivity beyond transition state theory (physics and sampling).

## Not covered
Combustion mechanism reduction with an error certificate (I judged testing already gives most of the benefit); enzyme kinetics; surface catalysis microkinetics beyond what S1 covers; the reaction network theory literature on global stability (not read this pass); the arXiv paper on a universal chemical relaxation oscillator (2209.03033, seen in a listing, not opened); the Turing-complete chemputer paper (2502.02872, not opened). Claims marked "from memory" were not checked against a page.
