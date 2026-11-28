# CHEM.analytical.chromatography-and-separations: Chromatography and separations (result pass)

## Before reading
Separation science asks how to pull a mixture apart into its components, in a column, an array of obstacles or a process, and how well it can possibly be done. Its theory comes in five kinds. (1) Transport laws for the band broadening of a zone (Taylor-Aris and Golay dispersion, the van Deemter law, the kinetic limit that links plate number to pressure and time). (2) Combinatorial and statistical limits on how many components of a mixture can be resolved (peak capacity, statistical overlap, the product rule for two-dimensional systems and its undersampling and orthogonality corrections). (3) Exact solutions of nonlinear column dynamics (the theory of characteristics for competitive Langmuir adsorption, the triangle theory of simulated moving beds). (4) Thermodynamic ceilings (minimum work of separation, minimum stages by the Fenske equation) against which a process is judged. (5) Designed separators in which geometry does the sorting: deterministic lateral displacement (obstacle arrays), whose theory is geometric. Constructions and exact optima are wanted most. Already held in the parent note and not repeated: statistical overlap theory, the van Deemter optimum, the triangle theory of simulated moving beds, Kruskal uniqueness for three-way data. Before reading I recalled: Taylor-Aris and Golay equations, Snyder's linear solvent strength theory, the Knox-Saleem kinetic argument, the Rhee-Aris-Amundson solution of multicomponent Langmuir chromatography, Fenske's equation, the Davis-Stoll-Carr undersampling correction.

## Sources
- S1 | https://arxiv.org/pdf/0711.0347 (Heller and Bruus, A theoretical analysis of the resolution due to diffusion and size-dispersion of particles in deterministic lateral displacement devices, 2007) | read in full: no (read the abstract, introduction, the bifurcating flow-lane model, the opening of the diffusion model, the comparison to experiment and the whole conclusion; skipped the middle derivation of the escape probability) | critical diameter from the lane width and its diffusion correction | new leaves: 2
- S2 | https://arxiv.org/pdf/1404.1249 (Risbud and Drazer, Directional locking in deterministic lateral displacement microfluidic separation systems, 2014) | read in full: no (read the abstract, the introduction, the section on design constraints and resolution including the resolution inequality, and the whole summary; skipped the derivation of the periodicity condition and the figures) | exact geometric theory of obstacle arrays in a dilute limit | new leaves: 2
- S3 | https://arxiv.org/pdf/2509.01078 (Nag and Subramanian, Energy efficiency of hydrocarbon isomer separation via the Levi-Blow mechanism, 2025) | read in full: no (read the abstract, the introduction, the section on the thermodynamic minimum work and the whole conclusion; skipped the details of the three process models) | energy benchmark against the minimum work | new leaves: 3
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8695086/fullTextXML (Janta et al., Strategies towards simpler configuration and higher peak capacity with comprehensive multidimensional gas chromatography, RSC Advances 2021) | read in full: no (read the abstract, the introduction and the conclusion; skipped the experimental sections and results) | measured peak capacity versus number of separated compounds | new leaves: 1
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12903029/fullTextXML (Coimbra et al., CFD mechanistic modeling of a monolithic chromatography system: challenges and opportunities, ACS Omega 2026) | read in full: no (read the abstract, the introduction, the conclusions and the future trends; skipped the model sections) | state of modelling of designed porous beds | new leaves: 1
- S6 | https://arxiv.org/pdf/2412.00601 (Hall et al., Sphere packing on a quantum computer for chromatography modeling, 2024) | read in full: no (read the abstract and the introduction; skipped the quantum hardware sections) | packing of a column as maximum independent set | new leaves: 1
- S7 | search summary of a web search on peak capacity and two-dimensional limits (including the statements of Giddings and of Davis and Giddings) | read in full: no (search summary) | statistical limit: separating 95 percent of peaks would need a peak capacity of 20,000; two-dimensional capacity is the product under orthogonality | new leaves: 0

