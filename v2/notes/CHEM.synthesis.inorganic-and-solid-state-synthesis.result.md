# CHEM.synthesis.inorganic-and-solid-state-synthesis: Inorganic and solid-state synthesis (result pass)

## Before reading
The parent note holds three results that touch this topic: the parabolic growth law of a product layer between two solids, classical nucleation theory with the open rule for which phase forms first, and the second-law minimum separation work. I do not repeat them. Solid-state synthesis means heating a mixture of powders (precursors) so that they react to give a target crystal (for example a battery cathode oxide). What is left falls into five groups. (1) Rules for choosing precursors that come from the thermodynamic picture of a phase diagram as a convex hull: which interface reacts first, how much of the energy budget each step uses, and the five principles tested on 35 target materials. (2) Exact kinetic laws for the transformation: Johnson-Mehl-Avrami-Kolmogorov kinetics and crystal size, sphere versions of the diffusion law, Kirkendall pores, defect equilibria, the scaling law for sintering, the onset temperature of a diffusion-limited reaction. (3) Geometry: densest sphere packing (a bound on how dense a powder compact can be) and its open binary version. (4) Inference limits: what can be learned from records that contain only successful syntheses, and when an X-ray pattern determines what a powder contains. (5) Precisely stated gaps: whether the pairwise-interface model holds generally, a closed rule for first-formed phases. Before searching I expected that the theory was mostly classical diffusion and nucleation laws plus convex-hull thermodynamics, with the new activity being data-driven planning; the pages confirm this and show that the new thermodynamic rules are phrased as validated principles with stated failure regions, without theorems.

## Sources
- S1 | https://arxiv.org/pdf/2009.10896 (Miura, Bartel, Goto and coauthors, "Observing and modeling the sequential pairwise reactions that drive solid-state ceramic synthesis", 2020, Advanced Materials 2021) | read in full: partly. Read: abstract, introduction, results on the pairwise reaction model for YBa2Cu3O6.5 with barium peroxide versus barium carbonate, the discussion of the first-formed phase rule and the role of a low-temperature melt. Not read: microscopy details, methods, supplement | sequence of pairwise interfacial reactions in a three-precursor mixture | new leaves: 3
- S2 | https://arxiv.org/pdf/2304.00743 (Chen, Cross, Miara, Cho, Wang, Sun, "Navigating phase diagram complexity to guide robotic inorganic materials synthesis", 2023) | read in full: mostly. Read: abstract, introduction, the five principles of precursor selection with the LiBaBO3 and LiZnPO4 examples, the results and discussion (35 target materials, 224 reactions) including the order-of-magnitude arguments and the stated failure region, the outlook, the start of the methods. Not read: supplementary information | principles of precursor selection from the convex hull | new leaves: 3
- S3 | https://arxiv.org/pdf/2304.09353 (Szymanski, Nevatia, Bartel, Zeng, Ceder, "Autonomous decision making for solid-state synthesis of inorganic materials", ARROWS3, 2023) | read in full: partly. Read: abstract, introduction, the description and results (design of the algorithm, comparison with Bayesian optimisation and genetic algorithms, remaining-driving-force idea), conclusion. Not read: methods, supplement | an active-learning loop that tracks the driving force left after intermediates form | new leaves: 2
- S4 | https://en.wikipedia.org/wiki/Avrami_equation | read in full: yes (the whole article apart from references) | derivation and use of the transformation law | new leaves: 1
- S5 | https://arxiv.org/pdf/2411.12011 (Amariamir, George, Benner, "SynCoTrain: a dual classifier PU-learning framework for synthesizability prediction", 2024) | read in full: partly. Read: abstract, the introduction to the challenges (negative data, model bias), the description of the co-training approach, the section on ground truth for positive-unlabeled learning. Not read: results tables, supplement | learning synthesisability from positive and unlabeled examples | new leaves: 1
- S6 | search summaries only (two web searches: precursor selection and pairwise reactions; synthesisability and positive-unlabeled learning) | read in full: no (search summary) | pointers to the graph-based reaction network paper (McDermott 2021), the selectivity metrics paper and the human-curated recipe study (Chung, Walsh, Payne), none opened | new leaves: 0
- S7 | no page | read in full: not applicable | all remaining leaves are from memory and marked own | new leaves: 8

