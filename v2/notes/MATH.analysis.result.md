# MATH.analysis: Analysis, differential equations and dynamical systems (result pass)

## Before reading
This subfield produces four kinds of result. (1) Well-posedness and uniqueness theorems: a given equation, or a given measurement of it, has exactly one answer, and sometimes how sensitively the answer depends on the data (the inverse-problems core). (2) Stability certificates: a function, an operator inequality or a root-location test that proves a dynamical system (ordinary, delay, partial, networked) returns to rest, and sometimes a computable margin. (3) Reduction theorems: homogenisation (a fine-scale pattern behaves like a uniform material, with an error bound), averaging and singular perturbation (fast parts can be replaced by their averages), and relaxation in shape optimisation (a shape problem is replaced by a convex problem over mixtures). (4) Sharp thresholds and rates: the sampling density, separation distance, or number of measurements below which recovery is impossible and above which an explicit algorithm succeeds. Most proven results are existence or uniqueness statements; constructive ones with explicit constants are rarer, and that gap is the main thing the later pairing step can use. Excluded: cryptography. Two things limited this pass: only one of ten planned web searches ran (the session search budget was exhausted), and the pages fetched were mostly unreadable. Most leaves are therefore marked own. Some topic ids are depth-two (MSC) because the three depth-three topics under this subfield cover only functional analysis, inverse problems and integral equations.

## Sources
- S1 | https://arxiv.org/abs/2606.10247 | read in full: yes (abstract page) | Uhlmann-Wang June 2026 claim on partial-data Calderon problem in dimension three; withdrawn after an error in an asymptotic expansion | new leaves: 1
- S2 | web search "Calderon problem breakthrough" (result summary only) | read in full: no | milestones of the Calderon problem: Calderon 1980, Sylvester-Uhlmann, Nachman, Astala-Paivarinta, Kenig-Sjostrand-Uhlmann, Kenig-Salo | new leaves: 2
- S3 | Springer, Durham and University of Washington Calderon survey PDFs | read in full: no (redirect, connection reset, unreadable PDF) | intended survey of Calderon problem | new leaves: 0

## Result leaves
### R: In dimension 3 or more, the map from boundary voltage to boundary current determines the conductivity of a body uniquely (Calderon problem), and in dimension 2 this holds for any bounded measurable conductivity bounded away from zero.
- topic: MATH.analysis.inverse-problems
- status: proven
- detail: Sylvester-Uhlmann 1987 (dimension 3 and up, smooth); Nachman 1996 and Astala-Paivarinta 2006 (dimension 2, rough conductivities).
- type: uniqueness of an inverse problem
- used: electrical impedance tomography research; not yet backed by a stable clinical algorithm
- mark: in source
- source: S2

### R: Recovering a conductivity from boundary data is only logarithmically stable, and no method can do better than that in general (error shrinks like one over the logarithm of 1 over the data noise).
- topic: MATH.analysis.inverse-problems
- status: proven
- detail: Alessandrini 1988 (upper bound on error); Mandache 2001 (matching exponential instability, so the logarithm is sharp).
- type: sharp stability rate
- used: tells imaging designers how much noise precision buys; seldom quoted outside the field
- mark: own
- source: prior

### R: Calderon problem with data on only part of the boundary, in dimension 3 or more, for arbitrary subsets of the boundary.
- topic: MATH.analysis.inverse-problems
- status: open
- detail: Known for the two boundary pieces of a specific geometry (Kenig-Sjostrand-Uhlmann 2007) and under concavity (Kenig-Salo). The June 2026 preprint claiming local uniqueness and a reduction to injectivity of a weighted X-ray transform was withdrawn because an expansion fails by cancellation.
- type: uniqueness with incomplete measurements
- used: not used outside the field
- mark: in source
- source: S1