## Result leaves
### R: Critical diameter of deterministic lateral displacement (the obstacle-array separator in which particles above a critical size are bumped sideways and smaller ones follow the flow): in an array that repeats after N columns, the flow in a gap divides into N lanes of equal flow rate, and with a parabolic velocity profile the first lane has width w1 solving 3 (w1/g)^2 - 2 (w1/g)^3 = 1/N for gap width g, and the critical particle diameter is twice w1
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: S1 states the lane model (Huang et al. 2004; Inglis et al. 2006); the closed equation follows from integrating the profile u = 6 u0 (x/g)(1 - x/g) over the first lane, which I derived from the formulas in S1. Valid for a point-like particle, zero diffusion, parabolic gap profile; the empirical law of Davis (critical diameter about 1.4 g times the offset fraction to the power 0.48) is from memory.
- type: exact design formula in an idealised model
- used: sizing of obstacle-array devices for blood cells and particles
- mark: in source
- source: S1

### R: Diffusion shifts the critical size: for small particles in an obstacle array, Brownian motion lets particles escape bumping, so the observed critical diameter is larger than the lane-model value, by a factor of 2.1 to 3.4 for an array with period N = 100, and the lane model is replaced by an escape probability per bump that depends on the diffusion distance in the transit time, with a pure convective lower critical diameter and a diffusion-dominated upper one
- topic: CHEM.analytical.chromatography-and-separations
- status: partial
- detail: Heller and Bruus 2007: model validated against one experimental device (period N = 100) and compared with data of three earlier arrays; it explains the systematic deviation seen in several experiments. It treats particle size dispersion as a distribution of diameters. Missing: exact resolution and throughput limits with diffusion, and a validation across devices.
- type: correction to a geometric law by diffusion
- used: design of sub-micrometre separators
- mark: in source
- source: S1

### R: Directional locking theory: for a square array of circular obstacles in the dilute limit at zero Reynolds number and infinite Peclet number, a suspended particle moves like a point particle past an obstacle of effective radius equal to the critical offset at which collisions become irreversible, which yields a periodicity condition that gives the devil's staircase of migration angle versus forcing angle; the resolution between two species obeys |alpha - alpha'| <= b_c / (l sqrt(p^2 + q^2)) + b_c' / (l sqrt(p'^2 + q'^2)) and the best forcing angle lies between the first locking transitions of the two species
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Risbud and Drazer 2014, within the stated approximations; it gives constraints on the ratio of critical offset to lattice spacing and shows that for two species with single-step staircases the resolution reaches the maximum value pi/4. Not covered: dense arrays, non-spherical particles, inertia, diffusion.
- type: exact geometric design rule
- used: design of obstacle-array separators
- mark: in source
- source: S2

### R: Open: a transport model for obstacle-array and similar separators that includes finite Peclet number, hydrodynamic interactions at non-dilute packing and size dispersion, with provable resolution and throughput bounds for a stated size distribution, and the array geometry that attains them, down to virus and vesicle size
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: S1 and S2 each treat one ingredient (diffusion; dilute locking) and S2 states that the understanding had previously been "only heuristic". Missing: a combined theory with a certificate of optimality over array geometries (shape, spacing, lattice angle). I saw the existence of numerical studies on non-dilute breakdown only as a title.
- type: optimal design under diffusion
- used: no
- mark: own
- source: S1, S2

### R: Minimum work of separation: separating an ideal mixture isothermally at temperature T into pure components requires at least W = - R T sum x_i ln x_i per mole of mixture, which is R T ln 2 (about 1.72 kilojoules per mole at 298 kelvin) for an equimolar binary mixture, whatever the mechanism
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Classical thermodynamics; S3 uses 1.73 kilojoules per mole as the benchmark for neopentane and n-pentane. For real mixtures with non-ideal activity the bound changes; for separation to finite purity it is lower. The bound is attained only by reversible processes and says nothing about rate.
- type: thermodynamic ceiling
- used: benchmark for separation process design
- mark: in source
- source: S3

