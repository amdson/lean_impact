# ENG.control: Control, robotics and embedded systems (result pass)

## Before reading
Control theory produces certificates: a function or inequality that, if checked once, guarantees a behaviour for all time or for all members of a family. The main types are Lyapunov functions (stability), barrier functions (a safe set is never left), passivity and dissipativity (a component never creates energy, so any interconnection of such components is stable), small-gain and contraction conditions (loop gain below one means stability of the whole), reachability (the exact or over-approximated set of states a system can reach), and consensus or coverage protocols for many agents with proved convergence rates. The field also produces synthesis algorithms (predictive control, robust control via convex programs) with guarantees on feasibility and stability. Weak points are the gap between continuous-time theory and sampled, quantised code, scaling of reachability beyond a few dozen states, and certificates that survive learned components. Note: web search budget ran out after one search, so only one source was read; most leaves are from memory (mark: own).

## Sources
- S1 | https://arxiv.org/html/2408.13271v1 | read in full: yes | survey of control barrier functions (standard, higher-order, adaptive); lists limits: feasibility, discretisation, uncertainty, no general construction | new leaves: 3
- S2 | https://arxiv.org/pdf/1903.11199 | read in full: no | Ames et al. overview of control barrier functions; seen in search result only | new leaves: 0

## Result leaves
### R: Passivity theorem. The negative feedback interconnection of two passive systems is passive, and with strict passivity or detectability it is asymptotically stable; stability of the whole follows from a check on each part separately.
- topic: ENG.control.robust-and-adaptive-control
- status: proven
- detail: Classical (Willems 1972 dissipativity; Desoer and Vidyasagar; Khalil). Compositional: each part certified alone.
- type: local rule that guarantees a global property
- used: robot teleoperation, some converter control; not widely used for multi-vendor power electronics
- mark: own
- source: prior

### R: Small-gain theorem. If the product of the input-output gains of two stable systems in a loop is below one, the loop is stable; the structured singular value (mu) gives the sharp version for structured uncertainty.
- topic: ENG.control.robust-and-adaptive-control
- status: proven
- detail: Zames 1966; Doyle 1982 for mu; exact computation of mu is hard (NP-hard in general), only bounds are computable.
- type: local rule that guarantees a global property
- used: aerospace robust control; not used for network-scale compositions
- mark: own
- source: prior

### R: Compositional stability of large networks by dissipativity with a sparse supply rate (vector Lyapunov or network small-gain): if the matrix of subsystem gains satisfies a spectral-radius condition, the whole network is stable regardless of size.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Dashkovskiy, Rueffer, Wirth 2010 (small-gain for networks of input-to-state stable systems); Arcak and others for passivity-based networks.
- type: local rule that guarantees a global property
- used: some networked-control and biochemical network analysis; little in grids
- mark: own
- source: prior

### R: Plug-in stability rule. Open: a condition each converter can check at its own terminals (for example a passivity-type or frequency-domain port condition) such that any network of devices satisfying it is stable, and that real controllers meet without large conservatism.
- topic: ENG.control.robust-and-adaptive-control
- status: partial
- detail: Port-based passivity conditions for grid-following and grid-forming inverters exist (Harnefors; Pates and Mallada; Gross, Dorfler and coauthors); they hold only in limited frequency bands and with simplified network models.
- type: certificate of compositional stability
- used: research prototypes; vendors do not publish controller code
- mark: own
- source: prior

### R: Nagumo's theorem and control barrier functions. A closed set is forward invariant under a system with a given control if a function h whose zero superlevel set is the set satisfies sup over inputs of its derivative at least minus alpha of h; then a quadratic program yields the least-change safe input.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Nagumo 1942, Ames and coauthors 2014 to 2019; S1 reviews standard, higher-order and adaptive forms.
- type: certificate (safe set stays safe)
- used: adaptive cruise control, robot safety filters
- mark: in source
- source: S1

