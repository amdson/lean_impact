# ENG.power: Electrical power and energy storage (value pass)

## Before reading
This subfield designs and runs the machinery that generates, moves, stores and consumes electricity: high-voltage grids and their expansion plans, the power converters (inverters) that connect solar, wind, batteries and chargers to the grid, the protection systems that stop faults spreading, the markets that decide who generates when, battery management software, electric vehicle chargers, motors, electrolysers that make hydrogen, and wind and solar plant layouts. Money lies in three places. First, avoided capital cost: grid and plant build-out is hundreds of billions of dollars a year, so a few percent of design slack is worth tens of billions. Second, avoided waste: curtailed renewables, congested lines, short-lived batteries, power lost in conversion. Third, reliability: an outage hour costs far more than the energy not delivered. Unaided leaves, topic by topic. Transmission planning: expansion planning under uncertainty that is solved only at toy size; study of new connections that is done by hand case by case. Converters: control laws for converters from different makers that provably cooperate (the inverter-only grid is already held, so I skip it). Stability and protection: protection settings that are provably coordinated when current flows both ways and fault current is limited by inverters; certified dynamic security margins computed in real time. Markets: market clearing with the true alternating-current physics instead of a linear shortcut; prices that are provably efficient with storage and non-convex costs. Battery management: charging rules that guarantee a lifetime while charging fast; state estimation with error bounds. Charging: smart charging of millions of vehicles with a guarantee that feeders stay within limits. Machines and drives: motor designs whose shape is computed from a topology optimization with a manufacturability guarantee. Hydrogen: operating and sizing rules for electrolysers fed by variable power with guaranteed stack life. Solar and wind plants: turbine layout and wake control with guaranteed output.

## Sources
- S1 | https://www.energy.gov/cmei/i2x/doe-distributed-energy-resource-interconnection-roadmap | DOE roadmaps for the backlog of requests to connect new generation; automation of connection studies | new leaves: 1
- S2 | https://arxiv.org/html/2404.00200v1 | Why market operators still use linear approximations instead of full alternating-current unit commitment | new leaves: 1
- S3 | https://eprints.whiterose.ac.uk/209066/1/Optimal_fast_charging_of_lithium_ion_batteries_.pdf | Optimal fast charging of lithium-ion cells; barriers to model-based control in products | new leaves: 1
- S4 | https://www.utilitydive.com/news/virtual-power-plants-vpp-der-distributed-energy-resources-derms/713282/ | Why aggregated small devices ("virtual power plants") have not scaled | new leaves: 1
- S5 | https://arxiv.org/pdf/2505.01331 | Computational limits of stochastic transmission expansion planning (searched; small test systems of 6 to 24 buses) | new leaves: 1
- S6 | https://thundersaidenergy.com/2022/09/08/green-hydrogen-can-electrolysers-run-off-renewables/ | Electrolyser degradation under variable power, roughly 1 dollar per kg added cost | new leaves: 1

## Value leaves
### V: Study of a new generator's connection to the grid done by a program with a proved-correct answer, not by months of manual case-by-case simulation
- topic: ENG.power.transmission-planning-and-grid-expansion
- wants: grid operators, developers of solar, wind and storage projects
- state: stalled
- worth: queue holds well over 1,000 GW of requests in the United States (Lawrence Berkeley National Laboratory queue reports, from memory); each year of delay on hundreds of GW is tens of billions of dollars of foregone generation
- model: designed
- obstacles: studies repeat many dependent power-flow runs, and the answer for one request changes with others in line (design question: study order and sharing rules); data entry is manual (process, not mathematics)
- practice: sequential cluster studies, manual engineering judgment, new automation tools; backlog persists
- math: a certified fast screening test showing that a set of requests is jointly feasible (a certificate of feasibility for many cases at once)
- mark: in source
- source: S1

