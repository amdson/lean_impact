# MATH.mathphys: Mathematical physics and mechanics (result pass)

## Before reading
This subfield produces three kinds of result. (1) Rigorous derivations that link scales: from particles to kinetic equations, from microstructure to effective material laws, from a lattice model to a continuum. (2) Bounds and classifications for designed or idealised systems: elastic moduli bounds for composites, band-gap and scattering bounds, buckling and rigidity theorems, phase-transition thresholds in lattice models. (3) Structure theorems for quantum many-body systems: area laws, gap results, locality bounds, complexity results. Few are constructions in the engineering sense, but several bound what any construction can achieve, which is what a certificate needs. Note: web search budget ran out after one search, so most leaves are own recall; one source read.

## Sources
- S1 | https://arxiv.org/abs/2408.07818 | read in full: yes (abstract page only; theorem text not shown) | Deng-Hani-Ma long-time derivation of the Boltzmann equation from hard spheres | new leaves: 1

## Result leaves
### R: For a rarefied hard-sphere gas, the Boltzmann equation is the limit of Newtonian particle dynamics for as long as the Boltzmann solution exists (extending Lanford's short-time theorem).
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: proven
- detail: Deng, Hani, Ma (2024), long-time extension of Lanford 1975; the step from Boltzmann to fluid equations remains separate.
- type: scale-bridging derivation
- used: not used outside the field
- mark: in source
- source: S1

### R: Navier-Stokes-Fourier equations are derived from the Boltzmann equation in the small mean-free-path limit, with convergence proved for renormalised or smooth solutions and quantified error.
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: partial
- detail: Bardos-Golse-Levermore programme; Golse-Saint-Raymond for renormalised solutions; smooth-solution results with rates by Guo, Jang and others. Error constants not explicit.
- type: scale-bridging derivation
- used: not used outside the field
- mark: own
- source: prior

### R: Hypocoercivity: for a broad class of kinetic equations with a confining potential, solutions decay exponentially to equilibrium with explicit rate in terms of the potential's constants.
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: proven
- detail: Villani 2009; Dolbeault-Mouhot-Schmeiser 2015 give explicit constants. Underlies convergence rates for Langevin-type samplers.
- type: explicit rate of convergence
- used: sampling methods in statistics and molecular dynamics
- mark: own
- source: prior

### R: Landau damping for the Vlasov-Poisson plasma: small analytic or Gevrey perturbations of a stable homogeneous state relax to equilibrium without collisions, with a proved time rate.
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: proven
- detail: Mouhot-Villani 2011; Bedrossian-Masmoudi-Mouhot 2016 for Gevrey data. Sobolev-class data and the nonlinear inhomogeneous case beyond small data are open.
- type: stability threshold
- used: plasma theory (qualitative)
- mark: own
- source: prior

### R: The Boltzmann-Grad limit and Lanford's theorem for gases with long-range or soft potentials (inverse-power forces) are proved with the Boltzmann equation as limit.
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: open
- detail: Hard spheres and short-range cases done; cutoff-free long-range forces (Landau and Coulomb regime) not derived from particles.
- type: scale-bridging derivation
- used: not used outside the field
- mark: own
- source: prior

### R: Stability of the Boltzmann H-theorem rates: entropy production bounds (Cercignani conjecture) hold with a linear bound for hard potentials only after modification; the original linear bound is false for Maxwell and some cases.
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: partial
- detail: Bobylev-Cercignani counterexamples; Villani's entropy-production results; Desvillettes-Villani for smooth solutions. Sharp explicit constants missing.
- type: entropy decay rate
- used: not used outside the field
- mark: own
- source: prior

### R: Wave kinetic equation derivation: for random-phase nonlinear Schroedinger waves, the kinetic equation is derived rigorously up to times near the kinetic timescale.
- topic: MATH.mathphys.kinetic-theory-and-transport
- status: partial
- detail: Deng-Hani 2021-2023 (full derivation to kinetic time); extension to longer times and to other dispersive waves open.
- type: scale-bridging derivation
- used: not used outside the field
- mark: own
- source: prior

### R: Hashin-Shtrikman and Hashin-Rosen bounds: for a two-phase isotropic composite with given volume fractions, the effective bulk and shear moduli lie between explicit bounds, and the bounds are attained by coated-sphere and laminate constructions.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Hashin-Shtrikman 1963; attainment by Milton, Francfort-Murat, Lurie-Cherkaev. Full characterisation of the set of achievable moduli (G-closure) known for two phases in two dimensions.
- type: bound with matching construction
- used: composite design, materials software
- mark: own
- source: prior