### R: Open: a physically realisable, scalable separation process of hydrocarbon isomers that comes within a small factor of the minimum work, with demonstrated purity; S3 estimates 39.4 kilojoules per mole for the Levi-Blow process (a directional mechanism combining a size-dependent diffusivity peak in zeolite pores with local heating), which is about 23 times the bound, against about 200 times for the Molex process and about 300,000 times for distillation
- topic: CHEM.analytical.chromatography-and-separations
- status: partial
- detail: The numbers of S3 are computed from simulation and thermodynamic data by the proposers of the mechanism, not from a pilot plant; it names pilot-scale demonstration as future work. Missing: independent verification and a theorem about how close a driven, local-heating separator can come to the bound. I also could not reconcile S3's count of about 400,000 distillation cycles with the Fenske equation (next leaf), so its comparison factors should be treated as unverified.
- type: proposal with an energy estimate against a ceiling
- used: no
- mark: in source
- source: S3

### R: Fenske equation: at total reflux the minimum number of equilibrium stages needed to take a binary mixture from composition x_B to a distillate x_D and bottoms x_B' of given purities is ln[ (x_D / (1 - x_D)) ((1 - x_B') / x_B') ] / ln(alpha), where alpha is the relative volatility, so the number of stages grows like 1 / ln(alpha) as alpha approaches one
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Classical (Fenske 1932). With purity 1 - 10^-8 at both ends the numerator is about ln(10^16), about 37; for relative volatility near 2.5 (my recollection for neopentane and n-pentane near room temperature) this is a few tens of stages, which is orders of magnitude below the 400,000 cycles that S3 quotes for distillation; I did not find out how S3 counts a cycle. The bound is for an ideal binary system at total reflux.
- type: stage-count limit
- used: distillation design
- mark: own
- source: prior

### R: Product rule and its limits for multidimensional separations: the peak capacity of a comprehensive two-dimensional separation is at most the product of the capacities of the two dimensions, reached only if the retention mechanisms are orthogonal and the first dimension is sampled often enough; undersampling the first dimension reduces the effective first-dimension capacity by a factor of the form sqrt(1 + c (sampling time / peak width)^2) with c about 0.21
- topic: CHEM.analytical.chromatography-and-separations
- status: partial
- detail: The product rule is stated in S7 (summary); the correction formula is from memory (Davis, Stoll and Carr 2008) and the constant is unchecked. S4 measured peak capacity 798 with 61 separated peaks in a 1 hour comprehensive two-dimensional run, and 9,198 with 107 separated peaks in a 25 hour comprehensive heart-cut run, so a twelve-fold capacity gain doubled the number of separated compounds, as the statistical overlap theory predicts. Missing: a rigorous version with a correlation between dimensions.
- type: capacity upper bound with sampling correction
- used: planning of two-dimensional methods
- mark: in source
- source: S4, S7

### R: Open: an orthogonality measure for two retention dimensions that provably predicts how many components of a given mixture will be resolved in a comprehensive two-dimensional separation, with a statement of when it fails
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: My formulation of a problem stated in the value pass. Current measures (correlation, bin counting, convex hull area) are heuristics that disagree; the retention maps are not random, so statistical overlap theory with random positions does not apply directly. Missing: a measure with a theorem linking it to the expected number of resolved peaks under a stated retention model.
- type: predictive measure with guarantee
- used: no
- mark: own
- source: prior

### R: Open: statistical overlap theory for designed (non-random) retention: for m components whose retention can be predicted with error sigma and adjusted in k tunable dimensions (temperature, gradient, solvent, column), the expected fraction resolved as a function of sigma, k and peak capacity, and the arrangement that maximises it
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: The classical Davis-Giddings result assumes random placement and gives a low resolved fraction at high saturation (S7: separating 95 percent of the peaks needs a peak capacity of 20,000); with predictable retention, peaks need not fall on each other, so the limit may be far weaker. Missing: the extension and an optimal arrangement theorem; related to the value pass leaf of a thousand-component separation.
- type: statistical limit with design freedom
- used: no
- mark: own
- source: S7

