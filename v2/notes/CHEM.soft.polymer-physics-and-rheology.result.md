# CHEM.soft.polymer-physics-and-rheology: Polymer physics and rheology (result pass)

## Before reading
This topic produces four kinds of result. (1) Exact solutions of idealised chain models (the Rouse and Zimm normal modes, phantom-network elasticity, the wormlike chain), which are clean theorems about designed or fitted objects and are often reusable for any network or tree. (2) Scaling laws and mean-field "tube" theory for entangled chains: plateau modulus, viscosity growing as roughly the 3.4 power of chain length, the exponential dependence of star-polymer viscosity on arm length. These are derived under stated assumptions and are not proofs. (3) Algorithms that turn a molecular recipe into a predicted flow response (the Branch-on-Branch and Time-Marching programs, slip-spring simulations) and the inverse of that map (infer molecular-weight distribution or architecture from rheology). (4) Precisely stated open problems: what an entanglement is, why entangled melts shear-band (or whether they do), what happens to rings, whether chain retraction faces a barrier. Existing leaves on this topic already cover Flory-Huggins, compatibilizers, first-principles tube theory, log-conformation schemes and self-avoiding walks, so I avoid those. Unaided I listed: Rouse modes on arbitrary graphs (viscosity as Kirchhoff index), double-reptation inversion, phantom network modulus, coil-stretch transition, Considere criterion, star viscosity, ring polymers, FENE existence theory. Searches then added the nonlinear-flow controversies, the multi-chain slip-spring programme, the unified entanglement-length formula and the non-uniqueness of the molecular-weight inversion.

## Sources
- S1 | https://arxiv.org/pdf/1505.02673 | read in full: yes (all text sections 1 to 4, reference list skipped) | Snijkers, Pasquino, Olmsted, Vlassopoulos 2015 perspective on entangled linear and branched polymers: tube-model successes and failures, shear banding, undershoots, extensional controversies | new leaves: 9
- S2 | https://arxiv.org/pdf/2603.27921 | read in full: no (introduction, sections 2 and 3, the parts on linear and nonlinear rheology and the conclusion read; applications and reference list skipped) | Masubuchi 2026 review of multi-chain coarse-grained models (primitive chain network, multi-chain slip-spring) | new leaves: 3
- S3 | https://arxiv.org/pdf/2001.01094 | read in full: no (abstract, introduction and the conclusion read; derivation and simulation details skimmed, two-column layout garbled) | Hoy and Kroger 2020 unified formulas for entanglement length, tube diameter and plateau modulus across chain stiffness | new leaves: 2
- S4 | https://arxiv.org/pdf/1708.02479 | read in full: no (abstract, introduction and the discussion and conclusion read; the middle sections on simulation methods skipped) | Michieletto, Marenduzzo, Orlandini, Turner 2017 review of ring polymers, threading and topological glass | new leaves: 3
- S5 | https://arxiv.org/html/2506.14926 | read in full: no (abstract, introduction, the uniqueness discussion and the conclusion read) | Pushkar et al 2025 inverse method for molecular-weight distribution from rheology; states non-uniqueness | new leaves: 2

## Result leaves
### R: Under the double-reptation picture with a step-function relaxation time (a chain of mass M relaxes completely at time tau(M) increasing with M and carries no stress before), the relaxation modulus is G(t) = G_N times the square of the weight fraction of chains with tau(M) greater than t, so the cumulative molecular-weight distribution is exactly the square root of G(t) over G_N; this inversion is exact and closed-form when G(t) is known at all times, and becomes non-unique and ill-posed for noisy or band-limited data
- topic: CHEM.soft.polymer-physics-and-rheology
- status: proven
- detail: Tuminello 1986 and des Cloizeaux's double reptation give the forward law; closed-form inversion follows by differentiation. S5 states that real data cover a finite frequency window, distinct distributions (for example a bimodal one and a broad unimodal one) give the same storage modulus within error, and its optimiser returns different solutions from different starts.
- type: exact inversion plus ill-posedness
- used: rheology-based molecular-weight characterisation of linear melts; not used where gel permeation chromatography is feasible
- mark: in source
- source: S5

### R: Open: a regularised inversion of rheology to molecular-weight distribution with a proved error bound that holds for finite-bandwidth data, quantifying how far two distributions with the same measured moduli can differ
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S5 adds constraints and smoothness penalties and obtains a unique minimiser in its setting but no bound on the distance between candidate distributions; false peaks appear when the number of resolved points grows. Missing: a stability estimate (Lipschitz or Tikhonov-type) linking data error and band limits to distribution error.
- type: stability estimate for an ill-posed inverse problem
- used: not used outside the field
- mark: in source
- source: S5

