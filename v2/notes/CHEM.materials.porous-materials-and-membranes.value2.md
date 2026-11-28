# CHEM.materials.porous-materials-and-membranes: Porous materials and membranes (value pass)

## Before reading
Porous materials are solids that are mostly empty space arranged in a repeating pattern of channels and cages: zeolites (silicon-oxygen frameworks, the workhorse of oil refining and water softening), metal-organic frameworks and covalent organic frameworks (built from rigid molecular struts), porous carbons. Membranes are thin films that let some molecules or ions through and hold others back; they separate gases, purify water, recover metals, and replace distillation, which is a large share of industrial energy use. What is designed is the pore: its size, shape, connectivity, chemistry and, for a membrane, the film that carries it. The well-known ceiling is the permeability-selectivity trade-off (the "upper bound"): a membrane that passes more of the wanted molecule also passes more of the unwanted ones. Stalled or laboratory-only capabilities I thought of before reading: (1) making on demand any one of the hundreds of thousands of computer-predicted zeolites, which almost none has ever been synthesised; (2) choosing the organic template molecule that makes a given framework form; (3) building a membrane whose pores are all the same size to the angstrom (graphene with atom-sized holes is the famous laboratory case); (4) thin membranes that stay selective even though real films have cracks and grain boundaries; (5) membranes that beat the trade-off by design of the whole pore-size distribution; (6) frameworks that switch pore state at a chosen pressure; (7) long-term ageing of glassy polymer membranes; (8) the plant around the membrane (the cascade) designed together with the material; (9) computer-designed framework membranes that survive fabrication. Held leaves that touch this: V-027 (pore networks designed from a specification), V-578 (a synthesis recipe for any predicted material that works elsewhere and at scale), V-584 (frameworks that stay stable in humid flue gas) and V-028 (which predicted materials can be made). I only add what these do not state.

## Sources
- S1 | https://arxiv.org/html/2601.17253 (Bai and co-authors, University of Massachusetts Amherst, "Assessment of the synthetic feasibility of hypothetical zeolite-like materials based on ZeoNet", January 2026 revision) | read in full: no (read the abstract, the whole introduction and the results, which are short, the summary and the geometric-filter methods; skipped the supporting information) | the authors say "it is nearly impossible at present to realize new zeolite structures through rational synthesis planning"; limited rules of thumb exist and a new structure "requires significant trial-and-error"; only a handful of structures are added to the International Zeolite Association database each year (260 known frameworks) against up to millions of enumerated ones; "it is unclear whether most hypothetical zeolites do not yet exist simply because their synthesis recipes have not been found or because there are intrinsic, hitherto unknown reasons that prevent their synthesis"; hypothetical structures have formation energies and bond geometry like real ones, so energy and geometry filters do not separate them; their neural classifier (3.4 percent false rejections, 0.4 percent false acceptances, 1,207 of 331,172 hypothetical structures judged makeable) "does not predict thermodynamic or kinetic feasibility, but infers synthesizability based on the similarity with existing materials". Largely a design and understanding question | new leaves: 2
- S2 | https://arxiv.org/html/2410.22111 (Wang, Pérez de Alba Ortiz and Dijkstra, Utrecht University, "Inverse Design Method with Enhanced Sampling for Complex Open Crystals: Application to Novel Zeolite Self-Assembly in a Coarse-Grained Model", October 2024) | read in full: no (read the abstract, the whole introduction and the whole conclusion; skipped methods and results sections) | they say "more than four million hypothetical zeolites remain unrealized in experiments"; "a generic, robust inverse design framework capable of optimizing the self-assembly of complex zeolitic frameworks does not currently exist" (theirs is a first, in a simplified model of silica plus a template particle); limits they state: seed size and shape are "somewhat subjective", settings need "fine-tuning after some trial runs", composition was fixed, the optimiser is stochastic and gives different answers from identical starts, and higher fitness did not always mean successful assembly; they reproduced five known frameworks and found one not in the database. A design question, at toy scale and not tied to a real template molecule | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9623591/fullTextXML (Account "Gas Separation Membranes with Atom-Thick Nanopores: The Potential of Nanoporous Single-Layer Graphene", Accounts of Materials Research 2022, open access) | read in full: no (read the abstract, the whole introduction, the opening section on design elements, the scale-up section and the whole perspective; skipped the detailed etching and transport chapters) | the authors list four needs (angstrom-sized pores, a narrow pore-size distribution, a pore density of 10^12 to 10^13 per square centimetre, edge chemistry); "it is currently not possible to incorporate monomodal pores in graphene": the best methods give a log-normal spread and the large-pore tail leaks, giving high permeance and poor selectivity; they call for "decoupled pore nucleation and pore expansion" so density and spread can be set independently, and better grain-growth control for bottom-up growth; scale: millimetre-scale gas-sieving membranes in 2018 and centimetre-scale in 2021; "the key technological barrier is the high cost of catalytic metal foil, complex pore generation techniques, and the complex graphene transfer protocol". A mix: pore-size control is a process-design question, foil cost and transfer are engineering | new leaves: 1
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13707221/fullTextXML (Lin and co-authors, "Beyond Permeability Prediction: Machine Learning for Gas-Separation Membranes from Data Curation to Experimentally Validated Discovery", Membranes 2026, review, open access) | read in full: no (read the highlights, the scope statement, the inverse-design and carbon-molecular-sieve passages, the whole validation-gap section, the process-surrogate paragraph, the outlook and the conclusions; skipped the dataset tables and most of the reference list) | the authors say fabrication history can change permeability "by orders of magnitude" for the same chemistry, defects (pinholes, grain boundaries, interfacial voids, cracks) "can collapse selectivity far below the value predicted for the ideal structure, which explains why computation-validated candidates often underperform", physical ageing and plasticisation shift performance so a single-time test "cannot certify long-term behavior", "a generated framework is ... a computational design hypothesis, not a discovered membrane", and the evidence that machine learning "routinely accelerates fabricated, durable and process-relevant membranes is much thinner" than for screening. Mixed: partly membrane physics and manufacturing, partly design with an unsolved transfer from ideal to real structure | new leaves: 3
- S5 | https://arxiv.org/html/2605.01820v1 (Bhattacharjee, Edery and Ramon, Technion, "Hindered transport of spherical particles in cylindrical pores: The role of structural heterogeneity in rejection-permeability trade-offs", May 2026) | read in full: no (read the abstract, the introduction and the whole conclusions; skipped the model derivation and results) | a theory paper, not a roadmap: it finds that when both particle sizes and pore sizes vary, the rejection-permeability trade-off shifts toward higher permeability at fixed rejection, and says "controlled heterogeneity can serve as a design lever"; limits it states: centreline-only particle paths, no wall hydrodynamics, no fouling, normal size distributions only, no experimental validation. A claim from a simplified model | new leaves: 1
- S6 | none (no search used; the held leaf V-584 rests on a 2019 search summary, which I did not reopen)

