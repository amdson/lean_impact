# MATH.numerical: Numerical analysis (result pass)

## Before reading
Numerical analysis produces algorithms with proved guarantees: bounds on error, on cost, and on how errors grow through rounding or time-stepping. Typical results are (a) backward-stability theorems (the computed answer is the exact answer to a slightly perturbed problem), (b) convergence rates for iterative solvers and discretisations, (c) structure-preserving methods that keep an exact invariant (energy, mass, positivity, symmetry) at the discrete level, (d) fast solvers whose cost is near-linear in the problem size, (e) rigorous enclosures, where a computer proves a true statement by interval arithmetic, and (f) randomised methods with probability-of-failure bounds. Version-1 leads already held here cover mixed precision, emulated double precision, randomised sketching, fast direct solvers, correctly rounded functions and a few solver-convergence questions. What looks missing is verified computation (certified enclosures, computer-assisted proofs, machine-checked numerics), structure-preserving integrators, multigrid and fast-solver theory, and a posteriori error estimation. Web search was unavailable in this run (the session's search budget was used up), so every leaf is from own knowledge and none is checked against a page; statuses and attributions should be treated as unverified.

## Sources
- S1 | none (web search budget exhausted; no page opened) | read in full: no | no source used | new leaves: 0

## Result leaves
### R: For smooth Hamiltonian systems, symplectic integrators keep a modified energy constant to within an exponentially small error over exponentially long times (backward error analysis), so energy does not drift.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: proven
- detail: Benettin-Giorgilli and Hairer-Lubich, 1990s; holds for analytic Hamiltonians with fixed small step. Fails for variable step size unless special care is taken.
- type: structure-preserving method with long-time guarantee
- used: celestial mechanics and molecular dynamics; not used for engineering simulation in general
- mark: own
- source: prior

### R: There is no general-purpose integrator that is symplectic, preserves energy exactly and is not just a time reparameterisation, for non-integrable Hamiltonian systems.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: proven
- detail: Ge and Marsden 1988. Workarounds: discrete-gradient and energy-projection methods keep energy but lose symplecticity.
- type: impossibility result that fixes design choices
- used: guides integrator choice in physics codes
- mark: own
- source: prior

### R: Discrete exterior calculus and finite element exterior calculus: finite elements built from compatible differential-form spaces give stable, convergent discretisations of Maxwell, Hodge-Laplace and elasticity problems, with exact discrete conservation laws.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: proven
- detail: Arnold, Falk and Winther 2006 onward; Hiptmair on edge elements. Open parts: fully general compatible elements for nonlinear materials and on curved or polyhedral meshes with hanging nodes.
- type: local rule giving a global invariant
- used: electromagnetics and structural codes; partly
- mark: own
- source: prior

### R: Multigrid with textbook efficiency: for elliptic problems on quasi-uniform meshes, V-cycle and W-cycle multigrid converge at a rate independent of mesh size, so total cost is proportional to the number of unknowns.
- topic: MATH.numerical.numerical-linear-algebra
- status: proven
- detail: Hackbusch, Bramble-Pasciak-Xu, 1980s. Open: the same for strongly anisotropic, high-contrast, indefinite (Helmholtz) and non-smooth coefficient problems with a rate proved in a robust sense.
- type: solver with size-independent convergence
- used: nearly all large PDE codes
- mark: own
- source: prior

### R: Robust multigrid or domain-decomposition preconditioner for the high-frequency Helmholtz equation with iteration count independent of frequency.
- topic: MATH.numerical.numerical-linear-algebra
- status: open
- detail: Pollution effect and loss of coercivity; partial results for shifted-Laplacian preconditioners, two-level methods with generalised eigenproblem coarse spaces (Gander, Spence, Graham) and sweeping preconditioners. No method proved frequency-robust with near-linear cost in general media.
- type: fast solver for wave problems
- used: seismic imaging and acoustics use heuristic versions
- mark: own
- source: prior

### R: Algebraic multigrid for general symmetric positive definite sparse systems with a convergence bound depending only on a computable strength-of-connection measure.
- topic: MATH.numerical.numerical-linear-algebra
- status: partial
- detail: Two-level theory (Falgout-Vassilevski, Brandt) exists; multilevel theory with a bound independent of the number of levels is known only for restricted classes. Open for general graph Laplacians beyond near-linear Laplacian solvers.
- type: fast solver
- used: algebraic multigrid is in every major solver library
- mark: own
- source: prior

### R: Symmetric diagonally dominant linear systems (graph Laplacians) can be solved in near-linear time in the number of nonzeros.
- topic: MATH.numerical.numerical-linear-algebra
- status: proven
- detail: Spielman and Teng 2004; simplified by Kelner, Orecchia, Sidford, Zhu and Cohen-Kyng-Miller-Pachocki-Peng-Rao-Xu to about m log m times log factors. Little used in practice compared with conjugate gradients with preconditioning.
- type: near-linear solver
- used: theoretical computer science, some graph-analytics code; barely in engineering solvers
- mark: own
- source: prior

### R: The matrix multiplication exponent is below 2.372, and numerically stable algorithms exist for fast matrix multiplication of the Strassen type but with weaker error bounds.
- topic: MATH.numerical.numerical-linear-algebra
- status: proven
- detail: Exponent bound: Alman, Duan, Vassilevska Williams, Xu, Xu, Zhou and later refinements. Stability: Bini-Lotti, Demmel-Dumitriu-Holtz-Kleinberg 2007 show fast methods are stable in a normwise sense but not componentwise. Practical gains come only from small-base cases such as the 4 by 4 and 5 by 5 schemes found by search (AlphaTensor-type work).
- type: bound plus stability caveat
- used: Strassen-type used in some libraries; asymptotically fast ones unused
- mark: own
- source: prior

### R: Preconditioned conjugate gradient cost bound: for a symmetric positive definite matrix with preconditioned condition number kappa, error shrinks by a factor 2((sqrt(kappa)-1)/(sqrt(kappa)+1))^k after k steps; with finite precision, Greenbaum showed the finite-precision run behaves like exact CG on a larger matrix with clustered eigenvalues.
- topic: MATH.numerical.numerical-linear-algebra
- status: partial
- detail: Greenbaum 1989 and Paige 1980. A sharp bound for general matrices with rounding errors in terms of the spectrum alone is not known (related to NUM-009 held).
- type: solver convergence guarantee
- used: everywhere
- mark: own
- source: prior

### R: Randomised SVD: with oversampling of a few extra columns, a random projection followed by orthogonalisation gives a low-rank approximation within a constant factor of the best rank, with failure probability decaying exponentially in the oversampling.
- topic: MATH.numerical.randomised-numerical-methods
- status: proven
- detail: Halko, Martinsson, Tropp 2011; improved analyses with sketch-size lower bounds. Held leaves cover sketch safety; this is the baseline theorem and its use in design codes is wide.
- type: probabilistic guarantee for a fast algorithm
- used: data analysis, PDE reduced models
- mark: own
- source: prior

### R: Leverage-score and Kaczmarz-type randomised iterative solvers: randomised Kaczmarz converges in expectation at a rate set by the scaled condition number, with matching lower bounds for specific row-sampling schemes.
- topic: MATH.numerical.randomised-numerical-methods
- status: proven
- detail: Strohmer and Vershynin 2009; accelerated and block variants later. Open: optimal rates for inconsistent and ill-conditioned systems versus conjugate gradients on equal cost.
- type: randomised iteration with proved rate
- used: tomography reconstruction
- mark: own
- source: prior

### R: Interval and ball arithmetic give rigorous enclosures: every output set provably contains the true value, and Krawczyk or interval Newton operators prove existence and uniqueness of a solution of a nonlinear system inside a box.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: proven
- detail: Moore 1966, Krawczyk 1969, Rump (INTLAB), Johansson (Arb). The wrapping effect makes enclosures blow up for long integrations of chaotic or unstable flows.
- type: certified numerics
- used: computer-assisted proofs, some safety analysis
- mark: own
- source: prior

### R: Tight rigorous enclosures of orbits of ordinary differential equations over long times using Taylor models or Lohner-type QR methods without exponential wrapping blow-up.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: open
- detail: Taylor models (Berz and Makino) and validated integrators (CAPD library, VNODE) control wrapping for moderate times. No general method keeps enclosure width within a fixed factor of the true sensitivity for chaotic systems.
- type: verified long-time enclosure
- used: proofs about the Lorenz attractor (Tucker 2002), periodic orbits, celestial mechanics
- mark: own
- source: prior

### R: Computer-assisted proofs of existence of solutions of partial differential equations: a Newton-Kantorovich argument around a numerical approximate solution proves a true solution lies within a computed radius.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: proven
- detail: Nakao, Plum, Lessard, van den Berg; used for Kuramoto-Sivashinsky, Navier-Stokes steady states, and in the recent proofs of singularity formation in fluid models from computed approximate profiles. Method is problem by problem.
- type: verified computation
- used: pure-mathematics proofs; not in engineering certification
- mark: own
- source: prior

### R: Error-free transformations: TwoSum, FastTwoSum and TwoProduct compute the exact rounding error of a floating-point sum or product in floating point, enabling compensated summation, dot products and accurate polynomial evaluation with results as if computed in twice the working precision.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: proven
- detail: Knuth, Dekker 1960s-70s; Ogita-Rump-Oishi 2005 for accurate sums and dot products. Proofs are short enough for machine checking, and some have been checked in Coq and Isabelle.
- type: exact error capture
- used: accurate libraries (XBLAS, ReproBLAS)
- mark: own
- source: prior

### R: Reproducible summation: a summation algorithm that gives the bit-identical result regardless of the order of additions, at a small fixed overhead and with an accuracy bound.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: proven
- detail: Demmel and Nguyen 2013-2015 (ReproBLAS, binned accumulators); also exact long accumulators (Kulisch). Not yet standard in GPU deep-learning libraries and no reproducible matrix multiplication at full tensor-core speed.
- type: bit-level reproducibility
- used: limited; some climate and particle codes
- mark: own
- source: prior

### R: Stochastic rounding has an unbiased error and error growth proportional to the square root of the number of operations with high probability, rather than linear growth.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: proven
- detail: Connolly, Higham and Mary 2021 for sums and inner products via martingale concentration; later extensions to matrix products and time-stepping. Open: sharp bounds for whole solvers and for biased hardware implementations.
- type: probabilistic error bound
- used: low-precision training
- mark: own
- source: prior

### R: Formally verified floating-point algorithms: machine-checked proofs (Coq, Flocq and Gappa, HOL Light, Isabelle) that elementary function code, square root, division and fused multiply-add based routines meet a stated error bound for all inputs.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: partial
- detail: Harrison (Intel division and exp), Boldo-Melquiond, Daumas-Melquiond. Whole numerical libraries and linear-algebra routines are mostly unverified; verified matrix factorisations with rounding bounds exist only for small cases.
- type: machine-checked numerics
- used: Intel and AMD microcode proofs, some avionics tools (Fluctuat, Astree)
- mark: own
- source: prior

### R: Automatic precision tuning: given a program and an output tolerance, choose a number format per variable so that a proved bound on output error holds, using forward or backward error analysis with sound rounding models.
- topic: MATH.numerical.computer-arithmetic-and-rounding
- status: partial
- detail: Tools FPTuner, Precimonious (search without proof), Daisy, Rosa (sound but small programs). No sound tool scales to large simulation codes with iterative solvers.
- type: certified mixed precision
- used: embedded code, small kernels
- mark: own
- source: prior

### R: Chebyshev interpolation: for functions analytic in a Bernstein ellipse of parameter rho, interpolation at Chebyshev points converges geometrically at rate rho^-n, and the barycentric formula evaluates it stably in linear time.
- topic: MATH.numerical.approximation-and-quadrature
- status: proven
- detail: Classical (Bernstein), with Trefethen's modern theory and Chebfun. Rational approximation analogue: AAA algorithm (Nakatsukasa, Sete, Trefethen 2018) gives near-best rational fits but without a proved bound on the error in general.
- type: approximation with geometric rate
- used: Chebfun, function libraries
- mark: own
- source: prior

### R: Gauss quadrature with n points is exact for polynomials up to degree 2n-1, and nodes and weights can be computed in linear time (Glaser-Liu-Rokhlin) with provable stability; Clenshaw-Curtis has comparable accuracy to Gauss for most integrands.
- topic: MATH.numerical.approximation-and-quadrature
- status: proven
- detail: Gauss 1814, Golub-Welsch 1969, Glaser-Liu-Rokhlin 2007, Hale-Townsend. The sparse-grid and quasi-Monte-Carlo extensions to high dimension have conditional rates only.
- type: quadrature with proved exactness
- used: finite element codes, spectral methods
- mark: own
- source: prior

### R: Quasi-Monte Carlo with product weights: lattice rules and digital nets can be constructed component by component so integration error in d dimensions is O(N^(-1+delta)) with constant independent of d under a summability condition on the weights.
- topic: MATH.numerical.approximation-and-quadrature
- status: proven
- detail: Sloan, Wozniakowski, Kuo, Nuyens, Dick 1998-2013. Open: tractability for integrands outside weighted Sobolev classes, such as those with kinks in finance and from PDE random fields.
- type: construction with dimension-independent rate
- used: finance, uncertainty propagation
- mark: own
- source: prior

### R: Sparse polynomial-chaos and compressed-sensing approximation of parametric PDE solutions: for solutions depending holomorphically on countably many parameters, best n-term polynomial approximation converges at a dimension-independent algebraic rate, and sparse recovery from random samples attains it up to logarithms.
- topic: MATH.numerical.uncertainty-quantification
- status: proven
- detail: Cohen, DeVore, Schwab 2010-2011 and Adcock, Brugiapaglia, Webster. Proof of rate is non-constructive about which terms to choose; adaptive constructive versions are partial.
- type: dimension-independent approximation rate
- used: uncertainty quantification codes
- mark: own
- source: prior

### R: Multilevel Monte Carlo: by combining coarse and fine simulations with variance-optimal sample allocation, the cost to reach root-mean-square error epsilon drops from epsilon^-3 to epsilon^-2 for typical stochastic differential equations and elliptic PDEs with random coefficients.
- topic: MATH.numerical.uncertainty-quantification
- status: proven
- detail: Giles 2008, Cliffe-Giles-Scheichl-Teckentrup 2011. Open: robust version for rare-event probabilities and for problems with discontinuous output.
- type: complexity improvement with proved rate
- used: finance, groundwater and reservoir modelling
- mark: own
- source: prior

### R: A posteriori error estimators that are reliable (guaranteed upper bound) and efficient (bounded below by a constant times true error) for finite element solutions, with computable constants.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: partial
- detail: Residual, equilibrated-flux (Braess-Schoeberl, Ern-Vohralik) and hierarchical estimators for linear elliptic problems have guaranteed constants. For nonlinear, time-dependent, convection-dominated and contact problems guaranteed constants are open or loose.
- type: guaranteed error bound
- used: adaptive mesh refinement
- mark: own
- source: prior

### R: Convergence of adaptive finite element methods: the loop of solve, estimate, mark, refine converges with optimal rate in the number of degrees of freedom.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: proven
- detail: Dörfler 1996, Binev-Dahmen-DeVore 2004, Stevenson 2007, Cascon-Kreuzer-Nochetto-Siebert 2008 for linear elliptic problems; Carstensen-Feischl-Page-Praetorius 2014 axioms. Nonlinear and time-dependent cases remain partial.
- type: algorithm with optimality proof
- used: engineering finite element tools
- mark: own
- source: prior

### R: Entropy-stable and positivity-preserving high-order schemes: discontinuous Galerkin and summation-by-parts methods with a discrete entropy inequality and a provably positive density and pressure, for the compressible Euler equations.
- topic: MATH.numerical.numerical-methods-for-differential-equat
- status: partial
- detail: Tadmor 1987 entropy-conservative fluxes; Chandrashekar 2013; Gassner and Fisher-Carpenter for high order; Zhang-Shu limiter for positivity. Robustness for turbulent flow with full Navier-Stokes terms and strong shocks is open.
- type: local rule giving global stability
- used: research flow codes
- mark: own
- source: prior

### R: Fast direct solvers for hierarchically structured matrices: for integral-equation discretisations with low-rank off-diagonal blocks, factorisation and solve cost is O(N) or O(N log N), with a proved bound on rank growth for non-oscillatory kernels.
- topic: MATH.numerical.numerical-linear-algebra
- status: proven
- detail: Hackbusch H-matrices; Martinsson-Rokhlin; Gillman-Young-Martinsson. For oscillatory kernels ranks grow with frequency and cost bound is O(N^1.5) in 3D (related to NUM-018 held).
- type: near-linear direct solver
- used: boundary element and electromagnetic codes
- mark: own
- source: prior

### R: Fast multipole method evaluates N-body sums with a prescribed accuracy in O(N) operations with rigorous truncation bounds.
- topic: MATH.numerical.approximation-and-quadrature
- status: proven
- detail: Greengard and Rokhlin 1987; error bounds for Laplace and Helmholtz kernels, with a rigorous version for Helmholtz at high frequency only partial.
- type: fast algorithm with proved error
- used: molecular dynamics, astrophysics, boundary elements
- mark: own
- source: prior

### R: Backward-stability of the QR algorithm and of the symmetric eigenvalue solvers is proved in practice, but global convergence of the shifted QR algorithm on nonsymmetric matrices has no proof of polynomial iteration count.
- topic: MATH.numerical.numerical-linear-algebra
- status: partial
- detail: Banks, Garza-Vargas, Kulkarni and Srivastava 2020 give a randomised nearly-matrix-multiplication-time algorithm for approximate eigenvalues with a proved bound; for the classic shifted QR iteration, global convergence is open (Smale's question).
- type: algorithm with proved guarantee versus open practical method
- used: LAPACK
- mark: own
- source: prior

### R: Backward error of Gaussian elimination: growth factor for partial pivoting is at most 2^(n-1) and attained, but in practice grows like n^(2/3); with random perturbation (smoothed analysis) the growth is polynomial.
- topic: MATH.numerical.numerical-linear-algebra
- status: proven
- detail: Wilkinson 1961; Sankar-Spielman-Teng 2006 for smoothed analysis. A proof for average-case or structured matrices from PDEs is open.
- type: bound with a gap between worst case and practice
- used: every linear solve
- mark: own
- source: prior

## Link hints
- Reproducible summation with V-018: bit-identical sums regardless of addition order remove the processor differences that block re-running AI computation on other hardware.
- Reproducible summation with V-218: an order-independent accumulator is the base for the same behaviour across vendors and compilers.
- Stochastic rounding error bound with V-224: random-walk error growth gives a baseline against which silent arithmetic corruption could be detected cheaply.
- Sound precision tuning with V-252: a precision tuner with proved error bounds is exactly the automatic mixed-precision compiler wanted.
- Validated long-time enclosures with V-253: the Taylor-model and wrapping-control line is the direct route to tight enclosures of orbits.
- Error-free transformations and formally verified floating point with V-254: machine-checked rounding bounds are the building blocks of a computer algebra system that proves its numeric answers.
- Computer-assisted PDE existence proofs with V-024: a numerical solution plus Newton-Kantorovich radius is the shape of a verified structural analysis.
- A posteriori error estimators with V-142: guaranteed bounds on output error are what a proved error estimate for separated turbulent flow needs.
- A posteriori error estimators with V-024: equilibrated-flux bounds give a rigorous discretisation error for composite structure analysis.
- Entropy-stable positivity-preserving schemes with V-142: provides the stability layer for flow codes that must not blow up in stalled flow.
- Adaptive finite element optimality with V-014: refinement driven by estimators is the algorithmic piece for simulation without hand-built meshes.
- Robust Helmholtz preconditioners with V-176: full-wave design of large metasurface lenses needs fast, frequency-robust solves.
- Fast direct solvers for hierarchical matrices with V-176: near-linear integral-equation solves make full-wave lens design feasible.
- Multilevel Monte Carlo with V-278: few-simulation fatigue certification is a variance-reduction problem of this type.
- Quasi-Monte Carlo with V-162: dimension-independent integration rates apply to uncertainty in long-range grid expansion plans.
- Structure-preserving integrators with V-013: energy-preserving time stepping of grid models supports stability proofs for inverter-only grids.
- Finite element exterior calculus with V-014: compatible discretisations on design geometry avoid conversion errors.
- Preconditioned conjugate gradient with rounding model with V-119: a bound on iteration count under finite precision is a certified worst-case solve time for control on a cheap chip.

## Impressions
The most transferable results are the verified-computation and error-certificate group (interval and ball arithmetic, Newton-Kantorovich enclosures, equilibrated-flux a posteriori bounds, formally verified rounding): they turn a simulation into a proof and bear on many certification capabilities. Reproducible and error-free arithmetic bears on checking AI computation. Structure-preserving schemes and entropy-stable methods give guarantees of the "local rule gives global property" kind. Fast-solver theory (multigrid, hierarchical matrices, Laplacian solvers) is strong where the operator is elliptic, weak for waves and indefinite problems, which is where the open leaves are.

## Not covered
No web searches were run (search budget was exhausted), so no recent breakthroughs from the last five years are checked, and no page was read. Left out: neural-network solvers, tensor-network and tensor-decomposition numerics, optimisation algorithms (held elsewhere), eigenvalue computation in infinite dimension, fractional and nonlocal operator discretisation, oscillatory integrals, stochastic differential equation schemes beyond multilevel Monte Carlo, and the held version-1 items listed above.
