# CHEM.physical: Physical and theoretical chemistry (value pass)

## Before reading
Physical chemistry builds the predictive layer under chemicals, batteries, catalysts, drugs and materials: computer programs that take a molecule or surface and return energies, rates, spectra, phase behaviour and light-driven outcomes. Its money lies in what industry still finds by trial and error: catalyst and electrolyte discovery (batteries, fuel cells, hydrogen, fertiliser), drug solid-form (polymorph) screening, process chemistry mechanisms, photostable dyes, photovoltaics and photo-therapies. Already held: energies accurate to one kilocalorie per mole for transition-metal chemistry. Stalled or laboratory-only capabilities I can think of, by topic. Kinetics: a program that, given reactants and conditions, finds the whole reaction network (every intermediate and competing path) without a chemist steering, including on catalyst surfaces and in solvent. Thermodynamics: reliable prediction of every crystal form of a drug, and of finite-temperature phase diagrams, from the molecule alone. Spectroscopy: spectra of large flexible molecules in solution that match experiment without fitting. Electrochemistry: simulation of an electrode held at a chosen voltage and acidity, with ions and solvent moving, long enough to get rates; electrolytes designed by computer. Machine-learned potentials (fast stand-ins for quantum calculations): one potential that is trustworthy across the periodic table, including charges, long-range forces and reactions, with a warning when it is out of its depth. Photochemistry: quantum dynamics through crossings of electronic states in large molecules and in environments, with controlled error. Cross-cutting: approximate density functionals with no single form that handles bond breaking, charge transfer and strong correlation together.

## Sources
- S1 | https://arxiv.org/html/2411.05925v2 (Todorova, Wippermann, Neugebauer, first-principles electrochemical interfaces) | read in full: yes | No standard way to hold electrode potential or acidity constant in simulation (open system exchanging charge and ions); finite surface conductivity ignored by periodic boundaries ("open conceptual challenge"); explicit-water runs limited to a few dozen picoseconds; semilocal functionals badly underestimate the band gap of water; machine-learned potentials must include long-range Coulomb forces. Mostly design/method questions, partly cost. | new leaves: 2
- S2 | https://ar5iv.labs.arxiv.org/html/1906.10223 (exploration of chemical reaction networks, Grimme/Reiher-group overview) | read in full: yes | Approximate methods have "surprisingly large errors for specific structures" with no uncertainty quantification; completeness of a network "cannot be rigorously proven"; most demonstrations proof-of-principle; no network of about 1,000 compounds and 10,000 reactions reported; no single software framework; explicit solvent and protein environments largely avoided. Design/method questions. | new leaves: 3
- S3 | https://arxiv.org/html/2512.10989v1 (Sanocki, Zavadlav, long-range machine-learned potentials) | read in full: yes | No dataset covers more than "a minute fraction of possible chemistries"; strictly local cutoffs overestimate short-range forces to compensate; deeper message passing gives diminishing returns and feature collapse; charge-inference schemes are "not yet robust enough" for complex systems; charge partitioning gives significantly different answers. Design/method. | new leaves: 2
- S4 | https://arxiv.org/html/2507.16218 (automated crystal structure prediction protocol with neural network potentials) | read in full: yes | Only single-molecule asymmetric units (no salts, hydrates, co-crystals); generating candidates becomes dominant cost; "failing to generate even one experimentally accessible form is a disqualifying failure"; ranks thermodynamics but not temperature, pressure, humidity or kinetics. Mixed design and physics. | new leaves: 2
- S5 | search summaries only (Beran 2023 Chem. Sci. crystal structure prediction review; Hoja et al. polymorph energetics; Ismail et al. 2022 graph-driven reaction discovery; Matsika 2021 conical intersections; MCTDH literature) | read in full: no | Polymorph gaps are 1-2 kJ/mol; search space of 230 space groups; multi-configuration time-dependent Hartree cost grows exponentially, layered variants lack established layer-selection schemes. | new leaves: 3
- Page fetches of the Beran review, the Chemical Society Reviews conical-intersection review, the foundation-model open-questions paper and PMC reaction-discovery review failed (blocked or unreadable PDF).