### R: Rouse dynamics of any Gaussian branched polymer or network: the relaxation modes are the eigenvectors of the graph Laplacian of the bead-and-spring graph, the relaxation times are the inverse nonzero eigenvalues times the friction over the spring constant, and the zero-shear viscosity contribution is proportional to the sum of inverse nonzero eigenvalues, which equals the Kirchhoff index (sum of effective resistances between all pairs of beads) divided by the number of beads; for a tree the Kirchhoff index equals the Wiener index (sum of path lengths between all pairs)
- topic: CHEM.soft.polymer-physics-and-rheology
- status: proven
- detail: The Laplacian-spectrum statement is Rouse theory applied to graphs (Gurtovenko, Blumen and others for dendrimers and networks); the identity between sum of inverse eigenvalues and resistance distance is classical graph theory (Klein and Randic 1993), and for trees resistance distance is path length. The consequence that viscosity of an unentangled branched molecule is a graph invariant and can be optimised over architectures is stated by me, not found in S1 to S5.
- type: spectral graph theory applied to polymer dynamics
- used: dendrimer and star viscosity formulas; the graph-invariant reading is not used in design practice
- mark: own
- source: prior

### R: Zimm model with preaveraged hydrodynamic interaction: the relaxation modes are the eigenvectors of a mobility-weighted Laplacian, the longest relaxation time grows as chain length to the power 3 nu and the intrinsic viscosity as chain length to the power 3 nu minus 1 (nu the swelling exponent); preaveraging is an uncontrolled approximation, and its effect on the exponents is checked only numerically
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Zimm 1956 solved the preaveraged problem exactly; the exact (non-preaveraged) Stokes-flow dynamics of a bead-spring chain is not solved. Missing: a bound on the error of preaveraging for relaxation times.
- type: exactly solved approximation
- used: dilute polymer solution rheology and light scattering
- mark: own
- source: prior

### R: Phantom network elasticity: for a network of Gaussian strands whose junctions fluctuate freely, the shear modulus is kT times the cycle rank (number of strands minus number of junctions plus one, per volume) and depends on no other topological detail; the affine network gives kT times the strand density; real networks fall between because trapped entanglements add an unknown contribution
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: James and Guth 1947 for the phantom result, a theorem for any connected graph of Gaussian springs. Missing: a derivation of the entanglement (topological) contribution to rubber modulus from the primitive-path picture with a stated error, the question S1 and S3 raise for melts.
- type: exact result plus open correction
- used: gel and elastomer design from crosslink density
- mark: own
- source: prior

### R: Tube-model prediction for star polymers: the zero-shear viscosity grows as the exponential of a constant (about 0.75) times the number of entanglements per arm, independent of the number of arms (for 4 to 32 arms), because stress relaxes only by arm retraction through the entropic barrier
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Pearson and Helfand 1984, refined by Milner and McLeish; S1 quotes the form with gamma prime of 0.75 and notes agreement with data on model stars. Not proved from microscopic dynamics; the constant is fitted.
- type: scaling law from a mean-field model
- used: design of branched additives in polyolefins
- mark: in source
- source: S1

### R: Hierarchical relaxation algorithms for branched polymers (Hierarchical model, Branch-on-Branch, Time-Marching Algorithm) predict the linear viscoelastic spectrum of arbitrary tree architectures from molar masses, branching topology and three measured numbers (entanglement modulus, entanglement molar mass and time, and a dilution exponent), with outer arms retracting first and relaxed material diluting the rest; they predict commercial low-density polyethylene and branched polyamides from reactor kinetics plus size-exclusion data
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: S1 gives them as the state of the art; two parameters are not fixed by theory: the fraction of tube diameter a branch point hops (1/40, 1/12 and 1 in the three programs) and the dilution exponent (1 or 4/3). Missing: a derivation or a bound fixing these, and a guarantee for architectures with branches on branches beyond the tested cases.
- type: algorithm without proved guarantee
- used: polyolefin processing models (BoB is freely available)
- mark: in source
- source: S1

### R: Open: determine which dynamic-dilution exponent (1 or 4/3) and which branch-point hopping fraction hold in hierarchical relaxation, with a derivation from chain statistics rather than a fit
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1 states that the extent and validity of dynamic dilution are questioned and that the branch-point hopping fraction differs by a factor of forty between the main programs; simulations and neutron scattering on branch-point regions are under way. Missing: an argument that fixes both numbers or shows they depend on chemistry.
- type: open parameter question
- used: not used outside the field
- mark: in source
- source: S1

