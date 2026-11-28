# CHEM.materials.porous-materials-and-membranes: Porous materials and membranes (result pass)

## Before reading
Porous solids (zeolites, metal-organic and covalent organic frameworks, carbons) and membranes separate molecules by size, shape and affinity. The mathematics that bears on designing them falls into five groups. (1) Framework geometry and rigidity: a zeolite is a periodic network of corner-sharing tetrahedra that is exactly balanced between freedoms and constraints, so its flexibility comes from symmetry; counting folding mechanisms and the "flexibility window" is a rigidity-theory problem. (2) Nets and topology: classification and enumeration of periodic nets, including interpenetrating or entangled copies, and the rules that link a building block's symmetry to the nets it can make. (3) Equilibrium adsorption theory: single-gas isotherms, the prediction of mixtures from them (ideal adsorbed solution theory), and the corrections that frameworks which change shape require. (4) Transport: solution-diffusion, Maxwell-Stefan diffusion, composite (mixed matrix) membrane bounds. (5) Characterisation as an inverse problem (pore-size distribution, surface area). The parent note CHEM.materials.result.md already holds the permeability-selectivity trade-off (Robeson, Freeman) and the classification of periodic nets by transitivity (five regular nets, millions of hypothetical zeolites, no inverse-design theory); the engineering note ENG.chemical.result.md holds equilibrium theory of adsorption columns and the minimum work of carbon dioxide capture. None of these is repeated. Method note: five pages were read (see Sources); the classical statements in the transport and characterisation leaves are from memory and marked so.

## Sources
- S1 | https://arxiv.org/pdf/1109.5203 (Kapko, Dawson, Rivin, Treacy, "Density of mechanisms within the flexibility window of zeolites", 2011) | read in full: yes, except the last paragraph of the discussion. Read: abstract, introduction, method (compatibility matrix, null space, entropy formula), the whole results section, table of 25 extensively flexible frameworks | rigidity counting for zeolites and what flexibility means for viability | new leaves: 4
- S2 | https://arxiv.org/pdf/1910.07744 (Baburin, Power, Proserpio, "Isotopy classes for 3-periodic net embeddings", 2019) | read in full: no. Read: abstract, the whole introduction and its outline of sections. Not read: sections 2 to 10 with the proofs and enumerations | classification of entangled periodic nets | new leaves: 1
- S3 | https://www.osti.gov/pages/servlets/purl/2566376 (Daru, Anderson, Proserpio, Gagliardi, "Symmetry is the key to the design of reticular frameworks", accepted manuscript 2025) | read in full: mostly. Read: abstract, introduction, the workflow and validation sections (seven steps, dataset frequencies), the conclusion. Skipped: examples of specific frameworks and the supporting information | topology prediction from building-block connectivity and symmetry | new leaves: 2
- S4 | https://arxiv.org/pdf/1807.01487 (Fraux, Boutin, Fuchs, Coudert, "On the use of the IAST method for gas separation studies in porous materials with gate-opening behavior", 2018) | read in full: partly. Read: abstract, introduction, section 2.1 (the equations of the ideal adsorbed solution theory) and the opening of 2.2 (hypotheses). Not read: the osmotic theory section and the comparison on literature data | where the standard mixture-adsorption theory fails | new leaves: 3
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13304006/fullTextXML (Ma, Jiang, Man, Zhao and Du, "High-Performance Polymer-Based Membranes for CO2 Separation: Recent Advances and Perspectives", Membranes 2026, open access) | read in full: partly. Read: abstract, introduction, glassy polymer challenges, microporous polymers challenge paragraph, the mixed matrix membrane challenge and percolation paragraphs, the whole conclusions and perspectives. Skipped: rubbery polymers, facilitated transport, the tables and the reference list | what membrane researchers identify as the obstacles, and the percolation result | new leaves: 2
- S6 | search summaries only (two searches): on the permeability-selectivity bound (summary says Freeman's theory gives a slope that depends only on penetrant size ratios; I could not verify against Freeman's paper; an arXiv optimisation paper that mentions it, 2608.03045, was opened and found to contain no derivation) and on reticular topology prediction (summary says one workflow gives 72 possible topologies from connectivity numbers, that low-symmetry or flexible building blocks make prediction hard) | read in full: no (search summary) | background | new leaves: 0