## Value leaves
### V: A program that maps the complete reaction network of a new chemical process (all intermediates, side products, catalyst states) automatically and with stated confidence, with no chemist steering
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: process chemists, pharmaceutical route developers, catalyst companies, atmospheric and combustion modellers
- state: works at toy scale
- worth: speculative: process development and mechanism studies cost tens of billions of dollars a year across pharma and chemicals; cutting months of trial and error per route would be a large fraction of that.
- model: designed
- obstacles: no guarantee that exploration is complete (design question, S2); no uncertainty quantification on cheap methods with large errors on particular structures (design, S2); fragmented software and no benchmark networks (design, S2); solvent and catalyst-surface rearrangement poorly handled (mixed, S2/S5).
- practice: experts steer exploration by hand and confirm key steps by experiment.
- math: a search procedure over networks with a proved coverage or stopping guarantee, plus error bars that propagate from the energy model to rates.
- mark: in source
- source: S2

### V: A single machine-learned stand-in for quantum calculations that is trustworthy across the periodic table, including charged, long-range and reactive systems, and that reports when it is out of its depth
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: materials and battery developers, drug discovery, simulation software vendors
- state: works at toy scale
- worth: speculative: it would replace per-project retraining and quantum reference runs, which dominate the cost of atomistic simulation campaigns.
- model: fitted
- obstacles: finite cutoffs miss long-range forces and models compensate wrongly (design, S3); charge assignment is ambiguous and not robust (design, S3); no dataset covers chemical space, no reliable out-of-range warning (design, S3).
- practice: retrain for each system; active learning with expert checking.
- math: architectures with built-in long-range electrostatics and conservation laws, with provable error bounds as a function of distance from training data.
- mark: in source
- source: S3

### V: Electrode simulation at a chosen voltage and acidity, with moving ions and solvent, long enough to give reaction rates
- topic: CHEM.physical.electrochemistry
- wants: fuel cell, electrolyser, battery and corrosion industries
- state: stalled
- worth: speculative: electrocatalyst and electrolyte improvements in hydrogen and batteries are worth hundreds of billions over decades; rate predictions would replace much trial and error.
- model: fitted
- obstacles: authors (Todorova et al., S1) cite lack of a standard potential-control method for an open system (design), pH control hard in molecular dynamics (design), lateral charge dynamics ignored by periodic boundaries (design), cost of a few dozen picoseconds (physics/cost), water band gap error (method).
- practice: constant-charge calculations plus experimental screening.
- math: a thermostat-like constant-potential and constant-pH dynamics with a proved correct ensemble, i.e. sampling the right open-system distribution.
- mark: in source
- source: S1

### V: Electrolytes designed by computer to meet conductivity, stability and viscosity targets, with ion-pairing and collective properties predicted before any synthesis
- topic: CHEM.physical.electrochemistry
- wants: battery makers
- state: stalled
- worth: speculative: electrolyte limits cap energy density and fast charging; improvement would be worth billions per year in cell value.
- model: fitted
- obstacles: sources report first-principles electrolyte prediction "remains unsolved" and discovery relies on intuition and trial and error; sampling needs long trajectories; reference experimental data unreliable (search summary, not read in full; sampling a design question, data a measurement problem).
- practice: high-throughput experiments, empirical models.
- math: error-controlled coarse-graining from quantum interactions to ion statistics.
- mark: own
- source: S5

### V: A reliable list of every crystal form a drug molecule can adopt, from the molecule alone, including salts, hydrates and temperature effects
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: pharmaceutical firms (late-appearing polymorphs have forced product recalls and reformulations), agrochemical and pigment makers
- state: works at cost
- worth: speculative: single late polymorph events cost hundreds of millions of dollars; routine screening saves much experimental screening.
- model: fitted
- obstacles: single-molecule limit and missing salts and hydrates (design, S4); candidate generation cost (design, S4); finite-temperature free energies and kinetics (physics plus method, S4/S5); gaps of 1-2 kJ/mol demand accurate energies (method).
- practice: months of experimental screening plus computed landscapes in blind tests.
- math: search guarantees that all low-energy structures are enumerated up to symmetry; error bounds for free-energy differences.
- mark: in source
- source: S4

