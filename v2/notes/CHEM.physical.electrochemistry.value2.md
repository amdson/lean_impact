# CHEM.physical.electrochemistry: Electrochemistry (value pass)

## Before reading
Electrochemistry studies reactions driven or measured by an electric potential at an electrode: batteries, electrolysers, electrosynthesis of organic molecules, sensors, corrosion, and electrical separations of ions. What it builds and runs: cells (electrodes, electrolyte, membrane), control waveforms (constant current, constant potential, pulses, alternating polarity), measurement schemes (voltammetry, impedance spectroscopy), and models of the interface between metal and solution (the electrical double layer). Already held for this unit (V-197, V-198): electrode simulation at fixed voltage and acidity with moving ions, and electrolytes designed by computer. This pass looks at other designed things: (a) programmed waveforms that steer which product forms; (b) measurement schemes whose output pins down one model; (c) electrodes that pick one ion or molecule out of a mixture; (d) molecules for flow batteries that cannot decompose; (e) paired reactions run at both electrodes; (f) cell designs whose lab results scale. Stalled or lab-only items I could think of before searching: alternating-polarity electrosynthesis (works, selectivity found by trial); impedance spectroscopy (fitting equivalent circuits that many data sets fit equally well); electrocoagulation and electro-flotation (tried since the 1800s, never mainstream); organic flow batteries (molecules that decompose over months); membranes made for flow batteries (not sold); electrophotocatalysis (needs a catalyst that works at both stages); electrochemical ammonia from nitrogen (reports of false positives). Where the money or welfare lies: cleaner synthesis of molecules, clean water and metal recovery, long-duration storage. I am not ranking by size of market.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8006177/fullTextXML (Zhu, Ackermann et al., "Organic Electrochemistry: Molecular Syntheses with Potential", ACS Central Science 2021, outlook article) | read in full: no (read the introduction and the closing outlook with the paragraphs on paired electrolysis, electrophotocatalysis, CO2 as building block and mechanism; the middle sections on individual reactions were not read) | The authors say a well-designed electrophotocatalyst "with inherent scalability remains a considerable hurdle", that paired electrolysis is the industrial gold standard because both electrodes make useful product, and that growth depends on mechanistic insight into short-lived intermediates. Mostly design of catalysts and conditions, plus mechanism measurement. | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9413246/fullTextXML (Chem. Rev. 2022, "Electrochemical Methods for Water Purification, Ion Separations, and Energy Conversion", review of about 8,600 lines) | read in full: no (read introduction 1.1, the "Challenges and Limitations" passage on electrocoagulation and electrokinetic separations, and the whole Conclusions and Outlook section 7.1 on materials design for multicomponent separations; the rest of the review, mostly device descriptions, was skipped) | The authors say electrocoagulation and electroflotation never became mainstream because of high operating cost and lack of systematic scale-up studies; that higher molecular selectivity of electrodes is needed at the fundamental level; that most selectivity work used idealised solutions while real effluents have complex speciation that changes selectivity and lifetime; membrane fouling and redox-material crossover are long-standing. Design and materials questions mixed with experiments on real water. | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10288619/fullTextXML (Lazanas and Prodromidis, "Electrochemical Impedance Spectroscopy, a tutorial", ACS Measurement Science Au 2023) | read in full: no (read abstract, section 1 overview, and sections 16.5 and 17 start on data validation and simulation to equivalent circuits; skipped the signal theory and applications sections) | This is a tutorial, not a problem list. It says the data check is the Kramers-Kronig test, that "every set of data can be simulated to a complicated equivalent electrical circuit" and the circuit should be kept as simple as possible with elements tied to physical processes; the choice of circuit is left to the analyst. Obstacle read from that, not stated: non-uniqueness of the model. | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11613321/fullTextXML (Chem. Rev. 2024, "How to Assess and Predict Electrical Double Layer Properties. Implications for Electrocatalysis", about 5,800 lines) | read in full: no (read introduction opening and the whole Summary and Outlook; the body on measurements and simulations was skipped) | The authors say few studies have addressed the fundamental science of the double layer, "we are still far from a comprehensive understanding" of how it sets electrocatalytic activity, the usual binding-energy volcano descriptor is not enough (water reorganisation and hydrogen-bond network connectivity matter, with a hundredfold difference in hydrogen evolution on platinum between acid and base not settled), and constant-potential all-atom simulation methods are lacking. Mostly theory and method, partly physics. | new leaves: 1
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5248651/fullTextXML (Angew. Chem. 2017, "Redox-Flow Batteries: From Metals to Organic Redox-Active Materials") | read in full: no (read the Challenges of Flow Batteries section and the Conclusion and Future Challenges section; skipped the catalogue of materials) | The authors say organic molecules must be designed for solubility of at least 2 molal, no hydrolysable groups, high reversibility, and stability at 50 to 70 degrees Celsius that is "barely investigated"; membranes made for flow batteries are "not commercially available"; for 20 years at 80 percent retention with one cycle a day, crossover must stay under 0.002 percent per cycle. Design of molecules and membranes, with a large share of experiment. | new leaves: 2
- S6 | WebSearch summary only (searched for programmed electrosynthesis): results from a JACS 2021 paper on rapid alternating polarity electrolysis and chemrxiv preprints on AC electrosynthesis theory | read in full: no (search summary); the JACS full text failed to open from Europe PMC | The summary says selectivity conditions are chosen empirically in most cases; a first analytical theory exists for reversible redox reversal, so far a preprint; experimental mechanism studies of current, frequency and electrode are thin. | new leaves: 1

