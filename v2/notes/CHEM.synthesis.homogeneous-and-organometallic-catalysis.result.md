# CHEM.synthesis.homogeneous-and-organometallic-catalysis: Homogeneous and organometallic catalysis (result pass)

## Before reading
The parent note holds two results for this topic: the Curtin-Hammett principle (product ratio set by the difference of transition-state energies, with the 0.4 kilocalorie per mole accuracy it demands) and the Sabatier principle with volcano plots and the oscillation escape route. The sibling note on physical chemistry holds the energetic span and degree of rate control, Eyring-Kramers escape, transition path theory, the open completeness of reaction-network exploration, quasi-steady-state reduction and the deficiency-zero theorem. I do not repeat those. What is left falls into five groups. (1) Hard limits on computing catalyst energetics: complexity of density functional theory, certified energy bounds, spin states, spin crossing. (2) Exact statements about catalytic cycles as networks: steady-state formula from spanning trees, thermodynamic consistency of rate constants, error amplification from energies to turnover rate, catalyst lifetime scaling. (3) Rigorous filters for exploring a reaction network: a pruning bound from the energy of the reaction, a topology check from Morse theory that detects missing stationary points. (4) Statistics of screening many computed catalysts: the winner's curse and selection with a false-discovery guarantee. (5) Design relations: Marcus theory, excited-state potentials for photocatalysts, the assumptions behind kinetic volcano plots. Before searching I expected that the theory would mostly be limits on computation and statistics, since the chemistry itself is judged by experiment; the pages show that the field's own stated gaps (expert bias in mechanism, multi-spin-state reactivity, selectivity-loss and deactivation paths) are exactly the places where a missing mathematical object, a certificate of completeness, would matter.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6396130/fullTextXML (Vogiatzis, Polynski, Kirkland, Townsend, Hashemi, Liu, Pidko, "Computational approach to molecular catalysis by 3d transition metals: challenges and opportunities", Chemical Reviews 2019) | read in full: partly. Read: the introduction, the passage on density functional choice and checks for spin states (spin-state spectrum, spin contamination, broken-symmetry singlet), section 3.5 (concluding remarks on model accuracy), the opening of section 4 (automated reaction path analysis) and section 5 (concluding remarks). Not read: the mechanisms of individual reaction classes, tool descriptions in section 4 | what limits computed predictions for catalysts of the 3d metals | new leaves: 4
- S2 | https://arxiv.org/pdf/0712.0483 (Schuch and Verstraete, "Computational complexity of interacting electrons and fundamental limitations of density functional theory", Nature Physics 2009) | read in full: partly. Read: abstract, introduction, the statement of the hardness result and the discussion of its meaning (about the first third of the paper). Not read: the reductions and the supplementary material | complexity of the universal density functional | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Morse_theory | read in full: partly. Read: the lead, definition of index, the handle-attachment theorem and the Morse inequalities section. Not read: Morse homology, generalisations | counting rules for minima and saddles of a function on a manifold | new leaves: 1
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6022257/fullTextXML (Wodrich, Busch, Corminboeuf, "Accessing and predicting the kinetic profiles of homogeneous catalysts from volcano plots", Chemical Science 2016) | read in full: partly. Read: abstract, introduction, the scope and limitations section and conclusions. Not read: the derivation of scaling relations and the hydroformylation data | volcano plots for homogeneous catalysts and their stated requirements | new leaves: 2
- S5 | search summaries only (two web searches: computational design of homogeneous catalysts; scaling relations in molecular catalysts) | read in full: no (search summary) | pointers to the augmented volcano plot paper (Chemical Science 2020), the perspective on automated design (Kalikadien and coauthors 2024) and the review of automated in silico design (Foscato and Jensen 2020), none opened | new leaves: 0
- S6 | no page | read in full: not applicable | all other leaves are from memory and marked own | new leaves: 9

