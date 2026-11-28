# CHEM.materials.crystal-structure-prediction: Crystal structure prediction (value pass)

## Before reading
Crystal structure prediction means: given only the chemical formula (and sometimes the pressure), compute how the atoms or molecules pack into a repeating crystal. The programmes are of two families. For inorganic solids (alloys, oxides, hydrides) the main tools are random search (AIRSS), evolutionary search (USPEX, XtalOpt), particle-swarm search (CALYPSO) and, since about 2023, learned generators (diffusion and flow models). For molecular crystals, which means above all drug molecules, the tools generate millions of packings and rank them by dispersion-corrected quantum calculation, and a series of blind tests run by the Cambridge Crystallographic Data Centre scores them. What is designed is the search procedure, the representation of a crystal, and the energy model used to rank candidates. The welfare is in drugs (a late-appearing, more stable crystal form has forced recalls and withdrawals), in pigments, explosives, organic electronics, and in the discovery of new inorganic compounds before anyone makes them. Stalled or laboratory-only capabilities I thought of before reading: (1) predicting which form actually crystallises, not only which is lowest in energy, because nucleation is a race, not a ranking; (2) a proof that no lower-energy structure exists for a given model, rather than a stochastic search that stops; (3) generative models that find structure types absent from their training data; (4) prediction for cells of hundreds of atoms (framework materials, complex intermetallics, proteins' small-molecule co-crystals); (5) crystals with disorder or partial occupancy; (6) turning prediction around: designing the molecule so that it packs in a wanted way (porous organic crystals); (7) choosing an additive, template or surface that forces one chosen form; (8) solving a structure from a powder pattern with a statement of whether it is unique; (9) a statement of whether a predicted metastable structure will survive on the shelf; (10) energy models that know when they are out of their depth. Already held and not repeated: V-582 (drug polymorph prediction with a certificate that the known form is the most stable), V-583 (machine-learned potentials with guaranteed curvature accuracy), V-028 and V-579 (which predicted materials can be made, and the planner back to precursors). My leaves add only what those do not cover.

## Sources
- S1 | https://arxiv.org/html/2611.17670v1 (Hu, Fu and co-authors, "Crystal Structure Prediction from Search to Learning: A 30-Year Expedition", survey of 210 method records, November 2026) | read in full: no (read the abstract, the whole introduction, section 4.3 on bounded mathematical optimisation, the whole of section 11 on molecular crystals, the opening of section 13 on experimental confirmation and the start of its table, and all of section 15 with the weaknesses and future directions; skipped the method-by-method sections 5 to 10 and the benchmark and dataset sections 12 and 14) | the authors say the main limits are: ranking (the right structure is often generated but not placed first; the leader recovers 35 of 46 targets at first place but 41 within its top 20), a single static-lattice energy used to choose among forms that differ by a few thousandths of an electron-volt per atom, learned potentials that fail exactly where new phases are sought, targets that are ordered, defect-free, zero-temperature and small (many generators are trained on cells of at most 20 atoms), and no way to test for success on structure types outside training. They report that in an audit of 68 experimentally examined predictions they "identify no independently confirmed discovery in which a deep generative model predicted the structure before experiment", and that one audited pipeline had 20 percent of its selected structures with the wrong composition because of software errors. Mostly design and evaluation questions, plus the physics of finite temperature | new leaves: 5
- S2 | https://arxiv.org/html/2611.02584v1 (Krajewski, Liu and co-authors, "Data-driven candidate structure ensemble generation beyond the convex hull with crystALL approach", Penn State, November 2026) | read in full: no (read the title block, the whole introduction, and the opening of section 2 on the approach; skipped the case studies in sections 2.1 to 3.3 and the methods) | the authors say stability-only search is biased (new "stable" compounds from generative screening often turn out to be known structure types, trivial substitutions, or chemically implausible), that real materials are statistical ensembles of many configurations (disorder, defects, high-entropy ceramics), and that the missing niche is "wide sets of candidates for many chemistries", which is out of reach of quantum calculation or experiment alone. This contradicted my belief that the stable-structure screening of 2023 had mostly produced genuinely new compounds. A design question about what the search should return | new leaves: 1
- S3 | https://arxiv.org/html/2610.37597v1 (Rogal, Tuckerman, Shtukenberg and co-authors, "The Acridine Polymorph Landscape: Characterization and Selective Control by Additives", New York University, October 2026) | read in full: no (read the abstract, the whole introduction and the whole conclusions; skipped results and methods) | for a single small molecule with nine known crystal forms, "control generally remains limited, with multiple forms accessible under similar crystallization conditions"; the foundation potentials misrank the polymorphs of the 20 molecules in the CPOSS209 set; the observed stability ordering and the temperature crossovers were recovered only with a system-specific fine-tuned potential plus fully anharmonic free energies, while harmonic and quasi-harmonic free energies failed; four metastable forms lie within 0.6 kJ per mole of each other at 300 kelvin, consistent with forms appearing together. Additive effects correlate with computed defect energies and structural similarity but the authors claim only a "rationale", not a design rule. This partly overturned what I believed: I had thought harmonic free energies were adequate for drug polymorph ranking | new leaves: 2
- S4 | https://arxiv.org/html/2605.28905v1 (a pharmaceutical-industry evaluation of the potential "CSP-MACE-Å", May 2026) | read in full: no (read the abstract, the whole introduction and the whole conclusion; skipped results and methods) | the seventh blind test was the first to include learned potentials and they "showed subpar performance relative to" dispersion-corrected density functional theory; the new potential reaches density-functional accuracy on 47 compounds and runs several orders of magnitude faster; free energy under the harmonic approximation "broadly match[es]" experimental temperature trends on five compounds "although the exact ordering of polymorphs across temperatures was not always correct"; the authors left the workflow unchanged and say the real gain would come from using the fast model inside structure generation. Engineering and design of the workflow | new leaves: 1
- S5 | https://arxiv.org/html/2611.23760v1 (Lim, Han and co-authors, "Physics-Guided Crystal Structure Elucidation from Powder X-Ray Diffraction with Universal Machine-Learning Interatomic Potentials", Seoul National University, November 2026) | read in full: no (read the abstract, the whole introduction, the discussion and the conclusion; skipped results and methods) | a powder pattern squeezes three-dimensional diffraction into one dimension, so peaks overlap and "different atomic arrangements can produce similar" patterns; light elements and neighbouring elements in the periodic table scatter too similarly; the search covers only ordered structures and "does not explicitly represent partial occupancies or substitutional disorder"; an energy difference of 6.6 meV per atom separated two candidates and equalled the potential's own error, so energy cannot decide between them. Recovered 71 of 77 simulated and 12 of 12 experimental references. A mix of measurement information limit (physics) and search design | new leaves: 2
- S6 | search summary only: a web search on why energy ranking cannot say which polymorph crystallises, whose summary cites a 2025 review "Toward dynamic crystal structure prediction" (CrystEngComm), a 2014 Chemical Society Reviews article on predicting organic crystal structures, the 2022 "Frontiers of molecular crystal structure prediction" review and a glycine nucleation simulation study | read in full: no (search summary) | the summary says energy ranking ignores nucleation kinetics and solvent effects, that "currently, it is not possible to predict either primary or secondary nucleation rates ab initio", and that in glycine simulations the lowest-energy form is hard to nucleate because its critical nucleus is the least stable of the candidates; the 2014 article is said to call crystallisation kinetics the main challenge to polymorph prediction. Used only for the leaf on kinetic prediction, marked as unverified | new leaves: 0 (supports one)

## Value leaves
### V: Predicting which crystal form actually appears from solution or melt under stated conditions, not only which form is lowest in energy
- topic: CHEM.materials.crystal-structure-prediction
- wants: pharmaceutical process developers; pigment, agrochemical and organic-electronics makers; anyone who must obtain one form reliably
- state: stalled
- worth: speculative: S1 and S3 both say energy ranking can find the forms but not decide which one a crystalliser delivers, and a wrong or late form is the standard cause of drug-formulation failures; no figure given
- model: fitted
- obstacles: S3 says four forms of acridine sit within 0.6 kJ per mole and appear together, so ranking by stability cannot decide; S6 (search summary) says nucleation rates cannot be computed from first principles at real supersaturation and that the 2014 review names kinetics as the main challenge. Whether a nucleation model can be designed from a computable surrogate (a ranking of critical-nucleus free energies, for instance) is a design question; the rare-event physics of nucleation is a physics and experiment question
- practice: experimental polymorph screens (hundreds of solvent and temperature conditions); melt crystallisation and additive screens as in S3; no predictive tool
- math: a computable, provably monotone surrogate for nucleation rate (for example, an upper bound on the critical-nucleus free energy from a coarse model) that ranks forms correctly whenever the gap exceeds a stated margin; none seen in print
- mark: own
- source: S3, S6

### V: A certificate that no lower-energy crystal exists for a given energy model in a stated cell, for cells beyond a few atoms
- topic: CHEM.materials.crystal-structure-prediction
- wants: computational materials groups; anyone who needs to know that a search is finished
- state: works at toy scale
- worth: speculative: turns "the search found nothing lower" into "nothing lower exists", which is what is needed to stop searching and to trust a predicted stable compound
- model: designed
- obstacles: S1 says integer-programming CSP has optimality guarantees "for the discretized formulation" only and that "stochastic search ... usually lacks a certificate that all lower-energy alternatives have been excluded"; certified optimisation is meaningful only within a stated cell, representation and interaction model. The gap from the discretised model to the continuous energy is a design and mathematics question. Held leaf V-582 asks for such a certificate for drug crystals; this leaf is the general inorganic and model-potential version, so the two overlap
- practice: repeated random or evolutionary searches until the lowest structure stops changing; sometimes thousands of runs
- math: branch-and-bound or convex-relaxation lower bounds on the lattice energy of periodic arrangements under pair or cluster-expansion models, with a proved gap to the continuous minimum; exhaustive enumeration of symmetry-inequivalent arrangements
- mark: in source
- source: S1

### V: Structure generators that find structure types absent from their training data, with prospective confirmation before synthesis
- topic: CHEM.materials.crystal-structure-prediction
- wants: inorganic discovery groups; self-driving laboratory programmes that need targets
- state: stalled
- worth: speculative: a generator that only reproduces known structure types adds little to discovery; one that extrapolates would open new compounds
- model: fitted
- obstacles: S1 reports "no independently confirmed discovery in which a deep generative model predicted the structure before experiment", and that controlled tests link recovery to structure types present in training; S2 reports that generatively predicted "new stable" compounds were often known types or trivial substitutions. What is stopping it is partly evaluation (inorganic blind tests with withheld targets do not exist; S1 calls for them) and partly representation: whether a model that respects space-group symmetry exactly can reach new topologies is a design question
- practice: classical search (USPEX, AIRSS, CALYPSO), which produced most of the confirmed predictions, mainly under pressure; template substitution
- math: generative models whose output distribution is exactly invariant under the space-group action and has support on all Wyckoff configurations, with a coverage guarantee; a standard of registered, leak-audited targets
- mark: in source
- source: S1, S2

### V: Structure prediction for cells of hundreds of atoms by searching over symmetry, topology and building blocks instead of coordinates
- topic: CHEM.materials.crystal-structure-prediction
- wants: designers of porous frameworks, zeolites, complex intermetallics and large co-crystals
- state: works at toy scale
- worth: speculative: most interesting materials (frameworks, quasicrystal approximants, large-cell intermetallics) are out of reach of present global search, so the largest unexplored territory is here
- model: designed
- obstacles: S1 says global-search cost "grows rapidly with the number of atoms and species" and that many generators are trained on cells of at most 20 atoms and "cannot represent larger cells at all". Reducing the search to a choice of net, building units and Wyckoff positions is a design question; S1 notes topology-based generation is only beginning
- practice: prototype substitution into known frameworks; topological generation as in S3 (which used it for a molecule with nine forms); building-block assembly
- math: enumeration and ranking of periodic nets and tilings with given vertex symbols, with a bound on how many symmetry-distinct arrangements a given set of building units can make
- mark: own
- source: S1, S3

### V: Structure prediction for crystals with disorder, partial occupancy and entropy-stabilised phases, returned as an ensemble with weights
- topic: CHEM.materials.crystal-structure-prediction
- wants: makers of solid electrolytes, high-entropy ceramics and alloys, thermoelectrics
- state: works at toy scale
- worth: speculative: many useful materials are stable because of disorder, and an ordered ground state is the wrong answer for them
- model: designed
- obstacles: S1: most methods target "ordered, defect-free, zero-temperature ground states", and entropy and partial occupancy are "seldom part of the objective"; S2 argues for ensembles of configurations and shows the approach needs far more candidates; S5 searches ordered structures only and gives an example where a partly occupied site gives an ordered answer with the wrong composition. Specifying what object a disordered-phase prediction returns is a design question
- practice: cluster expansion with Monte Carlo (the established route for one system at a time); special quasi-random structures; the ensemble approach of S2
- math: exact enumeration of symmetry-inequivalent orderings on a parent lattice with proved completeness, and error bounds on free energies computed from a truncated ensemble
- mark: in source
- source: S1, S2, S5

### V: Energy models for crystal ranking that report when a pair of candidates cannot be separated, with a calibrated confidence
- topic: CHEM.materials.crystal-structure-prediction
- wants: pharmaceutical solid-form teams; computational discovery groups
- state: works at cost
- worth: speculative: S1 and S5 say selection among near-degenerate candidates is the main place CSP fails; knowing which pairs are undecided saves expensive calculation and avoids false confidence
- model: fitted
- obstacles: S1: errors of learned potentials "are largest for unusual bonding, high pressures, and structures far from their training data, which is precisely where new phases are sought, and few workflows estimate when a learned energy should not be trusted"; S5: a 6.6 meV per atom gap equalled the potential's error; S3: foundation potentials misranked CPOSS209 polymorphs. A statistical-guarantee design question, though the underlying quantum reference also has error. Held leaf V-583 covers guaranteed curvature accuracy; this is about ranking confidence
- practice: ensembles of potentials; re-ranking the top few hundred with density-functional theory, then with free energies (S4)
- math: distribution-free (conformal) or Lipschitz-based bounds on energy differences between two candidate structures, valid across a stated family
- mark: in source
- source: S1, S3, S4, S5

### V: Free-energy ranking of all low-energy candidates at finite temperature as a routine, automatic step, including anharmonic crossovers
- topic: CHEM.materials.crystal-structure-prediction
- wants: pharmaceutical solid-form teams; organic-electronics designers
- state: works at toy scale
- worth: speculative: S3 and S4 show form stability ordering can flip with temperature, so a ranking at zero temperature can pick the wrong form for a manufacturing step
- model: designed
- obstacles: S3 needed a fine-tuned potential and fully anharmonic free-energy calculation for one molecule, and says harmonic free energies fail for crossovers; S4 reports that harmonic free energy "broadly" matched five compounds but "the exact ordering ... was not always correct". Cost per candidate used to be the obstacle (days of density-functional time per structure, S4); fast potentials now remove that, leaving the question of the right free-energy estimator, a design question
- practice: harmonic phonon corrections for a handful of final candidates; thermodynamic integration by experts for single systems
- math: free-energy estimators with proved error bars for soft, anharmonic crystals, valid across the whole candidate list at once (regularised thermodynamic integration is the lead named in S3)
- mark: in source
- source: S3, S4

### V: Designing the molecule so that its crystal packs in a wanted way (for example a porous organic crystal) by running structure prediction backwards
- topic: CHEM.materials.crystal-structure-prediction
- wants: designers of porous organic solids, organic semiconductors, energetic materials, pharmaceutical co-crystals
- state: works at toy scale
- worth: speculative: if packing could be specified the way a sequence specifies a protein, molecular crystals with designed pores, charge transport or mechanical response would become engineering
- model: designed
- obstacles: mostly not read in a source here (S1's confirmation table lists one entry, the porous organic crystal T2-gamma, found by lattice-energy global search with "energy-structure-function maps" and confirmed at ambient pressure, which I saw only as a table row); from memory, "energy-structure-function maps" (Day, Cooper and co-workers) computed a landscape for each candidate molecule and then looked for the rare ones with a wanted pore, but each molecule costs a full prediction. The obstacle is a design question: no map from a target packing to a molecule exists, so the search is forward only. S1 shows the cost of each forward prediction is the limiting step
- practice: crystal engineering by synthons (hydrogen-bond patterns), which works for simple motifs and fails for dense packings; forward screens with a few hundred molecules
- math: a search over molecules scored by a cheap upper bound on how many competing packings are lower in energy than the wanted one; none seen in print
- mark: own
- source: prior

### V: Choosing an additive, template or surface that selectively forces one chosen crystal form
- topic: CHEM.materials.crystal-structure-prediction
- wants: pharmaceutical crystallisation developers; makers of pigments and organic electronics
- state: works at toy scale
- worth: speculative: reliable selection of a form without a months-long screen
- model: fitted
- obstacles: S3: attempts to direct form "through solvent choice, additives ... have achieved selectivity in individual cases, but control generally remains limited"; the theory found only correlations between observed selectivity and computed defect energies and structural similarity, "a theoretical rationale" after the fact. Predicting a selecting additive before the experiment is a design question; the nucleation physics sits behind it (see the first leaf)
- practice: experimental additive libraries (S3 used 19 additives and 5 percent by weight); tailor-made additives by chemists' judgement
- math: none seen
- mark: in source
- source: S3

### V: Solving a crystal structure from a powder pattern, with a statement of whether the answer is the only one consistent with the data
- topic: CHEM.materials.crystal-structure-prediction
- wants: laboratories running automated synthesis; solid-state chemists with only powder samples
- state: works at toy scale
- worth: speculative: autonomous synthesis platforms produce many powders with unresolved patterns (S5 says so); an unsolved pattern is a wasted experiment
- model: designed
- obstacles: S5: three-dimensional data projected to one dimension, peak overlap, light atoms and neighbouring elements scatter alike, "different atomic arrangements can produce similar" patterns, and an energy gap of 6.6 meV per atom could not separate two candidates. That is partly physics of the measurement; but choosing a second, cheap measurement that makes the answer unique (pair distribution function, a different radiation, a nuclear magnetic resonance fingerprint) is a measurement-design question. Search design is also open: the method assumes an ordered structure and a known unit cell and space group
- practice: Rietveld refinement from a known model; direct-space search with energy filters (S5 solved 12 of 12 reference cases and 71 of 77 simulated ones)
- math: identifiability theory: which combinations of powder data and a second cheap measurement determine a crystal structure uniquely up to a stated tolerance, with a certificate or a list of all consistent structures
- mark: own
- source: S5

### V: A decision of whether a predicted metastable crystal will survive on the shelf, with a lower bound on its escape barrier
- topic: CHEM.materials.crystal-structure-prediction
- wants: designers of high-pressure-derived and metastable materials (superhard, superconducting, battery phases)
- state: works at toy scale
- worth: speculative: S1 says most experimentally confirmed predictions came from high-pressure search; whether any can be recovered to ambient pressure decides whether they matter
- model: designed
- obstacles: not read in a source here as a stated gap; S1's survey includes recoverable-synthesis entries but no systematic persistence test. Barrier search finds paths (an upper bound on the barrier) rather than a proof that none lower exists, so a lower bound is a design and mathematics question; phonon stability is only a necessary check
- practice: phonon calculation at zero pressure (necessary, not sufficient); nudged-elastic-band barrier calculations for a few paths; trying the quench in the laboratory
- math: lower bounds on the minimum energy barrier out of a basin of a periodic crystal, by exhaustive transition-state enumeration or convex relaxation; none seen
- mark: own
- source: S1, prior

### V: Prediction software that cannot silently return the wrong composition or cell
- topic: CHEM.materials.crystal-structure-prediction
- wants: every group running prediction pipelines and building benchmarks
- state: works at cost
- worth: speculative: weak leaf, mainly engineering; records that S1 found a published pipeline with 20 percent of selected structures wrong in composition
- model: designed
- obstacles: S1: "implementations can fail silently", with element-mapping and text-substitution errors, and comparisons are hard to reproduce because benchmarks differ in matcher tolerances and candidate budgets. This is routine engineering and checking, not a missing idea
- practice: ad hoc audits; versioned releases
- math: none seen (a machine-checked specification of the pipeline's conservation properties would be routine verification)
- mark: in source
- source: S1

## Impressions
Two things struck me. First, the survey S1 is blunt: the learned generators that dominate the 2023 to 2026 news have no independently confirmed prediction-first discovery, and the confirmed ones come from older search methods under pressure. The gap there is as much measurement design (withheld targets, separate scoring of generation and ranking) as modelling. Second, in organic crystals the difficulty has moved from finding the forms to choosing between forms within a few tenths of a kilojoule per mole, and then to the question nobody can compute, which form nucleates. Where a mathematical object looks decisive: certified lower bounds for lattice energies (leaf 2), identifiability of a structure from combined measurements (powder leaf), and enumeration of nets (large cells). Where it would clearly not help: the nucleation and additive leaves, which sit on rare-event physics and experiments, and the software leaf, which is checking work. Most leaves here are searches and rankings on a fixed energy model, which is the weaker kind of target the owner dislikes (a guarantee on something that works); the designed-object leaves are the inverse-design leaf (molecule from packing), the net-enumeration leaf and the measurement-design leaf.

## Not covered
Crystal surfaces and interfaces, clusters and nanoparticles, and protein or biomolecular crystallography; amorphous structure prediction; the quantum-chemistry accuracy question itself (the held leaf V-583); superconducting hydride prediction as such (only read through the S1 table summary); the cocrystal and salt screening literature, which I did not open.