Overturned by pages: (a) I expected the number of extensively flexible zeolites to be small and the flexibility window to be a curiosity. S1 reports that almost all of the 197 known zeolite frameworks have a flexibility window, that real structures sit at the low-density end of it, that 25 of 197 are extensively flexible (mechanisms growing in proportion to volume), and that only about 10 percent of the low-energy hypothetical zeolites in a large database have a window at all, so flexibility behaves as a screening criterion that low energy alone does not supply. (b) I expected the dominant selection rule for reticular frameworks to be geometric fit. S3 states that the workflow's key step is symmetry of the building blocks (with up to three symmetry groups per block because bonds stretch and twist) and that ranking falls back on how often each net occurs in databases, which biases it to the common nets (pcu most common), so the rule is partly statistical, not a theorem. (c) The earlier note said a mixed-matrix membrane surpasses the bound by filler properties; S5 adds that the jump appears only above the filler percolation threshold (30 to 50 percent by weight in one zeolite example) and warns that the many reports of passing the bound under ideal conditions are not backed by tests with mixed gas, high pressure and temperature cycling.

## Result leaves
### R: Every periodic three-dimensional framework has at least three infinitesimal folding mechanisms: a periodic truss of N joints with fixed bar lengths has 3N constraints and 3N plus 6 freedoms once the six unit cell parameters are free, so its compatibility matrix is rank deficient by at least 6; three of the null vectors are translations and the other three are not rigid rotations (they do not fit the lattice) and so are internal mechanisms, whatever extra symmetry the framework has. An aperiodic infinite framework gets no such guarantee. For idealised zeolites the tetrahedra are locally isostatic (six freedoms per tetrahedron, six constraints from the oxygens it shares), so extra flexibility comes only from redundancy created by symmetry (zeolites are non-generic frameworks).
- topic: CHEM.materials.porous-materials-and-membranes
- status: proven
- detail: Statement given in S1 with references to periodic rigidity (Borcea and Streinu; Ross, Schulze, Whiteley; Malestein and Theran for symmetric frameworks), not re-proved there. Missing: a count of mechanisms as a function of the space group and the Wyckoff positions of the framework (formula, not computation), which would let flexibility be predicted from topology.
- type: constraint counting for periodic frameworks
- used: used to analyse zeolite flexibility; the same count applies to architected lattices
- mark: in source
- source: S1

### R: Flexibility window (computed fact, not yet a theorem): idealised zeolite frameworks treated as periodic trusses with rigid tetrahedra and free oxygen joints can fold through a continuous range of densities without stretching any O-O bar. Almost all of the 197 known zeolite frameworks have such a window, real zeolites adopt the low-density end of it (where framework electrostatic energy is lowest), and only about 10 percent of the low-energy hypothetical zeolites in one large database have one when treated as pure silicates.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: S1 introduction and conclusion (the computations were done with a rigidity code and a geometry relaxation, GASP). Missing: a criterion on the net (not a computation per framework) that decides whether a window exists, and an explanation of why real structures at the low-density end are favoured, beyond the electrostatics argument.
- type: empirical regularity from rigidity computation
- used: proposed as a selection criterion for hypothetical zeolites
- mark: in source
- source: S1

### R: Growth of mechanisms with system size: for a framework with a flexibility window the number of folding mechanisms in a supercell of Nc unit cells grows like Nc to the power n over 3 with n between 0 and 3; bulk (extensive) flexibility is n equal to 3, surface mechanisms grow as Nc to the 2/3 and edge mechanisms as Nc to the 1/3. Of 197 known frameworks 25 are extensively flexible (for sodalite two mechanisms per unit cell asymptotically). When the framework is folded to the lowest symmetry (P1) only three mechanisms are guaranteed. In the examples the minimum-density state is also the maximum-symmetry state and all mechanisms pass through it, so the entropy from mechanisms is highest there.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: S1 results (Table I, figures 1 to 3). The rule that minimum density coincides with maximum symmetry and that every mechanism passes through that state is stated as general ("as a rule") but shown by examples only. Missing: a proof that the null space dimension is maximal at the symmetric configuration and a formula for the exponent n from symmetry.
- type: scaling law for mechanisms, supported by computation
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: designing a framework with a prescribed flexibility window, that is, choosing net and geometry so that the folding range gives pore openings in a stated interval, as a molecular valve or gate. Analysis methods exist (S1), but there is no construction from a target opening range to a net, and no statement of which nets give windows of a given width.
- topic: CHEM.materials.porous-materials-and-membranes
- status: open
- detail: Built from S1's closing remark that a window is "the hallmark of a viable zeolite framework" and a selection criterion; the design problem is my formulation. Missing: a map from net and symmetry to the range of density and pore window achievable, with a bound.
- type: inverse design problem for flexible frameworks
- used: not used
- mark: own
- source: S1

