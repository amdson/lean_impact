# CHEM.physical.thermodynamics-and-phase-equilibria: Thermodynamics and phase equilibria (value pass)

## Before reading
Thermodynamics and phase equilibria say what is stable under given temperature, pressure and composition: which phase (solid, liquid, gas, which crystal form), how much of a solute dissolves, how a mixture splits, and how a separation can be built from that. What the field builds and runs: equation-of-state and activity-coefficient models (UNIFAC, COSMO-RS and their relatives, which predict how far a liquid mixture departs from ideal), assessed thermodynamic databases for alloys (the CALPHAD method, assembled by experts), separation process simulators, and crystallisation processes. Already held for this unit (V-199, V-200): a complete list of crystal forms of a drug molecule from the molecule alone, and finite-temperature phase diagrams of new materials computed from chemistry. This pass looks for other designed things: (a) property predictors for mixtures that cover any molecule and report their own error; (b) rate prediction for nucleation (the birth of a new phase), which decides which crystal form appears; (c) experimental mapping of phase diagrams with a stopping statement; (d) routes that trap a chosen metastable phase; (e) separation processes designed to hold up when the thermodynamic model is wrong; (f) expert-made alloy databases made automatic. Stalled or lab-only items I could think of before searching: UNIFAC group tables with missing groups; solubility prediction (a long-standing open problem); classical nucleation theory (90 years old) still used because simulations cannot reach experimental time scales; polymorph control by process; hydrate inhibitors; automated CALPHAD; electrolyte activity at high concentration. Where the money or welfare lies: separation and purification is a large share of the cost of making medicines and chemicals, and a trapped metastable phase can carry a wanted property. I am not ranking by market size.

## Sources
- S1 | https://arxiv.org/pdf/2001.10675 (Jirasek et al., "Machine Learning in Thermodynamics: Prediction of Activity Coefficients by Matrix Completion", J. Phys. Chem. Lett. 2020) | read in full: no (read abstract, introduction and the results discussion plus outlook; skipped methods and supplement) | The authors say predicting binary mixture properties from first principles "is not possible yet, except for simple cases"; UNIFAC has taken three generations of specialists since 1975 and gives values for fewer than two thirds of the studied solute-solvent pairs for want of group parameters; their data-only matrix completion filled all gaps and beat it at room temperature for infinite-dilution values; they plan to add physical descriptors. The obstacle is model coverage and data, not a design proof. | new leaves: 2
- S2 | https://arxiv.org/pdf/2606.07656 (Ramani et al., "SC3: The Multi-Solvent Solubility Challenge and Benchmark", June 2026) | read in full: no (read abstract, introduction, conclusion and limitations; skipped the data-curation details and the model-by-model tables) | The authors say multi-solvent solubility models reported near the noise ceiling are not reliable enough to deploy; they recalibrate the measurement noise floor to 0.106 log units (about six times lower than the 0.6 to 0.8 figure usually cited); the best of 31 models sits about five times above it and more data does not close the gap, so they call it a "representation-limited plateau"; they do not say what representation would. This overturned my belief that solubility prediction was at its noise limit. One group's claim, not independently checked. | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4919765/fullTextXML (Sosso et al., "Crystal Nucleation in Liquids: Open Questions and Future Challenges in Molecular Dynamics Simulations", Chem. Rev. 2016) | read in full: no (read the introduction and the whole Future Perspectives section; the body on individual systems was skipped) | The authors say nucleation is a rare event beyond reach of ordinary simulation, ab initio calculation is not feasible for decades, classical force fields "fall apart" for realistic systems and interfaces, free-energy methods give no kinetics and depend on the chosen order parameter, path sampling is more complete but costly with no general implementation, and heterogeneous nucleation (on surfaces, with impurities and defects) is hardest. "Enhanced sampling methods specific to crystal nucleation" are named a crucial challenge. Method and computing questions, plus missing interatomic models. | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7032238/fullTextXML (Moodley, Rarey and Ramjugernath, "Model evaluation for the prediction of solubility of active pharmaceutical ingredients to guide solid-liquid separator design", Asian J. Pharm. Sci. 2018) | read in full: no (read abstract, introduction and conclusion; skipped the parameter tables) | The authors say over 30 percent of the effort of industrial property modellers is solvent selection; predictive models (UNIFAC, modified UNIFAC, COSMO-RS, COSMO-SAC, NRTL-SAC) work for simple molecules; the best model depends on the solvent and the solute, heat-capacity assumptions are solvent dependent, models tend to underestimate triterpene solubility, and "experimental results will be required if quantitative data is desired". Model gap and data. | new leaves: 1
- S5 | https://arxiv.org/pdf/2101.07385 (Ament et al., "Autonomous synthesis of metastable materials", 2021) | read in full: no (read abstract, introduction and discussion; skipped the methods) | The authors say processing conditions for metastable materials are "unpredictable", the explored space is "vanishingly small", most closed loops still rely on human intervention, and off-the-shelf active learning is often beaten by random search with twice the samples. Their loop mapped the phase boundaries of one oxide system (bismuth oxide) more than 100 times faster than random or exhaustive search and found conditions that trap a useful high-temperature phase at room temperature. Search design and experiment. | new leaves: 2
- S6 | WebSearch summary only (solvent selection and activity-coefficient limits): results included the RSC Digital Discovery 2025 COSMO-SAC benchmark and a patent text on UNIFAC missing groups | read in full: no (search summary) | The summary says UNIFAC is "rather inadequate due to missing functional groups or collapse of the group additivity rule with large, complex molecules", and that predictive models lack parameters for want of data. | new leaves: 0

