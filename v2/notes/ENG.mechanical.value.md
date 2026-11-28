# ENG.mechanical: Mechanical, automotive and manufacturing engineering (value pass)

## Before reading
This subfield designs and runs machines, vehicles, engines, heat systems and factories. It builds parts by cutting, casting, forming and printing. It builds the flow, stress and heat models used to size them, and it plans how the parts are assembled and how the factory is laid out. Money sits in four places. (1) Time and cost of design and certification: physical test programs for aircraft, cars and printed parts. (2) Scrap, rework and downtime in manufacturing. (3) Energy: heating, cooling and refrigeration use a large share of world electricity, and vehicle and engine efficiency adds to that. (4) Noise, vibration and wear, which are quality-of-life and warranty costs. Already held and not repeated here: simulation run directly on the design model, design models moving between tools, fold-out structures that cannot jam. Leaves thought of before searching, by topic: flow around vehicles (fluid dynamics for design): a turbulence model with a proved error bound; a design-time guarantee on separated flow. Structures: designs that carry a certified load margin without coupon testing; printed lattices with proved worst-case strength. Heat: heat exchangers shaped for printing with proved pressure drop and heat transfer; thermal management of battery packs with a guaranteed temperature limit. Wear: a design rule that bounds life of gears and bearings. Mechanisms: assembly sequences guaranteed to exist; mechanisms with proved motion ranges and no singular positions. Machining: toolpaths with proved chatter-free spindle speeds, and proved surface error. Forming and casting: mould and die shapes with guaranteed fill and no trapped air; springback-compensated tool shapes. Factory: layouts and schedules with proved throughput. Vehicles: control of engine and drivetrain with proved emissions and drivability. Refrigeration: defrost and compressor control with guaranteed stability. Acoustics: broadband active noise cancelling with proved stability.

## Sources
- S1 | https://ntrs.nasa.gov/citations/20140003093 | NASA CFD Vision 2030 study: grand challenges, turbulent separated flow not predictable | new leaves: 2
- S2 | https://www.nationalacademies.org/read/27939/chapter/13 | National Academies workshops on topology optimization with additive manufacturing and on statistical qualification | new leaves: 3
- S3 | https://www.ornl.gov/publication/data-driven-framework-predicting-machining-stability-employing-simulated-data | Chatter stability prediction in machining and why it is not adopted | new leaves: 2
- S4 | https://arxiv.org/pdf/2512.13219 | Assembly sequence and production line planning as combinatorial optimization | new leaves: 1
- S5 | https://link.springer.com/article/10.1007/s40962-026-01946-y | Casting simulation misses defects (air entrapment, incomplete fill) | new leaves: 1
- S6 | https://arxiv.org/abs/2306.01425v2 | Active noise control review: broadband road noise remains hard | new leaves: 1

## Value leaves
### V: Flow simulation of separated, turbulent flow (stalled wings, high-lift flaps, vehicle wakes) with a proved error bound, so design stays out of wind tunnels
- topic: ENG.mechanical.computational-fluid-dynamics-for-design
- wants: aircraft, car and turbine makers; regulators
- state: stalled
- worth: speculative: wind-tunnel and flight-test programs cost hundreds of millions per aircraft type; a bound would shorten them
- model: fitted (turbulence models are fitted to data)
- obstacles: turbulence closure is a model question (design question); resolving all scales is too costly at flight conditions (computation cost)
- practice: wind tunnels, flight tests, safety margins
- math: an error bound for scale-resolving or closure models, or a provably adequate coarse model for a defined class of flows
- mark: in source
- source: S1

### V: Printed parts qualified by computation, with a proved bound on strength and fatigue given the printer settings
- topic: IND-28
- wants: aerospace and medical device makers, regulators
- state: stalled
- worth: speculative: qualification is the stated bottleneck for printed flight parts; thousands of coupon tests per material and machine
- model: fitted (process-to-property links are measured)
- obstacles: defect and microstructure variation (partly physics); certification rules built on testing (process)
- practice: coupon test programs, building-block testing, statistical qualification
- math: worst-case strength guarantees for lattices and for parts under bounded defect size; certified computation chain from process to property
- mark: in source
- source: S2