### R: Finiteness of periodic isotopy types: there are only finitely many periodic isotopy types (classes of linear 3-periodic nets that can be deformed into each other without bonds crossing, with the periodicity bases varying continuously) of nets with a given labelled quotient graph. Within that, the paper enumerates the 25 periodic isotopy classes of depth-one embedded nets with a single-vertex quotient graph, and classifies embeddings of n parallel copies of the pcu net (the interpenetrated structures common in coordination polymers) using Burnside's lemma for counting orbits and group-supergroup methods for the maximally symmetric ones.
- topic: CHEM.materials.porous-materials-and-membranes
- status: proven
- detail: Baburin, Power and Proserpio 2019 (S2, abstract and introduction; theorem 6.4 is the finiteness theorem; proofs not read). The paper itself says that the dynamics of entangled structures (deformations avoiding bond collisions, flexibility with constraints) has hardly been investigated. Missing: classification for general quotient graphs, and the connection to flexibility.
- type: finite classification of entangled nets
- used: a classification tool for interpenetrated framework materials
- mark: in source
- source: S2

### R: Open: predicting the degree of interpenetration (number of independent copies of a net that grow through each other) for a given net and linker length. Chemists treat it as a heuristic (longer linkers allow more copies), and the classification of the possible entangled arrangements (previous leaf) is finite, but no result links building block size to the number of copies that can fit, and S3 says its workflow does not handle interpenetration at all and fails in one case because of that.
- topic: CHEM.materials.porous-materials-and-membranes
- status: open
- detail: S3 conclusion for the failure; the packing question is my formulation (maximum number of non-intersecting translates of an embedded net, a packing problem for periodic graphs). Missing: a bound on the number of translates of a net that can be embedded without bond crossing in terms of edge length and vertex geometry.
- type: packing problem for periodic nets
- used: not used
- mark: own
- source: S3, S2

### R: Symmetry-and-connectivity filter for topology prediction: given the number of connection points and the point-group symmetry of each building block, the candidate nets are those in a catalogue whose vertex and edge sets have matching connectivity and site symmetry (allowing up to three related symmetry groups per block, since stretching or twisting raises or lowers symmetry); the candidates are ranked by how often each net occurs in databases. In the validation 61 nets occur at least 100 times in a computed database of hypothetical frameworks and 17 at least 1000 times; in the experimental set only 15 occur at least 100 times and only pcu more than 1000 times.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: Daru, Anderson, Proserpio, Gagliardi (S3). A necessary-condition filter plus a frequency prior, not a theorem; it correctly predicts known materials and finds some unknown phases, but it is biased towards common nets, does not treat interpenetration, rod-shaped or 1D-periodic blocks, and has no synthesis guarantee. Missing: a sufficiency statement (when a net is the unique minimum of an energy for given blocks) and a geometric-tolerance theory.
- type: necessary-condition filter with statistical ranking
- used: online tool, research use
- mark: in source
- source: S3

### R: Open: net selection as the minimiser of a model energy: for rigid building blocks of stated shape and a stated bond-bending energy, which net minimises the energy, and is it unique? Reticular design assumes the experimental net is determined by the blocks (S3 and the search summary of S6 say it is not an independent variable), but no theorem decides it, and small changes in block geometry or acidity are reported to flip the outcome.
- topic: CHEM.materials.porous-materials-and-membranes
- status: open
- detail: From S3 (known frameworks match some predictions, one fails) and S6 (search summary). Missing: a model class in which the minimising net can be computed (for example a tiling with edge-length and angle penalties, the minimal energy of an embedding of each candidate net) and a tolerance result.
- type: missing selection principle
- used: not used
- mark: own
- source: S3, S6

### R: Ideal adsorbed solution theory (IAST): given the pure-gas isotherms n_i(P) of each component on one adsorbent at fixed temperature, the adsorbed mixture at total pressure P and gas fractions y_i is found from the equality of spreading pressures, the integral of n_i(p)/p dp from 0 to P_i* being the same for all components, together with P y_i = P_i* x_i, the sum of x_i equal to one and the sum rule 1/n_total = sum x_i / n_i(P_i*). It rests on hypotheses of which the first is that the adsorbing framework is thermodynamically inert; it is reliable for small molecules and mixtures of similar apolar fluids, but it needs extrapolation of isotherms to high pressure when capacities differ a lot.
- topic: CHEM.materials.porous-materials-and-membranes
- status: proven
- detail: S4 section 2.1 (Myers and Prausnitz); S4 lists non-ideal adsorbed solution models and vacancy solution theory as extensions. Only the first of the three hypotheses was read. Missing: a priori error bound for the mixture prediction in terms of measured isotherm properties.
- type: exact equations given hypotheses
- used: yes, the standard tool for screening adsorbents for mixtures
- mark: in source
- source: S4

