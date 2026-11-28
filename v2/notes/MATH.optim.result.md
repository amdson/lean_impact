# MATH.optim: Optimisation and mathematical programming (result pass)

## Before reading
This subfield produces algorithms with proved running times and approximation ratios, convex relaxations with exactness conditions (the relaxed problem's answer is provably the true answer), duality certificates that bound the best possible value, hardness and lower-bound results, and regret bounds for decisions made without knowing the future. Results that matter for designed systems are those that come with a checkable certificate: a dual solution, a sum-of-squares identity, a branch-and-bound tree, a competitive-ratio proof. Everything below is from memory; the web search budget of the session was exhausted before any search ran, so no page was read and every leaf is marked own. Statements should be re-checked against the literature before use.

## Sources
- S1 | none (web search budget exhausted; no search or page read) | read in full: no | no external material used | new leaves: 0

## Result leaves
### R: Convex optimisation to relative accuracy epsilon in time near-linear in the input size for linear programs and min-cost flow: maximum flow and minimum-cost flow on m edges can be solved in m^(1+o(1)) time (deterministic version also proved)
- topic: MATH.optim.convex-optimisation
- status: proven
- detail: Chen, Kyng, Liu, Peng, Probst Gutenberg, Sachdeva (2022) via a dynamic interior-point method; derandomised by van den Brand et al. (2023).
- type: algorithm with proved running time
- used: not used in practice (constants too large); influences theory of network design
- mark: own
- source: prior

### R: Gradient descent on smooth convex functions with a prescribed non-constant step-size schedule (some steps longer than 2/L) reaches error decaying faster than 1/n, with rate n^(-1.27...) for a specific "silver" schedule
- topic: MATH.optim.convex-optimisation
- status: proven
- detail: Altschuler and Parrilo (2023), Grimmer (2023-24), computer-assisted discovery via performance-estimation problems; optimal schedule for general n still open.
- type: algorithm with proved rate, found by semidefinite programming
- used: not used outside the field
- mark: own
- source: prior

### R: Exact worst-case rate of first-order methods: Nesterov acceleration is optimal (matching lower bound) for smooth convex minimisation, and the optimised gradient method (Kim and Fessler, from Drori and Teboulle) attains the exact optimal constant
- topic: MATH.optim.convex-optimisation
- status: proven
- detail: Nemirovski and Yudin lower bounds (1983), Nesterov (1983); exact constant by Drori (2017).
- type: tight bound
- used: widely in machine-learning training and image reconstruction
- mark: own
- source: prior

### R: Computer-checked worst-case proofs of optimisation methods: a method's convergence guarantee can be generated and verified by solving a small semidefinite program (performance estimation)
- topic: MATH.optim.convex-optimisation
- status: proven
- detail: Drori and Teboulle (2014), Taylor, Hendrickx, Glineur (2017); results are exact for the stated function class.
- type: certificate of algorithm guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Linear programming strongly polynomial algorithm (running time depends only on the number of constraints and variables, not on number sizes)
- topic: MATH.optim.convex-optimisation
- status: open
- detail: Smale's 9th problem; known for network flow (Tardos 1986) and for two-variable-per-inequality systems; the smoothed analysis (Spielman-Teng 2004, sharpened by Dadush-Huiberts, Huiberts 2022-23) shows simplex is polynomial on randomly perturbed inputs. Polynomial Hirsch conjecture also open.
- type: open problem with long record
- used: not used outside the field
- mark: own
- source: prior

### R: Semidefinite relaxation of optimal power flow is exact (returns a feasible physical solution) on radial networks under stated conditions (for example convex generator cost, no binding voltage lower limits or suitable load over-satisfaction)
- topic: MATH.optim.convex-optimisation
- status: proven
- detail: Lavaei and Low (2012), Farivar and Low (2013) for second-order-cone form on trees; exactness fails on some meshed networks, conditions for cycles partial.
- type: relaxation with exactness condition
- used: in research tools for distribution grids; solvers in some utilities
- mark: own
- source: prior

### R: Sum-of-squares hierarchy (Lasserre) converges to the global optimum of polynomial optimisation, with finite convergence generically
- topic: MATH.optim.nonconvex-and-global-optimisation
- status: proven
- detail: Lasserre (2001), Parrilo (2000); Nie (2014) generic finite convergence; degree bounds for general problems unknown and can be exponential.
- type: global-optimality certificate
- used: control certificates, some optimal power flow, geometry of molecules
- mark: own
- source: prior

### R: Exact rank-one recovery: for phase retrieval, low-rank matrix completion and some community-detection problems, the semidefinite or nuclear-norm relaxation returns the true solution with high probability when the number of random measurements exceeds a stated threshold
- topic: MATH.optim.convex-optimisation
- status: proven
- detail: Candes-Recht (2009), Candes-Tao, Chandrasekaran-Recht-Parrilo-Willsky (2012) convex geometry of inverse problems; phase transitions computed by Amelunxen-Lotz-McCoy-Tropp (2014).
- type: threshold below which relaxation fails and above which it is exact
- used: medical imaging, sensor networks
- mark: own
- source: prior

### R: Benign landscape: for low-rank matrix problems (matrix sensing, completion, phase retrieval) every local minimum of the non-convex factored problem is global, so local search finds the optimum
- topic: MATH.optim.nonconvex-and-global-optimisation
- status: proven
- detail: Ge, Lee, Ma (2016), Bhojanapalli-Neyshabur-Srebro (2016); extends to Burer-Monteiro solving of semidefinite programs (Boumal-Voroninski-Bandeira, 2016).
- type: landscape result
- used: large-scale semidefinite solvers
- mark: own
- source: prior

### R: Gradient descent escapes saddle points: perturbed gradient descent finds a second-order stationary point of a smooth function in time polylogarithmic in dimension
- topic: MATH.optim.nonconvex-and-global-optimisation
- status: proven
- detail: Jin, Ge, Netrapalli, Kakade, Jordan (2017).
- type: algorithm with proved guarantee
- used: machine learning theory
- mark: own
- source: prior

### R: Complexity of finding a local minimum of a smooth non-convex function with constraints: finding a Karush-Kuhn-Tucker point is complete for the class PPAD-and-PLS (CLS)
- topic: MATH.optim.nonconvex-and-global-optimisation
- status: proven
- detail: Fearnley, Goldberg, Hollender, Savani (2021-22), Gradient Descent is CLS-complete; so no efficient general local method unless the class collapses.
- type: hardness
- used: not used outside the field
- mark: own
- source: prior

### R: Spatial branch-and-bound with McCormick relaxations: for bilinear and factorable problems, the relaxation gap shrinks quadratically with box width, so a rigorous global optimum within tolerance is found in finite time
- topic: MATH.optim.nonconvex-and-global-optimisation
- status: proven
- detail: McCormick (1976), Tawarmalani-Sahinidis (2002), Bompadre-Mitsos (2012) convergence order; implemented in BARON, SCIP, Gurobi nonconvex.
- type: global-optimality certificate with a stopping rule
- used: chemical process design, pooling
- mark: own
- source: prior

### R: Christofides tour improved: a polynomial algorithm for metric travelling salesman with ratio 1.5 - 10^(-36), and for the path and graphic variants better ratios (7/5 for graph metric)
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: proven
- detail: Karlin, Klein, Oveis Gharan (2021); Sebo-Vygen (2014) for the graphic case.
- type: approximation guarantee
- used: not used outside the field (practice uses Lin-Kernighan and branch-and-cut)
- mark: own
- source: prior

### R: Exact optimality certificates for travelling salesman tours at scale: cutting-plane proofs (Concorde) with the dual certificate checkable independently
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: proven
- detail: Applegate, Bixby, Chvatal, Cook; 85,900-city instance solved 2006, certificate checked by an independent verifier.
- type: certificate of optimality
- used: routing and chip layout tools
- mark: own
- source: prior

### R: Integer programming in fixed dimension n is solvable in time n^O(n) times polynomial; improved to (log n)^O(n) (Reis-Rothvoss 2023) via the subspace flatness conjecture
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: proven
- detail: Lenstra (1983), Kannan (1987), Dadush (2012), Reis and Rothvoss (2023); lower-bound side (2^n) open.
- type: algorithm with proved running time
- used: not used outside the field
- mark: own
- source: prior

### R: Unique games conjecture: whether it is NP-hard to tell if almost all constraints of a two-variable label game can be satisfied. If true, simple semidefinite relaxations are the best possible approximations for max-cut, vertex cover and many constraint problems
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: open
- detail: Khot (2002); the 2-to-2 games theorem (Khot-Minzer-Safra 2018) proves a weaker form; Raghavendra (2008) gives the general optimal-relaxation theorem.
- type: tight relaxation-versus-hardness link
- used: guides which solvers to build
- mark: own
- source: prior

### R: Matroid and submodular optimisation with oracle guarantees: greedy gives 1-1/e for monotone submodular maximisation under a cardinality constraint, optimal unless P = NP; continuous greedy achieves 1-1/e under any matroid
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: proven
- detail: Nemhauser-Wolsey-Fisher (1978), Feige (1998), Calinescu-Chekuri-Pal-Vondrak (2011).
- type: tight approximation
- used: sensor placement, summarisation, ad allocation
- mark: own
- source: prior

### R: Totally unimodular and balanced matrix characterisation: linear programming gives integer optima exactly when the constraint matrix has stated structure; Seymour's decomposition (1980) classifies all such matrices and gives a polynomial recognition algorithm
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: proven
- detail: Seymour (1980); extensions to bounded-subdeterminant matrices (Artmann-Weismantel-Zenklusen 2017).
- type: structure under which relaxation is exact
- used: scheduling, flow, assignment formulations
- mark: own
- source: prior

### R: Convex hull of mixed-integer sets with extended formulations: lower bounds on the size of any linear program describing the travelling salesman polytope and the matching polytope (exponential)
- topic: MATH.optim.integer-and-combinatorial-optimisation
- status: proven
- detail: Fiorini et al. (2012); Rothvoss (2014) for matching. Shows when no compact exact linear formulation exists.
- type: lower bound
- used: not used outside the field
- mark: own
- source: prior

### R: Robust linear and conic optimisation: for box, ellipsoidal and polyhedral uncertainty sets the robust counterpart is again a linear or conic program of polynomial size; chance constraints are covered by scenario-sampling bounds (number of samples about d/epsilon)
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: proven
- detail: Ben-Tal and Nemirovski (1998), Bertsimas-Sim (2004) budgeted uncertainty; Calafiore-Campi (2006) scenario approach.
- type: tractable robust counterpart with probabilistic guarantee
- used: portfolio, supply chain, grid dispatch
- mark: own
- source: prior

### R: Two-stage robust problems with recourse: affine decision rules are optimal for some uncertainty sets (box uncertainty with single-sided constraints) and within a stated factor of optimal in others; exact solution of adjustable robust problems is NP-hard in general
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: partial
- detail: Bertsimas-Goyal (2012), Ben-Tal et al. (2004); tight gaps for general sets unknown.
- type: rule with proved gap
- used: unit commitment under renewable uncertainty
- mark: own
- source: prior

### R: Data-driven distributionally robust optimisation: with Wasserstein ambiguity balls, the worst-case expected cost is a finite convex program, with finite-sample guarantee that the true cost is below the bound with stated probability
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: proven
- detail: Mohajerin Esfahani and Kuhn (2018), Gao and Kleywegt (2016).
- type: out-of-sample certificate
- used: some energy and finance systems
- mark: own
- source: prior

### R: Online algorithms with tight competitive ratios: online matching (ranking, 1-1/e; Karp-Vazirani-Vazirani 1990), online weighted bipartite matching with budgets (adwords, 1-1/e, Mehta et al. 2007), paging (k-competitive, Sleator-Tarjan 1985), and the k-server conjecture (open for general metrics, 2k-1 known, Koutsoupias-Papadimitriou 1995; randomised version disproved at polylog levels via Bubeck et al. 2023 giving polylog k)
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: partial
- detail: deterministic k-server conjecture open; Bubeck-Coester-Rabani (2023) gave randomised O(log^2 k) competitive algorithm for all metrics, disproving the claim that it needs polynomial cost.
- type: tight guarantee against worst case
- used: ad allocation, cache replacement, ride matching
- mark: own
- source: prior

### R: Online convex optimisation: gradient-based methods achieve regret O(sqrt(T)) for convex and O(log T) for strongly convex losses, matching lower bounds; multiplicative-weights and mirror descent generalise it
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: proven
- detail: Zinkevich (2003), Hazan-Agarwal-Kale (2007), Arora-Hazan-Kale survey (2012).
- type: regret bound
- used: ad bidding, online learning, load balancing
- mark: own
- source: prior

### R: Online algorithms with predictions (learning-augmented): algorithms that are near-optimal when the prediction is good and keep a worst-case competitive ratio when it is wrong, with stated consistency/robustness tradeoff (for ski rental, caching, scheduling)
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: partial
- detail: Lykouris-Vassilvitskii (2018), Purohit-Svitkina-Kumar (2018); tight tradeoff curves known for several problems, not for general metric tasks.
- type: result type with best instances
- used: early use in caching and datacentre scheduling
- mark: own
- source: prior

### R: Shortest remaining processing time and its relatives: scheduling with unknown job sizes: Gittins index policy minimises mean response time in the M/G/1 queue with unknown sizes; SRPT is optimal with known sizes; competitive ratios for multi-server scheduling are O(log P)
- topic: MATH.optim.stochastic-and-robust-optimisation
- status: proven
- detail: Schrage (1968), Gittins (1979), Scully-Harchol-Balter (2018, 2020), Leonardi-Raz (2007).
- type: optimal policy
- used: cluster schedulers (partly)
- mark: own
- source: prior

### R: Existence and computation of equilibria with proved complexity: finding a Nash equilibrium of a two-player game is PPAD-complete; a bilevel linear program is NP-hard; the price of anarchy of selfish routing is at most 4/3 for linear latencies (tight)
- topic: MATH.optim.bilevel-and-equilibrium-problems
- status: proven
- detail: Daskalakis-Goldberg-Papadimitriou, Chen-Deng (2006); Jeroslow (1985); Roughgarden-Tardos (2002).
- type: hardness and tight bound
- used: traffic pricing, market design
- mark: own
- source: prior

### R: Convex-price clearing for combinatorial markets: Walrasian equilibrium exists with one price per good exactly when valuations are gross substitutes, and the lack of such prices for general bundle bids is characterised by integrality gap of the allocation linear program; convex-hull pricing minimises uplift
- topic: MATH.optim.bilevel-and-equilibrium-problems
- status: partial
- detail: Kelso-Crawford (1982), Gul-Stacchetti (1999), Paes Leme (2017 survey), Hogan-Ring (2003) convex hull pricing.
- type: condition under which a public price exists
- used: electricity markets (uplift payments)
- mark: own
- source: prior

### R: Quasi-polynomial and quantifier-free equilibrium computation for mixed-integer bilevel problems: solvable in polynomial time when the follower's integer variables are fixed in number
- topic: MATH.optim.bilevel-and-equilibrium-problems
- status: partial
- detail: Koeppe, Queyranne, Ralphs (2010) for fixed dimension; general case beyond second level of the polynomial hierarchy (Lodi et al.).
- type: tractable special case
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Spatial branch-and-bound with McCormick relaxations with V-003: global design with a known gap needs exactly this stopping rule
- Spatial branch-and-bound with McCormick relaxations with V-090: optimal reactor network structure is a non-convex mixed-integer problem
- Spatial branch-and-bound with McCormick relaxations with V-094: blending and pooling are bilinear
- Sum-of-squares hierarchy with V-025: certificate of global optimality for ply angles
- Sum-of-squares hierarchy with V-083: bound on suboptimality for shape design
- Sum-of-squares hierarchy with V-079: global optimal landing guidance, relaxation exactness is known (lossless convexification)
- Semidefinite relaxation exactness for power flow with V-013: grid stability with inverters, convex dispatch certificates
- Gittins index and SRPT with V-064: cluster scheduling with unknown job sizes
- Learning-augmented online algorithms with V-064: heuristics tuned on traces with a worst-case fallback
- Convex-hull pricing and Walrasian existence with V-017: combination bids with one public price per good
- Robust optimisation and scenario approach with V-093: scheduling with certified gaps under uncertainty
- Extended-formulation lower bounds with V-098: shows when site-wide heat networks have no compact exact formulation
- Online matching and k-server with V-085: slot allocation at airports under arrivals unknown ahead
- Exact optimality certificates (Concorde-style) with V-031: short printing path is a travelling-salesman problem

## Impressions
Most transferable: relaxation-exactness conditions (power flow, lossless convexification, total unimodularity) because they turn a hard design problem into a certified easy one; and certificates of global optimality (branch-and-bound, sum of squares), which answer the "known gap" demand in plant, wing and layup design. Online and learning-augmented algorithms look under-used in systems scheduling. Performance-estimation proofs are a natural target for machine checking.

## Not covered
No web search was possible (budget exhausted), so recent announcements after training were not checked. Left out: stochastic programming sample-complexity, mixed-integer solver engineering, derivative-free optimisation, mechanism design (other subfield), non-smooth optimal transport solvers, quantum optimisation.
