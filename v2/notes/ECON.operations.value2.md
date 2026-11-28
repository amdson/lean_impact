# ECON.operations: Operations and logistics (value pass)

## Before reading
Operations research as applied to logistics runs the planning software that decides which truck goes where, how much stock sits in which warehouse, which job a machine does next, which train or crew runs when, how many staff work which shift, and where depots go. Money lies in the sheer size of the activity: logistics is on the order of ten percent of world economic output, airlines lose billions of dollars a year to disruption, and a few percent saved on routes, stock or crews is worth billions. Stalled or laboratory-only capabilities I can think of, topic by topic. Vehicle routing: planners that handle the full mess of real constraints (time windows, driver rules, loading order, travel times that change through the day) at city scale and still give quality guarantees; routing that is stable from day to day so drivers learn their routes. Inventory and supply chains: a network-wide stock policy that provably avoids the bullwhip (small swings in shop demand becoming huge swings upstream). Production scheduling: factory schedules that repair themselves as machines break, with the rescheduling timing decided by a rule. Warehouse fleets: thousands of robots moving without deadlock or jams. Public transport and rail: timetables that stay conflict-free under delay, and trains running at braking-distance spacing (moving block signalling). Airline: recovery of aircraft, crews and passengers together within minutes of a disruption. Ports: berth and yard planning that copes with uncertain arrival times. Workforce: rosters that are fair, predictable and fatigue-safe, accepted by staff. What the field has given up on: single optimal solutions for rich real problems (it uses heuristics), a general nurse rostering solution after four decades, and deterministic timetables. What it would build if a design could be guaranteed correct beforehand: robot traffic rules and train timetables with proved freedom from deadlock and proved robustness to delay. What only works when an expert tunes it: vehicle routing software parameters, planners' manual overrides in disruption, port yard stacking rules.

IMPORTANT NOTE ON METHOD: every web page fetch was blocked in this run (the network permits searches only). No page was opened. All source claims come from search summaries and my own knowledge, which is weaker than the brief asks for.

## Sources
- S1 | https://arxiv.org/pdf/1906.06750 (Matl et al., survey of non-cost objectives in routing), Drexl 2012 "Rich vehicle routing in theory and practice", Hosny 2014 | read in full: no (search summary only) | research optimises cost on simplified problems, solutions based on cost alone often cannot be applied; implementation of models in real applications is rare | new leaves: 1
- S2 | https://research.tudelft.nl/en/publications/airline-disruption-management-a-literature-review-and-practical-c (Hassan, Santos, Vink 2021 review) and https://arxiv.org/pdf/2505.04274 (fleet and crew recovery with KLM) | read in full: no (search summary only) | integrated recovery hard because one option touches crew and aircraft at once; needs near real-time speed; a gap remains between models and the operations control centre; design/computation | new leaves: 1
- S3 | https://www.research-collection.ethz.ch/bitstream/20.500.11850/184815/1/293121.pdf (Goverde et al.), Delft timetabling studies, https://www.zib.de/node/4068 | read in full: no (search summary only) | conflict-free models assume deterministic train paths, a plan conflict-free on paper can be very sensitive to deviations; moving block (ETCS Level 3) raises capacity but is new | new leaves: 1
- S4 | https://sloanreview.mit.edu/article/the-bullwhip-effect-in-supply-chains and related summaries | read in full: no (search summary only) | bullwhip arises from interactions among scheduling, material planning and inventory control (Lee et al.) and persists even when inventory data is shared (behavioural experiment); static one-time optimisation a common weakness | new leaves: 1
- S5 | https://www.preprints.org/manuscript/202508.1120 and other summaries (dynamic job shop rescheduling) | read in full: no (search summary only) | static scheduling methods often impractical; when to reschedule is unknown in practice; scalability, robustness, trust, legacy integration persist | new leaves: 1
- S6 | https://par.nsf.gov/servlets/purl/10520468, https://arxiv.org/html/2404.16162v1, https://arxiv.org/pdf/2005.07371 (lifelong multi-agent path finding) | read in full: no (search summary only) | limited planning time, congestion from short-sighted planning, deadlock-avoidance incomplete, completeness trades off against throughput; warehouses may have over 4,000 robots; design questions | new leaves: 1
- S7 | Infosys and MSC pages on container terminal operations | read in full: no (search summary only; vendor material) | berth clashes from shifting arrival times, rule-based yard logic, legacy systems, mixed manual and automated safety | new leaves: 1
- S8 | https://shura.shu.ac.uk/8753 (Drake, nurse rostering, 28 wards in 14 hospitals) and Swiss and UK fairness studies | read in full: no (search summary only) | forty years of research without a single accepted solution; practice differs from the textbook problem; staff value predictable, fair, stable rosters | new leaves: 1