## Value leaves
### V: Electrode materials that pull one chosen ion or molecule out of a real, messy mixture (lithium from brine, a pollutant from effluent) and release it on a voltage change, with the selectivity set by design
- topic: CHEM.physical.electrochemistry
- wants: water treatment and metal-recovery operators
- state: works at toy scale
- worth: speculative: a separation that works by voltage alone, without chemicals or heat, would be a new class of separation unit
- model: designed
- obstacles: S2 says higher molecular selectivity of electrodes is needed at the fundamental level, and that most results come from idealised solutions while real effluents change both selectivity and lifetime. Whether a binding site discriminates by solvation, size or charge is a design question; lifetime in real water is experiment.
- practice: membranes, ion exchange and sorbents with chemicals for regeneration; electrical versions work for salt, not yet for a single trace species in a mixture
- math: a selectivity bound as a function of site geometry and solvation energies for ions of given size and charge; none seen
- mark: in source
- source: S2

### V: A rule that picks the pulse shape, switching rate and electrode for alternating-polarity electrosynthesis to give a chosen product ratio, without a trial series
- topic: CHEM.physical.electrochemistry
- wants: synthetic chemists using electrolysis
- state: works at toy scale
- worth: speculative: one experiment family that gives selectivity by programming the current would replace much reagent choice
- model: fitted
- obstacles: per the search summary S6, selectivity is picked empirically in most cases; a theory exists for reversible reactions only, and for ones that are only partly reversible the picture changes; experimental mechanism studies are thin. I could not open the full paper. A design question (waveform theory for coupled diffusion and slow steps) with a modest experimental load.
- practice: screen frequency and current by hand for each substrate
- math: periodically forced diffusion-reaction equations with redox steps of finite speed; optimal control of the waveform to maximise one product; closed form known only for the reversible case in the preprint
- mark: in source
- source: S6