## Value leaves
### V: A predictor of how far any liquid mixture departs from ideal behaviour that covers every molecule, never breaks the thermodynamic consistency rules, and reports an error bar for each prediction
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: designers of separation processes and formulations
- state: works at cost
- worth: speculative: process design starts from these numbers, and where they are missing today experiments are run or models are guessed
- model: fitted
- obstacles: S1 and S6 say the group-contribution method misses many pairs and large molecules, and that first-principles prediction is not yet possible; the data-only matrix completion of S1 covers all gaps but imposes no thermodynamic consistency (the Gibbs-Duhem relation linking the two components), has no stated error bar and was tested only at room temperature. A design question (build the consistency in and calibrate the error), data being already plentiful for a few thousand pairs.
- practice: model choice made by experts system by system (S4); experiments if numbers matter
- math: model classes that satisfy the Gibbs-Duhem and limiting-case conditions by construction, with a coverage guarantee for the uncertainty; none seen in S1
- mark: in source
- source: S1

### V: Solubility of a new compound in any solvent or solvent mixture predicted to within the repeat-measurement scatter
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: crystallisation and formulation chemists
- state: stalled
- worth: speculative: solvent choice for making and purifying new molecules is currently found by trial; a trustworthy predictor would remove most trials
- model: fitted
- obstacles: S2 says the best of 31 models stays about five times above the recalibrated noise floor and that more data does not close it, so the representation of molecules and solvents is the limit; the authors say whether a geometric encoding or solvation-energy supervision fixes it "remains open". S4 also notes that models underestimate solubility for large rigid molecules and that heat-capacity assumptions change the answer. Method question (representation), not data volume.
- practice: gradient-boosted trees on molecular descriptors; model choice per solute; experiments for quantitative needs
- math: none seen
- mark: in source
- source: S2

### V: Crystal nucleation rates, with error bars, for molecular liquids and solutions, from simulation, to be compared directly with experiment
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: crystallisation scientists; ice, hydrate and pharmaceutical crystal researchers
- state: works at toy scale
- worth: speculative: nucleation sets which crystal form appears and whether ice or hydrate blocks a pipeline; today theory from 1926 is used because no better is quantitative
- model: fitted
- obstacles: S3 says brute-force simulation reaches only idealised systems, enhanced sampling needs a chosen order parameter and gives no kinetics, path sampling is costly with no general implementation, and the interatomic models are not accurate enough for realistic liquids; the authors name "efficient enhanced sampling methods specific to crystal nucleation" a crucial challenge. A mix of algorithm design (sampling with a convergence guarantee) and model accuracy (physics).
- practice: classical nucleation theory fitted to one experiment; small-system simulations of 100 to 10,000 particles
- math: rare-event sampling estimators with a certified error and no dependence on a hand-picked order parameter; committor-based estimates exist, a general certificate does not
- mark: in source
- source: S3

### V: A crystallisation recipe (solvent mixture, cooling schedule, seed) that returns a chosen crystal form of a new molecule, derived from the molecule and a model, without a polymorph screen
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: process chemists making crystalline products
- state: stalled
- worth: speculative: an unwanted crystal form appearing late in development is a known source of delay; a recipe from a model would avoid it. This extends the held list of crystal forms (V-199) from which forms exist to how to get one.
- model: fitted
- obstacles: S3 says which form nucleates depends on early-stage clusters, solvent and defects that current simulation cannot treat; solvent effects on urea nucleation are given as an example of progress at small scale. Design question (a kinetic model for form selection) plus the model accuracy problem above.
- practice: screens of many solvents and conditions; seeding with the wanted form once found
- math: a competition model between nucleation of two forms under a cooling program with a proof of which form wins as a function of the program; classical for idealised cases
- mark: own
- source: S3

### V: A heat-treatment or deposition path that traps a chosen metastable phase, found from a model of the free-energy landscape and the speed of change in a handful of experiments
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: materials chemists who need a phase that is not the stable one (here an electrolyte phase of a fast ion conductor)
- state: works at toy scale
- worth: speculative: many useful phases are metastable; a path rule would turn discovery by luck into design
- model: fitted
- obstacles: S5 says processing conditions for metastable materials are unpredictable; their robotic loop found the conditions for one oxide system, using nested active learning with physics-informed regression, but they also note that standard active-learning models are often beaten by random search with twice the samples. No transfer to other systems is shown in the paper. A design question (a model of kinetics along a path) and experiments.
- practice: time-temperature-transformation diagrams measured per system
- math: optimal control of a time-temperature path under a nucleation and growth model so that a given phase is reached and others are avoided; none seen in S5
- mark: in source
- source: S5

