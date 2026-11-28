# ENG.control: Control, robotics and embedded systems (value pass)

## Before reading
This subfield designs the feedback laws, planners, estimators and embedded software that make machines act on their own: cars, drones, factory lines, robot arms, medical devices, power electronics, spacecraft. The value lies in (a) safety-critical autonomy that cannot be shown safe by testing alone (rare failures need billions of miles), (b) factory and warehouse automation where integration and commissioning (getting a new line to run) cost months, (c) energy and efficiency gains from tighter control (buildings, motors, grids, process plants), and (d) labour substitution by robots in unstructured work. Leaves from the topics, unaided: model predictive control (online optimisation inside a control loop: speed and guaranteed solve time on cheap chips); robust and adaptive control (guarantees when the plant is uncertain, learned or changing); motion planning (complete planners in high dimensions; planning with guaranteed safety around people); state estimation (estimators with consistency guarantees, no silent divergence); multi-robot swarms (decentralised coordination with proved progress); autonomous driving (a safety case); drones (excluded: dense air traffic already held); hybrid systems verification (proving properties of continuous-plus-discrete systems at realistic size); programmable controllers (correct-by-construction logic, cheaper commissioning).

## Sources
- S1 | https://ieeecss.org/node/30196 | IEEE Control Systems Society "Control for Societal-Scale Challenges: Road Map 2030" (scope: validation, cyber-physical-human systems, architecture, resilience) | new leaves: 2
- S2 | https://www.rand.org/pubs/research_reports/RR1478.html | RAND on why driving miles cannot demonstrate autonomous vehicle safety; SAE 2020-01-1205 dissent | new leaves: 1
- S3 | https://spectrum.ieee.org/covariant-ai-gigantic-neural-network-to-automate-warehouse-picking | warehouse picking, generalisation, manual fallbacks, no formal guarantees | new leaves: 2
- S4 | https://www.isa.org/intech-home/2020/march-april/features/blurring-the-boundaries-between-design-and-automat | virtual commissioning of programmable controllers; vendor figures (25 percent less commissioning time) | new leaves: 1

## Value leaves
### V: A safety case for a learned driving or robot policy that replaces billions of test miles with a proof about a checked envelope (a runtime monitor with a proved safe fallback)
- topic: ENG.control.autonomous-driving
- wants: vehicle makers, regulators, insurers, robot makers
- state: stalled
- worth: large: road crashes cost on the order of 1 trillion dollars a year globally; the speed of robotaxi rollout is gated by safety assurance (S2)
- model: designed (the monitor and fallback are designed; the perception model is fitted)
- obstacles: perception errors are not covered by a dynamics model (experiment/physics); composition of monitor, planner and fallback with timing (design question)
- practice: road and simulation miles, scenario libraries, field disengagement statistics
- math: a compositional theorem: if perception error is within a stated bound the monitored system never enters an unsafe set; plus a bound on what the monitor itself may miss
- mark: in source
- source: S2

### V: Planners and controllers for robots working beside people that carry a proved speed-and-separation guarantee without being so conservative that the robot is slow
- topic: ENG.control.motion-planning
- wants: factories using fenceless collaborative robots, care robots
- state: works at toy scale
- worth: speculative: removing safety cages and slow-down rules could roughly double throughput of many collaborative cells
- model: designed
- obstacles: reachable-set computation for high-dimensional arms is too costly or too loose (design question); human behaviour model (experiment)
- practice: fixed conservative standards (speed limits, protective stops), risk assessment by hand
- math: tight, cheap over-approximation of reachable sets with proved bounds, usable in a 1-millisecond loop
- mark: own
- source: prior

### V: Model predictive control with a certified worst-case solve time and certified feasibility on a cheap chip
- topic: ENG.control.model-predictive-control
- wants: automotive, power electronics, process plants, drone makers
- state: works at toy scale
- worth: speculative: model predictive control is known to beat classical tuning by a few percent in energy and yield on process plants, a very large pool of energy; wider use needs certification
- model: designed
- obstacles: iteration counts of optimisation solvers lack proved bounds for nonconvex problems (design question); floating-point effects (design question)
- practice: heavy testing, fixed iteration caps, simplified explicit controllers
- math: solver iteration bounds with a proved stability guarantee under early termination; exact fixed-point arithmetic error bounds
- mark: own
- source: prior

### V: Adaptive and learned controllers with a guarantee that survives fast parameter change (a certified safe learning rule)
- topic: ENG.control.robust-and-adaptive-control
- wants: aircraft, robot, energy-system makers
- state: stalled
- worth: speculative: lets learned policies be used in flight and medical devices where today only fixed-gain controllers get certified
- model: designed
- obstacles: existing robust guarantees assume small uncertainty; neural policies have none (design question)
- practice: gain scheduling, many simulations, flight test envelope expansion by hand (decades of effort per aircraft)
- math: certificates (barrier or Lyapunov functions) synthesised jointly with the policy at scale, with sound numerical checking
- mark: in source
- source: S1

### V: Correct-by-construction industrial controller programs generated from a specification, replacing hand writing and month-long commissioning
- topic: ENG.control.industrial-automation-and-programmable-c
- wants: machine builders, plant owners
- state: works at toy scale
- worth: large: commissioning is often a large share of project cost and delays start of production; vendors report 25 percent shorter commissioning and field time cut from months to weeks (S4, vendor figures)
- model: designed (the plant twin is fitted)
- obstacles: twins are not accurate enough (fitted, experiment); no standard formal semantics for the programming languages in use (design question)
- practice: virtual commissioning in simulation, manual test, fixes on site
- math: a synthesis procedure from a sequence-and-safety specification to controller code with proved safety interlocks, compositional across machines
- mark: in source
- source: S4