Overturned by pages: (a) I thought the quantum-complexity result on density functional theory said that useful accuracy is out of reach in principle. S2 says the opposite for practice: only an accuracy that must improve polynomially with the number of electrons is QMA-hard (QMA is the quantum analogue of NP); constant accuracy typically suffices and density functional theory remains successful. So the theorem does not forbid 1 kilocalorie per mole accuracy. (b) I believed computational mechanism studies of catalysis were largely predictive. S1 says the vast majority still have an explanatory character, describe only a small part of the real catalyst system, and are steered by the chemist's expectations (expert bias); for 3d metals, which open highly branched reaction networks, the comprehensiveness of the mechanism, not the electronic structure method, is called the most crucial factor. (c) I believed volcano plots for molecular catalysts were a general design tool. S4 says they require a priori knowledge of the mechanism and that the mechanism stays unchanged across all ligands and metals used.

## Result leaves
### R: Density functional theory cannot be efficiently exact: computing the universal functional (the part of the energy that does not depend on the molecule) to accuracy that improves polynomially with the number of electrons is hard for QMA, the quantum analogue of NP, because it would let one solve the two-dimensional Hubbard model with local magnetic fields, whose ground-state energy is QMA-complete, in classical polynomial time. So an efficiently computable approximation to the universal functional with polynomially small error would imply QMA equals P and would collapse the standard complexity classes.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: Schuch and Verstraete (S2, statement and discussion read; reductions not read). The authors stress that much lower (for example constant) accuracy typically suffices and that density functional theory remains highly successful, so no limit at chemical accuracy follows. Missing: the complexity of reaching constant accuracy (about 1 kilocalorie per mole) for energy differences of transition-metal complexes of a given size, either a classical polynomial-time algorithm with a proof or a hardness result at constant accuracy.
- type: complexity limit with a precise scope
- used: not used outside theory of electronic structure
- mark: in source
- source: S2

### R: Certified energy interval: any trial wavefunction gives an upper bound on the ground-state energy of a molecule (variational principle), and a relaxation of the two-electron reduced density matrix with the standard positivity conditions on the particle, hole and particle-hole matrices (a semidefinite programme of polynomial size) gives a rigorous lower bound, so every computed total energy can come with an interval that provably contains the exact value within the model Hamiltonian; for energy differences between spin states or between a resting state and a transition state, the interval of the difference is the difference of intervals.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: partial
- detail: variational 2-matrix methods (Mazziotti; Nakata and coauthors 2001; from memory, not read). S1 says the spin-state spectrum of a 3d complex can span a few kilocalories per mole or a few wavenumbers and that checks (spin contamination, broken-symmetry) are heuristic; none gives a bound. Missing: lower bounds tight enough (within about 1 kilocalorie per mole after subtraction) for complexes of 50 or more atoms, and scaling to the sizes of catalysts; present semidefinite programmes grow too fast.
- type: certificate of accuracy (two-sided bound)
- used: used for small molecules and benchmark systems
- mark: own
- source: S1

### R: Spin crossing rate in the Landau-Zener model: for two electronic states that cross, with spin-orbit coupling H and speed v through the crossing and slope difference of the two energy curves F, the probability of staying on the same spin surface after one passage is exp(minus 2 pi H squared over (hbar v times the slope difference)), so the probability to cross spin surfaces in one passage is one minus that; for 3d-metal reactions through a crossing region (two-state reactivity), the rate contains this factor times the thermal flux through the minimum-energy crossing point, which is a lower bound on the barrier of the crossed path.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: partial
- detail: Landau 1932, Zener 1932 (from memory, not read) exact in a two-state linear model with constant coupling. S1 says reactivity with multiple spin states and their interconversions in practical 3d catalysts is a development to be made and that spin-state energy levels lie within a few kilocalories per mole. Missing: a bound on the transmission through a seam of crossing for realistic multidimensional systems, and spin-orbit couplings from a method that is cheap enough for catalyst-size systems.
- type: closed-form transition probability in a model
- used: used in two-state reactivity analysis
- mark: own
- source: S1

