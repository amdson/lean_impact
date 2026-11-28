# ENG.aerospace: Aerospace engineering (value pass)

## Before reading
Aerospace designs aircraft, spacecraft, launch vehicles and the airspace around them. Its money sits in fuel (airlines spend roughly a quarter of operating cost on it), in development programmes that run to billions of dollars and are dominated by verification and certification, in lost vehicles and satellites, and in an airspace and orbit that are near capacity. Nearly everything is built to a specified model (aerodynamic and structural models, control laws, flight software, trajectories), so exact results about the model carry over. Unaided leaves, by topic: (aerodynamic-design) shapes that keep air flow smooth over long stretches of wing, and wing shapes optimised with a guaranteed global optimum; (aircraft-structures-and-aeroelasticity) a certificate that a wing cannot flutter anywhere in its flight envelope, including oscillations that start below the linear flutter speed, and structures that change shape in flight without fatigue failure; (flight-control-and-avionics) adaptive and learning controllers with a proved stability envelope, software proved correct to replace most testing, and a certified way to combine many redundant sensors; (spacecraft-design-and-attitude-control) attitude control that provably works under actuator failure, and autonomous satellite collision avoidance without phone calls between operators; (launch-vehicles-and-trajectories) real-time onboard guidance with a global-optimality guarantee for landing and low-thrust transfer, and abort or landing guidance with a proved reachable set; (air-traffic-management) proved-capacity routing and slot allocation at congested airports and airways, and conflict-free arrival sequencing; (deployable-and-lightweight-structures) not repeated here beyond the held entry on fold-out structures.

## Sources
- S1 | https://nap.nationalacademies.org/read/11664/chapter/11 | US decadal survey of civil aeronautics: adaptive flight control and certification named as key barriers | new leaves: 2
- S2 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8788539/ | Status of commercial aircraft morphing wings: demonstrated, not certified | new leaves: 1
- S3 | https://link.springer.com/article/10.1007/s11071-025-11065-8 | Nonlinear flutter and limit cycle prediction: costly, only partly reliable | new leaves: 1
- S4 | https://arxiv.org/html/2405.20449v1 | Convex-optimisation guidance for landing and low-thrust transfer; on-board global optimality gap | new leaves: 2
- S5 | https://carnegieendowment.org/research/2023/09/promoting-international-cooperation-to-avoid-collisions-between-satellites | Satellite collision avoidance: no comprehensive regime, manual coordination does not scale | new leaves: 1
- S6 | https://arxiv.org/pdf/2506.13821 | Software verification is 60 to 75 percent of avionics software cost; formal methods savings unquantified | new leaves: 1

## Value leaves
### V: A mathematical certificate that a wing or whole aircraft is free of flutter and sub-critical oscillation across its entire flight envelope, replacing most flight flutter testing
- topic: ENG.aerospace.aircraft-structures-and-aeroelasticity
- wants: aircraft makers, regulators, military (store clearance for each weapon loading)
- state: stalled
- worth: speculative: flutter clearance flight test campaigns and conservative structural margins cost tens of millions of dollars per new type, and military store-configuration clearance is a recurring cost.
- model: designed
- obstacles: nonlinear analysis is costly and convergence-sensitive (design question); structural variability between airframes (partly experiment); small flutter-speed errors become large oscillation-amplitude errors (design question).
- practice: linear analysis with safety factor plus incremental flight testing approaching the boundary.
- math: a computable sound over-approximation (Lyapunov or sum-of-squares style certificate) of the coupled fluid and structure model with parameter ranges.
- mark: in source
- source: S3

### V: Adaptive and learning flight controllers with a certified stability and performance envelope
- topic: ENG.aerospace.flight-control-and-avionics
- wants: aircraft and drone makers, regulators
- state: stalled
- worth: speculative: would allow control that survives damage and icing; the survey names it as a top challenge but gives no dollar figure.
- model: designed
- obstacles: no accepted certification method for software that changes its own behaviour (design question and regulatory); verifying learned components (design question).
- practice: fixed gain-scheduled control with exhaustive simulation; adaptive control used only in experiments.
- math: robust stability bounds for adaptation laws with explicit transient bounds; verified neural controller certificates.
- mark: in source
- source: S1