## Value leaves
### V: Synthesising any chosen framework from the 330,000 computer-predicted zeolites, by being told which organic template molecule and conditions make it
- topic: CHEM.materials.porous-materials-and-membranes
- wants: refiners and chemical makers (shape-selective catalysts, adsorbents, membranes); zeolite researchers
- state: stalled
- worth: speculative: S1 says screens of hypothetical structures show performance that "drastically exceeds" known zeolites for some separations and catalytic uses; the structures cannot be had
- model: fitted
- obstacles: S1: no rational synthesis planning exists, only rules of thumb, and a handful of new frameworks a year; whether the unmade structures are unmade for lack of a recipe or for an intrinsic reason is "unclear". The people in the field attribute it to missing understanding of template and framework selection, which is a design and theory question, with laboratory trial as the check. This overlaps held leaves V-578 and V-028 but is specific to a case where the targets are enumerated and the template is the missing design variable
- practice: trial-and-error hydrothermal screens with libraries of organic cations; a few new frameworks per year
- math: a theory of which template shapes select which tetrahedral frameworks, such as a classification of framework-template pairs that are the unique minimum of a coarse free-energy model; none seen
- mark: in source
- source: S1, S2

### V: A decision, with a stated reason, of whether a predicted framework can be made at all, not a pattern match to known ones
- topic: CHEM.materials.porous-materials-and-membranes
- wants: zeolite and framework researchers deciding which targets to attempt
- state: works at toy scale
- worth: speculative: the 4 million enumerated structures cost months each to attempt; a trustworthy filter would concentrate effort
- model: fitted
- obstacles: S1: hypothetical structures look as stable as real ones, geometric filters remove up to half, and the best classifier works by similarity to known zeolites, so it will always reject genuinely new topologies; the authors say it is not physics ("comprehensive physics-based understanding of synthesizability" is absent). Held leaf V-028 is the general version; this is the zeolite case with numbers. A design and understanding question
- practice: energy threshold (30 kilojoules per mole of silicon above quartz), geometric filters, neural classifiers (S1)
- math: a computable obstruction (for example a bound on nucleation barrier or a competing-phase argument) separating makeable frameworks from unmakeable ones within a stated model; none seen
- mark: in source
- source: S1