### R: Constructing a control barrier function. Given a dynamical system and a safe set, produce a function h that is valid (the quadratic program is feasible everywhere in the safe set) under input limits, or prove none exists.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: S1 notes no general construction; sum-of-squares and learned (neural) candidates exist but feasibility under input bounds is not guaranteed. Related to computing the viability kernel.
- type: synthesis of a certificate
- used: handmade for specific systems
- mark: in source
- source: S1

### R: Safety of sampled-data implementations. Conditions on sampling period and input hold such that a barrier-function safety filter run on a digital clock keeps the continuous-time safe set invariant, with explicit period bounds.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: partial
- detail: S1 notes inter-sample violations; robust and sampled-data barrier results exist for restricted classes (Breeden, Garg, Panagou 2021).
- type: bridge from continuous theory to code
- used: ad hoc small time steps
- mark: in source
- source: S1

### R: Feasibility of stacked barrier constraints. Conditions under which many barrier constraints and input bounds together admit an input at every state (no deadlock of the safety filter).
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: S1 says the quadratic program "might not have a feasible solution"; sufficient conditions exist for special cases.
- type: existence certificate
- used: not used outside the field in general form
- mark: in source
- source: S1

### R: Hamilton-Jacobi reachability. The backward reachable set of a nonlinear system with disturbances is the zero sublevel set of the viscosity solution of a Hamilton-Jacobi-Isaacs equation; it gives exact safety guarantees against worst-case disturbance.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Mitchell, Bayen, Tomlin 2005; grid computation costs grow exponentially, practical to about five or six states; decomposition and learned solvers (DeepReach, 2021) extend range without full guarantees.
- type: exact reachable set
- used: aircraft collision avoidance research
- mark: own
- source: prior

### R: Scalable verified reachability for hybrid systems with a proved over-approximation (zonotopes, support functions, Taylor models) at hundreds of continuous variables for linear dynamics and about tens for nonlinear.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: partial
- detail: Girard 2005; Frehse (SpaceEx) 2011; Althoff (CORA); linear scales to hundreds, nonlinear and switching does not; yearly ARCH competition tracks progress.
- type: algorithm with proved over-approximation
- used: automotive and aerospace verification prototypes
- mark: own
- source: prior

### R: Consensus on graphs. Agents following x_i' = sum over neighbours of (x_j - x_i) converge to the average if the graph is connected (undirected) or has a spanning tree (directed); the rate is set by the second-smallest Laplacian eigenvalue.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Olfati-Saber and Murray 2004; Moreau 2005 for time-varying graphs (uniform connectivity suffices).
- type: local rule that guarantees a global property
- used: sensor networks, formation control; clock synchronisation
- mark: own
- source: prior

### R: Distributed optimisation and control with convergence guarantees: primal-dual and gradient-tracking algorithms reach the global optimum of a sum of local convex costs over a changing graph, with linear rate under strong convexity.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Nedic and Ozdaglar 2009; Nedic, Olshevsky, Rabbat 2018 survey; Qu and Li 2018 gradient tracking.
- type: distributed algorithm with rate
- used: some distributed power dispatch trials
- mark: own
- source: prior

### R: Distributed frequency and voltage control in power networks with proved stability and optimality: primary droop plus a secondary consensus layer drives the grid to nominal frequency at minimum cost.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Dorfler, Simpson-Porco, Bullo 2016 (breaking the hierarchy); Zhao, Topcu, Li, Low 2014 (reverse engineering droop as optimisation); assumes simplified network models.
- type: protocol with proved property
- used: microgrid pilots
- mark: own
- source: prior

### R: Multi-agent path finding. Finding a minimum-total-cost collision-free set of paths is NP-hard on graphs; bounded-suboptimal solvers and decentralised rules with completeness (all agents reach goals) exist under conditions such as well-formed instances.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: partial
- detail: Yu and LaValle 2013 (hardness); Conflict-Based Search (Sharon 2015); push-and-swap and PIBT (Okumura 2019) with completeness under conditions; no decentralised rule with tight completion-time bound on general graphs.
- type: algorithm with guarantee
- used: warehouse robot fleets
- mark: own
- source: prior