### R: Linear solvent strength theory: if the logarithm of the retention factor of a solute is linear in the solvent composition (log k = log k_w - S phi), then in a linear gradient the retention time, the peak width and the effective retention factor at elution have closed forms in terms of the gradient steepness b and S, so that the peak capacity of a gradient run is about t_G / (4 sigma) in terms of gradient time and mean peak width
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Snyder and Dolan, from the 1970s; recalled from memory and not seen in these pages. Valid only where the linear model holds (a fair approximation over a limited composition range, poor for large molecules with large S values and for strongly nonlinear retention).
- type: exact formulas within a retention model
- used: all gradient method development
- mark: own
- source: prior

### R: Open: the gradient or program shape (composition versus time) that maximises the smallest resolution between adjacent solutes, or resolves the largest number of solutes, in a given time, for a retention model with known solute parameters, with a proof of optimality of the shape (linear, piecewise linear or other) and an algorithm that returns it
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: Numerical optimisation is routine and local; no theorem is known to me about the global optimum for more than two solutes. This is an optimal control problem with a nonlinear retention model and inequality constraints, and the value pass leaf on unattended method development depends on it. Missing: a global optimisation with bounds.
- type: optimal control with a guarantee
- used: heuristic search in method development software
- mark: own
- source: prior

### R: Kinetic limit of a packed column: with Darcy flow, permeability proportional to particle diameter squared (divided by a flow resistance factor Phi of about 500 to 1000), a constant reduced plate height h and a free choice of particle size, the largest plate number achievable at pressure drop dP and dead time t0 for a mobile phase of viscosity eta is N = sqrt( dP t0 / (Phi eta) ) / h, independent of the particle size once it is chosen to run at the optimal velocity
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: My derivation from t0 = N^2 H^2 eta / (dP K) with K = d_p^2 / Phi and H = h d_p; it is the idealised version of the Knox-Saleem argument (1969) and of kinetic plots. It holds in the idealised model; real constants vary with velocity and column.
- type: scaling limit
- used: kinetic plots to compare columns
- mark: own
- source: prior

### R: Dispersion in tubes: for flow in a circular tube of radius a with mean velocity u and molecular diffusion constant D, the effective axial dispersion of a solute is D(1 + Pe^2 / 48) with Pe = u a / D (Taylor-Aris), and in open-tubular chromatography the plate height is H = B / u + C u with the Golay coefficient C = (1 + 6k + 11 k^2) a^2 / (24 (1 + k)^2 D_m) for the mobile-phase mass transfer term plus a stationary-phase term proportional to the film thickness squared
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Taylor 1953, Aris 1956, Golay 1958; recalled from memory and not seen in these pages. Valid for fully developed laminar flow, thin film and long times.
- type: exact transport law
- used: capillary gas chromatography, flow chemistry
- mark: own
- source: prior

### R: Open: a lower bound on band broadening for any bed geometry (random packing, ordered pillars, monoliths, printed lattices) at given permeability, and a proof that a designed geometry attains it; today the dispersion of a bed is found by simulating its geometry
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: S5 says very few models relate monolith geometry to separation performance, that detailed models are over-parametrised and costly, that verification is often overlooked and that scaling analysis could be a basis for simplification; S6 models packing as a maximum independent set problem (solved only for small instances on quantum hardware). Missing: a variational statement (minimum dispersion at fixed pressure drop and surface area) and an optimal geometry.
- type: geometric optimisation with a bound
- used: no
- mark: in source
- source: S5, S6

### R: Exact solution of multicomponent Langmuir chromatography: for competitive Langmuir adsorption of n components in an ideal column, the equations for a concentration front have an explicit solution by the method of characteristics (a transformation to roots of an algebraic equation in the 'h' variables), giving the full wave structure (rarefaction waves and shocks) for any initial and feed composition
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Rhee, Aris and Amundson (1970s); recalled from memory; the triangle theory held in the parent note is a consequence for the moving bed. It fails for non-Langmuir isotherms (bi-Langmuir, anti-Langmuir, mixed-mode), where the structure of waves is not generally solvable; whether a comparable explicit solution exists for broad isotherm classes is open.
- type: exact solution of a nonlinear conservation law system
- used: preparative and bioseparation design
- mark: own
- source: prior