### V: Specifying a porous crystal and getting back the particle interactions that self-assemble it, without a seed crystal and without hand tuning
- topic: CHEM.materials.porous-materials-and-membranes
- wants: designers of programmed self-assembly; zeolite and framework synthesis; the colloid and nanoparticle assembly community
- state: works at toy scale
- worth: speculative: if it worked it would make open crystals a programmed-assembly target as tile sets are
- model: designed
- obstacles: S2: no generic inverse design framework for complex zeolitic frameworks exists; theirs needs a seed crystal and hand-tuned seed settings, is stochastic, fixes composition, and runs in a simplified model; the authors call mapping the template particle to a real molecule "future work". A design and theory question; compute is also heavy
- practice: forward trial of parameter sets; evolution-strategy optimisation with enhanced sampling as in S2
- math: existence and uniqueness of pair and three-body interactions whose lowest free-energy state is a given open crystal, with a proof that no competing polymorph (S2 found clathrate and an unknown framework instead of targets) has lower free energy; none seen for open frameworks
- mark: in source
- source: S2

### V: An atom-thick membrane with every pore the same size, made by a process that is self-limiting in pore growth
- topic: CHEM.materials.porous-materials-and-membranes
- wants: carbon-capture and hydrogen-purification membrane developers; water treatment
- state: works at toy scale
- worth: speculative: S3 states that the thinnest possible selective layer gives very high flux so that far less membrane area is needed; the stated performance claim is theoretical permeance of 10,000 to 100,000 gas permeation units at a pore density of 10^13 per square centimetre
- model: designed
- obstacles: S3: monomodal pores "currently not possible"; etching gives a log-normal spread whose large-pore tail ruins selectivity; they propose decoupling pore nucleation from pore expansion and controlling grain growth for bottom-up films. Process design (a self-limiting growth rule) is the missing idea; foil cost and transfer onto supports are engineering and cost
- practice: ozone etching in millisecond bursts, oxygen plasma, ion bombardment, then polymer or carbon reinforcement for centimetre-scale films (S3); polymer membranes for large-scale use
- math: a pore nucleation-and-growth process with quantised stable pore sizes (magic-number vacancy clusters) whose size variance is bounded by construction; analysis of when multiplicative growth gives a log-normal and what rule prevents it; none seen
- mark: in source
- source: S3

### V: A membrane whose whole pore-size distribution is designed to hit a target rejection and permeability, beating the standard trade-off
- topic: CHEM.materials.porous-materials-and-membranes
- wants: water, biopharmaceutical and food-processing membrane makers; gas separation
- state: works at toy scale
- worth: speculative: S5 reports up to 70 to 80 percent of fixed-rejection cases giving higher permeability when pore and particle sizes both vary, in a model; no experiment
- model: designed
- obstacles: S5: the result rests on a simplified model with particles on the pore axis, no wall hydrodynamics and normal distributions, and has never been tested; whether real membrane processes can realise a chosen distribution is a manufacturing question. Which distribution is optimal for a given feed is a design and mathematics question that I did not find answered
- practice: narrowing pore distributions (track-etched, block-copolymer membranes) is the usual direction, the opposite of S5's suggestion; process modelling by hindered-transport equations
- math: the optimal pore-size distribution for a given feed-size distribution under hindered transport, a variational problem with a solution and perhaps a proof that uniform pores are not optimal; none seen in print
- mark: in source
- source: S5

### V: A thin selective layer whose selectivity is guaranteed even with a stated density of pinholes, cracks and grain-boundary leaks
- topic: CHEM.materials.porous-materials-and-membranes
- wants: makers of thin-film composite, framework and graphene membranes
- state: stalled
- worth: speculative: S4 and S3 both say defects, not the ideal pore, set real performance and are why computed candidates underperform
- model: designed
- obstacles: S4: defects "can collapse selectivity far below the value predicted for the ideal structure"; S3: graphene films crack and tear on transfer and needed a reinforcing carbon layer. The film's architecture (a sealing layer, a bilayer, defect-tolerant stacking) is a design question; defect formation itself is process physics
- practice: defect-sealing coatings, reinforcement layers, trial-and-error fabrication with permeation tests
- math: a bound on the selectivity of a layered membrane as a function of defect area fraction and sealing-layer properties, with a design (series-parallel layering or a sealing architecture) that meets a selectivity target for all defect placements up to a stated density; none seen
- mark: in source
- source: S4, S3