### R: For piecewise-constant conductivity with a known finite number of pieces, recovery is Lipschitz stable (error proportional to data error), with a constant that grows very fast in the number of pieces.
- topic: MATH.analysis.inverse-problems
- status: partial
- detail: Alessandrini-Vessella 2005; Beretta-Francini and coauthors extended it. Missing: constants small enough to use for designing electrode layouts.
- type: stability with explicit constant
- used: not used outside the field
- mark: own
- source: prior

### R: A fast reconstruction algorithm for the two-dimensional Calderon problem (the D-bar method) that is proven to recover the conductivity from exact data, and is stable once the data are cut off in a controlled way.
- topic: MATH.analysis.inverse-problems
- status: proven
- detail: Nachman 1996; regularisation analysis by Knudsen, Mueller, Siltanen and coauthors. Missing: guarantees for finitely many electrodes and noise on real devices.
- type: reconstruction algorithm with proof
- used: lung imaging prototypes
- mark: own
- source: prior

### R: A function on a surface with a convex boundary and no trapped geodesics (a simple surface) is determined by its integrals along all geodesics, and so is a tensor field up to the obvious ambiguity. The distance between boundary points determines the metric (boundary rigidity) in dimension 2.
- topic: MATH.analysis.integral-equations-and-transforms
- status: proven
- detail: Pestov-Uhlmann 2005 for simple surfaces. Open in dimension 3 and up for general simple manifolds (Michel conjecture); proven there under extra conditions such as foliation by convex hypersurfaces (Stefanov-Uhlmann-Vasy 2017-2021).
- type: injectivity of a transform
- used: travel-time seismic imaging theory
- mark: own
- source: prior

### R: Compressed sensing recovery guarantee: a sparse signal of s nonzero entries in dimension n is recovered exactly, and stably under noise, by convex minimisation from about s log(n/s) random linear or random Fourier measurements, and fewer cannot work.
- topic: MATH.analysis.inverse-problems
- status: proven
- detail: Candes-Romberg-Tao 2006 and Donoho 2006; optimality of the measurement count by Foucart and coauthors. Missing: guarantees for the structured (non-random) sampling used in real scanners are only partial.
- type: threshold for recovery
- used: accelerated magnetic resonance imaging, some radar
- mark: own
- source: prior

### R: Super-resolution threshold: point sources on a line closer than about 1 over the highest measured frequency cannot be stably separated, and sources further apart than about 2 over that frequency are recovered exactly by convex minimisation.
- topic: MATH.analysis.inverse-problems
- status: partial
- detail: Candes-Fernandez-Granda 2014 (upper constant 2, later reduced), Moitra 2015 (matrix-pencil method, sharp-order stability). The exact constant between the two sides is not pinned down in higher dimension.
- type: separation threshold
- used: microscopy, radar processing
- mark: own
- source: prior

### R: Phase retrieval (recovering a signal from the magnitude of its Fourier-type measurements): there are efficient algorithms with proofs from random measurements, but stability fails in infinite dimension: no stable reconstruction exists for general function spaces.
- topic: MATH.analysis.inverse-problems
- status: partial
- detail: PhaseLift (Candes-Strohmer-Voroninski 2013), Wirtinger flow (Candes-Li-Soltanolkotabi 2015); instability by Cahill-Casazza-Daubechies 2016 and Alaifari-Daubechies-Grohs-Yin 2019. Missing: guarantees for the structured measurements in real optical setups.
- type: algorithm with guarantee and impossibility result
- used: X-ray and electron diffraction imaging
- mark: own
- source: prior

### R: A neural network cannot in general be both accurate and stable for an inverse problem: there are problems where stable and accurate networks exist but no training algorithm can compute them, and trained image-reconstruction networks have been shown to be unstable to tiny perturbations.
- topic: MATH.analysis.inverse-problems
- status: partial
- detail: Antun-Renna-Poon-Adcock-Hansen 2020 (instability observed); Colbrook-Antun-Hansen 2022 (computability limits proved). Missing: a certified-stable learned reconstruction for a clinically used operator.
- type: impossibility with matching open construction
- used: debated in medical imaging
- mark: own
- source: prior

