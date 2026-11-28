# ENG.control: Control, robotics and autonomy (value pass)

## Before reading
Control engineering designs the feedback programs that run plants, vehicles, robots and buildings: model predictive control (re-solving an optimisation every few seconds), robust and adaptive control, planners that find motions, estimators that infer hidden state from sensors, teams of robots, driverless cars, drones, and the controller programs inside factories. Its money lies in process industries (refineries and chemical plants earn from running closer to limits), in buildings (heating and cooling energy), in logistics and driving (labour), and in factory engineering hours (commissioning and changeover). Before searching, here is what I could think of that was promised and stalled, abandoned or lab-only. Model predictive control: controllers that need no expert to build and maintain; commercial building control that vendors abandoned. Robust and adaptive control: humanoid and legged robots whose controllers transfer from simulation to hardware without hand tuning. Motion planning: robots that plan through contact (pushing, regrasping) with a guarantee. State estimation: monitors that notice when the plant model has drifted without disturbing the plant. Swarms: commercial robot swarms (none reported). Autonomous driving: a driving system whose operating domain is defined so completely that unforeseen situations are recognised as such. Drones: delivery beyond visual line of sight with few remote operators. Hybrid systems: certified safety of learned controllers that look at images. Industrial automation: changing running controller code without stopping a line. Method note: in a first step no web page could be opened and I wrote the note from search summaries. In a second step (network widened) I read six pages (S9 to S14 below) and revised the note: corrections are stated in the obstacles lines and new leaves were added. S1 to S8 are still search summaries only.