### R: Safe distributed collision avoidance. Reciprocal velocity obstacles and barrier-function-based rules guarantee no collision among many agents in the plane under sensing assumptions; deadlock freedom is not guaranteed in general.
- topic: ENG.control.drones-and-low-altitude-air-traffic
- status: partial
- detail: van den Berg and coauthors 2011 (ORCA); Wang, Ames, Egerstedt 2017 (barrier certificates for multi-robot); deadlocks known in symmetric configurations.
- type: local rule that guarantees a global property (safety without liveness)
- used: games, warehouse robots, drone shows
- mark: own
- source: prior

### R: Robust model predictive control stability. With a terminal cost and terminal set satisfying a local control-Lyapunov condition, the closed loop is recursively feasible and asymptotically stable; tube methods extend this to bounded disturbances.
- topic: ENG.control.model-predictive-control
- status: proven
- detail: Mayne, Rawlings, Rao, Scokaert 2000; Mayne, Seron, Rakovic 2005 tubes.
- type: synthesis with guarantee
- used: process industry, automotive
- mark: own
- source: prior

### R: Economic model predictive control with model mismatch: stability and performance guarantees (dissipativity-based) when the stage cost is the economic objective and the model is wrong.
- topic: ENG.control.model-predictive-control
- status: partial
- detail: Rawlings and Amrit 2009; Angeli, Amrit, Rawlings 2012 (strict dissipativity); robustness to mismatch only for special cases.
- type: synthesis with guarantee
- used: some refinery trials
- mark: own
- source: prior

### R: Certified solve time for convex quadratic programs in model predictive control: an exact worst-case iteration count for active-set or first-order methods, independent of data except through problem size.
- topic: ENG.control.model-predictive-control
- status: partial
- detail: Cimini and Bemporad 2017 (exact complexity bounds for dual active-set, certified for box-constrained and some cases); Richter, Jones, Morari 2012 (first-order bounds). Related to leaf R2-CTL-012 already held; here as the method type.
- type: algorithm with proved running time
- used: embedded MPC code generators
- mark: own
- source: prior

### R: Explicit model predictive control. The optimal input is a piecewise affine function of the state, computable offline by multiparametric programming; online cost is a table lookup with bounded time.
- topic: ENG.control.model-predictive-control
- status: proven
- detail: Bemporad, Morari, Dua, Pistikopoulos 2002; number of regions grows exponentially, limiting to small problems.
- type: construction with bounded runtime
- used: automotive and power electronics
- mark: own
- source: prior

### R: Linear-quadratic regulator, Kalman filter and H-infinity control are solved exactly by Riccati equations or linear matrix inequalities, with a separation principle for output feedback of linear systems.
- topic: ENG.control.state-estimation-and-sensor-fusion
- status: proven
- detail: Kalman 1960; Doyle, Glover, Khargonekar, Francis 1989 (state-space H-infinity). The separation principle fails for nonlinear and constrained systems.
- type: closed-form synthesis
- used: everywhere in aerospace and automotive
- mark: own
- source: prior

### R: Convergence guarantees of nonlinear state estimators: contraction-based and moving-horizon observers with proved exponential error decay and bounded sensitivity to noise, including for rotation-group (attitude) estimation.
- topic: ENG.control.state-estimation-and-sensor-fusion
- status: partial
- detail: Mahony, Hamel, Pflimlin 2008 (nonlinear complementary filter on SO(3)); Rao, Rawlings, Mayne 2003 (moving horizon); extended Kalman filter has no general global guarantee; invariant EKF (Barrau, Bonnabel 2017) gives local guarantee with autonomous error dynamics.
- type: algorithm with proved convergence
- used: drone autopilots, aircraft attitude
- mark: own
- source: prior

### R: Contraction analysis. If the Jacobian of a system is uniformly negative definite in some metric, all trajectories converge to each other exponentially; this composes under feedback and parallel connection.
- topic: ENG.control.robust-and-adaptive-control
- status: proven
- detail: Lohmiller and Slotine 1998; Manchester and Slotine 2017 for control contraction metrics (constructive nonlinear tracking design via convex search).
- type: certificate that composes
- used: research; basis of some learning-stable controllers
- mark: own
- source: prior