### V: An experimental phase-diagram map that stops with a stated chance that no phase region larger than a given size was missed
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: groups that map phase behaviour by experiment (alloys, salts, soft matter) and automated laboratories
- state: works at toy scale
- worth: speculative: gives an end to the open-ended mapping that dominates materials and formulation work; distinct from held V-200 which computes diagrams
- model: fitted
- obstacles: S5 shows a loop that maps one system faster than exhaustive search but offers no completeness statement; boundaries may hide narrow regions. A design question (a stopping rule for level-set exploration with noisy boundaries).
- practice: grids of experiments chosen by experts; active learning in S5 for one system
- math: active learning of region boundaries with a probability of missing any region above a size; known in parts for smooth cases, not for first-order jumps
- mark: own
- source: S5

### V: Separation processes designed so that they meet specification for every value of the thermodynamic model parameters consistent with the stated prediction errors
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: process designers working with new molecules, where little data exist
- state: works at toy scale
- worth: speculative: early designs of solid-liquid and liquid-liquid separations are made from predictions that S4 says need experiments for quantitative use; a design robust to the error would reduce rework
- model: fitted
- obstacles: this is my own idea. S2 shows calibrated per-point uncertainty can be made; S4 shows predicted values vary between models for the same system. The missing piece is process design that takes that uncertainty in, rather than a point value. Design question; little experiment.
- practice: design at the predicted values, then test, then change the process
- math: robust or chance-constrained optimisation of separation sequences over an uncertainty set; known for linear problems, not for phase-equilibrium constraints
- mark: own
- source: S2

### V: Assessed alloy thermodynamic databases built automatically from sparse measurements, with uncertainty and consistency guaranteed, in place of expert hand fitting
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: alloy developers, who need phase diagrams for new compositions
- state: works at cost
- worth: speculative: assessment of each new system by a specialist is slow; automation would extend coverage
- model: fitted
- obstacles: from memory (no page read here): the CALPHAD method fits Gibbs energy models to data and relies on specialist judgement to choose terms and weights. Design question (an automated procedure with a rule for model terms); small experimental load. Not checked against a source.
- practice: assessments by specialists, a few systems at a time
- math: model-selection with uncertainty for Gibbs energy expansions under convexity and stability constraints
- mark: own
- source: prior

### V: Activity of salts in concentrated solutions (battery and brine range) predicted from a theory that works beyond the dilute limit
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: designers of electrolytes and brines
- state: stalled
- worth: speculative: concentrated electrolytes are used in modern batteries and in salt separations and have no predictive theory
- model: fitted
- obstacles: from memory: the classical Debye-Huckel picture holds at low concentration; beyond it fitted models are used. This is mostly a physics and model gap, not a design question, so weak for this search. Not checked in a source.
- practice: fitted models (Pitzer type) for each salt
- math: none seen
- mark: own
- source: prior

### V: Anti-nucleation additives designed for ice or gas hydrate (pipeline plugging), found from a model of the interface rather than by screening
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- wants: pipeline operators; cryopreservation and food-freezing groups
- state: works at toy scale
- worth: speculative: S3 notes hydrate formation endangers extraction and ice affects cells; additives are found by trial
- model: fitted
- obstacles: S3 says heterogeneous nucleation at realistic interfaces is the hardest case for simulation and models of the interface need extremely transferable force fields. Mostly physics and computing; weak.
- practice: screens of inhibitors in laboratory loops
- math: none seen
- mark: in source
- source: S3

## Impressions
For this topic the field's own diagnosis is mostly about missing models and missing data, not about missing design ideas. Where a design idea could carry the load: a stopping rule for phase mapping, process design that tolerates thermodynamic model error, and nucleation-rate estimators with certified error; each has a precise mathematical object. The solubility benchmark overturned my belief that models were at the noise ceiling, though it is one group and the claim is about a recalibrated floor. The metastable-phase work shows that a closed loop can find a path for one system but says nothing about a rule that transfers. Mathematics would clearly not help with the missing interaction models for realistic liquids, or with concentrated-electrolyte physics.

## Not covered
Azeotrope-breaking separation design; equation-of-state work for polymers; protein and polymer phase diagrams (condensates); gas-hydrate engineering beyond the nucleation review; the "fully automated discovery of phase diagrams with agentic language models" arXiv paper (2611.26749, seen in a listing, not read); the COSMO-SAC liquid-liquid equilibrium paper (RSC, not reachable); heat and work bounds in stochastic thermodynamics.
