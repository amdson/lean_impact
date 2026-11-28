# ENG.aerospace: Aerospace engineering (result pass)

## Before reading
Aerospace theory is mostly a theory of designed systems that must be safe without being testable to the required level. Its results come in these groups. Exact optima of idealised problems (the elliptic lift distribution, the Sears-Haack body, the Hohmann transfer and its limits, optimal staging, the Goddard singular arc). Stability and robustness certificates for control (control barrier functions, runtime assurance, adaptive control with bounded transient, structured-singular-value flutter margins). Topological obstructions (no continuous feedback can stabilise attitude on the rotation group from every start). Convex reformulations that turn non-convex guidance into problems with a checkable global optimum (lossless convexification). Combinatorial results for traffic (scheduling landings with limited position shifting, ground holding) and for conflict resolution (sequential resolution stability, reciprocal avoidance without deadlock proofs). Kinematic design theory for deployable structures (rigid foldable meshes). The open gaps are concentrated where guarantees meet real uncertainty: a flutter certificate over a whole flight envelope, a laminar-flow envelope guarantee, certified learning controllers, coordination of satellite operators, and decentralised aircraft separation with a collision probability that can be shown. Before reading I wrote the leaves I could think of from memory by topic. I then read five pages (a 2024 paper on discrete-time lossless convexification, a 2025 paper on a collision-time metric for low Earth orbit, a paper on rigid foldable quadrilateral meshes, a paper on control barrier function runtime assurance for fixed-wing aircraft, the abstract page of a paper on sequential conflict resolution) and added what they stated.

## Sources
- S1 | https://arxiv.org/html/2410.09748 | read in full: no (abstract end, the whole introduction, the conclusion; skipped the proofs and numerical examples) | guarantees for lossless convexification in discrete time | new leaves: 2
- S2 | https://arxiv.org/html/2512.09643v2 | read in full: no (abstract end, introduction, discussion; skipped methods and tables) | the "CRASH Clock" collision-time metric for megaconstellations | new leaves: 2
- S3 | https://arxiv.org/abs/1010.0448 | read in full: no (abstract page only) | stability of aircraft flows under sequential conflict resolution | new leaves: 1
- S4 | https://arxiv.org/html/2003.12896 | read in full: no (abstract, introduction, discussion of the inverse problem; skipped the proof of the rigidity theorem and the marching algorithm details) | design and deformation of all rigidly and flat-foldable quadrilateral mesh origami | new leaves: 2
- S5 | https://arxiv.org/html/2403.02508 | read in full: no (abstract, introduction, conclusion) | control barrier function safety filter for fixed-wing collision avoidance and geofencing | new leaves: 2
- S6 | web search summaries: lossless convexification and successive convexification papers, flutter robust-analysis papers and patents, decentralised conflict resolution papers, run-time assurance tutorial (Feron et al., arXiv 2110.03506), satellite collision-avoidance optimal control papers | read in full: no (search summary) | placed leaves and checked what exists | new leaves: 3

## Result leaves
### R: Lossless convexification in continuous time: for a class of optimal control problems whose only nonconvexity is a lower bound on the thrust magnitude (and similar nonconvex input constraints), the convex relaxation using a slack variable has an optimal solution that is feasible and optimal for the original problem, by the maximum principle, so powered-descent guidance can be solved with a polynomial-time convex solver
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- status: proven
- detail: Acikmese and Ploen (2005, 2007); generalisations to pointing constraints, integer constraints and some state constraints (S1 and S6). Convexity with general state constraints such as a landing glide-slope cone holds only if the trajectory touches the cone finitely many times (search summary of a tutorial).
- type: exact convex reformulation of a nonconvex design problem
- used: flight-tested (Mars-landing demonstrations) and a baseline for lunar landing, according to S1
- mark: in source
- source: S1

### R: Discrete-time lossless convexification: after an arbitrarily small perturbation of the dynamics, the optimal solution of the discretised convex relaxation satisfies the original nonconvex constraints at all but at most n_x minus 1 time grid points (n_x the state dimension); without the perturbation the relaxed solution can violate the original constraint at one, several or all grid points; for long-horizon cases where strict transversality fails the method is repaired by bisection on the value function
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- status: partial
- detail: S1 (2024, Applied Mathematics and Aeronautics at the University of Washington). A page overturned a belief of mine: I had taken lossless convexification as an exact result in the form used on computers; S1 states that continuous-time theory does not carry over to the discretised problem and gives counter-examples. Missing: zero violation (not "at most n_x minus 1") under natural conditions, treatment of general nonconvex constraints beyond the single magnitude lower bound, and guarantees between grid points (continuous-time constraint satisfaction).
- type: guarantee for the form actually computed
- used: not used as theorem
- mark: in source
- source: S1