### V: Electricity markets cleared with the true alternating-current network physics at full scale
- topic: ENG.power.electricity-market-design
- wants: market operators, consumers
- state: works at toy scale
- worth: speculative: the linear shortcut costs perhaps around 1 percent of production cost in small studies (S2); applied to a roughly 400 billion dollar a year United States wholesale market that is a few billion dollars, plus better voltage and loss handling
- model: designed
- obstacles: nonconvex physics combined with yes/no commitment decisions inside a deadline (design question: algorithm and relaxation quality); pricing of non-convex costs is unsettled (design and economics)
- practice: linear approximation, then manual repair of voltage and reactive power after clearing
- math: relaxations with proved gap bounds and an algorithm that repairs a relaxed answer into a feasible one with a stated cost bound
- mark: in source
- source: S2

### V: Fast charging of batteries with a guaranteed lifetime, by a control law that provably keeps each cell inside a safe-aging region
- topic: ENG.power.battery-management-systems
- wants: vehicle makers, drivers, stationary storage owners
- state: works at toy scale
- worth: battery is roughly a quarter to a third of an electric car's cost; a 10 to 20 percent lifetime or charge-time gain over hundreds of millions of cells is on the order of tens of billions of dollars (speculative estimate)
- model: fitted
- obstacles: aging models are fitted and drift as cells age (physics and experiment); combining online parameter estimation with optimization is complex (design question)
- practice: conservative charge curves set by cell testing; lab studies show gains of about 10 to 20 percent in cycle life
- math: a controller with a proved bound on aging under bounded model error (robust control guarantee)
- mark: in source
- source: S3

### V: Millions of home batteries, heaters and vehicle chargers coordinated as one power plant, with provable feeder limits and market rules that remain honest
- topic: ENG.power.electric-vehicle-charging
- wants: distribution utilities, aggregators, vehicle owners
- state: works at toy scale
- worth: DOE estimates up to hundreds of GW of flexible capacity in the United States by 2030, avoiding tens to hundreds of billions of dollars of peak plant and grid upgrades (Department of Energy "Liftoff" report on virtual power plants)
- model: designed
- obstacles: no common protocol across makers and no agreed rules for who may command what (partly design question: protocol with a guarantee); customer willingness and finance (economics, not mathematics)
- practice: pilots with utility-controlled devices; Delmarva pilot found customers wanted batteries for their own backup
- math: decentralized control law that provably respects network limits with only local information
- mark: in source
- source: S4

### V: Long-range grid expansion plans that account for uncertainty in a computed, provably near-best way at real network size
- topic: ENG.power.transmission-planning-and-grid-expansion
- wants: regional planners, regulators
- state: works at toy scale
- worth: grid investment in the United States is on the order of 100 billion dollars a year; a one percent better plan is on the order of a billion dollars a year (speculative)
- model: designed
- obstacles: scenario explosion, mixed integer size (design question: algorithm with approximation guarantee)
- practice: a handful of scenarios, engineer-chosen candidate lines, safety margins
- math: decomposition with proved optimality gap, or scenario-reduction with an error bound
- mark: in source
- source: S5

### V: Electrolysers fed directly by wind and solar, with operating and sizing rules that guarantee stack life
- topic: ENG.power.hydrogen-and-electrolysers
- wants: hydrogen producers
- state: works at toy scale
- worth: degradation adds about 1 dollar per kg in some analyses (S6) on a target price near 2 dollars per kg; at global scale of tens of millions of tonnes that is billions to tens of billions of dollars a year
- model: fitted
- obstacles: degradation under cycling poorly understood (physics and experiment); stack and battery sizing is a design optimization
- practice: run electrolysers near steady load, add batteries
- math: sizing and scheduling with a proved worst-case cost bound given a bound on the degradation rate
- mark: in source
- source: S6

### V: Protection settings for grids with two-way power flow and weak fault current, proved to isolate every fault and no healthy line
- topic: ENG.power.power-system-stability-and-protection
- wants: distribution and transmission utilities
- state: stalled
- worth: speculative: protection limits how much rooftop solar a feeder can host; relaxing it is part of the hundreds of billions in distribution upgrades
- model: designed
- obstacles: inverters limit fault current by their own control law, so classical overcurrent logic fails (design question)
- practice: conservative hosting limits, simulation of many fault cases
- math: a coordination condition over relay settings and inverter fault behaviour, checkable for the whole network at once
- mark: own
- source: prior