## Value leaves
### V: Planning software for delivery fleets that handles the full set of real rules at city scale and gives a known distance from the best plan
- topic: ECON.operations.vehicle-routing
- wants: parcel, grocery and food-distribution fleets; municipal services
- state: works at cost
- worth: speculative: last-mile delivery is a large share of parcel cost; a few percent of route distance on a fleet of tens of thousands of vehicles is worth hundreds of millions of dollars a year
- model: designed
- obstacles: research solves simplified problems and optimises cost alone, so results cannot be applied (S1, Matl, Hosny; design question); real travel times vary by time of day; planners need stable, explainable routes
- practice: commercial routing software with heuristics and planner overrides; no distance-to-best is known
- math: a bound, computable alongside a solution, on how far a heuristic plan is from the best for the rich constraint set (lower bounds from decomposition)
- mark: in source
- source: S1

### V: Delivery routes that stay almost the same day to day while still adapting to changing orders, so that drivers learn their areas
- topic: ECON.operations.vehicle-routing
- wants: courier and distribution companies; their drivers
- state: works at toy scale
- worth: speculative: familiarity cuts delivery time and errors; I know no estimate
- model: designed
- obstacles: cost-optimal plans change completely when one order changes (design question); the literature rarely models stability (S1 says cost dominates the objective)
- practice: fixed territories by hand, loses efficiency
- math: a routing structure (for example a fixed skeleton route with insertion) with proved ratio to the best plan and proved bounded change per order
- mark: own
- source: S1

### V: Rerouting a whole airline's aircraft, crews and passengers together within minutes of a disruption
- topic: IND-03
- wants: airlines; passengers
- state: works at toy scale
- worth: speculative: disruption costs the industry tens of billions of dollars a year by commonly quoted estimates (my knowledge, not verified here); joint recovery was shown to cut costs and raise passenger flow in research (S2)
- model: designed
- obstacles: one recovery option touches crew and aircraft schedules so sequential recovery fails (S2, design question); the joint problem is too large to solve in real time; a gap with operations control centres (S2)
- practice: human controllers, step-by-step recovery by resource, partial optimisers
- math: a decomposition with a bound on loss versus the joint optimum that solves each part in seconds
- mark: in source
- source: S2

### V: Train timetables that stay conflict-free under realistic delays, and trains running at braking-distance spacing
- topic: ECON.operations.rail-operations
- wants: rail infrastructure managers (dense metro and mainline networks)
- state: stalled
- worth: speculative: moving block signalling is reported to raise capacity on busy lines substantially; new track is the alternative and costs billions per line
- model: designed
- obstacles: timetable models assume deterministic train paths; a plan conflict-free on paper is very sensitive to small deviations (S3, design question); the new signalling system is not yet widely deployed (S3, engineering and cost)
- practice: buffer time added by hand, capacity checks by timetable compression under the UIC (International Union of Railways) rule
- math: timetables certified stable (delays damp out rather than spread) by a condition on the periodic schedule, within a bounded loss in capacity
- mark: in source
- source: S3