### R: Successive convexification (repeatedly solving convex subproblems around the last iterate with trust regions) converges to a point satisfying first-order optimality conditions of the nonconvex trajectory problem, for stated conditions on the dynamics and constraints
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- status: partial
- detail: Mao, Szmuk and Acikmeşe (2018) from memory and search summary (arXiv 1811.10803 and related titles); the limit is a local, not global, optimum. Missing: a certificate of global optimality or a bound on suboptimality for landing and ascent problems with state-triggered constraints.
- type: local convergence guarantee
- used: onboard guidance research and some flight tests
- mark: own
- source: S6

### R: Hohmann transfer optimality: among all impulsive transfers between coplanar circular orbits whose radius ratio is below about 11.94, the two-impulse Hohmann transfer minimises total velocity change; above about 15.58 the three-impulse bi-elliptic transfer is always better, and between the two values the answer depends on the intermediate radius
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- status: proven
- detail: Hohmann (1925); Barrar (1963), Moyer (1965) for optimality among all-impulse transfers; numbers from memory. Missing: guaranteed global optimality for transfers with low thrust and perturbations (only local certificates).
- type: exact optimum
- used: universal in mission design
- mark: own
- source: prior

### R: Optimal staging for minimum launch mass: for a rocket with N stages each of known specific impulse and structural fraction, the stage velocity increments that minimise total initial mass for a given total velocity increment are given by Lagrange conditions with a closed form when structural fractions are equal (equal split of the velocity increment) and a single scalar equation otherwise
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- status: proven
- detail: Tsiolkovsky rocket equation with Lagrange multipliers; Hall and Zambrano (1950s), from memory. Missing: optimal staging with reusable stages and with return propellant reserves as a proved result.
- type: closed-form optimum of a designed vehicle
- used: textbook
- mark: own
- source: prior

### R: Goddard problem (maximum altitude of a vertical rocket with drag): the optimal thrust has three arcs, full thrust, then a singular arc of intermediate thrust that keeps a specific combination constant, then zero thrust, proved by Pontryagin's principle
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- status: proven
- detail: Goddard (1919); Tsiotras and Kelley (1991), from memory. Missing: the same structure result for full three-dimensional ascent with heating and structural load limits.
- type: structure of optimal control
- used: reference problem
- mark: own
- source: prior

### R: Topological obstruction for attitude control: no continuous time-invariant state feedback can globally asymptotically stabilise the attitude of a rigid body on the rotation group from every initial condition (the space is not contractible), but a hybrid feedback with hysteresis achieves global stability
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- status: proven
- detail: Bhat and Bernstein (2000) for the obstruction; Mayhew, Sanfelice and Teel (2011) for hybrid feedback; from memory. Also, the standard "almost-global" smooth results (and unwinding of quaternion-based controllers) follow. Missing: robust hybrid designs with sensor noise and actuator limits and a bound on chattering.
- type: impossibility plus construction
- used: used in attitude control design
- mark: own
- source: prior

### R: Complementary-filter attitude estimators on the rotation group are almost-globally asymptotically stable (all initial errors except a measure-zero set), and no continuous estimator on that group can be globally stable
- topic: ENG.aerospace.flight-control-and-avionics
- status: proven
- detail: Mahony, Hamel and Pflimlin (2008), from memory. Missing: an estimator with a proved error bound under aircraft acceleration that corrupts the gravity reference.
- type: stability certificate with topological limit
- used: used in nearly every small flight controller
- mark: own
- source: prior

### R: Control moment gyroscope clusters have singular gimbal configurations where no torque can be produced along some direction; some singularities cannot be escaped by null motion (they are impassable), so no steering law avoids all singularities for a given cluster
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- status: proven
- detail: Margulies and Aubrun (1978); Bedrossian, Paradiso, Bergmann and Rowell (1990), from memory; the statement about all singularities needs checking. Missing: a cluster geometry and steering law with a proved attitude-agility guarantee.
- type: obstruction
- used: used in design of satellite attitude control
- mark: own
- source: prior

