# COMP.scientific: Scientific, numerical and symbolic software (result pass)

## Before reading
This subfield produces results of four kinds. (1) Cost-optimality theorems for generic tools: how much memory and recomputation reverse-mode differentiation needs, how many operations a gradient costs relative to the function (a small constant), how well interval arithmetic can enclose a range. (2) Rounding-error theory: worst-case and probabilistic bounds on floating-point error, convergence conditions for iterative refinement with a cheap low-precision factorisation. (3) Decidability and complexity limits for symbolic computation: undecidability of zero-testing for real expressions (Richardson), the Risch decision procedure for integrals, double-exponential cost of cylindrical algebraic decomposition, worst-case cost of Grobner bases. (4) Correctness statements about simulation software: stability of coupled schemes, long-time behaviour of structure-preserving integrators, statistical tests for whether a changed climate model is still the same model. From memory before searching: Griewank's binomial checkpointing and its optimality; the cheap-gradient principle; NP-completeness of optimal Jacobian accumulation (Naumann); Bolte and Pauwels on conservative derivatives; Higham and Mary probabilistic bounds; Carson and Higham GMRES-based iterative refinement; Richardson 1968; Risch 1969; Davenport and Heintz doubly exponential bound; added-mass instability of partitioned fluid-structure coupling; backward error analysis of symplectic integrators; Kennedy's dimension types.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/1811.05031 | read in full: no (abstract, the section on checkpoints, the section on higher-order differentiation and the closing section "Open and practical problems" in full; not the sections on operator overloading, memory and expression templates) | Margossian, review of automatic differentiation and its efficient implementation | new leaves: 5
- S2 | https://arxiv.org/pdf/2007.06674 | read in full: no (via pdftotext: introduction, the section on GMRES-based iterative refinement and scaling, the integer-LU future-work note, the section on data and communication compression, and the closing subsection 10.2 on rounding error analysis; not the software catalogue) | Abdelfattah et al., survey of numerical linear algebra with mixed precision (Exascale Computing Project report, 2020) | new leaves: 4
- S3 | https://arxiv.org/html/2510.13425 | read in full: no (introduction, sections 2 and 3 on modelling aspects and verification practice, section 6 conclusions; not the case study) | Siegel, Altuntas, Baugh and others, specification and verification for climate modelling (2025) | new leaves: 4
- S4 | https://en.wikipedia.org/wiki/Interval_arithmetic | read in full: no (dependency problem, wrapping effect, interval Newton method, bisection and history; not the implementation tables) | interval arithmetic | new leaves: 2
- S5 | https://en.wikipedia.org/wiki/Richardson%27s_theorem | read in full: no (introduction and the statement of the theorem; the page for the Risch algorithm returned an error 429) | undecidability of equality of real expressions | new leaves: 1
- S6 | search summaries only: Bunger on shrink wrapping (Numerical Algorithms 2017); Baker et al. and later work on the CESM ensemble consistency test (Geoscientific Model Development 2015, 2018; Kelleher and Mahajan 2026); Higham and Mary on probabilistic rounding error analysis | read in full: no (search summary) | corrected shrink-wrapping theorem; statistical port verification; probabilistic bounds | new leaves: 2
- Note: Wikipedia returned "too many requests" after the second fetch, so the Risch algorithm page was not read. The 2020 survey S2 says no clear conclusions exist on how to scale a matrix into half precision, which I had assumed was settled.