### R: Tikhonov regularisation (and iterative regularisation) converges at proven rates when the true solution satisfies a source condition, with the regularisation weight chosen from the noise level by the discrepancy principle, and without knowing the noise level by a posteriori rules with weaker guarantees.
- topic: MATH.analysis.inverse-problems
- status: proven
- detail: Tikhonov, Morozov, Engl-Hanke-Neubauer 1996; Bayesian version with posterior contraction rates by Stuart 2010 and Nickl 2023.
- type: parameter choice rule with a rate
- used: widely in imaging and geophysics
- mark: own
- source: prior

### R: Using an optimal-transport distance between measured and simulated waveforms makes the misfit convex with respect to time shifts and dilations of the signal, avoiding local minima in wave-speed inversion for those families; for general model changes no guarantee exists.
- topic: MATH.analysis.inverse-problems
- status: partial
- detail: Engquist-Froese 2014 and Yang-Engquist-Sun-Hamfeldt 2018. Missing: any global convergence guarantee for full waveform inversion with realistic data.
- type: convexity of a misfit
- used: seismic exploration research
- mark: own
- source: prior

### R: Exact controllability and observability of waves: waves in a domain can be steered to rest from boundary or interior actuation exactly when every ray bouncing in the domain meets the actuator region in a fixed time (geometric control condition).
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Bardos-Lebeau-Rauch 1992 (sufficiency, and necessity for smooth cases); Carleman-estimate methods for parabolic and degenerate cases (Fursikov-Imanuvilov 1996).
- type: control condition checkable from geometry
- used: not used outside the field
- mark: own
- source: prior

### R: A discretised Lyapunov-Krasovskii functional gives necessary and sufficient stability tests for linear delay systems, converging as the discretisation is refined, and an exact stability chart (stability crossing curves in the delay-parameter plane) can be computed for systems with several delays.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Gu 1997-2003 (discretised functional), Gu-Niculescu-Chen and Sipahi-Olgac 2005 (crossing curves). Missing: computable bounds for systems with many states or time-varying delay.
- type: exact stability test
- used: machining, network and process-control delay analysis
- mark: own
- source: prior

### R: Semi-discretisation of delay equations with periodic coefficients converges to the true stability boundary, giving stability lobe charts for milling chatter with proved convergence.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Insperger-Stepan 2002 and later proofs of convergence; extension to uncertain tool parameters is open.
- type: convergent stability chart
- used: milling stability lobes in machining software
- mark: own
- source: prior

### R: Converse Lyapunov theorems: every asymptotically stable system has a smooth Lyapunov function, but there is no general algorithm that computes one with a guarantee. Methods with guarantees exist for restricted classes: sum-of-squares for polynomial systems, continuous piecewise-affine functions by linear programming, and neural functions checked by an exact solver.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: partial
- detail: Massera 1956, Kurzweil 1956, Lin-Sontag-Wang 1996 (existence); Parrilo 2000, Giesl-Hafstein 2015, Chang-Roohi-Gao 2019 (computation). Missing: scalable certified computation for systems above a few dozen states.
- type: certificate existence versus computation
- used: aircraft and robot controller verification at small scale
- mark: own
- source: prior

### R: Small-gain theorems for networks: a network of subsystems that are each input-to-state stable is stable if the loop gains composed around every cycle are below one.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Jiang-Teel-Praly 1994 (two systems), Dashkovskiy-Ruffer-Wirth 2007 (networks). Missing: gains that can be measured at one device's own terminals for power-electronic devices.
- type: local rule guaranteeing a global property
- used: control of interconnected plants
- mark: own
- source: prior