### R: Attainable moment set under actuator failure: for static linear control allocation, the achievable moments of a set of effectors form a zonotope, and the aircraft remains controllable in all three axes after a stuck surface exactly when the origin lies in the interior of the remaining zonotope; with rate limits and nonlinear effectiveness only sufficient tests are known
- topic: ENG.aerospace.flight-control-and-avionics
- status: partial
- detail: A standard geometric fact (convex hull and Minkowski sum of segments); the failure-time recovery with dynamics is the part V-082 asks about. Missing: the reachable set under failure for nonlinear flight dynamics with a proved recovery.
- type: geometric characterisation
- used: used in control allocation design
- mark: own
- source: prior

### R: Control barrier functions: if a continuously differentiable function h defined on the safe set {h at least 0} satisfies, for every state, the existence of an input making the derivative of h at least minus alpha of h, then the safe set is forward invariant under any locally Lipschitz controller meeting that condition, and a quadratic program computes the minimal change to a nominal controller (a safety filter)
- topic: ENG.aerospace.flight-control-and-avionics
- status: proven
- detail: Ames, Xu, Grizzle and Tabuada (2017) and related; S5 and a search summary of the run-time assurance tutorial. Missing: a systematic way to construct a valid function for general nonlinear dynamics with input limits (existence amounts to finding a controlled invariant set); S5 states that how to design safe control laws for use in runtime assurance is still an open problem.
- type: invariance certificate and safety filter
- used: flown on a fixed-wing test aircraft in simulation (S5), and on a jet according to a search summary
- mark: in source
- source: S5

### R: Safety-filter control for fixed-wing aircraft: control barrier functions (high-order and backstepping versions for a Dubins-type kinematic model, and simplified position-based versions) with proved safety for collision avoidance and geofencing simultaneously, verified in simulation of a nonlinear kinematic model and a high-fidelity dynamic model
- topic: ENG.aerospace.flight-control-and-avionics
- status: partial
- detail: S5 (2024). Missing: guarantees with input limits (the authors plan the backup-set method), with angle-of-attack and attitude constraints, with sensing error and with many interacting aircraft, and any acceptance of such filters by a regulator (the search found none).
- type: certified safety filter for a designed aircraft system
- used: simulation; hardware experiments planned
- mark: in source
- source: S5

### R: Adaptive flight control with bounded transient: the L1 adaptive controller gives uniform bounds on the difference between the real and an ideal reference system in both signal norms, with bounds shrinking with sampling rate and filter bandwidth; classical model-reference adaptive control gives asymptotic stability and parameter convergence only under persistent excitation
- topic: ENG.aerospace.flight-control-and-avionics
- status: partial
- detail: Hovakimyan and Cao (2010), from memory. Missing: a certification-accepted proof of stability margins (time-delay margin) for the learning-based or adaptive controllers whose software changes in flight, as V-075 asks.
- type: transient guarantee for adaptive control
- used: flight tests on research aircraft
- mark: own
- source: prior

### R: Receiver autonomous integrity monitoring: under the assumption of independent Gaussian measurement errors with known variance, the parity-space test is the optimal detector of a single biased satellite and the protection level bounding the position error at a stated integrity risk is computable from the geometry
- topic: ENG.aerospace.flight-control-and-avionics
- status: proven
- detail: Parkinson and Axelrad (1988), Brown (1992), from memory. Missing: protection levels with proved integrity when the errors are multipath and heavy-tailed (urban), which is V-115's gap.
- type: detection optimality under a noise model
- used: standard in aviation navigation
- mark: own
- source: prior

### R: Prandtl lifting-line optimum: for a given span and total lift, the minimum induced drag is attained by the elliptic lift distribution; for a given root bending moment (a structural constraint), the minimum is attained by a bell-shaped distribution which gives about 11 percent less induced drag at fixed lift and a span about 22 percent greater
- topic: ENG.aerospace.aerodynamic-design
- status: proven
- detail: Prandtl (1918, 1933); Jones (1950); numbers from memory. Missing: a proved global optimum for full wing shape with viscous drag, compressibility and structural weight modelled together.
- type: exact optimum in a model
- used: textbook; guides wingtip and span choices
- mark: own
- source: prior

### R: Minimum wave drag: in linearised supersonic flow, among bodies of given length and volume the Sears-Haack body has the smallest wave drag; among those of given length and base area the von Karman ogive does
- topic: ENG.aerospace.aerodynamic-design
- status: proven
- detail: Sears (1947), Haack (1947), von Karman, from memory. Missing: global optimum for the nonlinear transonic and supersonic flow of complete configurations.
- type: exact optimum in a model
- used: textbook design
- mark: own
- source: prior