### R: The set of effective elasticity tensors achievable by composites of given materials: complete characterisation for three or more phases and for anisotropic cases.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: open
- detail: G-closure problem solved only in special cases (two-phase conductivity, two-dimensional elasticity bounds partially). Milton's translation method gives bounds not always sharp.
- type: set of achievable properties
- used: not used outside the field
- mark: own
- source: prior

### R: Extremal bulk-modulus and extremal Poisson-ratio materials: there are microstructures (Milton-Cherkaev pentamode materials) that realise any positive-definite elasticity tensor with only one nonzero stiffness direction, built from a hierarchy of laminates.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Milton-Cherkaev 1995; realised later as printed lattices. Manufacturable simplifications are not covered by the proof.
- type: realisation theorem
- used: acoustic cloaking proposals, printed metamaterials
- mark: own
- source: prior

### R: Quantitative periodic homogenisation: error between the solution of an oscillating-coefficient elliptic equation and its homogenised limit is bounded by a constant times the period, with the constant explicit in ellipticity ratio and domain smoothness.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Avellaneda-Lin 1987 (regularity), Kenig-Lin-Shen 2012-14 (convergence rates), Gloria-Neukamm-Otto for random media. Boundary-layer and edge effects bound is the sharp part.
- type: error bound with explicit rate
- used: multiscale simulation codes
- mark: own
- source: prior

### R: Stochastic homogenisation with a quantitative corrector: for random coefficient fields with finite-range correlation, the effective coefficient is computed from a finite sample with error decaying at the optimal rate and with Gaussian fluctuations.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Armstrong-Kuusi-Mourrat (2019 monograph); Gloria-Otto 2011-12. Tells how big a representative volume element must be.
- type: sample-size bound
- used: representative volume element sizing in materials simulation
- mark: own
- source: prior

### R: Non-periodic homogenisation: effective behaviour of a lattice with a bounded density of missing bonds or random defects, with the macroscopic modulus a continuous function of defect density below a rigidity threshold.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: partial
- detail: Percolation-based rigidity thresholds known for central-force lattices (Maxwell counting, Thorpe; Jacobs-Thorpe); uniform bounds with explicit defect size for designed lattices not proved.
- type: threshold below which random defects are tolerated
- used: not used outside the field
- mark: own
- source: prior

### R: Gamma-convergence from discrete lattice energies to continuum elasticity: nonlinear lattice (atomistic) energies converge to a continuum energy with explicit convergence and Cauchy-Born rule validity conditions.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Friesecke-James-Mueller on plates (2002, 2006 plate and rod theories from three-dimensional elasticity); Braides-Gelli, Ortner-Theil for Cauchy-Born. Explicit mesh-to-geometry error bounds for finite samples partial.
- type: scale-bridging derivation
- used: atomistic-continuum coupling methods
- mark: own
- source: prior

### R: Rigorous derivation of thin-plate, rod and shell theories from three-dimensional nonlinear elasticity by Gamma-convergence, with a hierarchy of scalings.
- topic: MSC-74
- status: proven
- detail: Friesecke-James-Mueller 2002 (Kirchhoff plate), 2006 (von Karman); rods by Mora-Mueller; shells by Friesecke-James-Mora-Mueller and Lewicka-Mora-Pakzad. Gives a proof ground for buckling load formulas.
- type: dimension-reduction derivation
- used: not used outside the field
- mark: own
- source: prior

### R: Buckling imperfection sensitivity: for axially loaded cylindrical shells, worst-case buckling load under imperfections of given amplitude scales as a power of amplitude (Koiter 1945), and rigorous lower bounds with explicit constants exist only for special shell shapes.
- topic: MSC-74
- status: partial
- detail: Koiter asymptotics proved formally; rigorous lower bound valid for all imperfections up to a given size is not proved for cylinders. Engineers use empirical knockdown factors (NASA SP-8007, about 0.3 to 0.5).
- type: certified safe-load bound
- used: aerospace design uses empirical knockdown, not the theorem
- mark: own
- source: prior

### R: Existence and structure of the elastic energy minimisers with no knockdown: shells whose first buckling load is stable to imperfection (positive Gaussian curvature spherical caps and some doubly curved shells show small sensitivity).
- topic: MSC-74
- status: open
- detail: No theorem classifying shells by imperfection sensitivity; Koiter's classification is local (near the first bifurcation).
- type: classification
- used: not used outside the field
- mark: own
- source: prior

### R: Rigidity of origami and tensegrity frameworks: generic rigidity in two dimensions is characterised by the Laman count (every subset of edges within the 2n-3 bound), and in three dimensions the characterisation is open.
- topic: MSC-74
- status: partial
- detail: Laman 1970 (two dimensions, with efficient algorithm); Connelly-Whiteley, Maxwell counting; three-dimensional generic rigidity open. Flat-foldability of origami is NP-hard (Bern-Hayes 1996).
- type: combinatorial certificate of rigidity
- used: structural engineering software, protein flexibility analysis
- mark: own
- source: prior