### R: Integral quadratic constraints: a feedback loop of a known linear system with an uncertain or nonlinear element is stable if a frequency-dependent matrix inequality holds, checkable by convex programming.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Megretski-Rantzer 1997; applied to neural-network controllers by Fazlyab and coauthors 2019. Missing: tightness for large networks and for time-varying delay.
- type: stability test by convex programming
- used: robust control design, aircraft certification studies
- mark: own
- source: prior

### R: Contraction analysis: a system whose Jacobian is uniformly negative in some state-dependent metric forgets its initial condition exponentially, and so any two trajectories converge; the metric can be searched by convex programming.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Lohmiller-Slotine 1998, Aminzare-Sontag 2014. Missing: systematic metric construction for hybrid and delayed systems.
- type: stability certificate by metric
- used: observer and synchronisation design
- mark: own
- source: prior

### R: Averaging and singular-perturbation theorems with explicit bounds: when a fast variable relaxes much faster than the slow one, solutions of the full system stay within an explicit distance of the reduced system for times up to one over the small parameter, with a computable smallest timescale ratio.
- topic: MSC-34
- status: partial
- detail: Tikhonov 1952, Fenichel 1979, Khalil's textbook bounds. Missing: tight timescale-ratio thresholds for networks of many controllers.
- type: threshold below which separation of timescales is safe
- used: cascaded control design
- mark: own
- source: prior

### R: Exponentially long stability of nearly integrable Hamiltonian systems: motion stays near its starting actions for times exponential in one over the perturbation size (Nekhoroshev estimate).
- topic: MSC-37
- status: proven
- detail: Nekhoroshev 1977; Poschel 1993 for the explicit exponents. Missing: explicit constants for specific designed systems such as magnetic field lines in confinement devices.
- type: long-time stability bound
- used: celestial mechanics; not used for engineering confinement design
- mark: own
- source: prior

### R: Quantitative stochastic homogenisation: a medium with random fine-scale coefficients behaves like a uniform one, and the error in the homogenised solution and in the effective coefficients decays at an optimal rate (the square root of the cell count) for sample sizes with explicit constants.
- topic: MSC-35
- status: proven
- detail: Gloria-Otto 2012; Armstrong-Kuusi-Mourrat 2016-2019 (optimal scaling and large-scale regularity). Missing: constants usable for a specific manufactured sample.
- type: error bound for coarse-graining
- used: composite and porous-media modelling in software, with rules of thumb
- mark: own
- source: prior

### R: Periodic homogenisation with boundary layers: for a lattice of finitely many cells, the effective model plus a boundary-layer corrector predicts the response with error that shrinks as the cell count grows, with the corrector computable from a single cell problem.
- topic: MSC-35
- status: partial
- detail: Bensoussan-Lions-Papanicolaou 1978; Allaire-Amar, Gerard-Varet-Masmoudi 2011 (boundary layers). Missing: bounds for lattices with defects or strong contrast between phases.
- type: error bound for coarse-graining with boundary
- used: not used outside the field
- mark: own
- source: prior

### R: Bounds on effective properties of composites: for two materials mixed in fixed proportions, the effective conductivity lies between Hashin-Shtrikman bounds, attained by explicit nested coated-sphere or laminate microstructures. The full set of attainable effective tensors (G-closure) is known for two-phase conductivity and not for three-dimensional elasticity.
- topic: MSC-35
- status: partial
- detail: Hashin-Shtrikman 1963; Tartar and Murat 1985, Lurie-Cherkaev 1984, Francfort-Murat 1986 (translation method, G-closure for conductivity); full three-dimensional elasticity G-closure is open.
- type: bound with matching construction
- used: composite design rules of thumb
- mark: own
- source: prior

### R: Relaxation of shape optimisation: a minimum-compliance structure design problem has no optimal shape in general, but its relaxation over mixtures of material and void (laminates) is a convex problem whose optimum is computed by a convex solver, giving a global bound on any shape's compliance.
- topic: MSC-35
- status: proven
- detail: Kohn-Strang 1986, Allaire 2002; free material design as convex problem by Ben-Tal-Kocvara-Nemirovski-Zowe 2000. Missing: the same global bound with manufacturing constraints (minimum feature size, overhang).
- type: convex bound for a non-convex design problem
- used: topology optimisation software uses the relaxation idea heuristically
- mark: own
- source: prior

