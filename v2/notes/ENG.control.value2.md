# ENG.control: Control, robotics and autonomy (value pass)

## Before reading
Control engineering designs the feedback programs that run plants, vehicles, robots and buildings: model predictive control (re-solving an optimisation every few seconds), robust and adaptive control, planners that find motions, estimators that infer hidden state from sensors, teams of robots, driverless cars, drones, and the controller programs inside factories. Its money lies in process industries (refineries and chemical plants earn from running closer to limits), in buildings (heating and cooling energy), in logistics and driving (labour), and in factory engineering hours (commissioning and changeover). Before searching, here is what I could think of that was promised and stalled, abandoned or lab-only. Model predictive control: controllers that need no expert to build and maintain; commercial building control that vendors abandoned. Robust and adaptive control: humanoid and legged robots whose controllers transfer from simulation to hardware without hand tuning. Motion planning: robots that plan through contact (pushing, regrasping) with a guarantee. State estimation: monitors that notice when the plant model has drifted without disturbing the plant. Swarms: commercial robot swarms (none reported). Autonomous driving: a driving system whose operating domain is defined so completely that unforeseen situations are recognised as such. Drones: delivery beyond visual line of sight with few remote operators. Hybrid systems: certified safety of learned controllers that look at images. Industrial automation: changing running controller code without stopping a line. Honest limit of this note: no web page could be opened in this session (every fetch was blocked by the network), so everything rests on search summaries. I read no page in full.