### R: Morse-theory check on a computed energy surface: for a smooth energy function on a compact configuration space with no stationary points of degenerate type, the alternating sum over stationary points of minus one to the power of the index (number of downhill directions) equals the Euler characteristic of the space, and the number of stationary points of index k is at least the k-th Betti number (the Morse inequalities). For a surface of rotations about single bonds the space is a torus, whose Euler characteristic is 0, so minima minus index-one saddles plus index-two saddles and so on must sum to zero. A violation proves that a stationary point has been missed.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: S3 gives the definitions, the handle-attachment theorem and the inequalities (read); the application to energy surfaces of molecules is my own statement (the same idea is used in landscape studies). The check cannot prove completeness, because compensating omissions can hide, and it needs a compact space or fixed boundary behaviour (dissociation channels at infinity change the count). Missing: a way to turn the check into a completeness proof by also counting stationary points at the boundary, and a rigorous treatment of the many degenerate points on surfaces of floppy catalysts.
- type: topological counting identity usable as an incompleteness test
- used: used in studies of energy landscapes; not used to certify mechanism searches
- mark: in source
- source: S3

### R: Rigorous pruning of a reaction search by thermodynamics: for any elementary step, the activation free energy is at least the reaction free energy when positive (the transition state lies above both ends), and the reverse barrier equals the forward barrier minus the reaction free energy (microscopic reversibility). So in a search for every elementary step below a stated barrier B, any step with reaction free energy above B can be discarded without computing its transition state, with no loss; a path that must pass through such a step is not reachable below B.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: elementary consequence of the definition of a barrier (my own statement). S1 calls for automated reaction network analysis to reduce expert bias and says it needs fast and reasonably accurate electronic structure calculations; it has no such pruning rule. Missing: tighter rigorous lower bounds on barriers from molecular graph changes (for instance bound by the energy of the most strained intermediate geometry), which would remove most steps without a transition-state search; also the sizing of the finite set of molecules reachable under a fixed list of elementary-step types and a bounded atom count (finite but exponential).
- type: rigorous filter for network exploration
- used: not used as a stated rule
- mark: in source
- source: S1

### R: Complete exploration of deactivation and selectivity-loss paths of a catalytic cycle is not available: studies of 3d-metal catalysts describe the main cycle in detail but not the branches that determine selectivity and catalyst lifetime, and manual exploration introduces expert bias. A procedure that from the resting state returns every elementary step below a stated barrier, including steps to dead-end complexes and ligand-redistribution products, with a guarantee of completeness, does not exist; the general statement (complete reaction network from one starting molecule) is already held as an open problem for physical chemistry.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: open
- detail: S1 (section 5 and section 3.5, read): the most crucial factors for model accuracy are the comprehensiveness of the mechanistic analysis and the accounting of all key phenomena; the extension of mechanistic work from cycles to deactivation paths is called particularly important. Missing: a rule set of elementary steps for organometallic chemistry (oxidative addition, reductive elimination, migratory insertion, beta-hydride elimination, ligand exchange, electron transfer) with a proof that closure under these rules finds every step of a given kind, together with a rigorous barrier filter (previous leaf).
- type: missing certificate of completeness for a catalyst-specific task
- used: not used
- mark: in source
- source: S1