### R: Open: alignment of chromatograms of the same unknown sample run under different conditions without mass spectrometry: given two peak lists related by an unknown monotone but non-linear retention map and with missed or extra peaks, the conditions on the data under which the peak correspondence is unique, an algorithm that finds it, and an error bound
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: Dynamic time warping and correlation optimised warping are heuristics; the problem is a constrained sequence alignment with a monotone warp and has a polynomial algorithm for known costs (dynamic programming), but uniqueness conditions and error bounds under noise are not known to me. Related to the value pass leaf on matching compounds across conditions.
- type: identifiability and matching with guarantee
- used: heuristics only
- mark: own
- source: prior

### R: Open: a statistical test that a chromatographic peak holds a single compound, from a multichannel detector signal (for example a diode array or mass spectrometer), with a stated detection limit for a hidden second component as a function of resolution, noise and spectral similarity, and a proof that the test controls false alarms
- topic: CHEM.analytical.chromatography-and-separations
- status: open
- detail: Peak purity is judged by spectral similarity indices; the underlying question is a rank test on a noisy matrix (rank one against rank two) with a structured, non-negative perturbation. Missing: power and false alarm theory in this setting and a lower bound on what is detectable at a given overlap; related to the parent leaf on Kruskal uniqueness which needs more than two modes.
- type: hypothesis test with guarantee
- used: heuristic indices
- mark: own
- source: prior

## Link hints
- Minimum work of separation and the isomer process open problem with V-088: a separation system with provably minimal energy
- Fenske and minimum-work ceilings with V-098: heat integration and utility networks proved optimal
- Directional locking theory and the beyond-dilute open problem with V-027: separators whose pore network or obstacle geometry is designed from a specification
- Bed dispersion lower bound with V-089: multiscale models of separation in porous systems with controlled error
- Bed dispersion lower bound with V-153: shapes generated with proved pressure drop and transfer
- Kinetic limit and Golay law with V-206: scaling a flow process by copying channels
- Statistical overlap with designed retention with V-575: predicting retention from structure so that a separation method is designed in advance
- Orthogonality open problem with V-570: models that transfer between columns and laboratories without recalibration
- Exact multicomponent Langmuir solution with V-559: purification processes designed from a model
- Optimal gradient open problem with V-100: automatic synthesis of a complete process from a reaction list, including the separation train
- Directional locking theory with V-265: sample-to-answer microfluidic diagnostics that sort cells and particles without a laboratory
- Co-elution test with V-570: spectral models and tests that stay valid across instruments

## Impressions
Separation science has a stock of exact transport laws and a few clean statistical limits, but the most transferable results are the geometric ones for designed separators: lane widths and the directional locking inequality give a closed design rule for sorting particles by size, and the open step (diffusion and dense arrays together, with an optimum over geometries) is a precise mathematical problem. The ceilings (minimum work, minimum stages) are classical, and the interesting open items are about reaching them. One page (S3) claims a process within about 23 times the thermodynamic bound; its comparison with distillation looks inflated against the Fenske equation, which made me trust its numbers less. The designed-retention extension of statistical overlap theory is the one clean new theory question in analytical separation: it asks whether a limit that is severe for random mixtures disappears when retention is predictable.

## Not covered
Gradient peak capacity beyond the linear solvent strength model; electrophoretic separations (isotachophoresis, field-flow fractionation); molecular imprinting and enantioseparation theory; membrane separation and nanofiltration models; Nernst-Planck transport in ion exchange; simulated moving bed with finite efficiency and non-Langmuir isotherms; stationary phase design from molecular dynamics. The Journal of Chromatography Open kinetic-limit tutorial found in search was not reachable and was not read.