### R: Convective constraint release stabilises the tube-model flow curve: in the Rolie-Poly approximation to the GLaMM model the steady shear stress against rate is monotonic (no stress maximum, so no constitutive shear-banding instability) when the constraint-release parameter beta exceeds a threshold that depends on the number of entanglements Z and on the viscosity ratio of solvent to polymer (about 0.3 at Z of 10 and 0.55 at Z of 50 when the Rouse viscosity is negligible); banding data at Z above 40 are consistent with beta about 0.5
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: S1 reproduces the parameter map from Adams, Olmsted and co-workers. Proved for the reduced constitutive model, not for polymer melts: beta is a fitted parameter. Missing: a molecular derivation of beta and a test with independent measurements.
- type: stability criterion for a constitutive model
- used: choice of constitutive models in simulation
- mark: in source
- source: S1

### R: Open: whether entangled linear melts shear-band intrinsically in a bulk constitutive instability, or only through edge fracture, wall slip and loading artefacts
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1 reports banding in velocimetry for Z above 40 and a repeat study that saw banding only under misalignment or with a wrapped edge, later found to have used lower molecular weight than quoted; calls for independent studies. Missing: agreed protocol and a model whose predictions separate the two causes.
- type: controversy needing a decisive test
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: a universal criterion for transient instability (stress overshoot leading to banding, necking or rupture) in start-up flows of entangled polymers, beyond the elastic argument that a falling stress with strain is a negative differential modulus
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1 notes recent criteria derived for Giesekus and Rolie-Poly models and the Marrucci-Grizzuti elastic argument; none is shown valid for general melts. Missing: a criterion in terms of measurable moduli that is proved sufficient and necessary for a stated class of models.
- type: stability criterion
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: whether chain retraction after a large step strain is free (as in the Doi-Edwards and GLaMM models) or faces a topological barrier, so that stress overshoot in shear is elastic yielding when an intermolecular gripping force is exceeded
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1 reports recent step-strain data where relaxation does not speed up at the Rouse retraction time, and Wang's proposal of a barrier; Sussman and Schweizer find an entropic barrier for rods. S1 says it has not been turned into a theory and must be reconciled with the Doi-Edwards over-orientation maximum. This overturns my assumption that Doi-Edwards stretch-relaxation was settled.
- type: mechanism question
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: explain the stress undershoot between overshoot and steady state at high rates in linear and branched polymers, and the second overshoot in combs with long arms
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1: the second overshoot is explained within the pom-pom model plus convective constraint release (first overshoot from branch orientation, second from backbone stretch with branch withdrawal), but the undershoot is seen systematically and is much larger than the GLaMM model predicts; elastic recoil does not explain it for combs.
- type: unexplained transient
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: explain why polystyrene melts, unlike concentrated solutions and unlike other chemistries, do not show extensional thickening at rates above the inverse Rouse stretch time, and test the proposal that monomeric friction falls and becomes anisotropic under strong stretch
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1: the interchain tube-pressure idea explained part but not the polystyrene-specific discrepancy; molecular dynamics of oligomers and slip-link simulations support the friction reduction; experimental verification is missing. A 2025 preprint proposes an entangled-to-packed crossover instead (seen only as a search summary).
- type: mechanism question
- used: matters for fibre spinning and film blowing models
- mark: in source
- source: S1

### R: Considere criterion: a filament under constant extension rate necks when the true stress derivative with respect to strain falls below the true stress, that is when the engineering stress passes a maximum; stable drawing of fibres and films therefore needs strain hardening faster than this, a necessary condition that is geometric and exact for a given constitutive law
- topic: CHEM.soft.polymer-physics-and-rheology
- status: proven
- detail: Classical (Considere 1885); S1 notes that rupture of highly entangled melts in extension has been explained as elastic yielding and that Fielding's calculation generalises Considere to a dynamic instability with molecular features. Missing: rupture criterion with proved sufficiency for a molecular model.
- type: stability criterion
- used: fibre spinning, film blowing, polymer drawing
- mark: in source
- source: S1