### R: Steady state of a catalytic cycle as a determinant: for a mechanism whose steps are first-order or pseudo-first-order in the intermediates, the steady-state fraction of each intermediate is the sum, over all spanning trees of the mechanism's directed graph that point towards that intermediate, of the product of the rate constants along the tree, divided by the same sum over all intermediates (matrix-tree theorem; King and Altman 1956, Hill 1977); the turnover rate is the net flux along any one cycle, a ratio of such sums. The number of terms can grow exponentially with the number of intermediates and cycles but its numerical value is a ratio of determinants and costs polynomial time.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: from memory (graph-theoretic steady states, Kirchhoff 1847); this is the general form of which the energetic span closed form (in the sibling note) is a special case for a single cycle. Missing: a guaranteed interval for the turnover rate from intervals on the barriers (the ratio of positive polynomials has no monotone dependence on each rate constant, so naive interval propagation overestimates the interval), and exact treatment of steps second-order in the catalyst (dimer formation), which fall outside the linear framework.
- type: exact formula for a network
- used: used in enzyme kinetics and in microkinetic analysis
- mark: own
- source: prior

### R: Error amplification from energies to turnover rate: in the energetic span picture the turnover frequency depends on the energy span (difference of the energies of the turnover-determining transition state and intermediate) as exp(minus span over RT), so an error epsilon on each of two computed energies changes the turnover rate by up to a factor exp(2 epsilon over RT); at 298 K, 1 kilocalorie per mole error on each gives a factor of about 29, and 3 kilocalories per mole gives about 25,000. A ranking of catalysts by computed turnover rate is therefore reliable only when the true span differences exceed twice the computed energy error.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: arithmetic from the energetic span formula (sibling note) with RT about 0.593 kilocalories per mole (my own computation). S1 says the many approximations in computational studies and the many results obtainable from reliable-looking protocols make comprehensiveness the main factor, which this amplification adds to. Missing: a tight statement when errors in the two energies are correlated (systematic errors partly cancel in the span, but not in a comparison of different intermediates).
- type: error propagation
- used: not stated in this form in practice
- mark: own
- source: S1

### R: Winner's curse in virtual screening: if N candidate catalysts have computed scores with independent errors of standard deviation sigma, the expected error of the best-scoring candidate (how much its score overstates its true value) can be as large as about sigma times the square root of 2 ln N (the expected maximum of N independent normal errors), so for N equal to 10,000 and sigma of 1 kilocalorie per mole the top candidate's score can be too optimistic by about 4.3 kilocalories per mole; the bias is smallest when true values differ widely among candidates.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: extreme-value fact for normal errors (my own application; the bound sigma sqrt(2 ln N) is standard). Missing: the same bound for errors that are correlated across similar catalysts (the usual case) and a correction rule that returns an unbiased estimate of the value of the selected candidate.
- type: selection bias bound
- used: not stated in computational catalyst studies
- mark: own
- source: prior

### R: Selection with a false-discovery guarantee: given a calibration set of catalysts with measured values and the same prediction model, conformal selection (using conformal p-values for the hypothesis that a candidate's true value is below a threshold, with Benjamini-Hochberg control) returns a set of candidates in which the expected fraction of candidates below the threshold is at most a chosen level, whatever the model, if calibration and test candidates are exchangeable.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: partial
- detail: Jin and Candes 2023 (from memory, not read). Missing: validity when the screened library is a different family from the calibration data (S1 describes catalysts from 3d metals whose mechanisms differ from those of noble metals), where exchangeability fails and no stated correction exists.
- type: guarantee conditional on exchangeability
- used: not used in catalysis
- mark: own
- source: S1

### R: Thermodynamic consistency of rate constants (Wegscheider conditions): for a mechanism in which each step is reversible and obeys microscopic reversibility, the product of forward over backward rate constants around any closed loop of steps equals the equilibrium constant of the net process of that loop (one for a loop returning to the same species). If the network has m reversible steps, s species and c independent cycles, these are c linear conditions on the logarithms of the m forward-over-backward ratios, so only m minus c ratios can be chosen freely; independently computed or fitted rate constants violate them unless projected onto this subspace.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: classical (Wegscheider 1901; Onsager), from memory. Missing: a statement on how errors in computed free energies spread under the projection (fitting the constraint spreads each error over the cycle) and use in automated mechanism fitting. S1 asks for networks that describe selectivity losses and deactivation, where cycle conditions would restrict the parameters.
- type: linear constraint from microscopic reversibility
- used: used in kinetic model building
- mark: own
- source: prior