## Sources
- S1 | search summaries of Darby et al., "MPC: Current practice and challenges" (https://skoge.folk.ntnu.no/prost/proceedings/adchem09/cd/abstract/239.html) and Forbes et al. | read in full: no (fetch blocked) | authors say the barrier is effort to build the application and keep it performing, many tuning parameters, and model mismatch that is hard to detect because identifying a plant needs perturbing it; partly design, partly practice | new leaves: 2
- S2 | https://arxiv.org/pdf/2411.06204 (Henze, Kircher, Braun, "Why has advanced commercial HVAC control not yet achieved its promise?") and https://www.osti.gov/biblio/2439974 | read in full: no (fetch blocked) | authors say vendors (Siemens around 2016, Johnson Controls around 2019, to their knowledge) ended their programmes; the business case is unproven, deployment needs specialised expertise, data are proprietary and varied; mostly economics and integration, partly design | new leaves: 0 (already held as V-129)
- S3 | search summaries on robotaxis (TechRepublic, The Next Web, Phil Koopman's page https://philkoopman.substack.com/p/all-robotaxis-have-remote-drivers) | read in full: no (fetch blocked) | commentators say more vehicles expose more rare situations (for example Waymo's 2026 recall after entering closed freeway construction zones), and systems must recognise when they are outside their competence; sources are news and opinion | new leaves: 1
- S4 | https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1607978/full (Kegeleirs and Birattari, "Towards applied swarm robotics") | read in full: no (fetch blocked) | authors say no commercial deployment has been reported; hardware is costly and fragile; the field defined itself too narrowly; lab swarms are dense while real uses are sparse; simulators are poorly suited; partly design, partly hardware | new leaves: 1
- S5 | search summaries on PLC programming (a slide deck on process automation, https://arxiv.org/pdf/1303.4761 and others) | read in full: no (fetch blocked) | authors say code is hand-written in vendor-specific tools, commissioning takes 60 to 90 minutes per device against a target under 10 seconds, the standard's edit-compile-load cycle interrupts execution; design question | new leaves: 1
- S6 | https://arxiv.org/pdf/2506.20487 and https://arxiv.org/html/2511.06465 (humanoid and bipedal sim-to-real surveys) | read in full: no (fetch blocked) | authors say whole-body control needs manual task design and gain tuning, and learned controllers transfer unreliably from simulation because of contact modelling, dynamics, state estimation and solver differences; design and modelling question | new leaves: 1
- S7 | https://arxiv.org/pdf/2202.11762 (Dawson, Gao, Fan, survey of learned Lyapunov, barrier and contraction certificates) | read in full: no (fetch blocked) | authors list open problems: scaling to multi-agent systems, image-based controllers, robustness to actuator failure; design/mathematics | new leaves: 1
- S8 | NASA UTM-BVLOS pages (https://www.nasa.gov/directorates/armd/aosp/atm-x/utm-bvlos/about-utm-bvlos) and https://www.mdpi.com/2226-4310/7/7/85 | read in full: no (fetch blocked) | sources say flights are limited to visual line of sight except by waiver, dependable onboard detect-and-avoid is a key requirement, operators supervise about 20 drones each; regulation plus design | new leaves: 1
- Two leaves are my own with no search.

## Value leaves
### V: Predictive controllers for plants that build and maintain themselves, with no control engineer to tune them or keep the plant model fresh
- topic: ENG.control.model-predictive-control
- wants: refineries, chemical and food plants, cement and steel makers; small plants that cannot afford a control team
- state: works at cost
- worth: speculative: model predictive control is a mature technology in large plants but its success rate across companies is uneven (S1) and smaller plants do not use it
- model: fitted
- obstacles: building and maintaining the application takes effort; many tuning parameters; plant drifts from its model (S1). Largely a design question about how the controller keeps its own model honest.
- practice: expert consultants identify the plant, tune, return when performance decays
- math: an adaptive predictive controller with a guarantee that tuning-free learning of the model never makes the plant leave its limits
- mark: in source
- source: S1

### V: A monitor that notices a plant model has drifted wrong, without having to disturb the plant
- topic: ENG.control.state-estimation-and-sensor-fusion
- wants: any plant or building running a model-based controller
- state: works at toy scale
- worth: speculative: S1 says mismatch is hard to detect because testing means perturbing a process that control tries to hold steady; an early warning would save re-tuning visits
- model: fitted
- obstacles: information in normal running data is thin; partly experiment (what is observable), partly design (a test signal too small to harm).
- practice: scheduled step tests by engineers
- math: a bound on how much model error can hide inside closed-loop operating data, and a smallest harmless probing signal
- mark: in source
- source: S1

### V: Humanoid and legged robot controllers that work on the real machine the first time, with no per-robot hand tuning
- topic: ENG.control.robust-and-adaptive-control
- wants: robot makers, warehouse and care-work users
- state: works at toy scale
- worth: speculative: humanoids are widely pitched for labour; S6 says hardware performance degrades relative to simulation for every platform tried
- model: designed
- obstacles: contact modelling, dynamics, state estimation and solver differences between simulator and machine; gain tuning (S6). A modelling question; hardware wear is physics.
- practice: manual gain tuning, domain randomisation, per-robot retraining
- math: a bound on the performance loss of a learned controller when contact dynamics differ within a stated set
- mark: in source
- source: S6

### V: Robots that plan through contact (push, slide, regrasp) and are guaranteed to find a plan if one exists
- topic: ENG.control.motion-planning
- wants: warehouses, kitchens, factories, anyone handling clutter
- state: works at toy scale
- worth: speculative: most manipulation in cluttered scenes needs contact rather than clear-path motion
- model: designed
- obstacles: the number of contact modes explodes and each is a different dynamics; no source read; my view: a mathematical design question.
- practice: scripted grasps, learned policies with no guarantee, human tele-operation
- math: a planner that handles contact modes implicitly with a completeness guarantee
- mark: own
- source: prior

### V: A driving system whose operating domain is stated so exactly that unforeseen situations are recognised as outside it and met by a safe stop
- topic: ENG.control.autonomous-driving
- wants: robotaxi, trucking and bus operators; regulators
- state: stalled
- worth: speculative: fleets pay for each stuck vehicle and each recall; commentators (S3) say more vehicles surface more rare cases (Waymo recalled about 3,900 vehicles in 2026 after entries into closed freeway construction zones)
- model: designed
- obstacles: S3 sources say traditional testing cannot cover changing inputs and systems must recognise when they are outside their competence; the domain is a verbal description, not a checkable one. Design question; partly overlaps held V-117 (runtime monitor).
- practice: billions of simulated and real miles, remote human help, fixes after each incident
- math: a formal operating-domain language with a decision procedure for "is this scene inside", plus a monitor sound for that language
- mark: in source
- source: S3

### V: Robot swarms compiled automatically from a mission statement, working at low robot density in real places
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: farming, inspection, disaster response, warehouses
- state: stalled
- worth: speculative: S4 says no commercial swarm deployment is reported
- model: designed
- obstacles: hardware cost and fragility; narrow field definition; lab swarms dense while real ones are sparse; simulators poorly suited (S4). Mixed; the behaviour-from-mission step is a design question. Overlaps held V-124.
- practice: hand-designed behaviours for single labs, industrial uses called swarms that use no swarm algorithm
- math: a synthesis method taking a mission and a minimum robot density to local rules with a proved success probability
- mark: in source
- source: S4

### V: Production-line controller programs changed while running, with the change checked to be safe before it takes effect
- topic: ENG.control.industrial-automation-and-programmable-c
- wants: factories that change products often; machine builders
- state: stalled
- worth: speculative: S5 puts commissioning at 60 to 90 minutes per device against a goal under 10 seconds, and reconfiguration under the common standard stops execution
- model: designed
- obstacles: the programming standard's edit-compile-load cycle; vendor-specific formats; hand-written code (S5). Design question. Overlaps held V-121 and V-122.
- practice: stop the line, load new code, re-test
- math: a type or contract system for control programs so a hot swap provably preserves invariants
- mark: in source
- source: S5

### V: Safety certificates for controllers that act on camera images, not only on clean state
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: driving, drone, and robot makers using learned vision
- state: works at toy scale
- worth: speculative: S7 lists image-based controllers and multi-agent systems as open
- model: designed
- obstacles: certificates are learned for low-dimensional state; high-dimensional input and unmodelled perception (S7). Design and mathematics question.
- practice: testing, simulation, runtime monitors
- math: certificates stated over a perception error bound rather than over the image
- mark: in source
- source: S7

### V: Drone delivery beyond visual line of sight with one remote operator per hundreds of drones, rather than about twenty
- topic: ENG.control.drones-and-low-altitude-air-traffic
- wants: delivery firms, emergency medicine, inspection
- state: works at toy scale
- worth: speculative: S8 says flights are mostly waiver-limited and operators supervise about 20 drones each
- model: designed
- obstacles: regulation, dependable onboard detect-and-avoid, shared airspace with crewed aircraft (S8). Partly regulatory; the avoidance part is a design question. Overlaps held dense-air-traffic leaves.
- practice: waivers, small trials, human monitors
- math: decentralised avoidance with a proved collision bound under sensor dropouts, plus an operator-load bound
- mark: in source
- source: S8

## Impressions
In several leaves (building control, MPC upkeep, automation) the failure is economic and about people, and sources say so: a theorem would help only where the step needing human expertise is a missing algorithm (self-tuning, self-monitoring models). The strongest places for a decisive result seem to be certificates for learned controllers and a checkable operating-domain language. Hardware cost (swarms) and regulation (drones) are not helped by mathematics. Several leaves overlap held ones (V-117, V-121, V-122, V-124, V-129) and are reframed as capabilities.

## Not covered
No page read in full. Eight searches. Not searched: state estimation in GPS-denied settings, real-time multicore timing, and warehouse-fleet deadlocks.