### V: An impedance measurement scheme that fixes one physical model of a battery or fuel cell, so that two groups fitting the same data get the same circuit
- topic: CHEM.physical.electrochemistry
- wants: battery and fuel-cell developers; corrosion engineers
- state: works at cost
- worth: speculative: fitted parameters used to track ageing only mean something if the model is unique
- model: fitted
- obstacles: S3 says any spectrum can be fitted to a complicated circuit and tells readers to keep it simple and physical; there is no check that the chosen circuit is the only one. This is a design question of measurement (extra perturbations, extra variables, such as several states of charge) rather than of equipment.
- practice: analyst chooses the circuit; consistency checks (Kramers-Kronig) catch drift and noise but not choice of circuit
- math: identifiability of linear models from frequency data, and a rule for the extra measurements that make a given class of models unique; ill-posedness of the relaxation-time inversion is known; a uniqueness result for stated classes would help
- mark: own
- source: S3

### V: A voltage waveform that lets one cheap electrode identify and measure several species in a mixture from one sweep, with proof that the species can be told apart
- topic: CHEM.physical.electrochemistry
- wants: makers of sensors for water, food and clinical samples
- state: works at toy scale
- worth: speculative: multi-analyte sensing without a separation step
- model: fitted
- obstacles: this is my own idea. Species with overlapping peaks are separated today by chemometrics on training data; no design rule says which waveform maximises information about concentrations. Design question (experiment design) with little experimental cost.
- practice: pattern recognition on sweeps (electronic tongues), calibrated per sample type
- math: optimal input design for a nonlinear electrode model: the waveform that maximises Fisher information on the concentrations; none seen applied to electrochemistry
- mark: own
- source: prior

### V: Flow-battery molecules for which every possible way to break down under cell conditions has been enumerated and found slow
- topic: CHEM.physical.electrochemistry
- wants: builders of long-duration storage cells using organic charge carriers
- state: works at toy scale
- worth: speculative: lifetime is the main weakness of organic carriers; a certified molecule would remove the test-and-fail loop of months
- model: fitted
- obstacles: S5 asks for no hydrolysable groups, high reversibility and stability at 50 to 70 degrees Celsius that is "barely investigated". Today decomposition routes are found when a cell fades. A certificate needs a program that lists every side reaction of the charged molecule in water (the automatic reaction-network mapping held as V-195). Design question (an exhaustive search with stated confidence), plus experiments to check it.
- practice: cycle cells for months and identify products by analysis
- math: none beyond the confidence rule for exploration noted under reaction kinetics
- mark: own
- source: S5

### V: Membranes made for flow batteries that let less than 0.002 percent of active molecule cross per cycle while conducting ions fast
- topic: CHEM.physical.electrochemistry
- wants: flow-battery builders
- state: works at toy scale
- worth: speculative: the crossover limit decides whether a 20-year life at 80 percent retention is possible
- model: designed
- obstacles: S5 says such membranes are not commercially available and gives the limit. Pore chemistry and size selectivity are design questions; making and ageing membranes is experiment. Weak for this search, as mostly material and measurement effort.
- practice: general-purpose ion-exchange membranes tested in cells
- math: none seen
- mark: in source
- source: S5

### V: A catalyst that does both the light step and the electrode step in one molecule and survives scale-up
- topic: CHEM.physical.electrochemistry
- wants: synthetic chemists who want extreme reduction or oxidation steps
- state: works at toy scale
- worth: speculative: opens reactions needing extreme potentials at small energy cost
- model: designed
- obstacles: S1 says the quest for a well-designed electrophotocatalyst with inherent scalability "remains a considerable hurdle". Whether the excited state of the catalyst lasts long enough and is stable under the electrode potential is a design question; the review gives no more detail.
- practice: catalysts found by trial from existing photocatalysts
- math: none seen
- mark: in source
- source: S1

### V: A set of paired electrolyses, an oxidation at one electrode and a reduction at the other that both give wanted products, chosen by a program from the list of known half-reactions
- topic: CHEM.physical.electrochemistry
- wants: chemical plants and laboratories that want to use all the current
- state: works at toy scale
- worth: speculative: S1 calls paired electrolysis the gold standard for industrial energy use; finding pairs that share solvent, salt, current density and membrane is done by hand
- model: designed
- obstacles: compatibility of two half-reactions in one cell (potential windows, cross-reactions, same salt) has no search procedure. Design question.
- practice: a few pairs found by chemists' knowledge (adiponitrile-type processes; halide-shuttle olefin dihalogenation in S1)
- math: a constrained pairing over reaction libraries with window and compatibility constraints; combinatorial, simple but no one has built the database of constraints
- mark: own
- source: S1