### V: Avionics software proved correct against its specification so proofs replace most structural testing
- topic: REG-01
- wants: avionics suppliers, aircraft makers, regulators
- state: works at toy scale
- worth: verification is about 60 to 75 percent of avionics software cost (S6); savings of 30 to 50 percent reported second-hand.
- model: designed
- obstacles: proof tooling cost and expert shortage (engineering); no accepted way to prove that proofs cover the same ground as tests (regulatory/design); specification errors.
- practice: coverage-based testing as DO-178C requires; partial use of formal proof under supplement DO-333.
- math: compositional proofs of timing, numerics (floating point) and scheduling that compose across components.
- mark: in source
- source: S6

### V: Machine-checked proof that a certification standard's requirements imply a stated failure probability (a worked "design for certification" calculus)
- topic: REG-01
- wants: regulators, manufacturers of autonomous aircraft
- state: stalled
- worth: speculative: new autonomous or electric aircraft types face multi-year, hundred-million-dollar certification; a calculus that composes component evidence would shorten it.
- model: designed
- obstacles: probability claims rest on test statistics (experiment) and on unmodelled interactions (design question).
- practice: safety cases assembled by experts and argued in prose.
- math: composition theorems for failure probability under dependent component failures.
- mark: in source
- source: S1

### V: Morphing wings and shape-changing surfaces that are guaranteed fatigue-safe and certifiable
- topic: ENG.aerospace.aircraft-structures-and-aeroelasticity
- wants: airlines (fuel), aircraft makers
- state: works at toy scale
- worth: speculative: a few percent fuel burn on a fleet burning on the order of hundreds of billions of dollars of fuel a year.
- model: designed
- obstacles: complexity, reliability, certification (design questions); actuator weight (partly physics).
- practice: full-size wing sections tested in wind tunnels; none in airliners.
- math: compliant mechanism synthesis with provable range of motion and stress bounds.
- mark: in source
- source: S2

### V: Real-time onboard trajectory guidance with a guarantee of global optimality or proven feasibility, for landing and low-thrust transfer
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- wants: space agencies, landing and rendezvous missions, satellite operators
- state: works at toy scale
- worth: speculative: precision landing and electric-propulsion transfers save propellant mass, worth tens of thousands of dollars per kilogram launched.
- model: designed
- obstacles: nonconvex dynamics with small convergence regions (design question); landing has been solved by lossless convexification, low-thrust not (design question).
- practice: ground-planned trajectories uploaded; for landing, convex guidance flown.
- math: convexification or certified global search for nonconvex optimal control with bounded solve time.
- mark: in source
- source: S4

### V: Automatic satellite collision avoidance among competing operators without human coordination
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: satellite operators, space agencies, insurers
- state: stalled
- worth: speculative: orbital shells at risk are worth hundreds of billions of dollars of constellation assets; a cascade would end use of some orbits.
- model: designed
- obstacles: operators use different risk thresholds and data (design of protocol); disagreement on risk estimates 1-in-5 versus 1-in-50 (modelling).
- practice: emails and phone calls; operators manoeuvre above 1 in 10,000 risk.
- math: a distributed manoeuvre protocol with proved convergence, bounded fuel cost and no mutual deadlock under bounded position uncertainty.
- mark: in source
- source: S5

### V: A guarantee that a whole fleet of satellites keeps its orbital slot, formation and collision margin using minimum fuel across years
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: constellation operators
- state: works at toy scale
- worth: speculative: fuel decides satellite lifetime; a few years of extra life across thousands of satellites is large.
- model: designed
- obstacles: perturbation models are fitted (partly fitted); optimisation scale (design).
- practice: ground operators plan stationkeeping by rule.
- math: bounded-error stationkeeping policies with proved fuel optimality bounds.
- mark: own
- source: prior