### R: Stability certificates for controllers containing a neural network: sum-of-squares, integral quadratic constraints or Lipschitz bounds proving a closed loop with a learned policy stays stable in a stated region.
- topic: ENG.control.robust-and-adaptive-control
- status: partial
- detail: Yin, Seiler, Arcak 2021 (IQC for neural controllers); Chang, Roohi, Gao 2019 (neural Lyapunov functions); region certified is typically small and the check scales poorly with network width.
- type: certificate for learned component
- used: research
- mark: own
- source: prior

### R: Adaptive control stability. Model-reference adaptive control with a Lyapunov-based update law gives bounded signals and tracking error to zero for linear plants with matched parameters; transient performance bounds come from L1 adaptive control with fast adaptation.
- topic: ENG.control.robust-and-adaptive-control
- status: proven
- detail: Narendra and Annaswamy; Hovakimyan and Cao 2010 (L1). Fast adaptation with unmodeled dynamics lacks general guarantees; certification of adaptive flight code remains unsettled.
- type: control law with proved property
- used: NASA flight tests (X-48B, AirSTAR)
- mark: own
- source: prior

### R: Sampling-based motion planning optimality. RRT-star and PRM-star are asymptotically optimal with probability one, and the number of samples needed scales like log n connectivity radius; completeness is only probabilistic.
- topic: ENG.control.motion-planning
- status: proven
- detail: Karaman and Frazzoli 2011. No finite-sample bound with a certificate of near-optimality in general; certified planning via convex decomposition of free space (graphs of convex sets, Marcucci 2023) gives provable optimum for restricted cases.
- type: algorithm with probabilistic guarantee
- used: robot arms, autonomous vehicles
- mark: own
- source: prior

### R: Trajectory planning over graphs of convex sets: shortest collision-free path in a union of convex regions found as a mixed-integer convex program whose convex relaxation is often tight, giving global optimum or a certified gap.
- topic: ENG.control.motion-planning
- status: proven
- detail: Marcucci, Umenberger, Parrilo, Tedrake 2023 (Science Robotics). Regions must be computed in advance; scales to tens of dimensions only with good relaxations.
- type: algorithm with optimality gap
- used: Boston Dynamics and academic arm planning
- mark: own
- source: prior

### R: Runtime assurance (simplex architecture). A verified simple controller with a proved recoverable set plus a monitor that switches from an unverified complex controller guarantees safety even if the complex controller is arbitrary.
- topic: ENG.control.autonomous-driving
- status: proven
- detail: Sha 2001; Responsibility-Sensitive Safety (Shalev-Shwartz et al. 2017) formalises safe following distance; the envelope check is proved, completeness of the envelope (not too conservative) is not.
- type: protocol with proved property
- used: aircraft (ACAS Xu verified logic), some driver assistance
- mark: own
- source: prior

### R: Co-design of control and schedule: stability of a control loop under deadline misses, jitter and delay holds if the miss pattern satisfies a weakly-hard constraint (at most m misses in any k consecutive periods), checked by a joint spectral radius or linear matrix inequality.
- topic: ACM-real-time-systems
- status: partial
- detail: Hespanha, Naghshtabrizi 2007 (networked control); Bernat, Burns, Llamosi 2001 (weakly-hard); Maggio and coauthors 2020 (survey); checks are conservative and rarely tied to the real multicore timing analysis.
- type: bridge from theory to implementation
- used: academic; some automotive scheduling tools
- mark: own
- source: prior

### R: Synthesis from temporal logic specification for hybrid and discrete systems: given a specification in a fragment (reactive generalised reactivity of rank one), an algorithm produces a controller that provably satisfies it or reports none exists; abstraction links it to continuous dynamics.
- topic: ENG.control.industrial-automation-and-programmable-c
- status: proven
- detail: Pnueli and Rosner 1989; Piterman, Pnueli, Sa'ar 2006 (rank-one in cubic time); Tabuada 2009 (bisimulation abstraction); continuous abstraction scales to about five states.
- type: correct-by-construction synthesis
- used: tools (Slugs, TuLiP) for research; limited industrial adoption
- mark: own
- source: prior