### R: IAST fails for flexible frameworks: for materials that open or breathe on adsorption (gate opening, breathing), the framework is not thermodynamically inert, the correct description is the osmotic ensemble (an adsorbed solution theory in which the framework state is a thermodynamic variable, called OFAST), IAST does not reproduce gate-opening in mixture adsorption, and on literature data it can overestimate selectivity by up to two orders of magnitude.
- topic: CHEM.materials.porous-materials-and-membranes
- status: proven
- detail: S4 abstract and introduction; the comparison with data and the OFAST derivation were not read. Missing: a general criterion that says from pure-gas data when IAST is safe, and a design rule for flexible adsorbents that gains selectivity in the osmotic theory rather than in IAST.
- type: failure of a standard theory
- used: corrects published claims of high selectivity in flexible frameworks
- mark: in source
- source: S4

### R: Open: certified prediction of mixture adsorption from single-component measurements with a stated error: IAST is exact only for an ideal adsorbed phase on an inert rigid framework; non-ideal extensions need fitted activity coefficients, and no result bounds the error of the prediction in terms of observed single-component data (the isotherms with their uncertainty), even for rigid frameworks.
- topic: CHEM.materials.porous-materials-and-membranes
- status: open
- detail: S4 states IAST's strengths and limitations qualitatively and lists extensions; the error-bound statement is my formulation. Missing: a theorem or calibrated test giving a bound on selectivity for a class of adsorbent and adsorbate pairs.
- type: missing error guarantee
- used: not used
- mark: own
- source: S4

### R: Mixed matrix membranes with percolating filler: below the filler percolation threshold the filler is isolated by polymer and the membrane stays limited by the polymer's trade-off, whereas above it a continuous filler path carries the transport; in one example high-aspect-ratio zeolite crystals at 30 to 50 percent by weight in a polyimide gave a sharp rise in performance with CO2/CH4 selectivity above 420 and CO2 permeability about 8280 Barrer and no decay over a year. Poor filler-polymer contact causes non-selective voids (Knudsen or viscous leakage) that destroy selectivity, and strong contact can block pores.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: S5, sections on mixed matrix membranes (the single experiment quoted by a review). Missing: a quantitative effective-medium theory with an explicit interface term that predicts the threshold loading and the selectivity, validated on mixed-gas data; S5 itself says systematic studies of interface stability under realistic conditions are absent.
- type: threshold phenomenon in a composite
- used: research use
- mark: in source
- source: S5

### R: Bound on an ideal mixed matrix membrane (own derivation, not found in S5): if the composite is isotropic, two-phase, with perfect interfaces and no defects, its permeability for each gas lies between the Hashin-Shtrikman bounds computed from the polymer and filler permeabilities and the filler volume fraction (the mathematics is that of conductivity of composites), so the selectivity of any such membrane is at most the ratio of the upper bound for the fast gas to the lower bound for the slow gas; the dilute-sphere Maxwell formula is the exact first-order result. Aligned fillers spanning the membrane reach the arithmetic-mean (Wiener) bound in the through-plane direction.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: From memory (Maxwell 1873; Hashin and Shtrikman 1962 for conductivity; transfer to gas permeability by the analogy of Fick and Ohm). The bound applies only to the ideal case S5 warns against assuming; interface resistance and defects are what the real membranes show. Missing: a bound that includes interface resistance and a selectivity bound that holds when both permeabilities depend on pressure (plasticisation).
- type: rigorous composite bound by analogy
- used: used as the standard comparison in mixed matrix membrane papers (Maxwell model)
- mark: own
- source: prior

### R: Multicomponent diffusion in pores obeys structure: with Maxwell-Stefan diffusivities (friction coefficients between each pair of species and between each species and the wall) the matrix of diffusion coefficients is symmetric and positive in the entropy-production sense (Onsager), the Fick diffusion matrix is the product of the inverse friction matrix and the matrix of thermodynamic factors, and its eigenvalues are real and positive; uphill diffusion of one component driven by another is allowed, yet the total entropy production stays positive.
- topic: CHEM.materials.porous-materials-and-membranes
- status: proven
- detail: From memory (Krishna and Wesselingh for the Maxwell-Stefan form in zeolites; Onsager reciprocity). Not on pages read. Missing: a closed prediction of mixture diffusivities from single-component data (exchange coefficients between unlike species are not determined by pure-component measurements) and a bound on membrane selectivity from the single-component fluxes.
- type: thermodynamic structure of the transport matrix
- used: yes, in modelling zeolite and framework membranes
- mark: own
- source: prior