### R: Aerodynamic shape optimisation is multimodal: starting a gradient method from different initial shapes in transonic or viscous flow can give different local minima with different drag, and no method certifies a global minimum or bounds the gap for a wing or body
- topic: ENG.aerospace.aerodynamic-design
- status: open
- detail: Multimodality was reported for inviscid and viscous cases by Chernukhin and Zingg (2013), from memory. Missing: any relaxation or bound; the problem V-083 asks about.
- type: gap in a global-optimality certificate
- used: not used
- mark: own
- source: prior

### R: Upper bound on turbulent dissipation by the background method: for shear-driven turbulent flow with fixed wall velocity U and width h, the energy dissipation per unit mass is bounded by a constant times U cubed over h, independent of viscosity; the true scaling for plane Couette flow is lower by a logarithmic factor
- topic: ENG.aerospace.aerodynamic-design
- status: proven
- detail: Doering and Constantin (1992); Constantin and Doering; Plasting and Kerswell for the improved bounds, from memory. Missing: a bound that is tight in its viscosity dependence, and a bound for external flows with separation.
- type: rigorous bound on a turbulent quantity
- used: not used outside fluid mechanics
- mark: own
- source: prior

### R: Non-modal growth and bypass transition: the linearised flow in a shear layer can amplify disturbances in energy by a factor growing like the square of the Reynolds number even when every normal mode decays (non-normal operator), so linear eigenvalue stability alone does not certify a transition-free envelope
- topic: ENG.aerospace.aerodynamic-design
- status: proven
- detail: Butler and Farrell (1992); Trefethen, Trefethen, Reddy and Driscoll (1993), from memory. Missing: a guaranteed transition-free envelope for a laminar-flow wing given roughness and noise, which V-084 asks for; present methods use an empirical growth-factor criterion.
- type: non-normality limit on a certificate
- used: guides transition prediction
- mark: own
- source: prior

### R: Robust flutter margin: the structured singular value (mu) analysis gives a flutter speed that stays valid for a stated set of model errors, but computing the structured singular value exactly is NP-hard, so only upper bounds are used; for structural nonlinearity such as free play, linear flutter speed need not be conservative (limit-cycle oscillations occur below it)
- topic: ENG.aerospace.aircraft-structures-and-aeroelasticity
- status: partial
- detail: Lind and Brenner (1997) for mu-based flutter margin; Braatz, Young, Doyle and Morari (1994) for hardness; from memory and search summary of flutter papers and patents. A search summary also reports that flutter speed prediction is sensitive to how accurately damping is identified. Missing: a certificate over the whole flight envelope (Mach, altitude, fuel state, structural nonlinearity), which V-074 asks for.
- type: robust stability bound with hardness
- used: used in flight-test flutter prediction
- mark: own
- source: S6

### R: Buckling of thin shells: imperfection sensitivity (Koiter) makes real cylindrical shells buckle at a fraction (often between a fifth and a half) of the classical linear buckling load; a design rule with a proved lower bound on the buckling load for a stated class of imperfections does not exist
- topic: ENG.aerospace.aircraft-structures-and-aeroelasticity
- status: open
- detail: Koiter (1945); knockdown factors from NASA SP-8007 are empirical. Missing: a lower-bound theorem or computed certificate for a defined imperfection set, enabling lighter shells.
- type: gap in a guaranteed lower bound
- used: empirical knockdown factors in design
- mark: own
- source: prior

### R: Michell structures and truss topology optimisation: minimum-compliance design of a truss on a ground structure is a convex problem (a linear or semidefinite program), the minimum-weight stress-limited layout is the Michell continuum and its optimality is certified by a dual strain field
- topic: ENG.aerospace.aircraft-structures-and-aeroelasticity
- status: proven
- detail: Michell (1904); Dorn, Gomory and Greenberg (1964) for linear programming form; Prager and Rozvany for optimality conditions; from memory. Related held leaves: RP-142 on relaxation of shape optimisation. Missing: global optimality with discrete member sizes, buckling and manufacturing limits.
- type: convex certificate of optimal design
- used: used in lightweight design
- mark: own
- source: prior