### V: Real-time certificate that the grid survives any single credible failure, replacing precomputed conservative limits on line flows
- topic: ENG.power.power-system-stability-and-protection
- wants: system operators
- state: stalled
- worth: speculative: transfer limits are set conservatively; relaxing a few percent on congested corridors is worth billions of dollars in congestion cost annually
- model: designed
- obstacles: dynamic simulation is slow and nonconvex (design question)
- practice: offline studies, fixed limits, operators' judgment
- math: Lyapunov-style (energy function) certificates for transfer limits that can be computed fast
- mark: own
- source: prior

### V: Wind farm layouts and turbine control with a guaranteed power output despite wakes
- topic: ENG.power.solar-and-wind-plant-design
- wants: wind developers
- state: works at toy scale
- worth: wakes cost roughly 10 to 20 percent of farm energy (from memory); a 1 to 2 point gain across a fleet is billions of dollars over a plant lifetime
- model: fitted
- obstacles: wake models are approximate (physics); layout optimization is nonconvex (design)
- practice: simulation-driven layouts, field trials of wake steering
- math: layouts with proved bounds relative to the best possible under a fixed wake model
- mark: own
- source: prior

### V: Motors and generators whose geometry is computed once, with guaranteed torque, loss and manufacturability, avoiding trial-and-error prototypes
- topic: ENG.power.electric-machines-and-drives
- wants: vehicle and industrial motor makers
- state: works at toy scale
- worth: motors use roughly half of world electricity; a one percent efficiency gain is on the order of tens of billions of dollars a year (speculative)
- model: designed
- obstacles: magnetic saturation makes the model nonlinear; manufacturing constraints (design)
- practice: parametric sweeps with finite-element tools and prototypes
- math: topology optimization with convergence and feasibility guarantees
- mark: own
- source: prior

### V: Converter control that remains stable no matter which other devices join the grid (plug-in stability rule)
- topic: ENG.power.power-electronics-and-converters
- wants: converter makers, utilities
- state: stalled
- worth: speculative: avoids repeated stability studies for each new project; closely related to held leaf V-013, so record as a possible sub-leaf only
- model: designed
- obstacles: makers keep control code private (non-technical); no composable stability condition (design)
- practice: per-project electromagnetic transient studies
- math: passivity-style condition that composes across devices
- mark: own
- source: prior

### V: Power-electronics designs (converter topology, filter and switching schedule) found by exhaustive search with a proved optimum for efficiency and size
- topic: ENG.power.power-electronics-and-converters
- wants: converter and charger makers
- state: works at toy scale
- worth: speculative: charger and inverter cost and size; a few percent of an inverter and charger market of tens of billions of dollars
- model: designed
- obstacles: discrete topology space is large (design question)
- practice: expert design and numerical tuning
- math: search with optimality bounds
- mark: own
- source: prior

## Impressions
The strongest leaves are those where the model is designed rather than fitted: market clearing, connection studies, transmission planning, protection coordination. Each has a documented history of people running a linear or small-scale substitute for the real problem. Batteries and electrolysers are mostly fitted models (aging physics), so a mathematical result helps only by giving robust guarantees under model error. The stability-certificate family (protection, security limits, plug-in rules) overlaps the held inverter-grid leaf; I kept distinct angles but a reader should treat them as cousins. A surprise: the connection backlog is attributed partly to process design, so a pure mathematical result there would be decisive only if it is accepted into the rules. Searches returned few explicit "grand challenge" statements; many leaves rest on my own knowledge.

## Not covered
Distribution-level voltage control details, nuclear and fossil plant design, long-duration storage chemistry, demand-side flexibility in industry, and detailed capital cost figures (numbers marked "from memory" were not checked).