### R: Largest free sphere and the pore limiting diameter are exactly computable for a rigid framework of hard spherical atoms: the Voronoi network (the vertices and edges of the Voronoi diagram of the atom centres) contains the centre of every locally largest empty sphere, so the largest included sphere and the largest sphere that can percolate through the framework are found in polynomial time by a shortest bottleneck path in that network, in two- and three-dimensional channel systems alike. Real frameworks need extra corrections for guest shape, flexibility and atomic radii.
- topic: CHEM.materials.porous-materials-and-membranes
- status: proven
- detail: From memory (computational geometry of Voronoi diagrams; the Zeo++ software of Willems and co-workers 2012). Not on pages read. Missing: the same for flexible frameworks (the pore limit varies along the flexibility window of the first leaves), for non-spherical guests, and a certified error from atomic radii uncertainty.
- type: exact geometric algorithm
- used: yes, in screening databases of frameworks
- mark: own
- source: prior

### R: Pore size distribution from an adsorption isotherm is an ill-posed inverse problem: the measured isotherm is the integral over pore width w of a local isotherm kernel (from density functional theory or molecular simulation) times the unknown distribution f(w), a Fredholm integral equation of the first kind, so small errors in the isotherm give large changes in f(w); regularisation (smoothness penalty, non-negativity) gives stable but model-dependent answers, and different kernels give different distributions from the same data.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: From memory (adsorption integral equation; Tikhonov regularisation applied by Ravikovitch, Neimark and others). Not on pages read. Missing: error bounds for the distribution with a stated kernel uncertainty and a statement of what is identifiable (moments or cumulative pore volume below a width are better determined than the shape).
- type: ill-posed inverse problem with regularisation
- used: yes, standard in porous material characterisation
- mark: own
- source: prior

## Link hints
- Periodic framework folding count and flexibility window with V-020 and V-359: architected lattices and a catalogue of printable structures need the same mechanism-count theory and the same symmetry-induced non-genericity.
- Flexibility window and gate opening with V-584 and V-027: frameworks that must stay stable in humid flue gas or be designed to a pore specification need a shape-change theory, since IAST screening overstates selectivity of flexible materials.
- IAST failure for flexible frameworks with V-096 and V-088: carbon capture cycles and separation systems designed from IAST data for flexible sorbents carry unquantified error.
- Mixed matrix percolation and the ideal Hashin-Shtrikman bound with V-027 and V-527: membrane design from a specification needs a bound with interface resistance, and a proved threshold.
- Symmetry-and-connectivity filter and net selection (open) with V-578 and V-579: a planner from target crystal to precursors needs to know which net the building blocks give.
- Finiteness of periodic isotopy types with V-189: assembly of large crystals from many parts where entangled copies compete with the target net.
- Interpenetration packing problem with V-027: pore volume is lost to a second copy; knowing the maximum copies prevents wrong predictions of porosity.
- Pore limiting diameter by Voronoi network with V-089: multiscale separation models need an exact pore geometry input with controlled error.
- Maxwell-Stefan structure with V-089 and V-262: diffusion models for membranes and artificial organs with consistent thermodynamics.
- Pore size distribution inverse problem with V-005 (analogy) and V-580: a certified error for what is inferred from an isotherm or diffraction pattern.

## Impressions
The strongest object is the periodic-rigidity account of zeolites: an exact counting statement (three guaranteed mechanisms), a clean selection hypothesis (a flexibility window is the hallmark of a viable framework, and only about a tenth of low-energy hypothetical zeolites have one) and a precise open question (a formula for the exponent in the growth of mechanisms from the space group). It is a result of a designed system that the machine-learning screens of hypothetical frameworks do not use. The mixture-adsorption theory is exact only for inert frameworks, and the largest source of error in screening flexible materials is a hypothesis, not a number. The membrane literature is practical, with few statements that can be checked by machine; the composite bound is the one place where an exact result would reduce guesswork. Net prediction is still heuristic: symmetry gives a necessary filter and the ranking comes from database frequency.

## Not covered
The Robeson and Freeman derivations (held in parent note, only seen as a search summary); carbon dioxide capture limits and column theory (engineering note); percolation theory (held); sorption kinetics and breakthrough curves; zeolite synthesis (structure-directing agents); water stability of frameworks; ionic-conducting and ion-selective membranes (desalination, aquaporin mimics); proofs inside the pages read.