### R: Rigid-foldability and non-jamming: a flat-foldable crease pattern (Miura-ori class) with generic parameters folds along a single-degree-of-freedom path from flat state, with a proved local-to-global condition for no branching at flat state.
- topic: MSC-74
- status: partial
- detail: Local flat-foldability: Kawasaki-Justin and Maekawa theorems; global single-path guarantee proved only for specific families (Tachi, Demaine-Tachi, Lang). General condition missing.
- type: local rule guaranteeing global property
- used: deployable solar panels
- mark: own
- source: prior

### R: Scattering and wave bounds: transmission through a finite stack of layers is bounded by Hankel-type or Fano-Bode limits on bandwidth times efficiency for passive linear devices, with the sum rule bounded by static polarisability.
- topic: MATH.mathphys.wave-propagation-and-scattering
- status: proven
- detail: Bode-Fano 1945-50; Miller et al. (2016) sum rules for absorbers; Rozanov limit on absorber thickness (2000). Bounds are met by designs only in special cases.
- type: fundamental performance limit
- used: antenna matching, absorber design
- mark: own
- source: prior

### R: Photonic band gap existence: periodic dielectric structures with high contrast in the coefficients open a band gap with width bounded below by explicit function of contrast, filling fraction and geometry in the high-contrast limit.
- topic: MATH.mathphys.wave-propagation-and-scattering
- status: partial
- detail: Figotin-Kuchment, Hempel-Lienau; high-contrast asymptotics (Cherednichenko, Cooper). Complete-gap three-dimensional design with proved width at moderate contrast not proved.
- type: gap existence with explicit width
- used: photonic crystal design (numerical)
- mark: own
- source: prior

### R: Unique continuation and stability for the inverse scattering and inverse conductivity problems: log or Holder stability estimates for recovering coefficients from boundary data, with the optimal stability exponent known.
- topic: MATH.mathphys.wave-propagation-and-scattering
- status: proven
- detail: Alessandrini 1988 (log stability, Calderon problem); Mandache 2001 (log is optimal); Stefanov-Uhlmann for travel-time tomography. Constants non-explicit in practice.
- type: stability estimate
- used: electrical impedance tomography, seismic imaging (qualitative)
- mark: own
- source: prior

### R: Limiting absorption and resolvent bounds: for a trapping-free obstacle, the solution of the Helmholtz equation at high frequency k obeys norm bounds growing at most linearly in k (nontrapping estimates), and the bound is sharp.
- topic: MATH.mathphys.wave-propagation-and-scattering
- status: proven
- detail: Morawetz 1961-75, Lax-Phillips, Vainberg; Galkowski-Spence for explicit constants in numerical analysis of high-frequency Helmholtz solvers. Underlies error control for finite element methods.
- type: explicit norm bound
- used: error estimates in wave solvers
- mark: own
- source: prior

### R: Area law for the ground state entanglement of a one-dimensional gapped quantum system: entanglement entropy is bounded by a constant depending on the gap and the interaction range, so matrix product states with polynomial bond dimension approximate the ground state.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Hastings 2007; Arad-Landau-Vazirani-Vidick 2013 for improved bound; efficient algorithm by Landau-Vazirani-Vidick 2015. Higher dimensions open.
- type: structural theorem enabling algorithm
- used: density matrix renormalisation group justification
- mark: own
- source: prior

### R: Lieb-Robinson bound: in a quantum lattice system with local interactions, influence of an operator spreads at most at a finite speed, with exponentially small leakage outside a light cone.
- topic: MATH.mathphys.wave-propagation-and-scattering
- status: proven
- detail: Lieb-Robinson 1972; Hastings-Koma 2006; Haah-Hastings-Kothari-Low 2018 (efficient local simulation of time evolution, optimal tight constants).
- type: locality guarantee
- used: simulation algorithms for quantum dynamics, quantum error correction thresholds
- mark: own
- source: prior

### R: Spectral gap of the Hamiltonian of a quantum many-body system is undecidable in general, but is decided in explicit families (frustration-free translation-invariant chains with local rule).
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Cubitt-Perez-Garcia-Wolf 2015 (undecidability for two-dimensional lattices); Bausch-Cubitt-Lucia-Perez-Garcia 2020; positive results for one-dimensional frustration-free chains (Knabe bound).
- type: undecidability and decidable families
- used: not used outside the field
- mark: own
- source: prior