### V: Inverse design of a framework membrane that includes synthesisability, activation stability, flexibility and film growth as constraints
- topic: CHEM.materials.porous-materials-and-membranes
- wants: membrane developers using computer screening
- state: works at toy scale
- worth: speculative: weak leaf, since the stated obstacles are data and experiment
- model: fitted
- obstacles: S4: the inverse problem "is under-constrained when synthesizability, activation stability, framework flexibility, defect formation and polycrystalline membrane growth are excluded"; the review's remedy is standard data schemas, uncertainty and prospective tests: data, experiments and coordination, not a missing idea
- practice: genetic-algorithm design over 10,000 starting frameworks for ethylene and ethane separation (S4 table), with synthesisability and membrane growth unresolved
- math: none seen
- mark: in source
- source: S4

### V: A framework that switches pore state at a chosen pressure, designed so that storage and release need no heating or cooling
- topic: CHEM.materials.porous-materials-and-membranes
- wants: designers of gas storage (natural gas, hydrogen), carbon-dioxide capture cycles
- state: works at toy scale
- worth: speculative: a step-shaped adsorption isotherm at a chosen pressure would give more usable capacity with less heat to manage
- model: designed
- obstacles: not read in a source here beyond S4's remark that framework flexibility changes diffusion barriers. From memory: flexible frameworks showing gate-opening at a pressure were found by chance and their transition pressure has been hard to set. Predicting and tuning the free-energy balance between the closed and open states is a design question; materials stability across many cycles is experiment
- practice: discovery by chance and screening of linker substitutions
- math: a design rule for the transition pressure of a flexible framework in terms of linker and node properties, stated as a bound on the free-energy gap between pore states; none seen
- mark: own
- source: S4, prior

### V: Prediction of years of ageing in glassy polymer membranes from short tests
- topic: CHEM.materials.porous-materials-and-membranes
- wants: makers of high-free-volume polymer membranes for gas separation
- state: stalled
- worth: speculative: high-permeability polymers lose permeability within months as the glass relaxes
- model: fitted
- obstacles: S4: ageing, plasticisation and swelling shift permeability and "a validation performed at a single point in time cannot certify long-term behavior". The main obstacle is slow glassy physics and the cost of long tests; whether relaxation can be extrapolated with a proof is a small design question
- practice: tests extended over months; thin-film accelerated ageing
- math: rigorous extrapolation of free-volume relaxation to long times for a stated polymer model; none seen
- mark: in source
- source: S4

### V: Choosing membrane properties by optimising the whole separation plant (cascade) together with the material, with a proof the design is optimal
- topic: CHEM.materials.porous-materials-and-membranes
- wants: process designers for hydrogen, carbon dioxide and olefin/paraffin separation; membrane developers who need a target
- state: works at cost
- worth: speculative: S4 notes that beyond a certain permeability support resistance dominates and extra selectivity may save little energy, so material targets depend on the plant; weak since process optimisation is partly routine
- model: designed
- obstacles: S4 says current work "should propagate calibrated uncertainty through the process model". Global optimisation over plant layouts with certificates is a design question; mostly routine engineering and uncertainty bookkeeping
- practice: process simulators with fixed membrane performance; cascade theory from isotope separation
- math: certified global optimum of a membrane cascade over layouts and membrane properties
- mark: own
- source: S4

## Impressions
The strongest finds are in zeolites, where the field's own authors write that rational synthesis planning is "nearly impossible" and that nobody knows whether the 4 million predicted frameworks are unmade for lack of a recipe or for a reason. That is an idea gap about how a template molecule selects a framework, in a system (tetrahedral frameworks with a template) that has a clean mathematical description, and it matches the owner's taste for programmed self-assembly. S2 shows the first inverse-design workflow, at toy scale, with admitted hand tuning. In membranes the unusual lead is the claim that deliberate pore-size spread could shift the trade-off, which comes from a single simplified-model paper and should be treated as a hypothesis. The atom-thick membrane leaf is a process-design problem (stop pore growth at a quantised size) rather than a proof about something that works. Against that, the defect, ageing and ML-validation leaves are limited by manufacturing, slow physics and data. I found no source that blames the design for the stall of metal-organic frameworks in industry; the humidity and scale leaves already held cover that.

## Not covered
Covalent organic framework crystallinity and single-crystal growth, ion-selective membranes (lithium and magnesium, desalination), porous liquids, hydrogen storage frameworks beyond the one leaf, carbon molecular sieve membranes beyond S4's mention, mixed-matrix membranes, and the metal-organic framework glass membranes of 2025-2026 (seen in listings, not read). No page here was read in full.