### R: Rigid-foldable and flat-foldable quadrilateral mesh origami: a rigidity theorem characterises all compatible crease patterns around one panel (given the sector angles and mountain-valley assignments at three of four vertices, the fourth is determined), so a whole mesh and its one-parameter flat-to-folded motion can be computed by marching panel to panel
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Feng, Dang, James and Plucinsky (S4, 2020). Held leaf RP-170 describes the partial classification and branching; this leaf gives the design theorem and marching algorithm. Related local rules: Kawasaki's theorem for flat-foldable degree-four vertices, and (search summary of Hull and Tachi) a flat-foldable degree-four vertex has a rigid folding motion from the flat state in its double-line version.
- type: design theorem with constructive algorithm
- used: used in deployable structure design research
- mark: in source
- source: S4

### R: Inverse design of a deployable rigid-foldable surface: given a target surface, find a crease pattern of a rigidly and flat-foldable quadrilateral mesh whose shape along its motion approximates the target, with the full ideal kinematics known
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: open
- detail: S4 calls the inverse problem far more difficult than the forward problem, says the configuration space is "simultaneously massive and fraught with robustness issues", restricts to patterns with two special properties, and reports promising initial results only. A search summary adds a later two-stage optimisation that approximates general surfaces under the rigidity and flat-foldability constraints. Missing: existence results (which surfaces can be approximated, with what error) and robustness to manufacturing error.
- type: inverse problem with partial algorithms
- used: not used
- mark: in source
- source: S4

### R: Sequential conflict resolution of intersecting aircraft flows is stable: for an infinite flow through a finite control volume, upper bounds on the maximal deviation of an aircraft from its route under pairwise sequential resolution maneuvers can be derived, with non-symmetric bounds for flows of positive width, and stability holds for all flow geometries treated
- topic: ENG.aerospace.air-traffic-management
- status: partial
- detail: Hand, Mao and Feron (2010), as stated in the abstract of S3 (I read only the abstract page). Missing: bounds with more than two flows meeting, with delays and communication loss, and with different aircraft speeds in a mixed fleet.
- type: stability bound for a rule-based resolution scheme
- used: not used
- mark: in source
- source: S3

### R: Reciprocal collision avoidance (velocity obstacles with equal sharing of responsibility) guarantees collision-free motion for agents with perfect knowledge and holonomic motion under stated conditions, but gives no proof of deadlock freedom or liveness, and no proof for real aircraft with turn limits, delay and measurement error
- topic: ENG.aerospace.air-traffic-management
- status: partial
- detail: van den Berg, Guy, Lin and Manocha (2011) from memory, and a search summary of decentralised conflict resolution papers that report mostly simulation or learning-based methods without formal guarantees. Missing: a decentralised rule with a proved collision-free and progress guarantee under realistic dynamics, giving the collision probability that regulators require (V-015).
- type: safety guarantee under idealisation
- used: used in robot and drone navigation
- mark: own
- source: S6

### R: Landing scheduling and ground-holding: sequencing aircraft on a runway to minimise total delay is NP-hard in general, but with limited position shifting (each aircraft may move at most k places from its first-come order) a dynamic program runs in time linear in the number of aircraft and exponential only in k; the single-airport ground-holding problem is a linear program with integral solutions
- topic: ENG.aerospace.air-traffic-management
- status: proven
- detail: Balakrishnan and Chandran (2010) for position shifting; Terrab and Odoni (1993) for ground holding; both from memory. Missing: guarantees for multiple dependent runways and sectors with uncertainty in demand and weather.
- type: tractable special cases of a hard problem
- used: used in tools for sequencing
- mark: own
- source: prior

### R: Collision-time metric for low Earth orbit: if all satellite manoeuvres stopped, the expected time to a collision can be computed analytically from the number densities of objects by shell, object sizes and relative speeds (a gas-kinetic estimate assuming randomised orbits), and analytic and simulated values agree within a factor of two; the reported value rose from 164 days in 2018 to 5.5 days in 2025
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- status: partial
- detail: S2 (2025). The estimate assumes random orbit phases and ignores ideal constellation design; the authors note that constellations with designed phasing could change the number. A page changed a belief of mine: I had assumed the orbital environment could ride out a lapse in manoeuvring for months; S2 puts the margin at days. Missing: a bound for a designed constellation with phasing, and a proof of what station-keeping error keeps conjunctions away.
- type: analytic risk estimate
- used: proposed as an indicator
- mark: in source
- source: S2