### R: Catalyst lifetime scaling: if the catalyst deactivates by a process first order in the catalyst, the maximum total number of turnovers is the turnover frequency divided by the deactivation rate constant, independent of the loading; if deactivation is bimolecular in the catalyst (dimerisation, aggregation), the maximum turnover number is of order the turnover frequency divided by (deactivation rate constant times initial catalyst concentration), so it rises as the catalyst is made more dilute, and a design that isolates the active sites (anchoring, large ligands) moves a catalyst from the second-order to the first-order case.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: elementary integration of the rate laws (my own). S1 says 3d metals undergo ligand redistribution and facile one-electron processes that limit lifetime, which is the missing deactivation information. Missing: deactivation rate constants from computation (see the exploration leaf) so that a lifetime can be bounded before a catalyst is synthesised.
- type: exact scaling law
- used: used implicitly in loading choices
- mark: own
- source: S1

### R: Marcus relation: for electron-transfer steps whose reactant and product energy surfaces are parabolas of equal curvature, the activation free energy is (reorganisation energy plus reaction free energy) squared over (4 times reorganisation energy), so the rate rises as the reaction becomes more downhill until the driving force equals the reorganisation energy (barrierless) and then falls in the inverted region; the slope of barrier against reaction free energy is one half of (1 plus reaction free energy over reorganisation energy), which gives the Bronsted-Evans-Polanyi relation as a derived result with slope between 0 and 1 for the parabola model.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: Marcus 1956 (from memory, not read), exact within the equal-curvature parabola model. Missing: a bound on deviations from the parabola model for the bond-breaking steps of organometallic cycles, where the linear free-energy slopes used in volcano plots are fitted, not derived.
- type: closed-form relation in a model
- used: used in electron transfer and photoredox analysis
- mark: own
- source: prior

### R: Excited-state potentials of photocatalysts: the excited state of a photocatalyst is a stronger reductant than the ground state by the zero-zero excitation energy E00, and a stronger oxidant by the same amount (the excited-state oxidation potential equals the ground-state one minus E00, the excited-state reduction potential equals the ground-state one plus E00, expressed in volts), so a photon of wavelength 450 nanometres (2.76 electron volts) can supply a driving force of at most 2.76 volts to an electron transfer, less after losses; reactions that need more require two photons in sequence.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: proven
- detail: thermochemical cycle (Rehm and Weller 1970), from memory. Missing: a design theorem for photocatalysts that gives, from a target substrate potential and an absorption wavelength, the existence of a catalyst scaffold with the needed ground-state potentials, combined with the Marcus window (previous leaf); and the cost of short excited-state lifetimes, which limit bimolecular electron transfer.
- type: thermodynamic ceiling
- used: used in photoredox catalyst selection
- mark: own
- source: prior

### R: Kinetic volcano plots from steric descriptors: the free energies of the intermediates and transition states of a hydroformylation cycle obey linear scaling relations against a single descriptor, so a kinetic volcano can be built; for phosphine ligands the descriptor correlates with the Tolman cone angle, which allows the kinetic profile of a bulky ligand to be estimated from a few computed profiles of small ligands (a structure-activity volcano), at the price of a fit whose peak position shifts when more ligand points are used (two-point against four-point fits).
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: partial
- detail: S4 (read): the method requires a priori knowledge of the key mechanism and that it stays unaltered across all catalysts; the authors state that a tool describing multiple pathways is a future objective. Missing: an error bound on the fitted scaling relations for ligands outside the fitted range, and a certificate that a new ligand or metal leaves the mechanism unchanged (see the exploration leaf above).
- type: empirical scaling relation with stated validity conditions
- used: used in computational screening of hydroformylation, hydrogenation and polymerisation catalysts
- mark: in source
- source: S4