### R: Knabe-type finite-size criterion: for a frustration-free local Hamiltonian on a line, a nonzero gap of a finite chain at a bounded length certifies a nonzero gap for the infinite chain.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Knabe 1988; Gosset-Mozgunov 2016 (improved, extended to other lattices); Lemm-Mozgunov 2019. A finite computation yields an infinite-size certificate.
- type: finite check certifying infinite system
- used: not used outside the field
- mark: own
- source: prior

### R: Gap and ground state of the two-dimensional Hubbard model at strong repulsion and moderate doping (superconducting order, stripes) are determined rigorously.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: open
- detail: Numerical consensus partly reached (Simons collaboration 2015, Zheng et al. 2017); no theorem. Half-filled Nagaoka ferromagnetism and Lieb's theorem at half filling are proven.
- type: ground state classification
- used: not used outside the field
- mark: own
- source: prior

### R: Pirogov-Sinai and Peierls-type phase-diagram results: for a lattice model with finitely many ground states and small perturbation, the low-temperature phase diagram is a small perturbation of the zero-temperature one, with explicit radius of validity.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Pirogov-Sinai 1975; Zahradnik 1984; Borgs-Kotecky. Radius constants rarely computed. Basis for proofs that a self-assembly model has a unique stable target at low temperature.
- type: stability of ordered phase
- used: not used outside the field
- mark: own
- source: prior

### R: Self-assembly in the abstract tile model: a target shape is built by a minimal set of tile types with matching Kolmogorov complexity bound, and tile-set size needed for an n by n square is Theta(log n / log log n).
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: proven
- detail: Rothemund-Winfree 2000; Adleman-Cheng-Goel-Huang 2001; Soloveichik-Winfree 2007 (program-size). Error-free assumption; kinetic error rates proved bounds only via proofreading blocks (Winfree-Bekbolatov 2003; Chen-Goel 2004).
- type: construction with optimal size and error-correction
- used: DNA tile design
- mark: own
- source: prior

### R: Ising and hard-core lattice models: the critical temperature of the two-dimensional Ising model and conformal invariance of its scaling limit are proved; three-dimensional critical exponents are unknown rigorously.
- topic: MATH.mathphys.homogenisation-and-the-mathematics-of-ma
- status: partial
- detail: Onsager 1944; Smirnov 2010 (conformal invariance); Chelkak-Smirnov. Three-dimensional bootstrap results are numerical.
- type: critical value and scaling limit
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Hashin-Shtrikman bounds with V-020: moduli bounds give a floor for lattices that tolerate defects
- Quantitative periodic homogenisation with V-021: error rate of finite samples against the unit cell prediction
- Stochastic homogenisation sample-size bound with V-021: representative-volume size
- Koiter imperfection sensitivity with V-087: buckling-safe constructions without knockdown
- Gamma-convergence plates, rods, shells with V-087: proved shell theory underlying buckling certificate
- Laman rigidity and flat-foldability with V-019: fold-out structures with no branching at flat state
- Pentamode realisation theorem with V-230: designed materials of extreme properties
- Rothemund-Winfree tile program size and proofreading with V-009: error rates of programmed assembly
- Pirogov-Sinai with V-050: unique stable target crystal at low temperature
- Pirogov-Sinai with V-012: no competing structures for patchy particles
- Bode-Fano and Rozanov limits with V-022: performance floor and ceiling for metasurfaces
- Photonic band gap high-contrast asymptotics with V-037: complete bandgap lattices
- Helmholtz resolvent bounds with V-176: error control for full-wave metasurface lens design
- Lieb-Robinson bound with V-001: locality used for error-correcting codes thresholds
- Knabe criterion with V-346: finite check certifying large analog simulator
- Area law in one dimension with V-325: classical simulation limits for Hubbard-type models
- Hubbard open problem with V-325: exact simulation of doped repulsive electrons
- Hypocoercivity with V-197: sampling convergence rates for long electrode simulations
- Alessandrini stability with V-123: error bound for tomographic state estimation
- Hilbert sixth problem result with V-089: multiscale separation models with controlled error

## Impressions
Most transferable: sharp bounds with matching constructions (Hashin-Shtrikman, Bode-Fano), finite-check-to-infinite-system certificates (Knabe, Lieb-Robinson), and quantitative homogenisation error rates, which bear on metamaterial certification, lattice defect tolerance and simulation error control. Buckling certificates are the largest gap with a record of attempts. Leaves are mostly own recall; the one source read concerns kinetic theory only.

## Not covered
Almost all web searching (budget exhausted): recent metamaterial, buckling, quantum many-body and self-assembly news not checked. Not covered: Navier-Stokes regularity, general relativity, integrable systems, quantum field theory, random matrix universality, spin-glass bounds (Parisi formula proved by Talagrand and Panchenko).