### V: Scale-up rules so that an electrochemical reaction developed in a 1-square-centimetre cell works the same in a square-metre stack
- topic: CHEM.physical.electrochemistry
- wants: process developers
- state: stalled
- worth: speculative: electrocoagulation and electroflotation were tried at scale in the 1800s and dropped for cost; S2 says systematic scale-up studies are missing
- model: designed
- obstacles: S2 attributes the failure to high operating cost and lack of systematic studies. Current spreads unevenly over a large electrode, bubbles block surface, and heat and flow change; a design rule (dimensionless groups for the cell) is the missing piece. Design and engineering question.
- practice: build pilot cells and tune
- math: similarity theory for coupled charge, flow and reaction in a cell: which dimensionless numbers must match to keep selectivity; classic current-distribution results exist for simple cells, not for gas-evolving ones
- mark: in source
- source: S2

### V: A single rule that predicts hydrogen-evolution and related electrode activity as a function of potential and acidity, within a factor of a few
- topic: CHEM.physical.electrochemistry
- wants: electrocatalyst designers
- state: stalled
- worth: speculative: today a catalyst's rank order can change between acid and base, so screening done at one condition misleads
- model: fitted
- obstacles: S4 says the usual descriptor (binding energy of intermediates, the volcano plot) is incomplete, that water reorganisation and hydrogen-bond connectivity matter, that the hundredfold acid-versus-base difference on platinum has competing explanations, and that "we are still far from a comprehensive understanding". This page overturned my belief that binding energy plus a correction for charge was close to enough. Mostly theory and physics, so weak for this search; the closest design piece is the missing constant-potential simulation method (held as V-197).
- practice: measure each catalyst at each condition
- math: none seen; a statement of which descriptors are needed to determine rate would be a start
- mark: in source
- source: S4

### V: Electrochemical nitrogen or carbon dioxide conversion with a measurement protocol that makes false product signals impossible
- topic: CHEM.physical.electrochemistry
- wants: laboratories reporting ammonia or carbon-containing products
- state: works at cost
- worth: speculative: removes wasted effort on contaminated or misread results
- model: fitted
- obstacles: from memory (not from a page read here): reports of electrochemical ammonia were later traced to contamination from air, labware and catalyst, and a labelled-gas control is now asked for. This is an experimental protocol issue, not a design question, so it is a weak leaf.
- practice: isotope-labelled gas controls and blank runs
- math: none seen
- mark: own
- source: prior

## Impressions
The strongest leaves are the two where the object is a program or a rule, not a material: a pulse-shape rule for programmed electrosynthesis and a measurement scheme that makes impedance models unique. Both have an obstacle that is a missing formalism and a low experimental load once it exists. The separation and storage leaves are real capabilities, but their obstacles are mostly materials and long tests, and the reviews say so in their own words. One page (S4) overturned a belief of mine: the standard volcano descriptor is not close to enough, and the double-layer reviewers describe the field as lacking basics; that leaf is mostly physics. The impedance tutorial does not list problems; the non-uniqueness point is my reading of it, not the authors' claim. Mathematics clearly would not help with membrane lifetime or with contamination protocols.

## Not covered
Fast-charging protocol design for lithium-ion cells (I judged that testing with Bayesian search already gets most of the benefit); corrosion coating design; water electrolyser membranes; lithium-mediated ammonia synthesis in detail; the Chem. Rev. self-driving laboratories review (PMC11363023, found but not opened); the roadmap for aqueous batteries (PMC7244306, not opened); the JACS alternating-polarity paper (full text did not open).
