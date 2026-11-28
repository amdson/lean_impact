# CHEM.analytical: Analytical chemistry (result pass)

## Before reading
Analytical chemistry is the discipline of measuring what is in a sample, so its mathematics is that of measurement design and inference. The result types are: (1) identifiability and sample complexity (how many measurements, at what noise, determine the structure or concentration at all, with impossibility results below that); (2) inverse problems with ambiguity (the phase problem in diffraction, orientation and conformation in cryo-electron microscopy, molecular formula and fragmentation tree from a mass spectrum, distance constraints in nuclear magnetic resonance structure); (3) statistical error control for identification (target-decoy false discovery rate in mass spectrometry); (4) optimal design theory for instruments and separations (van Deemter optimum, peak capacity and statistical overlap, the triangle theory of simulated moving bed chromatography, time-optimal control of spin systems); (5) multivariate calibration (uniqueness of trilinear decompositions, the second-order advantage, consistency of partial least squares). Before searching I could list from memory: Kruskal's uniqueness condition; the Davis-Giddings statistical overlap theory; the Mazzotti-Storti-Morbidelli triangle theory; the decomposition of masses by dynamic programming and the NP-hardness of fragmentation trees; target-decoy competition and the knockoff filter; time-optimal control of coupled spins by Cartan decomposition; the Saxe NP-hardness of distance embedding; bispectrum invariants for shift-invariant signals; the Rife-Boorstyn variance bound for frequency estimation. During the unit the shared web search budget ran out after my search calls had been refused, so I made no searches for this unit; I read four papers whose arXiv identifiers I already knew (checked by fetching their abstract pages) and one Wikipedia page. Result leaves already held in the project and not repeated here: super-resolution threshold (RP-125), Fisher-information limit of single-molecule localisation (RP-688), phase retrieval from random measurements and rank-one recovery (RP-126, RP-282), independent component analysis identifiability (RP-555), compressed sensing (RP-124).

## Sources
- S1 | https://arxiv.org/pdf/1908.00574 | read in full: no (introduction, the sections on the method of moments and sample complexity (VI-A), and all of section VII on heterogeneity, verification and theoretical foundations read; the 2-D classification and image formation sections skimmed) | Bendory, Bartesaghi, Singer 2019: mathematical theory and challenges of single-particle cryo-electron microscopy | new leaves: 6
- S2 | https://arxiv.org/pdf/1705.09590 | read in full: no (abstract, introduction, section 3.1 to 3.2 on ambiguities and uniqueness, the low-resolution section, and the conclusion read; algorithms sections not read in detail) | Bendory, Beinert, Eldar 2017: Fourier phase retrieval, uniqueness and algorithms | new leaves: 5
- S3 | https://arxiv.org/pdf/1810.00226 | read in full: no (abstract, introduction, Proposition 2.1 and its statement, the discussion read; the autocorrelation derivation and appendices not read) | Bendory, Boumal, Leeb, Levin, Singer: reconstruction from cryo-EM micrographs without particle picking | new leaves: 2
- S4 | https://arxiv.org/pdf/1707.00943 | read in full: no (abstract and the first page of the introduction read; proofs not read) | Perry, Weed, Bandeira, Rigollet, Singer: sample complexity of multi-reference alignment | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Van_Deemter_equation | read in full: no (the equation, plate count and optimum velocity sections read; the later sections on derivation and applications not read) | van Deemter equation in chromatography | new leaves: 1

Search was not available for this unit (the shared search budget was exhausted), so no page was found by searching; the mass spectrometry, nuclear magnetic resonance, chromatography, sensors and chemometrics parts rest on memory (marked "own", source "prior").

Something a page overturned: I believed the sample complexity of cryo-EM (the number of particle images needed) was understood; S1 says it is an open question for the full problem and that the known results (second and third moments, 1/SNR^2 and 1/SNR^3) hold under idealisations (perfect particle picking, no contrast transfer function). Also, S2 contradicts the intuition that multi-dimensional phase retrieval, being almost always unique, must be solvable: no method provably recovers the signal there.