Overturned by pages: (a) I believed that the precursor set with the largest total reaction energy would react fastest. S1 shows the opposite is possible: replacing barium carbonate by barium peroxide gives faster formation of the superconductor YBa2Cu3O6.5 (30 minutes against more than 12 hours), but about two thirds of the total driving force is used up in the first barium-copper reaction before the yttrium oxide takes part, and the total remaining for the last step is about the same as for the carbonate route; the speed comes from a low-temperature melt (kinetic selection), not from total driving force. (b) I believed the thermodynamic convex hull from density functional theory was too coarse to be useful for precursor choice; S2 reports that, with systematic formation-energy errors of about 25 milli-electron-volts per atom, hull-based principles still gave target phase in 32 of 35 cases and better purity than traditional precursors in 15 (at least 20 percent), with failures confined to shallow landscapes. (c) S5 and the search summary show that the supplementary check of positive-only recall is itself assumed to approximate the true recall, which I had taken as established.

## Result leaves
### R: First-phase rule at an interface: when two solid phases are heated in contact and can react, the first new phase to appear at their interface is the compound with the largest compositionally unconstrained reaction energy (the most negative reaction free energy over all possible products of any composition formable from the two phases), and when a mixture of three or more precursors has several interfaces the interface whose best reaction is most exergonic starts the reaction; a reaction energy below about 100 kilojoules per mole in magnitude at the reaction temperature was too small to overcome an activation barrier of 305 kilojoules per mole for barium carbonate decomposition.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: partial
- detail: S1 states the rule as established earlier for sodium cobalt and manganese oxides and confirmed for the yttrium-barium-copper system (the first ternary phase observed, barium-copper oxide Ba2Cu3O6 with oxygen release, is the one with the largest unconstrained reaction energy at the barium peroxide and copper oxide interface). Missing: a derivation or a proved condition (contact geometry, nucleation barrier, diffusion) under which the rule holds; validation is by two chemical families; the hypothesis that a multi-precursor mixture is dominated by one pairwise interface at a time has not been tested outside them.
- type: empirical selection rule with two validations
- used: used in planning algorithms for solid-state synthesis
- mark: in source
- source: S1

### R: Reaction energy budget along a pathway: because the reaction free energy is a state function, the energies of the successive pairwise reactions along any pathway from precursors to target add up exactly to the total, so the driving force remaining for the final step equals the total minus the energy already released by the intermediates; in the barium peroxide route about 130 of a total of about 200 kilojoules per mole is used by forming barium cuprate before yttrium oxide reacts. Choosing the precursor set that maximises the smallest remaining driving force over all reaction orders is a bottleneck-path problem on the network of possible intermediate reactions and is solved in polynomial time once the network is known.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: additivity is Hess's law (numbers from S1); the bottleneck formulation is my own statement, using that the remaining energy is monotone along paths; S3 uses this idea (remaining driving force after intermediates form) in an algorithm that re-ranks precursor sets after experiments identify intermediates. Missing: the network itself (which intermediates form from which pair) is unknown for a new system and has to be learned or predicted; S3 notes that predicting the temperature of a pairwise reaction and the phases formed remains difficult.
- type: exact accounting identity with a polynomial algorithm for the optimisation
- used: used implicitly in precursor planning
- mark: in source
- source: S3