### R: Is there a derivable scaling relation for molecular catalysts? In surface catalysis the slope of the scaling relation between the binding energy of a fragment AHx and that of the central atom A follows from bond-order conservation, (maximum number of hydrogens minus x) over the maximum number; for molecular complexes the corresponding relations are found by fitting, differ between metals (the search summary reports two different volcano shapes for hydroformylation thermodynamics, one for iridium and one for cobalt and rhodium), and there is no derivation or bound from a stated model of bonding that says when a scaling relation holds and when ligand design can break it.
- topic: CHEM.synthesis.homogeneous-and-organometallic-catalysis
- status: open
- detail: bond-order conservation result from memory (Nørskov and coauthors); the iridium versus cobalt-rhodium observation is from a search summary only (read in full: no). S4 uses relations fitted to computed data. Missing: a derivation of scaling slopes for molecular complexes from a tight-binding or valence-bond model with a proved range of validity, and conditions under which a ligand with a specific feature (a cooperative site, a hemilabile arm) provably decouples two binding energies.
- type: missing derivation of a design constraint
- used: not used
- mark: own
- source: S4

## Link hints
- DFT complexity result with V-004: computed energies accurate to 1 kilocalorie per mole for transition-metal chemistry; the theorem does not forbid it at constant accuracy, so the open item is a constant-accuracy algorithm or hardness result.
- Certified energy interval with V-004 and V-350: a classical or quantum computation of a catalyst energy with a rigorous bound would make computed selectivities and rates checkable.
- Morse check and pruning bound with V-195: mapping the complete reaction network of a new process with stated confidence needs a way to detect missing stationary points.
- Exploration of deactivation paths with V-204: a computer-found catalyst that works when synthesised needs its lifetime and selectivity losses predicted, not only its main cycle.
- Winner's curse with V-204 and V-214: screening thousands of catalysts on screen overstates the best by several kilocalories per mole.
- Conformal selection with V-214 and V-213: choose ligands with a stated expected false-discovery rate.
- Error amplification to turnover rate with V-214: ligand choice for wanted yield depends on energy errors of order 1 kilocalorie per mole.
- Spanning-tree steady state with V-195: exact turnover rate for a discovered mechanism, with uncertainty intervals.
- Marcus relation and excited-state ceiling with V-204: design of photoredox and electron-transfer catalysts for a chosen substrate.
- Wegscheider conditions with V-542: kinetic models whose mechanisms are discovered from data must obey cycle constraints.
- Kinetic volcano validity with V-214: mechanism-invariance certificate for ligand screening.
- Scaling-relation derivation with V-204: knowing when a catalyst can escape the volcano ceiling.

## Impressions
The most transferable results are certificates and exact error rules that a computational catalyst design would need but does not have: a rigorous energy interval, a completeness test for a mechanism search (Morse counting plus the thermodynamic pruning bound), a selection-bias bound for screening (winner's curse, conformal selection) and a derivation of when scaling relations bind. None is a deep theorem; all are used in neighbouring fields and absent from catalysis practice. The one hard limit found (quantum hardness of an exact density functional) is scoped so narrowly that it says almost nothing about chemical accuracy, and the open question it leaves, the complexity at constant accuracy for transition-metal complexes, is precise. The 3d-metal review names comprehensiveness of the mechanism as the main obstacle, which makes the exploration certificate the likeliest single missing object.

## Not covered
Mechanisms and design principles of specific reaction classes (cross-coupling, metathesis, polymerisation); electrocatalysis in homogeneous systems (catalytic Tafel relations); enzyme mimics; ligand descriptor databases and machine-learning models for catalysts; isolobal analogy and electron counting rules; solvent and dispersion corrections; main-group and frustrated Lewis pair catalysis. The 2020 augmented volcano plot paper and the 2024 perspective on automated catalyst design were not opened.