### R: Assume-guarantee contracts for cyber-physical components: algebra of contracts (composition, refinement, quotient) such that verifying each component against its contract proves the system.
- topic: ENG.control.industrial-automation-and-programmable-c
- status: proven
- detail: Benveniste et al. 2018 (contracts for system design); Incer, Benveniste, Sangiovanni-Vincentelli, Seshia 2022 (hypercontracts); timing and safety contracts for machine modules not standardised.
- type: compositional certificate
- used: some automotive and avionics design tools
- mark: own
- source: prior

### R: Chatter stability lobes. Stability of milling as a delay-differential equation with periodic coefficients is decided by semi-discretisation or the Floquet criterion, giving a spindle-speed versus depth-of-cut map; robust versions for uncertain parameters are only conservative.
- topic: ENG.control.industrial-automation-and-programmable-c
- status: partial
- detail: Insperger and Stepan 2002 (semi-discretisation); Altintas and Budak 1995 (zero-order approximation).
- type: stability map
- used: machining software
- mark: own
- source: prior

## Link hints
- Plug-in stability rule with V-168: a terminal-checkable passivity condition per converter is the missing composable rule.
- Plug-in stability rule with V-013: same rule would let a grid of inverters from many makers run with no synchronous reserve.
- Passivity theorem with V-168: parts certified separately, whole stable, suits devices with private code if only port behaviour is shared.
- Barrier functions with V-117: runtime monitor with proved safe fallback is a barrier-function filter around a learned policy.
- Runtime assurance with V-117: simplex architecture is exactly the monitor plus verified fallback structure.
- Barrier feasibility conditions with V-118: speed-and-separation guarantee needs a safety filter that is not too conservative.
- Barrier functions with V-225: hard-constraint safety while agents learn via a filter.
- Hamilton-Jacobi reachability with V-082: reachable set under actuator failure computed exactly for small-state models.
- Scalable reachability with V-125: over-approximation scaling is the stated bottleneck.
- Certified QP iteration counts with V-119: solve-time certificate for model predictive control on cheap chip.
- Explicit MPC with V-119: bounded lookup time for small problems.
- Economic MPC dissipativity with V-092: dissipativity-based proof under model mismatch.
- Neural-network stability certificates with V-075 and V-120: certified envelope for learned flight controllers.
- Adaptive control L1 with V-075: fast adaptation with transient bounds.
- Weakly-hard control co-design with V-128 and V-127: stability proof that survives deadline misses on multicore.
- Temporal-logic synthesis with V-121: correct-by-construction controller programs from specification.
- Assume-guarantee contracts with V-122: interface contracts for plug-and-play machine modules.
- Multi-agent path finding completeness with V-124: decentralised rules with completion time and no deadlock.
- Distributed collision avoidance with V-015: drone traffic without central control.
- Distributed frequency control with V-161: coordinating many home devices as one plant with feeder limits.
- Chatter stability lobes with V-145: robust version for uncertain tool dynamics.
- Graph-of-convex-sets planning with V-157: global optimum planning in robot workspaces.

## Impressions
Most transferable: composition certificates (passivity, small-gain, contraction, contracts) to multi-vendor systems such as grids and production lines; barrier-function filters and runtime assurance to any learned policy needing a safety case; certified-iteration-count optimisation to embedded chips. The recurring gap is between the clean continuous-time theorem and the implemented, sampled, quantised, multi-vendor system.

## Not covered
Only one search and one full page read were possible (search budget exhausted), so recent breakthroughs and prize citations were not searched. Not covered: stochastic and risk-sensitive control, networked control with quantisation limits (data-rate theorem), extremum seeking, repetitive control, spacecraft attitude specifics, soft robotics, quantum control, haptics.