## Result leaves
### R: Particle picking is impossible at low signal-to-noise: when each micrograph contains a projection at an unknown place with probability q, any deterministic detector's probability of correct detection tends to at most max(q, 1 minus q) as the noise standard deviation tends to infinity, that is, no better than a constant guess, so structure reconstruction at low signal-to-noise must avoid detecting particles first.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Proposition 2.1 of S3 (Bendory, Boumal, Leeb, Levin, Singer); proof in an appendix not read.
- type: impossibility result for a pipeline stage
- used: motivates direct methods; not used in standard pipelines, which pick particles
- mark: in source
- source: S3

### R: Autocorrelation analysis for cryo-EM without particle picking: low-order autocorrelations of the micrographs are determined by the unknown 3-D volume's parameters (independent of the unknown positions), the volume is recovered by solving polynomial equations, in one streaming pass over the data; demonstrated numerically on simulated micrographs at signal-to-noise 1/16 and 1/64 for two molecules (TRPV1 and BPTI, resolutions around 14 to 24 angstroms).
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: partial
- detail: S3 describes a proof of concept; the authors list challenges (not read in detail). Missing: a uniqueness theorem for the 3-D model from autocorrelations in the cryo-EM setting, a proof that the nonconvex polynomial system is solved efficiently, and experimental data.
- type: algorithm design with numerical validation
- used: not used outside the field
- mark: in source
- source: S3

### R: Sample complexity of multi-reference alignment: for a generic signal subject to a latent cyclic shift and additive white noise, the number of observations needed to recover the signal is proportional to 1/SNR at high signal-to-noise ratio, rises to 1/SNR cubed at low signal-to-noise ratio (the estimation error of any method stays bounded away from zero when N times SNR cubed is bounded), because the lowest moment distinguishing generic signals is the third (the bispectrum); the same technique extends to a mixture of signals.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Perry, Weed, Bandeira, Rigollet, Singer (S4, abstract; proofs not read); the general statement is that the sample complexity is 1 over SNR to the power of the lowest moment that distinguishes signals (S1).
- type: sample complexity law with a moment exponent
- used: explains an effect seen empirically in cryo-EM for twenty years
- mark: in source
- source: S4

### R: Cryo-EM sample complexity under idealisation: for perfect particle picking and no contrast transfer function, the structure is determined by the third moment when rotations are uniformly distributed, so the number of images needed scales as 1/SNR cubed, and by the second moment for a generic non-uniform distribution of rotations, scaling as 1/SNR squared; the method of moments and invariant polynomials (such as the third-order bispectrum) give algorithms.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: partial
- detail: S1 section VI-A (citing the multi-reference alignment and cryo-EM moment results). Missing: the sample complexity of the full problem with the contrast transfer function, unknown shifts and estimated (not given) particle positions; whether the second-moment regime is computationally tractable (S1 raises information-computation gaps explicitly).
- type: sample complexity result and open information-computation gap
- used: used for XFEL moment-based methods in research
- mark: in source
- source: S1

### R: Open: the number of particles needed to reach a given resolution in cryo-EM for a given signal-to-noise ratio (sample complexity of the full problem), and whether the information-theoretic sample complexity is achievable by an efficient (polynomial time) algorithm for the cryo-EM problem, as for non-uniform rotation distributions where the second moment suffices.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: S1 section VII-C states both as open and unexplored. Missing: a theorem for the full model, and a reduction that proves computational hardness or an algorithm.
- type: open problem (statistical and computational limits)
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: recovery of the whole range of conformations of a flexible molecule from cryo-EM images with a guarantee. The heterogeneity problem is ill-posed as stated (N two-dimensional images cannot determine N three-dimensional structures); discrete models (a few volumes, easy to extend maximum-likelihood expectation maximisation) do not scale in the number of volumes and ignore correlations among states; continuous models assume a low-dimensional linear subspace (principal components) or manifold (diffusion maps) or rigid-domain motion; there is no consensus on the proper model.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: S1 section VII-A (read in full). Missing: identifiability conditions for the distribution of conformations (what structure on the family of volumes makes it determined by the image distribution), and a method with a recovery guarantee; the heterogeneous multi-reference alignment model gives a first step (S4).
- type: open problem (identifiability of a distribution over structures)
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: verification of a cryo-EM reconstruction with confidence intervals immune to systematic errors. There is no agreed computational verification; the current resolution convention (two half-data reconstructions agree up to some tolerance at a frequency) can be unsound if the same refinement procedure induces correlated blunders in both halves, tilt-pair validation works for intermediate resolution only, and in practice validation is by heuristics and experts' experience.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: S1 section VII-B (read in full): one procedure was proposed to assess the amount of overfitting in the map; establishing computational tools that provide confidence intervals immunised against systematic errors is stated as one of the remaining challenges. Missing: a statistical guarantee for the half-map resolution estimate under dependence introduced by refinement.
- type: open problem (error bars with a proof)
- used: not used outside the field
- mark: in source
- source: S1