### V: Topology-optimized shapes that are guaranteed printable (overhangs, minimum feature size, support-free, residual stress limited) as part of the optimization
- topic: IND-28
- wants: any maker of lightweight parts
- state: works at toy scale
- worth: speculative: lighter parts in aircraft and cars; weight savings are worth fuel and range
- model: designed
- obstacles: manufacturability constraints are added after the fact and break optimality (design question)
- practice: manual cleanup of optimized shapes; trial builds
- math: constraint formulations with proved existence and convergence; shape classes closed under the printing rules
- mark: in source
- source: S2

### V: Chatter-free machining: spindle speed and depth of cut with a guarantee, despite uncertain tool and machine dynamics
- topic: ENG.mechanical.machining-and-numerical-control
- wants: machine shops, aerospace and mold makers
- state: works at toy scale
- worth: speculative: chatter limits metal removal rates on hard parts; scrap and slow cuts cost shops heavily
- model: fitted (tool-tip dynamics are measured)
- obstacles: uncertainty in model parameters prevents adoption of stability maps (design question: guarantees under bounded uncertainty); verification needs cutting tests
- practice: tap tests, test cuts, conservative speeds
- math: robust stability regions for delay equations with bounded parameter error
- mark: in source
- source: S3

### V: Toolpaths for five-axis machining with proved surface error and collision freedom
- topic: ENG.mechanical.machining-and-numerical-control
- wants: machine tool and aerospace makers
- state: works at cost
- worth: speculative: reduced polish and inspection time
- model: designed
- obstacles: geometry computations are approximate with tolerances stacked (design question)
- practice: simulation of cutting, first-article inspection
- math: certified geometric algorithms with error bounds for swept volumes
- mark: own
- source: prior

### V: Casting and die molds designed so fill is complete and air is not trapped, with guaranteed defect-free regions
- topic: ENG.mechanical.metal-forming-and-casting
- wants: foundries, car makers (large die-cast body parts)
- state: stalled
- worth: speculative: scrap rates of several percent in die casting; large integrated casting is a major cost lever
- model: fitted
- obstacles: simulation misses defects that form in reality (physics modelled poorly); mold search is trial and error (design question)
- practice: simulation plus trial shots, adjustment of gates and vents
- math: provable fill and vent placement conditions for a flow model
- mark: in source
- source: S5

### V: Forming and stamping dies shaped so the sprung-back part lands in tolerance on the first try
- topic: ENG.mechanical.metal-forming-and-casting
- wants: car body makers
- state: works at cost (with many iterations)
- worth: speculative: die tryout takes weeks per body panel and is a large launch cost
- model: fitted
- obstacles: springback depends on material variation (physics); the compensation iteration has no convergence guarantee (design question)
- practice: iterate die tryout with measured parts
- math: convergence guarantee for compensation iteration on a class of shapes
- mark: own
- source: prior

### V: Assembly sequences and fixtures that are guaranteed to exist and be found for products with thousands of parts
- topic: ENG.mechanical.assembly-and-factory-layout
- wants: car, aircraft and electronics makers
- state: works at toy scale
- worth: speculative: planning is manual; changeover time is lost output
- model: designed
- obstacles: search space grows exponentially in parts and feasible solutions are very rare (design question)
- practice: engineers plan by hand and by rules; simulators check
- math: structure theorems or efficient algorithms for classes of products (for example, decomposable assemblies)
- mark: in source
- source: S4

### V: Factory layouts and robot cells with proved throughput and no deadlock
- topic: ENG.mechanical.assembly-and-factory-layout
- wants: factory owners
- state: works at toy scale
- worth: speculative: lines are overbuilt with buffers to avoid stoppages
- model: designed
- obstacles: interaction of many machines and breakdowns (design question)
- practice: discrete-event simulation, buffers
- math: throughput and deadlock-freedom theorems for line classes under failure models
- mark: own
- source: prior