### V: Stock policies for a whole supply chain that provably do not amplify small changes in shop demand into large swings upstream
- topic: ECON.operations.inventory-and-supply-chain-planning
- wants: manufacturers, retailers, suppliers
- state: stalled
- worth: speculative: excess and missing stock is a large share of supply chain cost; the bullwhip effect is a standing complaint since the 1990s (S4)
- model: fitted
- obstacles: interactions among production scheduling, materials planning and inventory control (S4, design question); people underweight stock on order, and the swings persisted in experiments even with shared inventory data (S4, behaviour); static one-time optimisation
- practice: safety stock rules by hand, vendor-managed inventory, shared point-of-sale data
- math: control-theoretic bounds on variance amplification across a multi-stage chain under a stated demand model, with a policy meeting the bound
- mark: in source
- source: S4

### V: Factory schedules that repair themselves when machines break or rush jobs arrive, with a rule for when to reschedule
- topic: IND-02
- wants: factories, semiconductor fabs, hospitals (operating theatres)
- state: works at toy scale
- worth: speculative: unplanned disruption is routine in fabs; the gain is throughput and on-time delivery on very expensive equipment
- model: designed
- obstacles: static methods impractical (S5); when to reschedule is unknown in practice (S5, design question); scalability and robustness
- practice: dispatching rules, human schedulers, periodic rescheduling
- math: a rescheduling rule with a proved bound on loss versus the best, given a model of disruptions
- mark: in source
- source: S5

### V: Thousands of warehouse robots moving without jams or deadlock at full throughput
- topic: IND-21
- wants: online retailers, third-party logistics
- state: works at toy scale
- worth: speculative: fulfilment centres with over 4,000 robots (S6) run below their possible throughput because of congestion; capital cost of the fleet is large
- model: designed
- obstacles: planning time limited; short-sighted planners worsen long-run congestion; deadlock avoidance trades completeness against throughput (S6; design question)
- practice: one-way lanes (highways), zoning, hand-set traffic rules, human intervention on deadlock
- math: traffic rules for a given warehouse layout with proved freedom from deadlock and proved throughput within a factor of the best
- mark: in source
- source: S6

### V: Port berth and yard planning that remains good when ship arrivals shift
- topic: IND-22
- wants: port operators, shipping lines
- state: works at cost
- worth: speculative: congested ports delay global trade by weeks in bad periods; I have no sourced figure
- model: designed
- obstacles: arrival times shift and bookings change late; rule-based yard logic uses fixed heuristics (S7, vendor source, weak); legacy systems
- practice: manual planning, rule-based terminal operating systems
- math: planning rules robust to a bounded arrival-time uncertainty with proved loss
- mark: in source
- source: S7

### V: Rosters that nurses accept as fair and predictable, published well ahead, while meeting coverage and fatigue limits
- topic: ECON.operations.workforce-scheduling
- wants: hospitals, nurses; also retail, call centres
- state: stalled
- worth: speculative: nurse turnover is a major hospital cost; staff would need about 29 percent extra pay to accept night-only shifts (S8, UK choice study); scheduling is a lever
- model: fitted
- obstacles: textbook problem differs from real policy; fairness is not formally defined; research gave little that makes rosters better in practice (Drake, S8)
- practice: self-rostering and manual rostering by ward managers, commercial rostering software with limited use
- math: a formal fairness notion for rosters with an algorithm that achieves it and a bound on the coverage cost
- mark: in source
- source: S8

## Impressions
The recurring story in this subfield is a gap between the optimiser and the reality it is run in: the plan is optimal for a model nobody trusts (deterministic trains, simplified routes, textbook rosters). That suggests the useful mathematical result is robustness and structure (stable timetables, deadlock-free traffic rules, bounded bullwhip) more than faster solvers. The robot-traffic and timetable leaves fit the owner's taste best: designed systems, failure blamed on design. The nurse rostering and inventory leaves are weak because the model is fitted to people. The port leaf rests on weak (vendor) evidence.

## Not covered
No page was opened (all downloads blocked), so the four required full reads did not happen. Eight searches run. Not searched: public bus network design, facility location, queueing and call centres, airline revenue management, airport slots (the topic ids IND-23 and facility location have no leaf). No first-round note existed for this subfield.