### R: Coil-stretch transition: a flexible polymer in steady planar extension unravels abruptly when strain rate times the longest relaxation time exceeds one half, with hysteresis between coiled and stretched branches when hydrodynamic interaction is included; in the finitely extensible dumbbell model the extensional viscosity grows by orders of magnitude at the transition
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: de Gennes 1974 gave the argument; the dumbbell model proves the threshold with fixed drag. Hysteresis arises from conformation-dependent drag and is shown in simulation and single-DNA experiments; a proof for bead-spring chains is missing.
- type: threshold with hysteresis
- used: drag reduction by polymer additives, enhanced oil recovery
- mark: own
- source: prior

### R: Global existence of weak solutions: for the finitely extensible nonlinear elastic (FENE) dumbbell model coupled to the Navier-Stokes equations (a kinetic model of dilute polymer solutions) global weak solutions exist for large data in two and three dimensions (Masmoudi 2013 for spring-force exponent large enough; Barrett and Suli for related models with regularised kernels), but uniqueness and smooth solutions for Oldroyd-B-type closures in three dimensions with large data are open
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Existence theory is established for these models; the blow-up question for Oldroyd-B (does the stress stay bounded) is open. Missing: a regularity theorem for Oldroyd-B in three dimensions.
- type: well-posedness theory
- used: justifies numerical methods in viscoelastic flow codes
- mark: own
- source: prior

### R: Ring polymers in melts do not show a rubbery plateau and relax by a power law that the tube model cannot describe; rings in dense solutions form hierarchical inter-ring threadings that percolate above a ring-size threshold, and a melt with a small fraction of pinned rings undergoes a liquid-glass transition at low volume fraction (a topological glass)
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: S1 and S4 report this from simulation and rheology; no proof and no analytical theory for the exponent. S4 proposes a model of a ring as a loop with mobile slip-links. Missing: an analytic relaxation law and the effect of ring size on the glass onset.
- type: simulation-supported phenomenon
- used: genome folding and DNA gel electrophoresis models
- mark: in source
- source: S4

### R: Open: a topological invariant for threading between a ring and a soft environment (other rings, dangling ends in a gel) that is defined when linking number is not, because threadings can disappear in time; and a detection algorithm for melts not embedded in a regular mesh
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S4 states that physical entanglements of this kind are hard to describe mathematically and lists generalisation of its mesh-based threading detection as the first open question. Missing: an invariant with a computable definition for arbitrary configurations and a stability under small motion.
- type: invariant needed
- used: not used outside the field
- mark: in source
- source: S4

### R: Unified entanglement formulas: with the Kuhn length l_K and packing length p, the plateau modulus per thermal energy equals the contour density divided by the square of the tube diameter, and its dependence on l_K over p interpolates between the three previously incompatible power laws (cube for loosely entangled flexible chains, square for semiflexible chains, power one plus epsilon for tightly entangled chains); maximal entanglement (smallest entanglement length) coincides with the onset of local nematic order
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Hoy and Kroger 2020 fit and justify the formulas with molecular dynamics, primitive-path analysis and scaling arguments over the whole isotropic range. Not proved; missing: a derivation of the crossover form from a model that is proved to reduce to each limit, and test on real polymers across stiffness.
- type: interpolating scaling law
- used: not used outside the field
- mark: in source
- source: S3

### R: Primitive-path analysis defines the tube diameter operationally as the thickness set by the shortest paths that chains can contract to with ends fixed and no crossings; it is computable from a simulated melt configuration (Rubinstein-Helfand construction, Everaers et al 2004, Kroger's Z1 code) but the definition depends on the contraction algorithm and on how ends and the periodic box are treated
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Provides the microscopic link from topology to the plateau modulus per S3 and S1; an algorithm-independent definition of an entanglement count with a proved bound on algorithmic variation is missing. S1 notes that concatenated and knotted rings are being used as a way to count entanglements without disentanglement.
- type: operational definition
- used: coarse-graining of melts in simulation
- mark: in source
- source: S3

### R: Multi-chain slip-spring model: dynamics of Rouse chains joined by slip-springs whose hopping, creation and destruction follow detailed balance with a defined free-energy functional, so that equilibrium is exactly the Boltzmann distribution of that functional; adding a repulsive term exactly restores Gaussian chain statistics; a variant limiting each bead to one slip-spring (Fermi-Dirac statistics) fails dynamically because sliding is blocked like an asymmetric exclusion process
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: S2 describes the construction (Uneyama and Masubuchi) and the failure of the one-per-bead variant; mapping rules to the Kremer-Grest model give quantitative predictions. Missing: a proof that the model converges to the tube model for dense slip-springs, and a thermodynamically consistent version for blends and copolymers (kinetics of slip-springs in inhomogeneous systems is nontrivial).
- type: model with thermodynamic consistency
- used: simulation of linear and nonlinear rheology, warpage predictions in injection moulding
- mark: in source
- source: S2

