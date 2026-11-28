# CHEM.synthesis.stereochemistry-and-asymmetric-synthesis: Stereochemistry and asymmetric synthesis (result pass)

## Before reading
The parent note holds one result for this topic, Frank's model of symmetry breaking (an unstable mirror-symmetric state in a reaction where each mirror-image form catalyses itself and inhibits the other), and one nearby result, the Curtin-Hammett principle (product ratio set by the difference of transition-state energies). I do not repeat them. "Enantiomers" are mirror-image molecules; "enantiomeric excess" (ee) is the difference between the shares of the two, "racemic" means an equal mixture. What is left falls into five groups. (1) Exact relations that every design has to respect: how much energy difference buys how much ee, the closed-form relations of kinetic resolution and its dynamic version, why photochemical routes with circularly polarised light give so little. (2) Amplification and deracemisation: which kinetic orders are necessary, and models of the grinding method that turns a racemic solid into one enantiomer. (3) Phase-equilibrium facts (the eutectic ee as a phase-rule consequence). (4) Computational limits: certifying that the lowest-energy transition state has been found; prediction intervals for new catalysts. (5) Counting and specification: how many stereoisomers a skeleton has, and what a formal definition of the stereodescriptor rules would need. Before searching I expected the theory to be mostly kinetics and phase diagrams, with the sharpest open item being deracemisation of compounds that crystallise as racemic compounds; the pages confirm that and add a model-level gap about symmetry breaking in grinding.

## Sources
- S1 | https://arxiv.org/pdf/1007.3184 (Wattis, "Mathematical models of homochiralisation by grinding of crystals", 2010) | read in full: partly. Read: abstract, introduction with the review of models (Frank, Saito-Hyuga, Uwaha, Sandars) and of the experiments (Soai, Kondepudi, Viedma, Noorduin), the conclusions. Not read: the derivation of the model and the appendices apart from the first lines of Appendix A | which mathematical mechanisms give chiral symmetry breaking in a closed system driven by grinding | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8815034/fullTextXML (Lerdwiriyanup and coauthors, "Influence of Ostwald's rule of stages in the deracemization of a compound using a racemic resolving agent", Crystal Growth and Design 2022) | read in full: partly. Read: abstract, introduction, conclusion. Not read: experimental and structure sections | limits of deracemisation for compounds that are not conglomerate formers | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Kinetic_resolution | read in full: partly. Read: introduction, history, theory section with the derivation of the selectivity relations, the practicality section, the headings of the examples, the dynamic kinetic resolution lead. Not read: the catalogue of examples | closed-form relations of kinetic resolution | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11406055/fullTextXML (Schmid, Schlosser, Glorius, Jorner, "Catalysing (organo-)catalysis: trends in the application of machine learning to enantioselective organocatalysis", Beilstein J. Org. Chem. 2024) | read in full: partly. Read: introduction, the end of the catalyst design section and the section on machine-learning-driven experimental design, the conclusion. Not read: the primer on machine learning, selectivity prediction sections | state of computational catalyst design for enantioselectivity | new leaves: 2
- S5 | search summaries only (two web searches: deracemisation limits; enantioselectivity prediction) | read in full: no (search summary) | the 2015 Chemical Society Reviews tutorial on Viedma ripening and the Chemical Reviews survey of selectivity relationships are not on allowed hosts and were not opened | new leaves: 0
- S6 | no page | read in full: not applicable | all remaining leaves are from memory and marked own | new leaves: 8

