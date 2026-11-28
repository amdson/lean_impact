# CHEM.synthesis.homogeneous-and-organometallic-catalysis: Homogeneous and organometallic catalysis (value pass)

## Before reading
Homogeneous catalysis uses metal complexes (a metal atom held by organic "ligands") dissolved in the same liquid as the reactants to speed up and steer reactions. Ligand choice controls which product forms (selectivity), how fast it forms (activity) and how long the catalyst lasts. It sits under the making of drugs, plastics, fragrances and many chemicals, and the working catalysts were mostly found by screening and intuition. Welfare lies in cheaper selective routes, replacement of scarce metals (palladium, rhodium, iridium) with cheap ones (iron, nickel, manganese), and fewer wasteful steps. Nothing in the tree held this topic's own leaves (the held catalyst-design leaf V-214 sits under stereochemistry). From memory before reading: (1) the quantum-chemical workhorse (density functional theory) is accurate to a few kcal/mol at best for these systems, and cheap metals have several close-lying electronic states, so predictions can flip; (2) transition-state search (finding the saddle point that sets a reaction rate) is not reliably automatic; (3) the active species and the catalyst's way of dying (aggregation, ligand loss, poisoning by the substrate) are usually unknown, so lifetime is not predictable; (4) substrate scope of a new catalyst is found by trying substrates, and published scopes are small because trying is costly; (5) autonomous labs optimise within a fixed ligand library and inherit the library's biases; (6) catalyst libraries assembled in the flask contain several species and nobody knows which one works; (7) machine-learning force fields trained on organic molecules do not handle metal spin and charge. Stalled lines recalled: ligand design by descriptors (Tolman parameters, buried volume) that explain after the fact; automated mechanism discovery (Reiher, Maeda, Zimmerman groups); computed catalyst lifetimes.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13331578/fullTextXML (Munarriz, Stuyver and Laplaza, "The Future of Foundation Machine Learning Potentials and DFT in Homogeneous Catalysis", Chemistry 2026, a perspective) | read in full: mostly (introduction, sections 2 and 7 on the hard boundaries, parts of 5 and 8, conclusion) | authors say density functional results depend on functional and basis set, solvation is fragile, and open-shell and multireference cases are hard; spin-state benchmark (SSE17) errors are 5-7 kcal/mol for common functionals, with maxima over 10; machine-learned potentials treat energy as a single-valued function of geometry, which fails when several electronic states compete; they say reliability needs calibrated uncertainty and automatic escalation to better methods; mostly physics and method limits plus data, with design questions in the uncertainty and escalation machinery | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13680910/fullTextXML (Catal. Sci. Technol. 2026, "Implementing modular design principles for molecular homogeneous catalyst discovery", a perspective) | read in full: mostly (introduction, section 2, section 5 on dynamic assembly, section 6 on metal-ligand libraries, conclusions) | authors say dynamic libraries make several catalysts in one flask whose concentrations are unknown, so the best catalyst is hard to identify; in-situ metal-ligand libraries "overlook the true structure of the metal complex formed, which may lead to misleading results"; reporting unproductive combinations is crucial for machine learning; a poorly designed library is costly and uninformative | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13439374/fullTextXML (Bennett et al., "An autonomous lab for data-driven homogeneous catalysis", Nat. Commun. 2026, the Flex-Cat platform) | read in full: mostly (introduction, autonomy scope, discussion; methods and results figures skimmed) | authors say reactor setpoints (temperature, pressure, gas mix) are shared across all wells, so independent-well optimisation fails; they used a two-stage Bayesian procedure; 320 initial experiments were needed for a 16-ligand library; findings hold only within the finite library; the move from a 2 mL to a 20 mL reactor "may reflect scale-dependent mixing and gas-liquid transport effects", not studied | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13463118/fullTextXML (Jensen group, "Computational prediction of substrate scope of a homogeneous catalyst", Chem. Sci. 2026) | read in full: mostly (introduction, treatment of N-aryl amides, summary and outlook; methods skimmed) | authors say that predicting substrate scope needs every barrier in the cycle and that transition-state search "tends to be time-consuming" with a "relatively large" failure rate; to their knowledge only one earlier study predicted scope for an appreciable number of substrates (81, apparently with manual transition-state work); their screen of 69 aromatic substrates underestimated barriers by 6 to 8 kcal/mol for two out-of-range substrate classes; low barriers in the productive cycle are not enough because of catalyst deactivation by O-H and N-H groups | new leaves: 2
- S5 | https://arxiv.org/html/2109.05887v2 (Reiher group, autonomous reaction network exploration in homogeneous and heterogeneous catalysis; also used for the planning topic) | read in full: partly (introduction, structure comparison, workflows for conformers and transition states, conclusions) | authors say a general package for autonomous study of any catalytic system "has not been established, yet"; exhaustive density-functional exploration of a network of a million structures is "not feasible"; no universal transition-state algorithm "will most likely ever exist", so the software must detect failure and hand over; mostly cost with a design side in pruning | new leaves: 1
- S6 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12772449/fullTextXML (Dalmau, Garcia-Abellan and Alegre-Requena, ACS Catal. 2026 viewpoint on machine learning in homogeneous catalysis) | read in full: partly (abstract and opening, the closing section on potentials and inverse design) | authors say progress "is still largely guided by intuition and trial-and-error approaches that differ little from those used decades ago", and that curated data sets and benchmarking are underdeveloped; inverse design with filters for cost and synthesisability is a promising direction | new leaves: 1
- S7 | web search summary only (Fey and Lynam, WIREs, "why prediction is still a challenge"; a Green Chemistry review on operando monitoring that found 7 hits for catalyst decomposition in homogeneous catalysis versus 116 in heterogeneous; Martin et al., Nature Catalysis 2022) | read in full: no (search summary) | said to claim: deactivation of molecular catalysts is under-studied and hard to predict | new leaves: 1 (marked as such)