### R: Common-lines synchronisation: the relative orientations of projections of a molecule are determined from common lines between pairs of images (Fourier slice theorem); at low noise the orientation estimation can be formulated as angular synchronisation over the rotation group, whose semidefinite relaxation is tight (returns the global maximum-likelihood solution) below a noise threshold.
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Bandeira, Boumal, Singer 2017 (tightness of the maximum-likelihood semidefinite relaxation for angular synchronisation, as cited in S2's reference list and S1; from memory for the statement). Missing: tightness for the rotation group of dimension 3 with outliers and heterogeneity at realistic noise, where S1 says that rotation estimation fails at low signal-to-noise.
- type: tight convex relaxation under a noise threshold
- used: used in cryo-EM ab initio initialisation research
- mark: own
- source: prior

### R: One-dimensional Fourier phase retrieval has non-trivial ambiguities: a complex signal with support length N has up to 2^(N-1) different signals with the same Fourier magnitude (obtained by flipping zeros of its z-transform in reciprocal pairs), besides the trivial ambiguities (global phase, shift, conjugate reflection); so Fourier magnitude alone does not determine a one-dimensional signal.
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Theorem 3.1 of S2 and its discussion (the number depends on the zeros of the true signal). The project already holds phase retrieval from random measurements (RP-126); this leaf is the deterministic Fourier case.
- type: ambiguity classification
- used: explains why crystallography needs extra information (atomicity, density modification)
- mark: in source
- source: S2

### R: Uniqueness in classical phase retrieval: almost every complex signal of support length N is determined (up to rotation) by its Fourier magnitude together with one temporal magnitude |x[N-1-l]| inside the support (l not equal to (N-1)/2; for the middle entry up to conjugate reflection too), and this cannot be improved by knowing all temporal magnitudes (explicit non-unique signals exist for every length); non-negativity alone does not give uniqueness; minimum-phase and sparsity priors give uniqueness for almost all signals or for all.
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Theorem 3.2 of S2 and the surrounding text (Beinert and Plonka). Missing: a stable algorithm; see next leaf.
- type: uniqueness theorem with sharpness
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: provable multidimensional Fourier phase retrieval. Almost all multi-dimensional signals are determined uniquely by their Fourier magnitude, but there is no method that provably recovers the signal, and the understanding of alternating-projection algorithms (Fienup-type, still the most popular) is limited; it is also not clear what maximal sparsity allows efficient and stable recovery from Fourier magnitude when all frequencies are available.
- topic: CHEM.analytical.crystallography-and-diffraction
- status: open
- detail: S2 conclusion (read). Missing: an algorithm with a recovery guarantee for two- and three-dimensional objects (crystal electron density), stability estimates, and convergence theory for alternating projections or charge-flipping iterations.
- type: open problem (provable algorithm for a generically unique inverse problem)
- used: alternating projection and charge-flipping are standard in diffractive imaging and crystallography without proofs
- mark: in source
- source: S2

### R: Low-resolution phase retrieval of sparse signals: an s-sparse signal can be recovered exactly from 2s squared minus 2s plus 2 low-pass Fourier magnitudes by a combinatorial algorithm, which is unstable in noise because of error propagation; with a few carefully designed masks exact recovery holds for sparse signals whose support is not clustered (a separation condition); the known methods for combined phase retrieval and super-resolution rely on inefficient semidefinite programs or lack theory.
- topic: CHEM.analytical.crystallography-and-diffraction
- status: partial
- detail: S2 (low-resolution paragraph and conclusion). Missing: an efficient, noise-stable algorithm with a guarantee for combined phase retrieval and super-resolution (the optical imaging case).
- type: recovery guarantee with a separation condition, algorithm gap
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: minimal measurement number for uniqueness in frequency-resolved optical gating (FROG, used to characterise ultrashort laser pulses), and theory for the algorithms used to estimate a signal from such measurements.
- topic: CHEM.analytical.crystallography-and-diffraction
- status: open
- detail: S2 conclusion states both. Missing: a uniqueness theorem with the minimal number of measurements and a convergence theory for the standard algorithms.
- type: open problem (uniqueness bound)
- used: FROG algorithms are used in laser laboratories
- mark: in source
- source: S2

### R: Open: provable identification of the phases present in a powder diffraction pattern when lattice parameters vary with composition (solid solution) and when sites are substituted or disordered. A three-dimensional diffraction pattern is collapsed to one dimension, so peaks overlap, and refinement against a library of reference patterns is a non-convex least squares problem; I know of no uniqueness theorem for mixed phases with continuous composition ranges.
- topic: CHEM.analytical.crystallography-and-diffraction
- status: open
- detail: From the project's capability list (V-212, which cites a critique that an autonomous laboratory analysis missed substitution and site disorder); I read no page on powder diffraction in this unit. Missing: identifiability conditions (which patterns determine the phase fractions and composition parameters uniquely) and an algorithm that returns a certificate or a list of all consistent explanations.
- type: open problem (identifiability with continuous parameters)
- used: not used outside the field
- mark: own
- source: prior

### R: Target-decoy false discovery rate control in mass spectrometry: if a search against the real database is accompanied by a search against a decoy (reversed or shuffled) database and each incorrect match is equally likely to be a target or a decoy, then the number of decoy matches above a score threshold estimates the number of incorrect target matches, and a target-decoy competition with a plus-one correction controls the false discovery rate (in expectation), in the same way as the knockoff filter.
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Elias and Gygi 2007 (method), and the connection to the knockoff filter of Barber and Candes 2015 and He and coauthors 2015 (from memory, not verified here). The guarantee depends on the decoy being exchangeable with incorrect targets, which fails for peptides with shared properties, post-translational modifications and very large search spaces. Missing: a guarantee that is valid when the exchangeability assumption holds only approximately, with a bound on the false discovery rate inflation.
- type: statistical error control by construction of a null
- used: standard in proteomics
- mark: own
- source: prior

### R: Molecular formula assignment from an accurate mass is a bounded knapsack decomposition problem solvable in pseudo-polynomial time by dynamic programming (decomposing a mass into integer multiples of element masses within a relative error), with the number of candidate formulas growing quickly with mass and error; the fragmentation tree of a small molecule (an explanation of the tandem mass spectrum by losses from a molecular formula) is a maximum colourful subtree problem that is NP-hard, and is solved by dynamic programming heuristics or integer programming in practice.
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Bocker and coauthors 2008 and 2009 (from memory, not verified here). Missing: an algorithm that determines the full structure of an unknown small molecule from its tandem mass spectrum with guarantees (fragmentation trees give the formula and a skeleton explanation only); the problem of generating all structures consistent with a spectrum with a bound on the list size is open.
- type: complexity classification with practical algorithms
- used: used in small-molecule identification software
- mark: own
- source: prior

### R: Time-optimal control of coupled spins: for two or more coupled spin one-half systems with fast local controls (radiofrequency pulses much faster than the coupling), the minimum time to realise a target unitary transformation is given by a geometric problem on the Lie group after a Cartan decomposition (a symmetric-space structure), with explicit time-optimal syntheses for two coupled spins (the transfer of coherence in a fraction of the 1/(2J) time of standard pulse sequences).
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Khaneja, Brockett, Glaser 2001 (from memory, not verified here). Missing: time-optimal solutions for larger spin networks with relaxation (cross-correlated relaxation-optimised pulses are known but without a general optimality theory) and design of pulses robust to inhomogeneity with a proved bound.
- type: optimal control synthesis theorem
- used: used in NMR pulse sequences (relaxation-optimised and optimal-control pulses)
- mark: own
- source: prior

### R: Distance geometry for NMR structure: determining 3-D coordinates from a set of upper and lower bounds on pairwise distances (from nuclear Overhauser effects) is NP-hard even when the target is a one-dimensional embedding of a weighted graph with exact distances (Saxe 1979), and rigidity theory characterises when the exact distances determine the structure uniquely (generic global rigidity, already held in the project as RP-306).
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Saxe 1979 and Moré and Wu 1997 (from memory); the embedding with noisy bounds is handled in practice by simulated annealing and torsion-angle dynamics without guarantees. Missing: an algorithm with an approximation guarantee for bounded-error distances with sparse data, or a certificate that a structure is uniquely determined by the observed restraints.
- type: hardness result for an inverse problem
- used: used implicitly; practical programs use heuristics
- mark: own
- source: prior

### R: Statistical overlap theory (Davis and Giddings 1983): in a separation with peak capacity n (the number of resolvable peaks) of a randomly composed mixture of m components, with saturation alpha = m over n, the expected number of single-component peaks is about m times exp(minus 2 alpha), so a complex mixture is resolved only when the peak capacity greatly exceeds the number of components; orthogonal two-dimensional separation multiplies peak capacities.
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: From memory (Poisson model of random retention times), not verified here. Missing: statements for non-random (structured) mixtures and a minimum peak-capacity bound for provably separating a given list of compounds.
- type: probabilistic limit of a designed measurement
- used: used for planning of comprehensive two-dimensional chromatography
- mark: own
- source: prior

### R: Van Deemter optimum: the plate height of a column as a function of mobile phase velocity u is H = A + B/u + C u (eddy diffusion A, longitudinal diffusion B, resistance to mass transfer C), minimised at the velocity square root of B over C, where H equals A plus twice the square root of B times C; the plate count is N = (retention time over peak standard deviation) squared, or 5.545 times (retention time over half-height width) squared; for open tubular columns (Golay equation) the A term vanishes.
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: S5 (Wikipedia, equation and optimum velocity read). The equation is a model whose coefficients are measured; missing: tight lower bounds on energy or time of separation for multi-component non-ideal mixtures (project capability V-088 notes these are unknown) and optimum gradient programs for several components.
- type: optimum from a rate-theory model
- used: used in column design and flow rate choice
- mark: in source
- source: S5

### R: Triangle theory of simulated moving bed chromatography: for a four-zone simulated moving bed with Langmuir adsorption isotherms, the operating parameters (the flow-rate ratios in the zones) that give complete separation of a binary mixture lie exactly in a triangular-shaped region of the plane of two ratios, whose vertices are given in closed form from the isotherm parameters; the same exact design for non-ideal or multi-component systems is not known.
- topic: CHEM.analytical.chromatography-and-separations
- status: proven
- detail: Mazzotti, Storti, Morbidelli 1997 (from memory, not verified here; derived from equilibrium theory for hyperbolic systems of conservation laws). Missing: exact regions for non-Langmuir isotherms, ternary mixtures and finite column efficiency with a proved bound on the loss of purity.
- type: exact design region by equilibrium theory
- used: used in industrial simulated moving bed design
- mark: own
- source: prior

### R: Kruskal's uniqueness condition and the second-order advantage: a trilinear decomposition of a three-way array (such as excitation-emission fluorescence data over several samples) into R components is unique (up to scaling and permutation) if the sum of the Kruskal ranks of the three factor matrices is at least 2R plus 2; this gives the second-order advantage in analytical chemistry, in which an analyte can be quantified in a sample containing unmodelled interferents without a calibration of the interferents.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Kruskal 1977 (uniqueness), Sanchez and Kowalski 1986 (second-order advantage), from memory; the project holds identifiability in independent component analysis (RP-555) but not this tensor result. Missing: uniqueness under noise with stability bounds, and necessary conditions that are not far from the sufficient one for realistic spectra (which are non-negative and highly collinear).
- type: uniqueness theorem enabling calibration without interferent models
- used: used in fluorescence and chromatography-mass spectrometry chemometrics (PARAFAC)
- mark: own
- source: prior

### R: Consistency of partial least squares calibration: in fixed dimension partial least squares regression is consistent, but when the number of variables (spectral channels) grows faster than the number of samples it is inconsistent unless the signal is sparse or the problem has low effective dimension, which motivates sparse variants; for linear sensor arrays the concentrations of k analytes are identifiable from the responses exactly when the sensitivity matrix has full column rank, and noise is amplified by its condition number.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: partial
- detail: Chun and Keles 2010 for the inconsistency in high dimension (from memory, not verified here); the identifiability statement for linear sensor arrays is elementary linear algebra. Missing: calibration-transfer theory: when a calibration made on one instrument can be transferred to another with a bound on added error from a small set of standards (no theorem known to me; the stops in the capability list V-134 and V-320 describe drift and per-device calibration).
- type: consistency result and open calibration-transfer problem
- used: partial least squares is the standard calibration method in near-infrared analysis
- mark: own
- source: prior

## Link hints
- Particle picking impossibility with V-523 and V-543: any pipeline step that thresholds noisy detections needs a stated failure bound; here it shows the step cannot work at low signal-to-noise.
- Heterogeneity identifiability with V-523: the open leaf is the guarantee wanted there.
- Verification with confidence intervals with V-543: error bars on every link of lineages is the same kind of statistical guarantee against systematic error.
- Multi-dimensional phase retrieval with V-212: a provable crystal structure or phase identification algorithm from diffraction intensities.
- Powder pattern identifiability with V-212 and V-199: states what must be proved about mixtures with continuous composition; crystal-form prediction needs the same.
- Sample complexity laws with V-114: recovery guarantees that count measurements and survive noise, with a moment-based exponent.
- Target-decoy exchangeability with V-488: a model that knows when it does not know needs a null with exchangeability; the approximate version is open.
- Time-optimal spin control with V-486: designed pulse sequences with a proved bound are the same control problem as in magnetic resonance imaging.
- Calibration transfer with V-134 and V-320: sensors that need no individual calibration require a transfer bound.
- Statistical overlap theory with V-088 and V-559: limits on separation design for mixtures and fermentation products.
- Triangle theory with V-088: exact design region for provably complete separation, to extend beyond Langmuir.
- Second-order advantage with V-274: damage identification in the presence of unmodelled disturbances.
- Fragmentation tree hardness with V-210: planning that matches what instruments can identify.
- Method of moments for cryo-EM with V-563: analog or streaming computation of the third moment with certified accuracy is a hardware-friendly route.

## Impressions
The strongest transferable block is the sample-complexity and ambiguity theory around cryo-EM and phase retrieval: crisp impossibility results (low signal-to-noise detection, 2^(N-1) ambiguity) with sharp uniqueness theorems, paired with open algorithmic guarantees (multidimensional phase retrieval, tractability of the second-moment regime, continuous heterogeneity). These are precise and could be stated for a prover. The design-theory leaves (van Deemter, statistical overlap, triangle theory, time-optimal spin control) are clean results with limited reach beyond their field and extensions that are open (non-ideal mixtures, spin networks with relaxation). The mass spectrometry, nuclear magnetic resonance and chemometrics leaves are from memory and were not checked against sources.

## Not covered
Electrochemical and optical sensor physics and response theory beyond identifiability; isotope-ratio statistics; chemical imaging; Raman and infrared spectral unmixing; electron crystallography and X-ray free-electron laser diffraction theory (serial femtosecond crystallography); protein structure prediction; quality assurance and metrology (uncertainty of measurement, GUM); ion mobility; two-dimensional NMR spectroscopy sampling theory and non-uniform sampling reconstruction guarantees (not read).