Overturned by pages: (a) I believed deracemisation by grinding needed an elaborate nucleation-size argument. S1 argues the opposite: in its model symmetry breaking comes only from the two handednesses competing for achiral material, with fragmentation recycling the crystals; critical cluster sizes are not needed. S1 also reports that a model truncated at tetramers shows no symmetry breaking while one truncated at hexamers does, so the conclusion depends on how many cluster sizes are kept. (b) I believed that deracemisation was possible only for conglomerate formers; S2 and the search summary say conglomerate formation is a prerequisite (about 10 percent of chiral compounds) but that conversion into a conglomerate salt can extend reach, and S2 shows that even then a metastable conglomerate converts to more stable phases (Ostwald's rule of stages), so only a limited time window exists. (c) I believed the ideal kinetic resolution gave good ee for both product and starting material; S3's numbers show with a selectivity factor of 10 the recovered substrate reaches 99 percent ee at about 70 percent conversion, while product ee above about 80 percent is unattainable.

## Result leaves
### R: Energy-to-ee conversion: if two competing pathways to the mirror-image products differ in free energy of activation by delta, the product ratio is exp(delta over RT) and the enantiomeric excess is tanh(delta over 2RT). At 298 K (RT about 0.593 kilocalories per mole) 90 percent ee needs delta of about 1.75, 99 percent about 3.1 and 99.9 percent about 4.5 kilocalories per mole. A computed energy difference that is wrong by 1 kilocalorie per mole turns a predicted 90 percent ee into about 56 percent.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: arithmetic from the Eyring relation (my own computation; S3 gives the same relation between selectivity factor and energy difference). Missing: a method that reaches errors of a few tenths of a kilocalorie per mole for catalysts of the size used in practice; S4 reports that computer-designed catalyst discovery still depends on knowing the mechanism and that new mechanisms remain a challenge.
- type: error propagation for a design target
- used: used in assessing selectivity
- mark: in source
- source: S3

### R: Exact relations of kinetic resolution: when two enantiomers react irreversibly with first-order rate constants kR and kS, with selectivity factor s equal to kR over kS, the ee of the recovered substrate is fixed by conversion c and s through s equal to ln[(1 minus c)(1 minus ee)] over ln[(1 minus c)(1 plus ee)], the product ee is ee times (1 minus c) over c, and the best yield of enantiopure product is 50 percent. The substrate ee rises towards 100 percent as conversion goes to 1, at the price of yield; for s equal to 10, 99 percent ee needs about 70 percent conversion, and product ee above about 80 percent is unreachable.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: S3 derives these from first-order kinetics (including the numerical example for s equal to 10) and states that they are an idealisation: deviations from first order in substrate, for example from a substrate-catalyst complex, make the relation inexact, so chemists report yield and ee. Missing: the same closed forms when the catalyst complex saturates (Michaelis-Menten type) or the catalyst deactivates, which is the usual case for synthetic catalysts.
- type: exact trade-off relation
- used: used to report selectivity of kinetic resolutions
- mark: in source
- source: S3

### R: Dynamic kinetic resolution: if the two enantiomers of the substrate interconvert much faster than either reacts, the product ratio is fixed at s at every moment (the Curtin-Hammett limit), so the product ee equals (s minus 1) over (s plus 1) independent of conversion and the yield can reach 100 percent, against 50 percent for a kinetic resolution; if racemisation is not fast, the product ee falls with conversion towards the kinetic-resolution curve, with the racemisation rate constant relative to the faster reaction as the controlling ratio (Kitamura, Tokunaga, Noyori 1993, from memory, not read).
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: S3 gives the qualitative statement (racemate epimerises easily, up to 100 percent yield) and examples (Noyori ruthenium-BINAP hydrogenation of ketoesters, Fu's combination of a ruthenium racemisation catalyst with a planar chiral acylation catalyst, 99 percent yield and 93 percent ee for secondary alcohols); the limit formula is my own derivation from the Curtin-Hammett statement in the parent note. Missing: a design rule for pairing a racemisation catalyst with a resolution catalyst that do not deactivate each other; no theorem covers the interaction.
- type: exact limit with a conditional design rule
- used: used in industrial synthesis of single-enantiomer building blocks
- mark: in source
- source: S3

### R: Autocatalysis needs a nonlinear order to amplify: in the toy model for two enantiomers r and s that are made by autocatalysis with rate constants kr and ks and a shared supply, with linear autocatalysis (rate proportional to r and to s) the relative ee (r minus s over r plus s) stays constant, and with equal rate constants and no loss the absolute ee stays constant, so no amplification occurs; with second-order autocatalysis (rate proportional to r squared and s squared) the ee is amplified, and the amplification survives a loss term. Cross-inhibition between the two forms (Frank's model, parent note) aids symmetry breaking and allows it at lower catalytic fidelity.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: S1 summarises the analysis by Saito and Hyuga (2005) of the family dr/dt = k r^2 (1 minus r minus s) minus lambda r, and the pitchfork bifurcation in Sandars-type models; counterintuitive finding that stronger cross-inhibition lowers the fidelity needed. The ordinary-differential-equation statements are for the toy models only. Missing: a proof that any experimentally realisable mechanism with stated rate laws satisfies the nonlinear-order condition, and a general design rule for building such a reaction in a preparatively useful reaction type (the parent note leaves that open).
- type: necessary condition on kinetic order
- used: used in interpretation of the Soai reaction and in origin-of-life models
- mark: in source
- source: S1

### R: Symmetry breaking in a closed grinding system is not proved for the full model. In the aggregation-fragmentation models reviewed by Wattis, a racemic mixture of crystal clusters of two handedness, growing from one achiral dissolved species and broken up by grinding, is driven by energy input (not by mass input), and the symmetry-breaking transition arises from the two handednesses competing for achiral material; locked homochirality results because primary nucleation of the opposite enantiomer is kinetically prohibited. For tetramer-truncated cluster equations the mirror-symmetric state stays stable; for hexamer-truncated equations it becomes unstable under conditions on the rate constants. No stability proof is given for the full infinite-size system.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: open
- detail: S1 (read). Missing: a theorem for the untruncated generalised Becker-Doering system with fragmentation (conditions on growth, break-up and attachment rates under which the symmetric state is unstable and a homochiral state is stable), and an answer to the author's question whether starting with a few large crystals of one handedness and many small crystals of the other leads to the majority (by mass) or the larger crystals winning.
- type: stability question for an infinite system
- used: models used to interpret the Viedma and Noorduin grinding experiments
- mark: in source
- source: S1

### R: Deracemisation beyond conglomerate formers: grinding with in-solution racemisation (Viedma ripening) converts a racemic solid into a single enantiomer with yield close to 100 percent, but only if the compound crystallises as separate left and right crystals (a conglomerate; about 10 percent of chiral compounds) and can racemise in solution. A route for racemic-compound formers is to make a conglomerate salt with a racemic resolving agent; this extends the reach (estimated about tenfold if such salts exist) but one tested system (a salt of phenylglycinamide with N-acetyl tryptophan) leaves only a limited time window because the metastable conglomerate converts to more stable homochiral and racemic phases, following Ostwald's rule of stages, and the ee falls from 100 percent when the process runs on.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: open
- detail: S2 (read: the roughly 10 percent figure, the process limits and the conclusion that a careful survey of all crystal forms is needed); the tenfold estimate is from a search summary only. Missing: a rule predicting from the molecule whether a racemate forms a conglomerate, a conglomerate salt or a racemic compound (crystal structure prediction with a stated margin, see the capability of predicting every crystal form of a molecule), and a theorem for the time window as a function of the relative stabilities of the phases.
- type: reach limit of a physical process
- used: used for single-stereocentre pharmaceutical intermediates
- mark: in source
- source: S2

### R: Eutectic ee from the phase rule: for a racemic compound in a solvent at fixed temperature and pressure, three components (the two enantiomers and the solvent, with the constraint that the enantiomers are chemically identical apart from handedness) and three phases (solution, racemic crystal, pure-enantiomer crystal) leave no degrees of freedom, so the solution ee at which both solids are in equilibrium is a fixed number (the eutectic ee). A solution with ee above it deposits pure enantiomer solid and its mother liquor tends towards the eutectic ee; below it, only racemic crystals deposit and the solution gets richer in the excess enantiomer. So enrichment by one crystallisation can never take a scalemic mixture across the eutectic value.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: Gibbs phase rule applied to the ternary system (my own application; the description of the phase diagram is classical, Jacques, Collet, Wilen 1981, from memory, not read). Missing: prediction of the eutectic ee of a compound in a given solvent from the molecular structure, and the choice of solvent to push the eutectic ee towards 100 percent.
- type: exact constraint from thermodynamics
- used: used in enantiopurification by crystallisation
- mark: own
- source: prior

### R: Circularly polarised light as a chiral reagent is a kinetic resolution with a tiny selectivity: if a racemic chromophore reacts photochemically at a rate proportional to its absorbance of the light used, and its absorbance of left and right circularly polarised light differs by the anisotropy factor g (g between minus 2 and 2, typically of order one thousandth to one hundredth for organic molecules in the ultraviolet and visible range), then the selectivity factor is (1 plus g/2) over (1 minus g/2), about 1.0005 to 1.005; by the kinetic-resolution relation, appreciable ee needs conversion within a fraction of a percent of complete (the product of the reaction rate and the number of photons absorbed must be of order 1 over g).
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: my own derivation by inserting the rate ratio into the kinetic-resolution relation from S3 (the numerical range of g is from memory). Missing: chromophores with g near its maximum in a range of useful wavelengths, and a chemical use of the effect that does not require destroying almost all the material.
- type: limit by reduction to a known relation
- used: not used in preparative synthesis
- mark: own
- source: S3

### R: Boltzmann sum over transition-state conformers: when the first step that fixes the stereochemistry is irreversible and the conformers of each diastereomeric transition state interconvert faster than they react, the ratio of the mirror-image products equals the ratio of the sums over all conformers of exp(minus free energy over RT), generalising the Curtin-Hammett statement (parent note) from two states to the full conformer ensembles; a prediction that misses a low-energy conformer of the disfavoured transition state overestimates the ee.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: standard statistical-mechanics argument (from memory). Missing: a completeness certificate for the conformer search: finding the global minimum of a molecular energy landscape is NP-hard for general cluster models (Wille and Vennik 1985, from memory), and no method gives a stated probability that no lower conformer exists for catalyst-sized systems; S4 describes automated catalyst simulation tools (ACE, AARON, CatVS) that compute energies for a known mechanism without such a certificate.
- type: exact ensemble formula, with a missing search certificate
- used: used in computed selectivity
- mark: own
- source: S4

### R: Computer-designed enantioselective catalysts stop at known mechanisms: genetic-algorithm and screening tools find improved organocatalysts when the mechanism and the selectivity model are known, with synthesisability of the proposed catalysts the stated bottleneck; discovery of catalysts for reactions with new mechanisms is described as ongoing, and statistical models are warned to be valid only inside their domain of applicability.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: open
- detail: S4 (read): algorithm tailored a base for a propargylation of benzaldehyde using multi-objective fitness (activity and selectivity), with the authors noting dependence on detailed mechanism knowledge; an automated flow optimisation with Gaussian process found conditions for a spirooxindole synthesis; Bayesian optimisation reached 96 percent yield from 15 points in six variables. Missing: a method that proposes catalysts whose stereo-determining transition state is not given beforehand, with a prediction interval for ee that holds for scaffolds outside the training data.
- type: open design problem
- used: not used outside research
- mark: in source
- source: S4

### R: Prediction intervals for the ee of a new catalyst scaffold are not guaranteed: split conformal prediction gives a distribution-free interval with correct average coverage when training and new examples are exchangeable; for a new catalyst family the distribution differs, and weighted conformal prediction restores coverage only if the density ratio between new and old catalysts is known, which it is not.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: partial
- detail: conformal prediction (Vovk and coauthors; weighted version by Tibshirani, Barber, Candes, Ramdas 2019) from memory; S4 conclusion states that the domain of applicability must be analysed carefully and that statistical correlations are not causation. Missing: a shift model for chemical scaffolds under which a stated interval is valid.
- type: guarantee under covariate shift
- used: not used in catalysis
- mark: own
- source: S4

### R: Counting stereoisomers: for an open chain with n stereocentres whose two ends are identical (so that a mirror-plane or two-fold axis can make some isomers meso), the number of stereoisomers is 2 to the power n minus 1, plus 2 to the power (n over 2 minus 1) when n is even, and 2 to the power n minus 1 when n is odd (for example 3 for tartaric acid, 4 for trihydroxyglutaric acid, 10 for tetrahydroxyadipic acid); for a general skeleton the count is given by Polya enumeration with the group of the skeleton's symmetries (rotations for distinct stereoisomers, full group including reflection for enantiomer pairs).
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: from memory (classical enumeration); checked only against the three examples named. Missing: a closed form for rings and for branched skeletons with several kinds of stereogenic units (axes, planes, helices), which software computes case by case.
- type: enumeration formula
- used: used in structure generators and in naming
- mark: own
- source: prior

### R: Formal specification of stereodescriptor assignment is not settled: the Cahn-Ingold-Prelog rules assign R or S labels by ranking substituents through a hierarchical digraph of atoms with a sequence of comparison rules; revised rules (2013 and later) were proposed because earlier rules were ambiguous, and reports state that software implementations disagree on difficult molecules. A statement of the revised rules as a precise function from a molecular graph with geometry to labels, with a proof that an implementation computes it, is not known to me.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: partial
- detail: from memory (Hanson and coauthors 2018 for the algorithmic analysis and proposals for revised rules), not read; the statement about disagreeing implementations should be checked. Missing: the formal specification and a verified implementation, to be used as the reference semantics for stereochemistry in reaction data and in chemical programming languages.
- type: missing formal specification
- used: used everywhere in chemical naming
- mark: own
- source: prior

### R: Kagan's model of nonlinear effects: for a metal catalyst with two chiral ligands, a ligand of ee value eeL gives homochiral complexes (two enantiomeric forms) and a heterochiral complex (meso), formed in the proportions fixed by an equilibrium; if the heterochiral complex is less reactive than the homochiral ones (rate ratio g less than 1), the product ee is above the linear expectation (a positive nonlinear effect, with the meso form acting as a reservoir that removes the minor ligand enantiomer), and if more reactive, below (a negative effect). The product ee is eeL times the intrinsic ee of the homochiral catalyst times (1 plus beta) over (1 plus g times beta), with beta the ratio of meso to homochiral complex.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: Kagan and coauthors 1986 (formula from memory, not read; the qualitative content is certain). Missing: extensions to higher aggregates and to catalysts that change aggregation with concentration, and a use of the effect as a design target (a catalyst made from a cheap ligand of modest purity).
- type: closed-form model with a design implication
- used: used to detect catalyst aggregation
- mark: own
- source: prior

### R: Symmetry reduces the competing pathways: if a catalyst has a symmetry group G (for example a two-fold axis of a C2-symmetric diphosphine), the distinct diastereomeric transition states for approach of the substrate by different binding sites and faces are the orbits of G on the set of approach modes, so their number is at least the number of modes divided by the order of G, and with a C2 axis equivalent sites give equal pathways; fewer distinct transition states cannot lower the number of competing states below the number of orbits, so a high-symmetry design reduces the number of states that must be raised in energy.
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- status: proven
- detail: orbit counting (Burnside), applied to a design principle used since Kagan's DIOP ligand (1971, from memory). Missing: a theorem that relates a given symmetry and shape of the catalyst pocket to a lower bound on achievable ee, that is, a statement of what symmetry buys beyond reducing the count.
- type: group-theoretic design rule
- used: used in ligand design
- mark: own
- source: prior

## Link hints
- Energy-to-ee conversion with V-214 and V-004: a ligand chosen on screen for mirror-image selectivity needs transition-state energy differences accurate to a few tenths of a kilocalorie per mole.
- Boltzmann conformer sum with V-004 and V-195: certified completeness of transition-state search would let computed selectivity carry a guarantee.
- Computer-designed catalysts open problem with V-214 and V-204: a catalyst for a new mechanism proposed from the mechanism, with an interval on ee.
- Prediction intervals under shift with V-213: transfer to new substrates and scaffolds needs a shift model.
- Deracemisation beyond conglomerates with V-005, V-199 and V-582: predicting which crystal forms a racemate adopts decides whether a purely physical route to a single enantiomer exists.
- Grinding stability question with V-050: one-handed assembly selected by a competition mechanism, with proved polymorph selection.
- Nonlinear order for amplification with V-565: copying and amplification of handed information-bearing polymers needs the nonlinear-order condition to avoid racemic drift.
- Kinetic resolution relations with V-209: a route planner that includes resolution steps can use exact yield-ee trade-offs.
- Dynamic kinetic resolution limit with V-210: planning that counts the cost of coupling a racemisation catalyst with a resolution step.
- Stereodescriptor specification with V-208: a chemistry programming language and reaction database need a verified meaning for stereochemical labels.

## Impressions
The most transferable results are the exact relations (energy to ee, kinetic resolution, the dynamic limit, the eutectic ee) that turn a design target into a number a computation or a plan must meet; none of them is new, but together they say that today's computed selectivities, accurate to one to three kilocalories per mole, cannot deliver a stated ee, which is a clean statement of the obstacle for V-214. The open mathematics that could matter most is in two places: a completeness certificate for conformer and transition-state search, and a stability theorem for the closed grinding system, because the second would turn a laboratory curiosity into a design rule for single-enantiomer solids. The deracemisation of racemic-compound formers is a precise open problem whose missing ingredient is a prediction of crystal form.

## Not covered
Enzymatic and biocatalytic asymmetric synthesis; chiral chromatography and membrane resolution; asymmetric induction models for specific reaction classes (Felkin-Anh, Cram, Zimmerman-Traxler) as theory; atropisomer and planar chirality design; chiral-induced spin selectivity; origin-of-life homochirality models beyond the grinding models; absolute configuration determination by spectroscopy. The Chemical Society Reviews tutorial on Viedma ripening and the Chemical Reviews survey of selectivity relationships were not opened.