### V: Plug-and-play assembly of production lines: proved-compatible machine modules that need no re-engineering when reconfigured
- topic: ENG.control.industrial-automation-and-programmable-c
- wants: small manufacturers, high-mix factories
- state: stalled
- worth: speculative: flexible manufacturing is long promised; a reconfigurable line could cut changeover cost, a large part of small-batch costs
- model: designed
- obstacles: interface contracts for timing, safety and material flow not standardised or composable (design question)
- practice: bespoke integration by system integrators
- math: assume-guarantee contracts for hybrid systems with composition theorems
- mark: own
- source: prior

### V: State estimators with a guaranteed bound on error (never silently wrong), for navigation, surgical and self-driving use
- topic: ENG.control.state-estimation-and-sensor-fusion
- wants: autonomous vehicle, aircraft, surgical robot makers
- state: works at toy scale
- worth: speculative: integrity guarantees are what allows removal of human supervision
- model: fitted (noise and sensor models)
- obstacles: unmodelled outliers and nonlinear estimation bounds that are loose (design question and experiment)
- practice: Kalman filters tuned by hand, fault detection thresholds, redundancy
- math: set-valued or interval estimators with tight bounds in high dimension; consistency certificates for nonlinear filters
- mark: own
- source: prior

### V: Large teams of simple robots (warehouse, farm, construction, search) with decentralised rules and a proved completion time and no deadlock
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: warehouse operators, farms, disaster response
- state: works at toy scale
- worth: speculative: warehouse fleets are already large; deadlock and traffic jams cap fleet density, so proved throughput could raise it by tens of percent
- model: designed
- obstacles: multi-agent path finding is hard in the worst case but practical rules exist (design question); communication loss (physics/experiment)
- practice: central planners with human intervention, simulation
- math: provably deadlock-free local rules with throughput bounds; approximation guarantees for well-formed instances
- mark: own
- source: prior

### V: Verification of hybrid systems (continuous dynamics with switching) at the size of a real vehicle or plant
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: aerospace, automotive, medical device makers, regulators
- state: works at toy scale
- worth: speculative: certification of aircraft and cars is a very large share of development cost; automation of safety proofs would cut it
- model: designed
- obstacles: reachability analysis scales badly beyond about ten to a hundred continuous variables (design question: computation)
- practice: simulation and flight/road test; code-level static analysis; limited model checking
- math: scalable reachability and invariant synthesis, e.g. decomposed or learned certificates with a sound final check
- mark: in source
- source: S1

### V: Robot manipulation that generalises to new objects with a known failure rate, so that picking and household tasks no longer need human fallback
- topic: IND-14
- wants: warehouse operators, home robot makers
- state: stalled
- worth: large: warehouse picking labour is tens of billions of dollars a year; household robots would be larger (speculative)
- model: fitted
- obstacles: learned grasp models fail on novel objects; no way to bound failure rate other than field data (experiment, and partly a design question)
- practice: field trials, success-rate metrics, manual fallback queues (S3)
- math: none seen (the model is learned); possibly generalisation bounds that are tight enough to be useful
- mark: in source
- source: S3

### V: Controller design for hard real-time embedded software with proved timing on multicore chips (no worst-case slack)
- topic: ACM-real-time-systems
- wants: automotive, aerospace, industrial
- state: stalled
- worth: large: multicore chips are underused in safety-critical systems because worst-case timing cannot be bounded; cost is paid in chips and certification effort
- model: designed
- obstacles: shared caches and memory buses make timing analysis loose (design question: hardware and scheduler co-design)
- practice: measure and add large margins; use single cores
- math: scheduling and interference bounds with composable timing contracts
- mark: own
- source: prior

### V: Co-design of controller and its software implementation (sampling, quantisation, delays) with a stability proof that carries to the code
- topic: ACM-embedded-cyber-physical
- wants: automotive, medical device makers
- state: works at toy scale
- worth: speculative: removes late-stage integration failures, which dominate embedded software cost
- model: designed
- obstacles: gap between continuous control theory and the code running on the chip (design question)
- practice: model-in-the-loop, hardware-in-the-loop testing
- math: end-to-end verified compilation of a controller with proved stability preserved under rounding and timing jitter
- mark: own
- source: prior

### V: Building and district energy control that is plug-and-play (self-commissioning, proved comfort and stability) across heterogeneous buildings
- topic: MSC-93
- wants: building owners, utilities
- state: stalled
- worth: large: buildings use roughly a third of final energy; control tuning losses of 10 to 30 percent are widely cited (speculative figure)
- model: fitted
- obstacles: each building needs a bespoke model (experiment); interaction of many controllers (design question)
- practice: hand tuning, rule-based schedules, rarely re-tuned
- math: distributed control with stability proofs under model error and uncertainty; data-driven control with finite-sample guarantees
- mark: in source
- source: S1

## Impressions
Dominant theme: the field can design controllers but cannot certify them cheaply, and certification dominates cost in aircraft, cars and plants. Where the plant is physical and uncertain (perception, grasping, buildings) the model is fitted and a theorem is a weaker lever. Where the object is a designed system with composable parts (controller code, timing, line integration, multi-robot rules, solver bounds) a construction with a proof looks decisive. Strongest: the compositional safety case, certified controller code from specification, and certified-timing model predictive control. The honest limit: learned perception and manipulation will remain measured, not proved. The air traffic leaf is already held and not repeated. Thin research: only four searches were run (budget), none on swarms or estimators.

## Not covered
Medical devices (pacemakers, insulin pumps; belong elsewhere), spacecraft guidance, power electronics (grid leaf already held), legged locomotion, quantum control, process-industry plant specifics, networked control over lossy links.