## Value leaves
### V: A computation that predicts, before the catalyst is made, which substrates a new catalyst will convert, including how it will be poisoned, so published scope is complete and no chemist has to guess
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: users deciding whether to adopt a new reaction; catalyst inventors
- state: works at toy scale
- worth: speculative: S4 opens with the point that "the vast majority" of new reactions never reach use partly because scope is small and unmapped
- model: designed
- obstacles: S4: transition-state search is slow and fails often; templates are narrow (errors of 6-8 kcal/mol for substrate classes outside the benchmark); side reactions that kill the catalyst (borylation of O-H and N-H groups) must be found automatically, which they are not; automated transition-state search and side-reaction enumeration are design questions, accuracy is partly method physics
- practice: experiments on dozens of substrates; one automated screen of 69 (S4); one manual computational study of 81 Suzuki substrates
- math: a screening procedure that carries an error bound from its cheap barrier estimates to a three-way answer (works, fails, unknown) with proven coverage
- mark: in source
- source: S4

### V: A transition-state search that either finds all relevant saddle points of a reaction network within a stated bound or reports a certified failure
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: everyone who computes mechanisms and substrate scopes; automated reaction-discovery programmes
- state: stalled
- worth: speculative: transition-state failure is the bottleneck named in S4 and S5
- model: designed
- obstacles: S5 says a universally successful algorithm "will most likely never exist" and designs software to detect failure instead; S4 notes large failure rates; whether a failure can be certified rather than just flagged is a mathematical design question
- practice: chains of algorithms with human hand-over (S5)
- math: completeness-with-certificate results for saddle-point search on a stated energy model (topological or Morse-theoretic bookkeeping), or at least a bound on missed saddle points
- mark: in source
- source: S5

### V: Automatic discovery of the whole catalytic cycle, including resting states and decay branches, from the metal precursor, ligand and reactants alone
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: groups designing catalysts by mechanism
- state: works at toy scale
- worth: speculative: S5 says no general package for "any catalytic system" exists; the nearest runs only on limited systems (hydroformylation by a cobalt hydride, low-index metal surfaces)
- model: designed
- obstacles: S5: exhaustive exploration of a million-structure network needs about 10^9 single calculations; the pruning scheme (reactivity descriptors) lacks a statement of what it can miss; conformers explode with size; the pruning guarantee is a design question, the cost is computation
- practice: expert-defined mechanism, tested by experiment
- math: pruned exploration with a completeness bound at a chosen barrier threshold
- mark: in source
- source: S5

### V: A way to predict the lifetime of a molecular catalyst (how it decomposes, aggregates or is poisoned), not only its activity
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: users of expensive or scarce metal catalysts; developers of cheap-metal catalysts
- state: stalled
- worth: speculative: lifetime sets how much metal is spent per kilogram of product
- model: fitted
- obstacles: S7 (search summary only): deactivation is studied far less than mechanism (7 versus 116 literature hits); S4 shows deactivation by the substrate as a failure mode in one case; no general predictive approach found; the kinetics of side reactions needs the same transition-state machinery as the leaf above, so partly a design question, partly missing experiments
- practice: long-run tests; operando spectroscopy of trace species (S7, not read)
- math: none seen
- mark: in source
- source: S7

### V: Learned energy models for metal catalysts that track which electronic state they describe, so they remain valid near spin crossings
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: designers of iron, cobalt and nickel catalysts to replace precious metals
- state: stalled
- worth: speculative: the cheap metals tend to have near-degenerate spin states, which is where today's models fail
- model: fitted
- obstacles: S1: a model that maps geometry to a single energy cannot represent two competing states; common functionals err by 5-7 kcal/mol on spin-state splitting; training on those functionals copies their bias; high-level reference data are costly; a representation design question plus expensive reference data
- practice: wavefunction single-point checks on density-functional geometries
- math: multi-state potential-surface representations with provable consistency at crossings; a criterion for when to escalate to higher-level methods (S1 mentions "multireference imbalance")
- mark: in source
- source: S1