### R: Orbital runaway threshold: in a lumped model of the number of objects at an altitude, there is a population above which debris growth from collisions exceeds removal by drag and disposal, so growth is self-sustaining (Kessler's cascade); the main Starlink shell near 550 kilometres is reported to lie inside the unstable range
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- status: partial
- detail: Kessler and Cour-Palais (1978), Liou and Johnson (2008), as cited in S2. Missing: a proved safe population bound for a designed constellation with stated disposal reliability.
- type: threshold from a dynamical model
- used: used for policy
- mark: in source
- source: S2

### R: Automatic collision avoidance among competing satellite operators with a bound on each pair's collision probability when each operator manoeuvres for its own interest (different risk thresholds and data)
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- status: open
- detail: A search summary reports fuel-optimal avoidance with station-keeping constraints and reinforcement-learning methods, all as optimisation or simulation without a formal guarantee, and one preprint reports 207,000 automated manoeuvres by one operator in six months. Missing: a coordination protocol with a proved collision-probability bound, and a probability-of-collision computation robust to dilution when position uncertainty is large (the dilution effect, known from Alfano and others from memory).
- type: coordination guarantee
- used: not used
- mark: own
- source: S6

### R: Fuel-optimal impulsive rendezvous in the Hill-Clohessy-Wiltshire relative-motion model: necessary conditions are given by the primer vector (Lawden), and on a fixed time grid the problem is a linear program; a global optimum with free impulse times is certified only through a gridding argument
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- status: partial
- detail: Lawden (1963); Lion and Handelsman (1968), from memory. Missing: a certificate of global optimality over impulse times, and the same with perturbations and constellation-wide fuel constraints (V-081).
- type: necessary conditions and discretised optimum
- used: used in mission planning
- mark: own
- source: prior

## Link hints
- Discrete-time lossless convexification with V-083: an exact convex route to a global optimum for a restricted class of design problems, with a proved gap.
- Lossless convexification with V-082: recovery trajectories after actuator failure computed with a certificate.
- Control barrier functions and safety filter with V-117: a safety case for a learned policy via a checked runtime monitor with a proved invariance property.
- Control barrier function runtime assurance with V-075: adaptive and learning flight controllers inside a certified envelope.
- Control barrier function safety filter with V-015: dense autonomous air traffic of drones without central control, if extended to many agents.
- Reciprocal avoidance gap with V-124 and V-015: decentralised robot teams and aircraft with proved no-deadlock.
- Robust flutter margin with V-074: a mathematical certificate that a wing is free of flutter across the envelope.
- Non-modal growth with V-084: laminar-flow wing guarantee.
- Aerodynamic shape multimodality with V-083: proved global optimum or a bound.
- Topological attitude obstruction with V-082: attitude recovery with a guarantee of global convergence.
- Collision-time metric and orbital runaway threshold with V-080 and V-081: collision avoidance among operators and a guaranteed slot, margin and fuel for a fleet.
- Primer vector rendezvous with V-081: fuel-minimum fleet keeping.
- Rigid-foldable quad meshes with V-078: morphing and shape-changing surfaces guaranteed fatigue-safe.
- Origami inverse design with V-359: a catalogue of printable structured materials covering every stiffness behaviour.
- Buckling lower bound with V-078: certifiable lightweight shells.
- Landing scheduling with limited position shifting with V-015: guaranteed throughput for dense air traffic.
- Receiver integrity monitoring with V-115 and V-086: integrity bounds in cities and under interference.

## Impressions
The most transferable aerospace results are the convexification and invariance results (lossless convexification, control barrier functions), since they turn a non-convex design or safety question into a convex or checkable one. The page on discrete-time lossless convexification showed that the form used on computers lacks a clean guarantee, which makes it a concrete target for a machine-checked proof: the theorem with at most n_x minus 1 violations after perturbation, and the removal of the perturbation. Topological obstructions (attitude control, estimator on the rotation group) tell where an "everywhere stable" claim cannot be made. The collision-time page changed my picture of constellation risk, but it is an estimate, not a theorem. The weakest area is anything that must hold over a flight envelope with uncertainty (flutter, laminar transition, buckling): no guarantee exists and the proven pieces are idealised.

## Not covered
Rotorcraft, hypersonics and re-entry heating, propulsion cycles, combustion instability, orbital mechanics in the three-body problem and low-energy transfers, space debris removal, spacecraft thermal design, composites failure theory, noise.