### V: Finite-temperature phase diagrams of new alloys, salts and molecular mixtures computed directly from the chemistry
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: alloy, battery and cement designers; chemical engineers
- state: works at toy scale
- worth: speculative: databases of phase diagrams are built by decades of experiment; computed ones would shorten alloy and process design.
- model: fitted
- obstacles: free energies need long sampling and accurate energies (method/cost); vibrational and configurational entropy treated approximately.
- practice: CALPHAD fitting to experimental data.
- math: free-energy estimators with proven variance and bias bounds.
- mark: own
- source: prior

### V: Simulation of light-driven reactions in large molecules and in solution through electronic-state crossings, with controlled error
- topic: CHEM.physical.photochemistry
- wants: designers of photostable dyes, solar materials, photoswitches, photodynamic therapy
- state: works at toy scale
- worth: speculative: sunscreens, displays, photovoltaics and photopharmacology are multi-billion markets in which stability is found by exposure testing.
- model: fitted
- obstacles: exact quantum wavepacket methods grow exponentially with the number of motions (design/maths, S5); trajectory-hopping methods are uncontrolled approximations near crossings (design, S5); excited-state energies near crossings are hard (method). Search summary only.
- practice: expert-chosen small models; trial exposure tests.
- math: tensor-network or layered propagation with a proven error bound controlled by a tolerance, for realistic vibrational couplings.
- mark: in source
- source: S5

### V: One approximate energy formula (density functional) that handles bond breaking, charge transfer and strongly correlated metal centres together, with error known before use
- topic: QMS-01
- wants: everyone running electronic-structure calculations
- state: stalled
- worth: speculative: most computed chemistry in industry uses density functional theory; known systematic failures force expensive wavefunction checks.
- model: designed
- obstacles: delocalization and static-correlation errors; single-determinant starting points; remedies each fix one problem (search results, not read in full; design question).
- practice: choose among hundreds of functionals by benchmark and chemist judgment.
- math: functional forms satisfying exact conditions (fractional charge and spin) with a proved error class.
- mark: in source
- source: S5

### V: Spectra of large flexible molecules in solution that match experiment without fitting
- topic: CHEM.physical.computational-spectroscopy
- wants: analytical chemistry, structure identification in drug and natural product work
- state: works at toy scale
- worth: speculative: structure assignment by nuclear magnetic resonance and infrared still depends on expert interpretation.
- model: fitted
- obstacles: conformer sampling and solvent averaging; energy accuracy (method). Not found in a source.
- practice: expert comparison of computed and measured spectra; conformer searches.
- math: sampling with guaranteed coverage of low-energy conformers plus propagated error.
- mark: own
- source: prior

### V: A computer-found catalyst for a new reaction that works when synthesised, designed from the mechanism rather than by experimental screening
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- wants: chemicals, fertiliser, fuels, pharma
- state: stalled
- worth: speculative: catalysts underpin a large share of chemical manufacturing value; screening campaigns cost years.
- model: fitted
- obstacles: search summaries say design is data-hungry and expensive, metrics drift from realistic structures, operating conditions add dimensions, and trial and error still dominates (authors of a catalysis review; not read in full); accuracy-efficiency trade-off and length and time scale limits (method/physics).
- practice: experimental screening guided by simple descriptors.
- math: certified error propagation from energy errors to predicted rate and selectivity ranking.
- mark: in source
- source: S5

## Impressions
Across the four pages read, authors blame method and software design more than physics: no controlled-potential ensemble, no completeness guarantee on reaction networks, no long-range structure in machine-learned potentials, no coverage guarantee in crystal search. Mathematics looks decisive where a guarantee is the missing piece: constant-potential sampling (correct ensemble), network coverage with error propagation, and error-controlled quantum dynamics. It would not help where the limit is cost of reference quantum data or missing experiments (kinetics of crystallisation, unreliable electrolyte data). Many leaves here have `model: fitted` since the quantum energy model is itself approximate, so they are weaker than designed-system leaves. What the field has given up on: one universal density functional. What only works with expert tuning: reaction network exploration, choosing functionals, conformer and catalyst choice.

## Not covered
Spectroscopy and photochemistry received no full-page read (the Chemical Society Reviews page was blocked); quantum computing for chemistry (held elsewhere); molecular dynamics force fields for biomolecules; atmospheric and combustion kinetics in detail; polymer physical chemistry.