### V: A computing workflow in which each prediction states its range of validity and escalates by itself from a cheap model to an expensive one, with a recorded trail
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: catalysis modellers who mix machine-learned potentials, semi-empirical methods and density functional theory
- state: works at toy scale
- worth: speculative: S1 argues credibility needs this more than larger models
- model: designed
- obstacles: S1: calibrated uncertainty "on domain-matched distortions", and escalation rules, are not standard; benchmark sets lack explicit charge and spin labels; a design question for software and statistics
- practice: expert judgement of when to trust a cheap method
- math: conformal or decision-focused uncertainty guarantees that bound the chance a skipped expensive calculation would have changed the mechanistic conclusion
- mark: in source
- source: S1

### V: An autonomous catalyst-discovery lab that needs tens, not hundreds, of initial experiments and can introduce ligands not in a fixed library
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: groups with scarce reagents or newly made ligands
- state: works at toy scale
- worth: speculative: S3's platform needed 320 initial experiments for 16 ligands and states findings hold only inside that library
- model: fitted
- obstacles: S3: shared plate setpoints constrain the search; no priors from descriptors were used; scale-up from 2 to 20 mL not fully studied; algorithm design plus experimental cost
- practice: human-chosen library plus Bayesian search; 360 closed-loop experiments for three campaigns in S3
- math: sample-efficiency guarantees for mixed discrete-continuous search with hierarchical constraints
- mark: in source
- source: S3

### V: A measurement scheme that says which catalyst in a mixture actually does the work (in dynamic or in-situ assembled libraries), and what its true structure is
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: groups screening large catalyst libraries cheaply
- state: stalled
- worth: speculative: dynamic assembly could test large catalyst libraries in one flask (S2) if the active member could be named
- model: designed
- obstacles: S2: concentrations of species in a dynamic mixture are unknown and condition sensitive; the true complex formed in in-situ metal-ligand libraries may differ from the assumed one and mislead; the deconvolution tricks used so far are specific to individual cases; an instrument and scheme design question
- practice: deconvolution by replacing a module (Ramstrom) and follow-up synthesis of the winners
- math: identifiability conditions: designs of mixtures and measurements from which each member's activity can be recovered with a guarantee
- mark: in source
- source: S2

### V: Inverse design of ligands: an algorithm that proposes a new ligand for a wanted selectivity and returns only ligands that can be made in a few steps
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: catalyst developers
- state: works at toy scale
- worth: speculative: S6 says catalyst development "differs little from decades ago"
- model: fitted
- obstacles: S6 names filters for cost and synthesisability but I read only the closing summary; depends on reliable prediction of selectivity (see the stereochemistry topic, where such prediction currently fails for new substrates) and on route planning for the ligand itself; mostly data and prediction obstacles
- practice: modular ligand libraries (S2) and manual ligand editing
- math: none seen
- mark: in source
- source: S6

### V: Discovery-scale catalyst results that carry over to a process-scale gas-liquid reactor by a design rule, with the mixing and gas transfer effects accounted for
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: process developers of hydroformylation and hydrogenation
- state: works at toy scale
- worth: speculative: S3 flags that scale-dependent mixing and transport "warrant dedicated study"
- model: fitted
- obstacles: engineering and measurement of gas-liquid transfer at two scales; weak as a mathematical target
- practice: re-optimisation at each scale
- math: scale-invariant similarity rules for gas-liquid catalytic reactors
- mark: in source
- source: S3

### V: Reporting and sharing of unproductive catalyst-substrate combinations so data sets reflect failure as well as success
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- wants: builders of machine-learning models for catalysis
- state: stalled
- worth: speculative: S2 says reporting productive and unproductive module combinations "will be crucial"; S6 says curated data and benchmarks are underdeveloped
- model: fitted
- obstacles: publication habits and coordination, not design; recorded as a weak leaf
- practice: some high-throughput groups publish full grids
- math: none seen
- mark: in source
- source: S2

## Impressions
This topic is dominated by method physics and cost, not by missing designs: the hard parts named are electronic structure of cheap metals, transition-state search, and the cost of exploring networks. Where design questions remain, they are about software with guarantees: certified failure of transition-state search, pruned exploration with a completeness bound, uncertainty-aware escalation, identifiability in mixed libraries. The one result that changed my view: S4 says only one earlier study had predicted substrate scope for many substrates, so "predicted scope" is rarer than I assumed. S1's point that a learned potential cannot be single-valued across competing electronic states is a clean, specific limit. Mathematical results look decisive for certification and identifiability leaves; they would not help the energy-accuracy problem in the cheap-metal regime.

## Not covered
Catalyst design for specific industrial processes (olefin polymerisation, hydrogenation of carbon dioxide, nitrogen fixation); photoredox and electrocatalysis; metal-organic frameworks and single-atom catalysts (heterogeneous); the Fey and Lynam review and the deactivation literature (search summary only); the descriptor-based design literature (Tolman, Sigman) was not read.