## Result leaves
### R: Reverse-mode differentiation of a program made of L sequential steps of comparable cost, with a fixed number of stored states (checkpoints), has an optimal placement given by binomial partitioning: with s stored states and at most r repeated forward sweeps one can reverse C(s + r, s) steps, and this is optimal.
- topic: INF-24
- status: proven
- detail: Griewank 1992 (scheme), Grimm, Pottier, Rostaing-Schmidt 1996 (optimality); S1 states this for sequential steps of comparable cost. For general programs Hascoet and Pascual 2013, cited in S1, argue no single optimal placement exists and users should place checkpoints by hand.
- type: optimal schedule
- used: implemented in the Revolve family, Tapenade, Adol-C and CppAD; used in adjoint climate and seismic codes
- mark: in source
- source: S1
### R: Optimal checkpoint placement and optimal Jacobian accumulation for an arbitrary program (a general computation graph, not a chain) are NP-hard; no polynomial rule gives the best memory-versus-recomputation tradeoff.
- topic: INF-24
- status: proven
- detail: Naumann 2008 for optimal Jacobian accumulation and for reversing computation graphs (own, from memory; not checked). What is missing: approximation guarantees for the general case with stated gap to the best placement.
- type: hardness
- used: motivates heuristic checkpointing in frameworks
- mark: own
- source: prior
### R: Cheap gradient principle: the gradient of a scalar function computed by a program is obtained by reverse-mode differentiation at a cost within a small constant factor of the program's own cost (a Hessian-vector product costs a constant factor too), independent of the number of inputs.
- topic: INF-24
- status: proven
- detail: Baur-Strassen 1983 for arithmetic circuits, Griewank and Walther 2008 for programs; Pearlmutter 1994 for Hessian-vector products; S1 states the linear cost of a Hessian-vector product. The memory cost is what checkpointing trades.
- type: complexity guarantee for a generic tool
- used: all machine-learning training
- mark: in source
- source: S1
### R: An optimal method for higher-order derivatives (second and third order of vector-valued functions): whether repeated application of reverse-mode differentiation is optimal, and a library design (higher-order chain rules) that beats it in cost and numerical stability.
- topic: INF-24
- status: open
- detail: S1 closing section: posed by Betancourt 2017 and 2018, who argues recursive application is inefficient and can be unstable; two alternatives (univariate Taylor series; a differential-geometric formulation prototyped in a research library) exist without a cost theorem. Riemannian Hamiltonian Monte Carlo, which needs these derivatives, is almost never used because of the cost.
- type: optimal algorithm question
- used: not used
- mark: in source
- source: S1
### R: Differentiate through any solver of an implicit problem (an algebraic equation, an ODE, a PDE) with a derivative that does not depend on which solver was used and has bounded memory, with no hand-written rule per solver.
- topic: COMP.scientific.differentiable-and-probabilistic-program
- status: partial
- detail: S1 describes semi-analytical derivatives (implicit function theorem for algebraic and ODE solutions) that cut run time by orders of magnitude and are agnostic to the solver; it says this fails to extend easily to PDE solvers and field-specific analytical solutions, where the coding burden grows. What is missing: a general construction with an error bound relating the derivative of the computed solution to the derivative of the true one.
- type: solver-independent differentiation
- used: Stan, JAX, CasADi implement the ODE and algebraic cases
- mark: in source
- source: S1
### R: Automatic differentiation of programs that are only piecewise smooth returns a derivative that is correct except on a set of inputs of measure zero, or in the sense of conservative derivatives, but may be wrong at the kinks, and Clarke generalised derivatives cannot in general be computed by the chain rule.
- topic: COMP.scientific.differentiable-and-probabilistic-program
- status: proven
- detail: Bolte and Pauwels 2020-2021 (conservative derivatives for definable functions), Mazza and Pagani 2021 for programs with control flow (own, from memory, not checked here). What is missing: a method that certifies the derivative on a stated region including the kinks, and handling of discontinuities in physical simulators with contact.
- type: correctness domain of a generic tool
- used: justifies using automatic differentiation on networks with rectified units
- mark: own
- source: prior
### R: For floating-point linear algebra, backward error bounds proportional to n u (problem size times unit roundoff) can be replaced, with probability bounded below independently of n, by bounds proportional to the square root of n log n times u, under the assumption that rounding errors are independent with zero mean.
- topic: COMP.scientific.reproducibility-and-floating-point-deter
- status: proven
- detail: Higham and Mary 2019 and 2020 (probabilistic rounding error analysis), reported in S2 section 10.2 and in a search summary. The randomness assumption is what is missing for round-to-nearest in structured inputs; it is justified for stochastic rounding. Held leaf RP-260 covers stochastic rounding itself.
- type: sharper error bound under a probabilistic model
- used: shows half-precision accumulations are usable at larger sizes than the worst-case bound allows
- mark: in source
- source: S2
### R: Iterative refinement with a low-precision LU factorisation as preconditioner (GMRES-based iterative refinement) solves a linear system to working-precision accuracy at a cost dominated by cubic work in low precision, for a wider range of condition numbers than classical LU-based refinement; scaling and conversion to half precision are used to avoid overflow.
- topic: ACM-mathematical-software
- status: proven
- detail: Carson and Higham 2017-2018; the algorithm and the half-precision scaling procedure are in S2 (the proofs were not read). Reaches close to peak double-precision speed on tensor-core hardware. What is missing: a rule for when the condition number is too large and the refinement stalls, checkable cheaply before the solve.
- type: convergence theorem for a mixed-precision algorithm
- used: dense solvers in GPU libraries
- mark: in source
- source: S2
### R: A rule for when and how to scale a matrix (two-sided diagonal scaling) so that its entries fit into half precision without overflow or loss of accuracy in the factorisation.
- topic: ACM-mathematical-software
- status: open
- detail: S2 says that despite a large literature on scaling for linear systems and linear programs, no clear conclusions are available on when or how to scale; the survey's own algorithm is a heuristic. What is missing: a theorem relating the scaling to the backward error of the half-precision factorisation.
- type: preprocessing with a guarantee
- used: heuristics in libraries
- mark: in source
- source: S2
### R: Accuracy analysis of factorisations done in integer (fixed-point) arithmetic after quantising the matrix, including shorter integers (16-bit, 8-bit), column-wise dynamic scaling during the factorisation, and per-channel ranges as in deep-learning quantisation.
- topic: INF-06
- status: open
- detail: S2 section 2.7.3 reports an experiment where the only error arises in conversion between floating point and fixed point, with backward error growing as more bits are dropped, and lists a detailed error analysis as future work. What is missing: the analysis and overflow control.
- type: error analysis
- used: not used
- mark: in source
- source: S2
### R: Choose the lowest safe floating-point format per variable of a large simulation automatically, with a proved bound on the error of the final result, not only for small kernels.
- topic: COMP.scientific.reproducibility-and-floating-point-deter
- status: open
- detail: Rigorous bounds exist for small expressions (Symbolic Taylor Forms, cited in S3, scaled up in later work) and for linear algebra kernels (S2); tuning tools for whole codes give no guarantee. What is missing: a compositional bound for time-stepping codes over many steps.
- type: tuning with a guarantee
- used: not used
- mark: own
- source: S3
### R: Interval arithmetic gives the exact range of a function over a box when each variable occurs once in the expression and the function is continuous; otherwise it over-estimates (dependency problem), and enclosing a set that is not a box (the line segment from (-1,-1) to (1,1) becomes the whole square) loses accuracy at each step (wrapping effect), which compounds in long integrations of differential equations.
- topic: COMP.scientific.verified-numerics-and-interval-methods
- status: proven
- detail: Moore 1966; S4 states the single-occurrence property, the dependency problem, the wrapping effect and the remedy of bisection, which becomes less necessary for narrower intervals. The general problem of tight enclosure of long-time ODE orbits is held as RP-256.
- type: exact-range theorem with a known source of loss
- used: verified solvers for short trajectories
- mark: in source
- source: S4
### R: Centered forms (mean-value form, Taylor interval extensions of higher order) converge to the true range at a rate quadratic (higher order for higher-degree forms) in the box width, while the natural interval extension converges only linearly.
- topic: COMP.scientific.verified-numerics-and-interval-methods
- status: proven
- detail: Moore, Hansen, Neumaier (own, from memory; S4 lists the Taylor interval extension of degree k and the mean-value form as the degree-zero case but the convergence orders were not read there). What is missing: dimension-independent bounds for high-dimensional boxes.
- type: convergence order
- used: global optimisation and verified root finding
- mark: own
- source: S4
### R: Shrink wrapping (Makino and Berz) for limiting the wrapping effect in Taylor-model integration of differential equations was stated with a flawed theorem and proof, and a corrected version was given by Bunger in 2017.
- topic: COMP.scientific.verified-numerics-and-interval-methods
- status: partial
- detail: Search summary only. A corrected theorem exists; whether it yields enclosures without exponential growth over long times for chaotic or merely stable systems is not shown by the summary.
- type: correctness repair of a published technique
- used: verified integrators (COSY, related tools)
- mark: in source
- source: S6
### R: Equality of real numbers defined by expressions built from the integers, pi, ln 2, a variable x, addition, subtraction, multiplication, composition, sine, exponential and absolute value is undecidable (Richardson's theorem); for some other classes of expressions zero-testing algorithms exist.
- topic: ACM-symbolic-and-algebraic-manipulation
- status: proven
- detail: Richardson 1968 (S5 states it); decidability of exponential-logarithmic expression equality holds conditionally on Schanuel's conjecture (own, from memory, Macintyre and Wilkie). Consequence: no computer algebra system can simplify all expressions and certify the result; every answer rests on partial zero tests.
- type: undecidability result
- used: explains why systems return unsimplified or wrong-branch answers
- mark: in source
- source: S5
### R: The Risch algorithm decides whether an elementary function has an elementary antiderivative and computes it when it does; the transcendental case is complete, the algebraic case is far more complex and not fully implemented in general-purpose systems.
- topic: ACM-symbolic-and-algebraic-manipulation
- status: proven
- detail: Risch 1969, Bronstein 2005, Trager 1984 (own, from memory; the page was unavailable). Special functions (error function, polylogarithm integrals) require extensions. What is missing: a verified implementation whose outputs carry checkable certificates.
- type: decision procedure
- used: Maple, Mathematica and SymPy implement parts
- mark: own
- source: prior
### R: A computer algebra system in which every integral, limit or equation solution comes with a certificate checked by a proof assistant: certificates exist for antiderivatives (differentiate and zero-test), polynomial identities (algebraic certificates), and real polynomial inequalities (sum-of-squares certificates), but not for limits, definite integrals with branch cuts, or general equation solving.
- topic: ACM-symbolic-and-algebraic-manipulation
- status: partial
- detail: The first two certificate kinds reduce to zero-testing, which Richardson's theorem shows cannot be complete; sum-of-squares certificates exist for polynomial positivity. What is missing: certified procedures for limits, branch-cut integrals and equation solving in the elementary class.
- type: certificates for symbolic answers
- used: not used outside research proof-assistant tactics
- mark: own
- source: prior
### R: Quantifier elimination for real closed fields by cylindrical algebraic decomposition costs time doubly exponential in the number of variables, and this is unavoidable for the problem; Grobner basis computation has worst-case cost doubly exponential and ideal membership is EXPSPACE-complete in general, but far better on well-behaved systems (cost singly exponential in the number of variables for regular sequences).
- topic: ACM-symbolic-and-algebraic-manipulation
- status: proven
- detail: Davenport and Heintz 1988 (lower bound for quantifier elimination), Mayr and Meyer 1982, Lazard 1983 (own, from memory, not checked). These set the limit for verifying hybrid systems and design rules by symbolic methods.
- type: complexity limits
- used: verification tools for hybrid systems rely on heuristics under these limits
- mark: own
- source: prior
### R: Statistical test for whether a new run of a climate model (after a port, compiler change or non bit-for-bit optimisation) is distinguishable from an accepted ensemble of runs with tiny perturbed initial conditions (ensemble consistency test), with an ultra-fast version that needs only nine model time steps and a correction for the false discovery rate.
- topic: COMP.scientific.reproducibility-and-floating-point-deter
- status: partial
- detail: Baker et al. 2015, Milroy et al. 2018, Kelleher and Mahajan 2026 (search summaries of the papers; S3 describes ensemble consistency testing as the statistical approach when bitwise reproducibility is unattainable). The test is a detector, not a proof: it does not apply to changes that are expected to change answers (adding a physical process), and its power against subtle errors is evaluated empirically. What is missing: a guarantee on both error rates for a stated class of errors.
- type: statistical equivalence test
- used: CESM, E3SM and MPAS port verification
- mark: in source
- source: S3
### R: Bitwise-identical results of an Earth-system model across processor counts, compilers and hardware at small cost, including summation order, halo exchange order and coupling order.
- topic: COMP.scientific.reproducibility-and-floating-point-deter
- status: open
- detail: S3 states bitwise reproducibility is often unattainable because of chaotic dynamics and varied hardware and software environments. Reproducible summation and exact dot products exist at modest cost (held RP-259), and verification of equivalence between sequential and parallel programs exists for small codes. What is missing: end-to-end reproducibility for a full model with all communication patterns, and a bound on slowdown.
- type: determinism at scale
- used: not used
- mark: in source
- source: S3
### R: Equivalence of a sequential and a parallel numerical program (message-passing, OpenMP, GPU threads) can be checked by symbolic execution and model checking under real, IEEE floating-point or exact-arithmetic semantics for bounded inputs (the CIVL model checker), and sparse-matrix operations and parallel patterns can be modelled and checked with bounded analysis (Alloy).
- topic: COMP.scientific.simulation-frameworks-and-coupling
- status: partial
- detail: Siegel et al., Dyer et al., Benavides et al., all reported in S3 section 3.3; S3 notes the checks find real defects in ocean model parameterisation schemes. Bounded, small scale. What is missing: unbounded proofs and full-size models.
- type: bounded equivalence checking
- used: research case studies on ocean model code
- mark: in source
- source: S3
### R: Partitioned (staggered) coupling of an incompressible fluid with a light structure is unconditionally unstable in simple model problems when the ratio of fluid to structure mass exceeds a threshold of order one (the added-mass effect), whatever the time step; implicit or quasi-Newton coupling, or Robin-type interface conditions, restores stability.
- topic: COMP.scientific.simulation-frameworks-and-coupling
- status: proven
- detail: Causin, Gerbeau, Nobile 2005 and later (own, from memory, not checked). What is missing: a stability and accuracy guarantee for general multiphysics coupling of independently written codes, of which this is one proved case.
- type: instability theorem with remedies
- used: guides coupling choice in fluid-structure codes
- mark: own
- source: prior
### R: Operator splitting methods of order higher than two cannot have all positive coefficients (for real time steps); higher-order splittings need negative or complex substeps, which breaks stability for dissipative problems; first-order (Lie) and second-order (Strang) splittings are always available.
- topic: ACM-modeling-and-simulation
- status: proven
- detail: Sheng 1989, Suzuki 1991 (own, from memory, not checked). Governs how coupled physics modules can be advanced one at a time.
- type: order barrier
- used: standard in multiphysics codes
- mark: own
- source: prior
### R: Backward error analysis of symplectic integrators: a symplectic method applied to a Hamiltonian system conserves a modified energy to exponentially small error over exponentially long times, so long-time energy drift is bounded for step sizes below a threshold.
- topic: ACM-modeling-and-simulation
- status: proven
- detail: Benettin and Giorgilli 1994, Hairer, Lubich, Wanner (own, from memory, not checked). Applies to smooth, non-dissipative Hamiltonians; breaks with adaptive step sizes unless designed carefully.
- type: long-time guarantee for a designed integrator
- used: orbit and molecular-dynamics integration
- mark: own
- source: prior
### R: Physical dimensions can be tracked by a type system with principal types, and its parametricity theorem implies the Buckingham Pi theorem: any dimensionally valid function can be expressed through dimensionless groups; a program that type-checks cannot mix incompatible units.
- topic: COMP.scientific.scientific-data-and-workflows
- status: proven
- detail: Kennedy 1994 (dimension types), Atkey, Johann, Kennedy 2013 (parametricity gives the Pi theorem) (own, from memory, not checked). Covers dimensions and units, not coordinate frames or conventions.
- type: static guarantee for a data discipline
- used: F# units of measure, some libraries
- mark: own
- source: prior
### R: A workflow semantics in which the output of every step is a function of its declared inputs only, content-addressed so that a rerun years later either reproduces the bytes or reports exactly which input changed.
- topic: COMP.scientific.scientific-data-and-workflows
- status: partial
- detail: Purely functional package managers (Nix) provide this for software builds by hashing declared inputs; it is a design property rather than a theorem and cannot control hardware nondeterminism, undeclared network data or floating-point order. What is missing: a formal statement covering numerical results and a check that declared inputs are complete.
- type: determinism by construction
- used: reproducible builds in some research pipelines
- mark: own
- source: prior