### V: Broadband active noise cancelling in cars (road and tire noise) with proved stability
- topic: ENG.mechanical.acoustics-and-vibration
- wants: car makers, trucks, aircraft cabins
- state: stalled
- worth: speculative: cabin noise sets comfort and heavy sound-insulation weight in every car
- model: designed (control law); room acoustics fitted
- obstacles: control delay limits bandwidth and the noise comes from many incoherent sources (partly physics, partly design of sensors and filters)
- practice: engine-order cancellation works; passive insulation for the rest
- math: stability and performance bounds for multichannel feedforward control with delay
- mark: in source
- source: S6

### V: Gears, bearings and sliding parts with a design rule that bounds life, replacing safety factors and endurance tests
- topic: ENG.mechanical.tribology-and-wear
- wants: gearbox, wind turbine and engine makers
- state: stalled
- worth: speculative: wind turbine gearbox failures and over-designed drivetrains cost billions of dollars per year; wear predictions diverge from measurements
- model: fitted
- obstacles: surface roughness and lubricant film are not captured (physics and model fit)
- practice: rig tests, large margins, condition monitoring
- math: none seen (the model itself is empirical)
- mark: own
- source: prior

### V: Heat exchangers and cold plates whose shapes are generated with proved pressure drop and heat transfer, and printable
- topic: ENG.mechanical.heat-transfer-and-thermal-management
- wants: battery, data center and aerospace thermal designers
- state: works at toy scale
- worth: speculative: data center cooling and battery packs; cooling is a large share of energy use
- model: designed
- obstacles: optimization of flow shape is non-convex and relies on expensive flow simulation (design question)
- practice: parametric sweeps, expert shape choice
- math: certified bounds for optimal channel networks; simplified flow models with proved accuracy
- mark: own
- source: prior

### V: Battery pack and power electronics cooling control with a guaranteed temperature limit under all driving loads
- topic: ENG.mechanical.heat-transfer-and-thermal-management
- wants: electric vehicle makers
- state: works at cost (with large margins)
- worth: speculative: margins shorten fast-charge and limit power
- model: fitted
- obstacles: thermal runaway physics (physics); model error (fitted)
- practice: test cycles, margins
- math: robust invariance for thermal models with bounded error
- mark: own
- source: prior

### V: Refrigeration and heating systems controlled with proved stability and efficiency across loads (variable-speed compressors, heat pumps, defrost)
- topic: ENG.mechanical.heating-ventilation-and-refrigeration
- wants: building owners, grocers, utilities
- state: works at cost
- worth: speculative: heating and cooling is roughly a third of building energy use
- model: designed (control) over fitted plant
- obstacles: interaction between many controllers (design question); tuning per building
- practice: tuning by commissioning, rules of thumb
- math: stability certificates for coupled controllers
- mark: own
- source: prior

### V: Engine and drivetrain controllers with proved emissions and drivability limits across all conditions
- topic: ENG.mechanical.vehicle-dynamics-and-powertrains
- wants: car makers, regulators
- state: works at cost
- worth: speculative: calibration takes thousands of engineer-hours per engine variant
- model: fitted
- obstacles: combustion variability (physics); calibration is a large search (design question)
- practice: dynamometer calibration, drive cycles
- math: guaranteed bounds on calibrated maps from model classes
- mark: own
- source: prior

### V: Mechanisms (robot arms, linkages) whose motion range is proved free of singular positions and collisions
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: robot, machine tool and vehicle makers
- state: works at toy scale
- worth: speculative: workspace is lost to conservative design
- model: designed
- obstacles: solving polynomial motion equations exactly (design question)
- practice: numerical sampling and tests
- math: certified algebraic solving for kinematics
- mark: own
- source: prior

## Impressions
The strongest pattern is that "qualification by test" is the actual bottleneck: printed parts, aircraft flow, die casting, engine calibration. A guarantee that replaces test volume has clear dollar value. Leaves built on fitted physics (turbulence, wear, springback) are weaker; the math would need to bound the fit error. Strongest designed-model leaves are assembly planning, mechanism kinematics, printable topology optimization and control stability certificates. Wear is a case where a theorem clearly would not help. Search results were thin on compliant mechanisms and heat exchanger shapes, so those leaves rest on prior knowledge.

## Not covered
Combustion chemistry, tire and road contact, metrology and tolerance stacking, supply-chain scheduling, welding and joining, and robot grasping. Compliant mechanisms and heat exchanger searches returned nothing usable.