### R: Open: a single-chain closure for the relaxation modulus of entangled melts that accounts for the roughly 50 percent contribution of correlations between different chains, which multi-chain simulations find to be time-dependent
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S2 reports that interchain correlations contribute about half of the relaxation modulus in both the primitive chain network and slip-spring models, which is a fundamental difficulty for single-chain tube theory; the time-stress discrepancy of contour-length-fluctuation theory (inconsistent relaxation time and plateau modulus) is related. This contradicts the usual statement that tube theory is a mean-field theory whose neglected correlations are small. Missing: a theory predicting the interchain term.
- type: limitation of a closure
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: design of the molecular architecture (branch number, branch lengths, positions, polydispersity) of a polymer that realises a target set of linear and nonlinear rheological properties (viscosity, strain hardening, damping function, double overshoot), with a method that guarantees the target is reachable or not
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: S1 states that the precise roles of molar mass, branch number and distribution on each nonlinear phenomenon are not fully decoded, so designing macromolecules with desired performance remains a challenge; forward prediction exists for linear response only. Missing: an inverse map or a characterisation of the reachable set of response functions.
- type: inverse design
- used: not used outside the field
- mark: in source
- source: S1

### R: Sticky Rouse and sticky reptation for associating polymers: stress relaxation of chains with stickers of lifetime tau_s shows a plateau between the Rouse time of the segments between stickers and the sticker opening time, with terminal time set by the sticker lifetime times the number of stickers squared; vitrimers (exchangeable covalent networks) flow with Arrhenius viscosity above a topology-freezing temperature, with no general theory linking exchange rate to the full spectrum
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Leibler, Rubinstein and Colby 1991 for sticky reptation; vitrimer rheology is largely empirical. S1 notes functionalised polymers with hydrogen bonding as a huge area; S2 lists vitrimers as an inhomogeneous system the multi-chain model has not rigorously treated. Missing: theory of the viscoelastic spectrum from exchange kinetics and network topology with a bound.
- type: model with open extension
- used: supramolecular polymer and vitrimer design
- mark: own
- source: S1

## Link hints
- Rouse modes on trees (Kirchhoff index) with V-046: sequence and architecture to property map starts with an exact viscosity formula for unentangled branched molecules
- Rouse modes on trees with V-629: graph invariants for unentangled tail of the predicted branched-melt response
- Double-reptation inversion with V-841: machine-readable polymer records need a molecular-weight distribution recoverable from rheology
- Convective constraint release stability criterion with V-045: the monotonic-flow-curve condition is the stability part of a thermodynamically consistent flow law
- Hierarchical relaxation algorithms (BoB, TMA) with V-629: the recipe-to-flow predictor, which still needs fixed branch-point friction
- Considere criterion with V-095: necking condition constrains stable drawing and film blowing, a processing guarantee from a design model
- Architecture inverse design with V-049: design of chain architecture for target rheology parallels design for target morphology
- Multi-chain slip-spring with V-095: warpage prediction from molecular weight already shown; a proved version gives property guarantees
- Sticky Rouse and vitrimer theory with V-599: transient networks that store and return work
- Ring-polymer threading invariant with V-054: defect-line topology in liquid crystals needs the same entanglement-without-linking-number tool
- Phantom network modulus with V-055: stiffness-from-structure rule for gels
- Coil-stretch transition with V-089: polymer-containing flow models with controlled error

## Impressions
The most transferable results are the exact graph-theoretic ones (Rouse modes on arbitrary networks, phantom networks) because they are theorems about any designed topology, and they have not been used as optimisation targets. The tube-model family is a predictor with three or four unfixed parameters; every open leaf here is of the form "what fixes this parameter". The inverse problems (distribution from rheology, architecture from target response) are mathematically the best-posed open leaves: they are stability or reachability statements. Surprises: the claimed single-chain mean field is now said to miss half the modulus, and the shear-banding record rests on a few contested experiments.

## Not covered
Glass transition theories of polymers (held under other topics), crystallisation kinetics of polymers, polymer solutions near the theta point and polyelectrolytes, LAOS (large-amplitude oscillatory shear) analysis, the Doi-Edwards theory itself (held as an existing leaf), dielectric and neutron scattering inversion, and the 2025 entangled-to-packed extensional crossover paper (seen as a search summary only).