## Sources
- S1 | search summaries of Darby et al., "MPC: Current practice and challenges" (https://skoge.folk.ntnu.no/prost/proceedings/adchem09/cd/abstract/239.html) and Forbes et al. | read in full: no (fetch blocked) | authors say the barrier is effort to build the application and keep it performing, many tuning parameters, and model mismatch that is hard to detect because identifying a plant needs perturbing it; partly design, partly practice | new leaves: 2
- S2 | https://arxiv.org/pdf/2411.06204 (Henze, Kircher, Braun, "Why has advanced commercial HVAC control not yet achieved its promise?") and https://www.osti.gov/biblio/2439974 | read in full: no (fetch blocked) | authors say vendors (Siemens around 2016, Johnson Controls around 2019, to their knowledge) ended their programmes; the business case is unproven, deployment needs specialised expertise, data are proprietary and varied; mostly economics and integration, partly design | new leaves: 0 (already held as V-129)
- S3 | search summaries on robotaxis (TechRepublic, The Next Web, Phil Koopman's page https://philkoopman.substack.com/p/all-robotaxis-have-remote-drivers) | read in full: no (fetch blocked) | commentators say more vehicles expose more rare situations (for example Waymo's 2026 recall after entering closed freeway construction zones), and systems must recognise when they are outside their competence; sources are news and opinion | new leaves: 1
- S4 | https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1607978/full (Kegeleirs and Birattari, "Towards applied swarm robotics") | read in full: no (fetch blocked) | authors say no commercial deployment has been reported; hardware is costly and fragile; the field defined itself too narrowly; lab swarms are dense while real uses are sparse; simulators are poorly suited; partly design, partly hardware | new leaves: 1
- S5 | search summaries on PLC programming (a slide deck on process automation, https://arxiv.org/pdf/1303.4761 and others) | read in full: no (fetch blocked) | authors say code is hand-written in vendor-specific tools, commissioning takes 60 to 90 minutes per device against a target under 10 seconds, the standard's edit-compile-load cycle interrupts execution; design question | new leaves: 1
- S6 | https://arxiv.org/pdf/2506.20487 and https://arxiv.org/html/2511.06465 (humanoid and bipedal sim-to-real surveys) | read in full: no (fetch blocked) | authors say whole-body control needs manual task design and gain tuning, and learned controllers transfer unreliably from simulation because of contact modelling, dynamics, state estimation and solver differences; design and modelling question | new leaves: 1
- S7 | https://arxiv.org/pdf/2202.11762 (Dawson, Gao, Fan, survey of learned Lyapunov, barrier and contraction certificates) | read in full: no (fetch blocked) | authors list open problems: scaling to multi-agent systems, image-based controllers, robustness to actuator failure; design/mathematics | new leaves: 1
- S8 | NASA UTM-BVLOS pages (https://www.nasa.gov/directorates/armd/aosp/atm-x/utm-bvlos/about-utm-bvlos) and https://www.mdpi.com/2226-4310/7/7/85 | read in full: no (fetch blocked) | sources say flights are limited to visual line of sight except by waiver, dependable onboard detect-and-avoid is a key requirement, operators supervise about 20 drones each; regulation plus design | new leaves: 1
- S9 | https://arxiv.org/html/2411.06204v1 (Henze, Kircher, Braun and others, viewpoint from the 2023 Intelligent Building Operations workshop) | read in full: introduction, sections 2 and 4.2, conclusion; field-demonstration section skimmed | authors say field tests show 15 to 25 percent cost and emission savings but vendors dropped programmes (Siemens about 2016, Johnson Controls about 2019); they blame the business case and deployment cost, not algorithms: one study needed 10 person-months of engineering for two floors, another found the initial investment too high; they call for algorithms that deploy at very low cost and for replicable turnkey solutions for standard equipment; economics and integration, plus a design question about deployment effort | new leaves: 0 (corrected the MPC leaf)
- S10 | https://arxiv.org/html/2511.06465v1 (sim-to-real transfer for bipedal locomotion, chapter) | read in full: introduction and conclusions; method sections not read | authors say learned controllers perform well in simulation but transfer unreliably to hardware; remedies are better simulator calibration, robustness training and online adaptation, with trade-offs: identification is laborious, broad randomisation gives conservative policies, adaptation complicates verification; design and modelling | new leaves: 0 (corrected the humanoid leaf)
- S11 | https://arxiv.org/pdf/2103.03544 (Marko et al., white paper "Challenges of engineering safe and secure highly automated vehicles") | read in full: abstract, introduction, challenge 2, conclusion; challenges 1, 3 and 4 only skimmed | authors say after a decade of investment self-driving is in the "valley of disillusionment"; four obstacles: continuous post-deployment improvement, uncertainty and incomplete information (a complete operating domain is impossible in principle, the system must cope with unknown scenarios), verification of machine-learning components, prediction; technical, with regulation set aside | new leaves: 1 (and corrected the operating-domain leaf)
- S12 | https://arxiv.org/pdf/2202.11762 (Dawson, Gao, Fan, survey of learned certificates) | read in full: limitations, future work and conclusion; earlier sections skimmed | authors say there is no theory for how much data a certificate needs, learned-certificate guarantees are conservative, verification does not scale beyond about 100 neurons, and multi-agent work covers only fleets of identical agents; future: heterogeneous multi-agent and distributed certificates; mathematics and design | new leaves: 2 (and corrected the image-based leaf)
- S13 | https://arxiv.org/pdf/2312.11207 (Balazs et al., decentralized traffic management of autonomous drones) | read in full: abstract and introduction; method and experiment sections not read | authors say aerial traffic coordination is a legal and technological bottleneck as unmanned vehicles multiply and decentralised automation is unavoidable; they give a decentralised algorithm safe in simulation for two dimensions and flew 100 drones in a 125 m radius circle | new leaves: 0 (corrected the drone leaf)
- S14 | https://www.frontiersin.org/articles/10.3389/frobt.2025.1607978/full (Kegeleirs and Birattari, "Towards applied swarm robotics") | read in full: introduction, start of practical issues, conclusion and barriers table; middle skimmed | authors say design of swarm control software has been thoroughly investigated with many successful (semi-)automatic design methods; barriers are outdated platforms, simulator gap, poor integration of vision and communication, a rigid definition of swarm, unverified assumptions about swarm properties and lack of formal validation and standard metrics; mixed, mostly not design of the controller | new leaves: 1 (and corrected the swarm leaf)
- Two leaves are my own with no search.

## Value leaves
### V: Predictive controllers for plants that build and maintain themselves, with no control engineer to tune them or keep the plant model fresh
- topic: ENG.control.model-predictive-control
- wants: refineries, chemical and food plants, cement and steel makers; small plants that cannot afford a control team
- state: works at cost
- worth: speculative: model predictive control is a mature technology in large plants but its success rate across companies is uneven (S1) and smaller plants do not use it
- model: fitted
- obstacles: building and maintaining the application takes effort; many tuning parameters; plant drifts from its model (S1). S9 (read in part, for buildings) says the barrier is deployment cost and business case rather than algorithms (10 person-months of engineering for two floors in one study) and asks for algorithms that deploy at very low cost. So a theorem is not the main lever; the lever is automation of model building and upkeep. Design question with an economic part.
- practice: expert consultants identify the plant, tune, return when performance decays
- math: an adaptive predictive controller with a guarantee that tuning-free learning of the model never makes the plant leave its limits
- mark: in source
- source: S1, S9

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
- obstacles: contact modelling, dynamics, state estimation and solver differences between simulator and machine; gain tuning (S6). S10 (read in part) says the remedies each have a cost: identification is laborious, broad randomisation yields conservative policies, and online adaptation complicates verification; it advises starting from a verifiable nominal model. A modelling question; hardware wear is physics.
- practice: manual gain tuning, domain randomisation, per-robot retraining
- math: a bound on the performance loss of a learned controller when contact dynamics differ within a stated set
- mark: in source
- source: S6, S10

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
- obstacles: S3 sources say traditional testing cannot cover changing inputs and systems must recognise when they are outside their competence. Correction from S11 (read in part): the authors say a complete operating domain is impossible in principle, because anything physically possible can happen and any split of the world into relevant and irrelevant parts is wrong; so the leaf should be read as a system that copes with unknown situations and detects that it is outside tested conditions, not as a complete specification. Design question; partly overlaps held V-117 (runtime monitor).
- practice: billions of simulated and real miles, remote human help, fixes after each incident
- math: not a complete domain language (S11 says that cannot exist); rather a monitor with a proved bound on missing a scene outside the tested set, plus a safe stop that works from any state
- mark: in source
- source: S3, S11

### V: Robot swarms compiled automatically from a mission statement, working at low robot density in real places
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: farming, inspection, disaster response, warehouses
- state: stalled
- worth: speculative: S4 says no commercial swarm deployment is reported
- model: designed
- obstacles: hardware cost and fragility; narrow field definition; lab swarms dense while real ones are sparse; simulators poorly suited (S4). Correction from S14 (read in part): the authors say designing swarm control software has been thoroughly investigated, with many successful (semi-)automatic design methods, so the missing piece is not the design step; the barriers are platforms, the reality gap, a rigid definition of swarm, and unverified claims about swarm properties. Overlaps held V-124.
- practice: hand-designed behaviours for single labs, industrial uses called swarms that use no swarm algorithm
- math: a method that turns a mission and a robot density into local rules with a proved success probability, which is the formal validation S14 says is missing
- mark: in source
- source: S4, S14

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
- obstacles: certificates are learned for low-dimensional state; high-dimensional input and unmodelled perception (S7). Correction from S12 (read in part): the survey I cited for this mentions image feedback only in passing; its stated limits are missing data-requirement theory, conservative generalisation bounds, and verification not scaling beyond about 100 neurons, so the image-based part is my extrapolation. Design and mathematics question.
- practice: testing, simulation, runtime monitors
- math: certificates stated over a perception error bound rather than over the image
- mark: own
- source: S12

### V: Drone delivery beyond visual line of sight with one remote operator per hundreds of drones, rather than about twenty
- topic: ENG.control.drones-and-low-altitude-air-traffic
- wants: delivery firms, emergency medicine, inspection
- state: works at toy scale
- worth: speculative: S8 says flights are mostly waiver-limited and operators supervise about 20 drones each; a 100-drone laboratory flight exists (S13)
- model: designed
- obstacles: regulation, dependable onboard detect-and-avoid, shared airspace with crewed aircraft (S8). S13 (read in part) says coordination is a legal and technological bottleneck and that decentralised automation is unavoidable; it reports a decentralised algorithm safe in two-dimensional simulation and 100 drones flown in a 125 m radius circle; it says nothing about operators per drone, so my operator-ratio framing is unsourced. Partly regulatory; the avoidance part is a design question. Overlaps held dense-air-traffic leaves.
- practice: waivers, small trials, human monitors
- math: decentralised avoidance with a proved collision bound under sensor dropouts, plus an operator-load bound
- mark: in source
- source: S8, S13

### V: Checks that a learned safety certificate is valid, for networks with thousands of neurons rather than about a hundred
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: makers of learned controllers for robots, vehicles and drones
- state: stalled
- worth: speculative: without it, neural controllers cannot carry a proof, so safety stays tested rather than proved
- model: designed
- obstacles: S12 (read in part) says no effective verification of certificates scales beyond about 100 neurons; probabilistic bounds from generalisation theory are conservative and applied only after training; no theory predicts how much data a certificate needs. Mathematics and design question, not experiment.
- practice: sampling-based testing, small verified networks, runtime monitors
- math: verification that scales with network size, for example probabilistic validity bounds built into training and tight enough to be useful
- mark: in source
- source: S12

### V: Safety certificates for fleets of different machines (trucks, drones, robots with different dynamics) that compose without relearning
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: logistics fleets, mixed air and ground delivery operators
- state: works at toy scale
- worth: speculative: real fleets are mixed; today's certificate methods handle fleets of identical agents (S12)
- model: designed
- obstacles: S12 (read in part) says existing multi-agent certificate work covers identical agents only; suggests compositional verification, handling of communication delay and node failure, and scaling contraction metrics. Mathematics question.
- practice: test in simulation per mix; conservative separation rules
- math: compositional certificates: a certificate for each subgroup and a proved rule for combining them
- mark: in source
- source: S12

### V: Automated vehicles that improve after deployment from field data while their safety argument is updated and still checkable
- topic: ENG.control.autonomous-driving
- wants: vehicle makers, regulators, insurers
- state: stalled
- worth: speculative: S11 lists continuous post-deployment improvement as the first of four obstacles and says homologation must be extended to cover the whole life cycle
- model: designed
- obstacles: S11 (read in part; this challenge only skimmed) says design and test processes must cover the life cycle, with monitoring, update methods and fail-awareness, and open standards; a safety case that stays valid through updates is a design and process question with regulatory parts.
- practice: fixed software releases with re-certification, fleet data used offline
- math: update rules for a controller with a proof that a verified safety property is preserved by each admissible update
- mark: in source
- source: S11

### V: Swarms whose emergent properties (coverage, aggregation, robustness) are validated by proof or standard metrics before building
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: swarm researchers and the first commercial users
- state: stalled
- worth: speculative: S14 says swarm properties are often assumed without empirical validation and calls for formal validation and standard performance metrics
- model: designed
- obstacles: S14 (read in part) names unverified assumptions about swarm properties and missing standard metrics, besides platform cost and the simulation gap. Design and mathematics question for the property part. Overlaps the swarm leaf above.
- practice: lab experiments on small simple tasks such as aggregation
- math: proved bounds on emergent properties as a function of robot count, density and sensing range
- mark: in source
- source: S14

## Impressions
The second step read six pages (S9 to S14). They overturned three first-round framings: building control is limited by deployment cost, not algorithms (S9); swarm software design is not the missing piece (S14); a complete operating domain for a driving system cannot exist (S11). In several leaves (building control, MPC upkeep, automation) the failure is economic and about people, and sources say so: a theorem would help only where the step needing human expertise is a missing algorithm (self-tuning, self-monitoring models). The strongest places for a decisive result seem to be certificates for learned controllers and a checkable operating-domain language. Hardware cost (swarms) and regulation (drones) are not helped by mathematics. Several leaves overlap held ones (V-117, V-121, V-122, V-124, V-129) and are reframed as capabilities.

## Not covered
S1 to S8 were not opened; of S9 to S14, the parts read are stated in each source line (none was read to the last section in full except as stated). Eight first-step searches plus two in the second step. Not searched: state estimation in GPS-denied settings, real-time multicore timing, warehouse-fleet deadlocks, industrial automation beyond the search summary.