### R: The disk minimises the lowest Dirichlet eigenvalue among domains of given area (Faber-Krahn), but the minimiser of the third and higher eigenvalues among planar domains is unproven, and Polya's conjecture (the k-th eigenvalue is at least the value from Weyl's asymptotic law) remains open.
- topic: MSC-35
- status: open
- detail: Faber 1923 and Krahn 1925 for the first eigenvalue; Polya 1954 conjecture, proved for tiling domains; numerical candidates by Oudet and Antunes-Freitas; computer-assisted proofs are partial.
- type: optimal shape for resonance frequency
- used: not used outside the field
- mark: own
- source: prior

### R: Shapes of least drag in a viscous flow: among bodies of fixed volume moving in Stokes (very slow) flow, the minimiser is front-back symmetric with 120-degree tips; Newton's minimal-resistance body problem has a solution among convex bodies and a non-convex class with different optimum.
- topic: MSC-35
- status: partial
- detail: Pironneau 1973 (Stokes flow shape); Buttazzo-Ferone-Kawohl 1995 (Newton problem in the non-convex class). Missing: provably optimal shape for flows at moderate Reynolds number.
- type: provably optimal shape
- used: not used outside the field
- mark: own
- source: prior

### R: Lax-Richtmyer and Kreiss stability: a consistent finite-difference or finite-element scheme converges exactly when it is stable, and stability for systems with boundaries is characterised by the GKS condition and by the Kreiss matrix bound sup of the norm of the n-th power at most e times n times the Kreiss constant.
- topic: MSC-35
- status: proven
- detail: Lax-Richtmyer 1956; Kreiss 1962, Gustafsson-Kreiss-Sundstrom 1972. Open: fully discrete stability proofs for high-order schemes with nonlinear boundary operators and variable coefficients.
- type: stability criterion for numerical methods
- used: schemes checked by hand in solver development
- mark: own
- source: prior

### R: Summation-by-parts operators with penalty boundary terms give discretisations of linear wave and diffusion problems whose energy provably does not grow, and entropy-conservative flux pairs extend this to the Euler equations in semi-discrete form.
- topic: MSC-35
- status: partial
- detail: Kreiss-Scherer 1974, Carpenter-Gottlieb-Abarbanel 1994, Tadmor 1987, Chan 2018; time integration with proved entropy stability (relaxation Runge-Kutta, Ketcheson 2019) covers only some cases.
- type: discrete energy estimate
- used: research flow solvers; partially in production codes
- mark: own
- source: prior

### R: Beurling-Landau density: a band-limited signal can be stably recovered from samples at a set of points exactly when the density of the set exceeds the bandwidth, and a signal confined to a time interval and a frequency band has about twice time times bandwidth degrees of freedom (prolate spheroidal functions).
- topic: MATH.analysis.integral-equations-and-transforms
- status: proven
- detail: Landau 1967, Slepian-Pollak 1961, Landau-Pollak 1962.
- type: sharp sampling threshold
- used: communications engineering as a rule of thumb
- mark: own
- source: prior

### R: Well-posed boundary integral formulations of scattering: on Lipschitz domains (corners allowed) the layer-potential operators are invertible on L2, and combined-field formulations for the Helmholtz equation have condition numbers with explicit dependence on wavenumber for convex obstacles, but trapping obstacles lack sharp bounds.
- topic: MATH.analysis.integral-equations-and-transforms
- status: partial
- detail: Coifman-McIntosh-Meyer 1982, Verchota 1984; Chandler-Wilson-Graham-Langdon-Spence 2012 (wavenumber-explicit bounds). Missing: explicit bounds for trapping geometries.
- type: conditioning bound
- used: boundary element solvers for acoustics and electromagnetics
- mark: own
- source: prior