### R: Five precursor-selection principles on the reaction convex hull: choose precursors so that (1) reactions start between two precursors only, (2) the precursors are high in energy (large total driving force), (3) the target is the deepest point on the reaction convex hull between them, (4) the composition slice between the two precursors meets as few competing phases as possible, and (5) if by-products cannot be avoided, the target lies far below the neighbouring stable phases (large inverse hull energy). Tested on 35 quaternary oxides, phosphates and borates (224 reactions, 27 elements, 28 precursors): the target was obtained in 32 of 35 cases, with purity 20 percent or more above traditional precursors in 15 cases, similar in 16, worse in 4; failures occurred when the reaction energy was shallower than about minus 70 milli-electron-volts per atom and the inverse hull energy shallower than about minus 50, comparable to the thermal energy at 1000 kelvin (about 86 milli-electron-volts).
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: partial
- detail: S2 (read), principles justified by order-of-magnitude arguments (entropy term about 15 against 200 milli-electron-volts per atom in 100 experimental ternary oxide reactions; skewed hull directions; driving force as proxy for kinetics through the nucleation barrier, the transformation law and Fick's law). Missing: a theorem relating the hull geometry to a kinetic outcome; the quantitative threshold below which driving force no longer predicts success; the unusual predicted precursors (LiBO2, LiPO3, LiNbO3) did not appear in a text-mined database of 19,488 recipes, so learning from the literature could not have proposed them.
- type: design principles with a stated failure region
- used: used on a robotic synthesis platform
- mark: in source
- source: S2

### R: Stability and decomposition as a linear programme: a compound is thermodynamically stable (at zero kelvin in the model) exactly when its formation energy lies on the lower convex hull of the formation energies of all competing phases in the composition space, and its decomposition energy is the optimum of a linear programme over non-negative weights of competing phases that reproduce its composition; at fixed temperature and pressure and closed to gases the equilibrium product of any mixture of N elements contains at most N phases (Gibbs phase rule), so a target that is not a hull vertex can be formed only as a metastable (kinetically selected) phase. If each computed formation energy has independent error epsilon, the decomposition energy has error up to epsilon times the square root of (1 plus the sum of squared weights), at most about 1.4 epsilon for two phases and growing slowly, so the classification of compounds within about 2 epsilon of the hull is unreliable.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: standard thermodynamics and linear programming (from memory), error formula from independent-error propagation (my own); S2 uses systematic errors of about 25 milli-electron-volts per atom in density functional formation energies and argues the relative depth of hull directions survives them. Missing: certified error bounds when the errors are correlated across chemically similar phases (the usual case, which partly cancels), and temperature-dependent corrections for gases and vibrational entropy.
- type: exact thermodynamic structure with error propagation
- used: used in computational materials databases
- mark: own
- source: S2

### R: Liquid-assisted route: the amount of liquid formed from a pair of precursors at a given temperature is given exactly by the lever rule on the pseudo-binary phase diagram (liquid fraction equals the distance of the overall composition from the solid side, divided by the tie-line length), so a precursor pair whose eutectic lies below the firing temperature provides a liquid in which diffusion is much faster than in the solid, as in S1 where a barium-copper oxide melt at about 900 degrees Celsius is rapidly absorbed into yttrium oxide to form the product.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: partial
- detail: the lever rule is exact thermodynamics (from memory); the mechanism is reported in S1 (kinetic selection by a melt formed by BaCuO2 and CuO). Missing: prediction of eutectic temperatures and compositions of oxide mixtures from first principles (the capability of computing finite-temperature phase diagrams directly from the chemistry), and a rule for choosing precursors that make a transient melt without losing the target to a stable by-product.
- type: exact lever rule with a prediction gap
- used: used in flux and liquid-phase sintering practice
- mark: in source
- source: S1

### R: Johnson-Mehl-Avrami-Kolmogorov kinetics: if nuclei of the new phase appear randomly in the untransformed material at constant rate per volume and grow at a constant rate in all directions, ignoring overlap by an extended-volume argument, the transformed volume fraction is Y equals 1 minus exp(minus K t to the n) with n equal to the dimension of space plus 1 (4 in three dimensions, 3 for thin films) and K equal to pi times nucleation rate times growth rate cubed over 3; for preformed nuclei n is 3; if nucleation sites saturate quickly n falls to 1, 2 or 3. The time to finish scales as one over the product of nucleation rate and growth rate cubed to the one quarter, and the final crystallite size as the ratio of growth rate to nucleation rate to the one quarter, so faster growth and slower nucleation give larger crystals.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: S4 (read in full): Kolmogorov 1937, Johnson and Mehl 1939, Avrami 1939 to 1941. Within the model's assumptions (random nucleation, growth independent of the extent of transformation, isotropic growth). Missing: the law for diffusion-limited growth where the growth rate falls in time, for non-random nucleation at grain boundaries and interfaces (the case in powder mixtures), and for reactions between solids, where it is not the standard model.
- type: exact transformation law
- used: used in crystallisation of glasses, metals and polymers, and in fitting reaction kinetics
- mark: in source
- source: S4

### R: Sphere versions of the diffusion law: for a spherical particle of radius r0 that reacts through a growing product shell, with diffusion across the shell as the slow step, Jander's equation [1 minus (1 minus alpha) to the one third] squared equals k t applies the planar parabolic law to a sphere and is only approximate; the Ginstling-Brounshtein equation 1 minus 2 alpha over 3 minus (1 minus alpha) to the two thirds equals k t is exact for steady diffusion across a spherical shell of constant volume, and Carter and Valensi correct for the volume change; in all versions the rate constant is proportional to D over r0 squared, so the time to complete reaction scales with the square of the particle radius and a powder is finished only when its largest particles are (a tenfold smaller radius gives a hundredfold shorter time).
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: from memory (Jander 1927; Ginstling and Brounshtein 1950; Carter 1961), not read. Missing: a bound on conversion time for a real powder with a size distribution, irregular shape and contact network, which sets how much regrinding is needed; S1 reports regrinding and repelletising being necessary when the carbonate route is slow.
- type: exact kinetic laws under stated model
- used: used in ceramics processing
- mark: own
- source: prior

### R: Onset temperature of a diffusion-limited reaction: if the product layer thickness x grows as x squared equals k0 exp(minus Q over RT) times t, a layer of observable thickness x_obs forms in time t at the temperature T_on equal to Q over R divided by the natural logarithm of (k0 t over x_obs squared); so T_on is set mostly by the activation energy Q and moves in proportion to it (for Q of 300 kilojoules per mole and a logarithm of 25, T_on is about 1450 kelvin, and a 10 percent error in Q shifts it by about 145 kelvin); the empirical Tammann rule (reaction starts near half the melting temperature) corresponds to Q of about 17 times R times the melting temperature.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: partial
- detail: closed form from the parabolic law of the parent note (my own arithmetic; Q over R is about 36,080 kelvin for 300 kilojoules per mole); the Tammann rule and the correlation of activation energy with melting temperature (van Liempt, Sherby) are empirical, from memory. S3 and S2 both say the temperature at which a given pairwise reaction occurs cannot be predicted. Missing: activation energies and prefactors for interdiffusion across a product layer from computation, within the factor of order 10 in rate that would give onset temperatures within tens of kelvin.
- type: closed form with a sensitivity statement
- used: used qualitatively to choose firing temperatures
- mark: own
- source: S3

### R: Kirkendall effect: when two metals or oxide components interdiffuse with unequal partial diffusion coefficients D_A and D_B, the interdiffusion coefficient is x_B D_A plus x_A D_B (Darken's equation) and inert markers move at a velocity proportional to the difference D_A minus D_B times the concentration gradient, so the faster species leaves more atoms behind than it receives, and the excess vacancies condense as pores (Kirkendall voids) or leave hollow shells in the oxidation of nanoparticles.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: Darken 1948, Smigelskas and Kirkendall 1947 (from memory, not read). Missing: a model giving the porosity left in a reacted powder compact from measured partial diffusivities, and multicomponent versions where a vacancy wind couples several species.
- type: exact relation with a consequence for defects
- used: used in alloy and oxide processing, hollow nanostructure synthesis
- mark: own
- source: prior

### R: Defect equilibria set by atmosphere (Brouwer diagram): for an oxide with oxygen vacancies (doubly charged) formed by the reaction in which lattice oxygen leaves as O2 gas and releases two electrons, mass action gives the product of vacancy concentration, electron concentration squared and the square root of oxygen partial pressure equal to a constant, so the electron concentration scales as pO2 to the minus one sixth when electroneutrality is between electrons and vacancies, and as pO2 to the minus one quarter when a fixed acceptor dopant fixes the vacancy concentration; the carrier concentration and conductivity of a synthesised oxide can thus be set by the oxygen partial pressure during cooling.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: standard defect chemistry in the dilute-defect limit (Kroger and Vink; exponents from memory, not rederived). Missing: a computed defect formation energy accurate enough to set the atmosphere (an error of 0.2 electron volts is a factor of about 10 in concentration at 1000 kelvin, since the thermal energy is 0.086 electron volts), and non-dilute versions where defects interact.
- type: power-law relations with a synthesis use
- used: used in electroceramics and oxide processing
- mark: own
- source: prior

### R: Herring's scaling law of sintering: if two powder compacts are geometrically similar and differ only in particle size by a factor lambda, the time to reach the same stage of densification scales as lambda to the power m, with m equal to 1 for viscous flow, 2 for evaporation-condensation, about 3 for lattice diffusion and about 4 for surface diffusion (and grain boundary diffusion), so halving the particle size shortens sintering by a factor 8 to 16 for the diffusion mechanisms.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: Herring 1950 (dimensional argument, exponents from memory, not read). Missing: a rule for which mechanism dominates for a given composition, particle size and temperature, which sets the exponent, and a bound for powders with size distributions.
- type: scaling law from similarity
- used: used in ceramic powder design
- mark: own
- source: prior

### R: Kepler conjecture: no packing of equal spheres in space has density above pi over the square root of 18, about 0.7405, the value of the face-centred cubic and hexagonal close packings. A computer-assisted proof was announced by Hales in 1998 and published in 2005, and a fully formal proof was completed in the HOL Light and Isabelle proof assistants by the Flyspeck project (2014, published 2017). The same bound caps the density of any compact of equal spherical powder particles; random close packing, about 0.64, is an observed value, not a proved bound.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: proven
- detail: from memory (Hales; Hales and coauthors, Forum of Mathematics Pi 2017), not read; I do not know of a formalisation in Lean. Missing for ceramics: nothing in the monodisperse case; the densest packings of spheres of two or more sizes are not known, which is the case in bimodal powder mixtures (next leaf).
- type: sharp bound with a formal proof
- used: used as the ceiling in powder compaction arguments
- mark: own
- source: prior

### R: Densest packing of spheres of two sizes in three dimensions: for most size ratios the maximum density of packings of large and small spheres is not known; proven results are for discs in the plane for specific size ratios, where only certain ratios admit a packing in which every small disc touches three large ones and all packings with that structure are densest. Bimodal powder mixtures, used to raise green density, therefore have no proved density ceiling.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: open
- detail: from memory (Kennedy 2006 and Heppes for plane discs with two sizes; the three-dimensional case is open), not read. Missing: the maximum density for binary sphere packings as a function of size ratio and number ratio, even for one fixed ratio (for example 0.414, where small spheres fit the octahedral holes).
- type: open optimisation in geometry
- used: used in ceramic powder blending, by heuristics
- mark: own
- source: prior

### R: Learning synthesisability from successes only: when records contain only successful syntheses (positives) and unlabeled candidates, a classifier trained to separate labeled from unlabeled examples ranks candidates in the correct order of the probability of being synthesisable if labeled examples are drawn independently of the features among all positives (the selected-completely-at-random assumption), and the probability itself is recovered only after dividing by the unknown labeling frequency, which is identifiable only under an additional irreducibility assumption (some region of feature space contains only positives); recall measured on held-out labeled examples estimates the true recall only under the same assumption.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: partial
- detail: Elkan and Noto 2008; Blanchard, Lee, Scott 2010 (from memory). S5 (read) states that recall is the standard measure and that its use rests on the assumption that the positive data are a representative sample of all positives, and runs a check on stability labels where full labels exist; a text-mined recipe set cannot be representative of unreported successes (S2: the best precursors found were absent from 19,488 recipes). Missing: a statement of what can be guaranteed when reporting depends on the chemistry (popular chemistries over-reported), and a use of the few datasets that contain failures (S3 releases a data set of 188 syntheses with positive and negative outcomes).
- type: identifiability limit of a learning problem
- used: used in synthesisability classifiers
- mark: in source
- source: S5

### R: Identifiability of a powder diffraction pattern: different crystal structures can have identical diffraction patterns (homometric structures, Patterson 1939), so the pattern alone does not fix the structure; for a mixture of known candidate phases, the phase fractions are uniquely determined by non-negative least squares exactly when the candidate patterns restricted to the support are linearly independent, and fail to be determined when two candidate patterns (or a combination of them) overlap in all peaks, as happens with substitution and site mixing, so a reported phase list is guaranteed only relative to the candidate list and a pairwise-separation margin between the candidate patterns.
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- status: partial
- detail: homometry is classical crystallography; the linear-algebra uniqueness statement is mine (standard rank argument; noise adds a margin requirement). Value notes elsewhere report critiques that automated analysis of autonomous laboratory results missed substitution and site mixing. Missing: a certificate of correct phase identification with a stated margin (ratio of pattern difference to noise) for a stated candidate set, and a treatment of solid solutions where the candidate set is continuous.
- type: identifiability and uniqueness condition
- used: used in Rietveld refinement and phase search, without certificates
- mark: own
- source: prior

## Link hints
- First-phase rule and energy budget with V-211: an autonomous laboratory that makes any predicted stable solid needs a predictor of the first-formed phase and of the driving force left for the final step.
- Five principles on the convex hull with V-578 and V-579: a recipe for any predicted material from precursors needs a theory of when hull geometry decides success.
- Stability as a linear programme and its error propagation with V-028: which predicted materials can be made begins with a certified stable-or-metastable decision.
- Metastable target by kinetic selection with V-028: the amorphous and nucleation limits on metastability remain heuristic.
- Positive-unlabeled identifiability with V-578 and V-028: synthesisability predicted from literature records is limited by reporting bias.
- Diffraction identifiability with V-212: identification of what a powder contains, with certificate relative to a candidate list.
- Onset temperature sensitivity with V-211: choosing heating schedules that avoid kinetic traps needs activation energies to a few percent.
- Liquid-assisted route with V-200: finite-temperature phase diagrams computed from the chemistry would predict useful eutectics.
- Sintering scaling and sphere diffusion laws with V-578: scale-up of a recipe by a factor of 1000 changes particle contact and size distribution.
- Kepler bound and binary packing with V-232: clay and ceramic powder compacts without collapse or cracking depend on packing density.
- Kirkendall relation with V-026: solid-state battery layers whose contact survives cycling are affected by void formation from unequal diffusion.
- Brouwer exponents with V-577: oxide electrolytes and cathodes whose carrier and vacancy concentrations are set in synthesis.

## Impressions
The most transferable results are the thermodynamic design rules of S1 to S3, because they are the first quantitative, tested attempts at a synthesis planning theory for solids, and their stated failure region (reaction energy shallower than about 70 milli-electron-volts per atom, comparable to thermal energy) marks where a different kind of theory is needed (kinetics, nucleation, transport). The missing mathematical object is a model in which the pairwise-interface sequence, the energy budget and the diffusion laws combine to give the product sequence and the time to completion with a bound; every ingredient exists as an exact law in its own model. The identifiability results (positive-only learning, powder patterns) are cheap to state and say what guarantees any data-driven planner can give: relative to the candidates and to the reporting process, not absolutely. The Kepler conjecture is included as a fully proven, formally verified statement of direct relevance to powder compacts, with its binary version open.

## Not covered
Metal-organic framework and zeolite synthesis (nucleation by modulators, reticular design); hydrothermal and solution routes (Pourbaix hull is held elsewhere); thin-film and vapour growth; mechanochemistry; molten salt and flux growth in depth; glass formation criteria; combustion synthesis; nanoparticle size control (handled in the nanoscience subfield). The supplements of S2 and S3 and the graph-based reaction network paper were not read.