## Link hints
- Binomial checkpointing with V-249: bounded memory when differentiating long implicit simulators.
- NP-hardness of optimal checkpointing and Jacobian accumulation with V-249: states what a cheap general rule cannot guarantee.
- Higher-order differentiation (open) with V-250: exactly the cheap-curvature target.
- Conservative derivatives with V-249: what automatic differentiation returns at kinks and contact.
- Solver-independent implicit differentiation with V-249: removes expert-written rules per solver.
- Probabilistic rounding error bound with V-252: sharper accuracy guarantee for automatic mixed precision.
- Half-precision scaling and integer LU (open) with V-252: missing error analyses for the lowest formats.
- Mixed-precision iterative refinement with V-215: the same low-precision-with-correction idea used in 4-bit and 8-bit training.
- Interval arithmetic wrapping effect with V-253: the known loss mechanism behind blow-up of long enclosures.
- Richardson's theorem with V-254: limit on any proof-producing algebra system.
- Certificates for symbolic answers with V-254: partial list of what can already be certified.
- Ensemble consistency test with V-248: the existing statistical test that the target would put error rates on.
- Bitwise reproducibility at scale with V-247: stated open obstacle.
- Bounded equivalence checking of parallel code with V-247: starting point for porting checks.
- Added-mass instability and splitting order barrier with V-255: proved stability limits for coupling independently written codes.
- Dimension types and the Pi theorem with V-257: static check of units when two programs exchange data.
- Content-addressed workflow semantics with V-256: rerun years later.
- Cylindrical algebraic decomposition limit with V-125: bound on symbolic verification of hybrid systems.

## Impressions
The most transferable pieces are the optimality-with-hardness pairs (checkpointing: optimal for chains, NP-hard in general) and the no-go theorems (Richardson, splitting order, added-mass instability, doubly exponential quantifier elimination), because each tells a designer exactly what a guarantee cannot cover. The probabilistic rounding bound and mixed-precision refinement are the closest to machine-checkable gaps: both are stated as inequalities with explicit conditions. The reproducibility and coupling targets (V-247, V-248, V-255) have only detector-style tools and bounded checks so far; a theorem there would be new.

## Not covered
Probabilistic programming inference (held as STA-011), adaptive mesh and mesh-generation theory, performance-portability, sparse direct solver complexity, arbitrary-precision multiplication complexity, correctly rounded elementary functions (held), and quantum-chemistry software.