### V: Attitude and flight control that provably recovers from actuator failure and stuck control surfaces
- topic: ENG.aerospace.flight-control-and-avionics
- wants: airlines, drone operators, satellite builders
- state: works at toy scale
- worth: speculative: loss-of-control is a leading cause of fatal accidents; also lets simpler, cheaper redundancy.
- model: designed
- obstacles: reachable set under failure is hard to compute (design question).
- practice: redundancy, with duplicated hardware.
- math: computable controllable-set certificates under failure.
- mark: own
- source: prior

### V: Wing and body shapes optimised with a proved global optimum (or bound on suboptimality) rather than a local one from gradient search
- topic: ENG.aerospace.aerodynamic-design
- wants: aircraft makers, turbine makers
- state: works at toy scale
- worth: speculative: one percent drag on a fleet is billions of dollars of fuel across decades.
- model: designed (but turbulence closure is fitted)
- obstacles: nonconvex design space with expensive evaluations (design); turbulence modelling (physics, fitted).
- practice: adjoint gradient search from several starting designs and wind tunnel confirmation.
- math: global bounds for shape optimisation of low-fidelity models plus error control to higher fidelity.
- mark: own
- source: prior

### V: Wings that keep flow smooth over long stretches (laminar flow) designed to a guaranteed transition-free envelope
- topic: ENG.aerospace.aerodynamic-design
- wants: airlines
- state: abandoned
- worth: speculative: laminar flow offers on the order of 10 percent drag reduction on long-range aircraft; held back by economics and difficulty keeping surfaces clean (S2 search).
- model: fitted
- obstacles: roughness and contamination in service (physics/experiment); transition prediction (fitted).
- practice: limited flight tests; designs with small laminar regions.
- math: none seen; weak for a mathematical result.
- mark: in source
- source: S2

### V: Provably collision-free arrival sequencing and slot allocation at congested airports
- topic: ENG.aerospace.air-traffic-management
- wants: air navigation providers, airlines
- state: works at toy scale
- worth: speculative: delays cost the US economy tens of billions of dollars a year.
- model: designed
- obstacles: human controllers and weather uncertainty (partly outside model); proof of robustness under delays (design).
- practice: rule-based metering and controller judgement.
- math: scheduling algorithms with proved worst-case delay and separation under bounded uncertainty.
- mark: own
- source: prior

### V: Certified sensor fusion and navigation that keeps a proved error bound when satellite navigation signal is lost
- topic: ENG.aerospace.flight-control-and-avionics
- wants: airlines, drone operators
- state: stalled
- worth: speculative: loss of satellite navigation signal is a growing cause of diversions; backups need integrity guarantees.
- model: designed
- obstacles: error models are fitted (partly); integrity risk claims need proofs (design).
- practice: inertial backup with drift, ground beacons.
- math: guaranteed error bounds for filters under non-Gaussian faults.
- mark: own
- source: prior

### V: Lightweight lattice and shell structures designed from a proved buckling-safe construction with no knockdown factor
- topic: ENG.aerospace.deployable-and-lightweight-structures
- wants: rocket and aircraft makers
- state: stalled
- worth: speculative: thin shells are designed with large empirical safety reductions; removing them saves structural mass worth thousands of dollars per kilogram to orbit.
- model: designed
- obstacles: imperfection sensitivity of buckling (physics-in-model, design question).
- practice: empirical knockdown factors from tests.
- math: bounds on buckling load under bounded imperfection.
- mark: own
- source: prior

## Impressions
The recurring pattern is certification: the field cannot ship new capabilities (adaptive control, morphing, autonomy) because no accepted proof method exists, so a guarantee has direct dollar value. Strongest for mathematics: flutter certificate over a whole envelope, composable certified adaptive control, and global-optimality guidance. Weak: laminar flow (economics and cleanliness, fitted models) and anything bound by turbulence or weather.

## Not covered
Propulsion and combustion, manufacturing and composites cure, human factors, airport ground operations, hypersonics and thermal protection.