### R: Kadison-Singer and interlacing polynomials: any finite collection of vectors that is a tight frame with small vectors can be split into two parts, each nearly as well-conditioned, and this yields linear-size spectral sparsifiers of graphs by a deterministic polynomial-time method.
- topic: MATH.analysis.functional-analysis-and-operator-theory
- status: proven
- detail: Marcus-Spielman-Srivastava 2015 (Kadison-Singer); Batson-Spielman-Srivastava 2012 (sparsifiers). Missing: fast constructive algorithms for the frame-splitting statement.
- type: construction with proved guarantee
- used: graph sparsification algorithms
- mark: own
- source: prior

## Link hints
- Stability crossing curves for delay systems with V-145: exact stability charts for chatter-free machining with several delays; uncertainty in tool parameters is the gap.
- Semi-discretisation lobes with V-145: proven convergence of the stability boundary for periodic delay equations.
- Discretised Lyapunov-Krasovskii tests with V-128: controller and software co-design with sampling and delay as a delay-system test.
- Small-gain for networks with V-168: plug-in stability for converters needs a loop-gain condition each device checks locally.
- Small-gain for networks with V-013: inverter-only grid stability as a cycle-gain condition.
- Integral quadratic constraints with V-120: certified safe envelope for adaptive and learned controllers with uncertain nonlinearity.
- Integral quadratic constraints with V-075: certified stability envelope for adaptive flight controllers.
- Converse Lyapunov computation with V-092: constraint-satisfying controllers for nonlinear plants via certified Lyapunov-type functions.
- Contraction metrics with V-082: recovery after actuator failure as convergence of trajectories under a time-varying metric.
- Compressed sensing guarantee with V-182: camera optics and decoder designed together with a reconstruction guarantee.
- Instability of learned reconstruction with V-182: decoder guarantees must avoid the Antun-Hansen failure modes.
- Phase retrieval guarantees with V-008: mask computation is a non-convex inverse problem with the same structure.
- Relaxation of shape optimisation with V-083: proved global bound on wing and body shapes.
- Relaxation of shape optimisation with V-144: proved global bound on topology-optimised, printable shapes.
- Bounds on effective composite properties with V-021: large lattice samples behaving as the unit cell predicts.
- Quantitative homogenisation with V-089: multiscale separation models with controlled error.
- Boundary-layer homogenisation with V-021: finite-sample prediction with boundary correction.
- Wavenumber-explicit boundary integral bounds with V-176: metasurface lenses on the full wave model.
- Geometric control condition with V-112: quiet zones that stay valid across room changes (actuator placement for waves).
- Beurling-Landau sampling with V-235: sound-zone control needs a minimum microphone density to avoid aliasing.
- Calderon problem stability with V-258: impedance-based sensing has logarithmic limits on resolution.
- Summation-by-parts energy stability with V-217: bitwise-reproducible simulation needs scheme stability that does not depend on summation order.

## Impressions
The most transferable results are the certificate-type ones: stability tests checkable by convex programming (integral quadratic constraints, discretised delay functionals, small-gain for networks) and relaxation theorems that turn a non-convex design problem into a convex bound. Both give a number a regulator or designer can check, which is the form the capability list asks for. The thresholds with matching constructions (compressed sensing, super-resolution, Landau density) transfer to sensing designs. Gaps most worth pairing: constants that are small enough to use (stability constants, homogenisation constants), and computing certified Lyapunov functions at scale.

## Not covered
Harmonic analysis in depth (uncertainty principles, restriction), nonlinear PDE regularity (Navier-Stokes, Euler singularities), ergodic theory and mixing rates, bifurcation theory, optimal transport theory proper, wavelet and frame construction, and Hilbert-sixth-problem derivations. The searches planned on homogenisation, shape optimisation and Lyapunov computation did not run because the search budget was exhausted; those leaves come from memory and carry no source check.
