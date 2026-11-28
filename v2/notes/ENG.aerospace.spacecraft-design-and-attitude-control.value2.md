# ENG.aerospace.spacecraft-design-and-attitude-control: Spacecraft design and attitude control (value pass)

## Before reading
This topic is how a satellite or probe is designed as a whole (mass, power, heat, pointing, propulsion, lifetime) and how it is kept pointing the right way (attitude control: sensors such as gyroscopes, sun sensors and star trackers; actuators such as reaction wheels, magnetic coils and thrusters; the logic that decides what to do when something goes wrong). Money: a mid-size satellite costs tens to hundreds of millions of dollars and a science telescope can cost a billion; a single bad fault-response decision can end a mission within hours. The constellation era adds many cheap satellites whose lifetime and reliability are the business. Capabilities I expected to be stalled: (1) fault protection ("safe mode") that is proved not to make a bad situation worse; (2) attitude control that works after launch without months of commissioning troubleshooting on small satellites; (3) global attitude control that is robust (the topology of rotations forbids a smooth one; hybrid switching works in theory); (4) design closure with guaranteed margins from requirements, instead of expert team sessions; (5) drag, lifetime and space-weather robustness built into the design; (6) autonomy whose decisions the ground can predict and explain. Held already and not repeated: V-080 (collision avoidance among operators), V-081 (fleet orbit slot keeping), V-082 (control that recovers from actuator failure), V-405, V-408, V-411, V-413 (servicing, formation flight, relative navigation, satellites built for repair). The leaves below focus on sensor-fault cascades, commissioning failure, drag and lifetime, and constrained pointing.

## Sources
- S1 | https://en.wikipedia.org/wiki/Hitomi_(satellite) (Wikipedia article on the Japanese X-ray astronomy satellite Hitomi / ASTRO-H, lost March 2016) | read in full: the lead and the sections on the loss and the replacement (about a fifth of the text); the instrument sections and reference list were not read, and the article cites JAXA and press sources that I did not open | new leaves: 2. What it says stopped the technology: a gyroscope unit reported a rotation that was not happening; the wheels counteracted it and saturated; the computer went to "safe hold"; the sun sensor could not lock; thruster firings continued and "caused Hitomi to rotate even faster due to an incorrect software setting", so parts broke off. A design (software logic and settings) question, not physics
- S2 | https://arxiv.org/pdf/2101.07722 (Mughal et al., "Aalto-1, multi-payload CubeSat: In-orbit results and lessons learned", 2021) | read in full: abstract, introduction, the tether deployment section and the attitude control section (5.2), section 5.3 on computers and radio, and the discussion and conclusions; the instrument sections skimmed | new leaves: 2. Authors: partial success; two sun sensors unusable; first detumbling attempt failed because the magnetic coil driver kept rebooting the attitude module (fixed by firmware in June 2018); satellite started spinning up again after detumbling was switched off, "the main cause remains unknown" (suggested: disturbance torque, residual magnetic dipole from unknown materials or solar-panel current loops); controlled spin-up for tether deployment "not successful"; tether did not deploy ("It is somewhat unclear why"); lesson: buy modules early and test all modes in qualification. Mostly engineering, with one open modelling question
- S3 | https://arxiv.org/pdf/2406.08342 (Shambaugh, Capella Space, "Doing Battle with the Sun: Lessons from LEO and Operating a Satellite Constellation in the Elevated Atmospheric Drag Environment of Solar Cycle 25", 2024) | read in full: abstract, background, the sections on lowering the altitude floor, adding mass, the whole "low drag mode" section, lessons learned and summary (about half); other sections on orbit-prediction details skimmed | new leaves: 3. Authors: solar activity in 2022 far exceeded the 2019 forecast, so density was two to three times predicted; the company estimated it would lose six of seven satellites by the end of 2022; "solar physics is still a nascent field" with epistemic uncertainty in forecasts; lifetime estimate must be continually monitored and probabilistic; low drag mode raised lifetime by 24% and cut accumulated aerodynamic momentum 20 to 30% at a cost in pointing precision and power. Obstacle partly physics (solar forecast), partly design (no margin, attitude control sized for symmetric satellite)
- S4 | https://arxiv.org/pdf/2206.15077 (Su and Zhang, "Attitude Control of Rigid Bodies: A Survey of Representations, Topological Obstructions, and Stabilization Techniques", 2022) | read in full: abstract, overview, and sections on hybrid control laws and global versus almost-global control (about half); other control technique sections not read | new leaves: 1. Authors: the space of rotations cannot be covered by any smooth three-number description, and no continuous feedback can stabilise attitude globally; global stabilisation needs hybrid (switching) laws; building a family of "synergistic potential functions" is challenging; switching can excite flexible structure or fuel slosh. Mathematical, not engineering
- S5 | https://arxiv.org/pdf/2111.10970 (Castano et al., Jet Propulsion Laboratory, "Operations for Autonomous Spacecraft", 2021) | read in full: abstract, introduction and section 2 (the mission scenario) only; the tools and user study sections not read | new leaves: 1. Authors: operating spacecraft with onboard autonomy "has never been studied to a level of detail sufficient for consideration in mission concepts"; uplink teams must convey intent and predict its impact, downlink teams must reconstruct and explain what the autonomy decided and identify anomalies "that may otherwise be hidden by autonomous decisions"; results from mock-up tools tested on JPL operators
- Searches used: 1 (spacecraft autonomy and fault protection roadmap), which returned arXiv pages and search summaries; I also found papers by querying the arXiv listing interface (export.arxiv.org). A search summary mentioned an explainable neural anomaly detector for reaction-wheel telemetry (arXiv 2604.08424): read in full: no (search summary), only used in one "practice" line.

## Value leaves
### V: Fault protection that is proved never to make a developing sensor fault worse: a bad gyroscope reading cannot lead to wheel saturation, thruster spin-up and breakup
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: operators and builders of science satellites, communication and Earth-observation spacecraft; insurers
- state: stalled
- worth: speculative: S1 documents the loss of a spacecraft in a day after a sensor fault; the programme had cost several hundred million dollars (my recollection, not in the page read) and JAXA planned a replacement (S1)
- model: designed
- obstacles: S1: faulty gyro data, wheels saturate, safe hold, sun sensor does not lock, thrusters fire against an "incorrect software setting", rotation increases until parts break away. Authors of the account (JAXA, as relayed by S1) attribute the loss to the logic and the settings, a design question. Fault logic of this kind is a network of modes with sensor-consistency checks, which is a hybrid system
- practice: fault trees, fault-injection testing on a simulator, review by experts; survives most single faults but did not catch this chain
- math: a verified mode-logic theorem for the spacecraft's fault-protection automaton: for all single and double sensor faults of stated types, the angular rate and momentum stay below structural limits, with the sensor cross-checks (gyro against star tracker, sun sensor, wheel speeds) as explicit assumptions
- mark: in source
- source: S1

### V: Onboard parameter and configuration tables (thruster settings, gains, thresholds) automatically checked against a model of the spacecraft before they are accepted
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: spacecraft operators, who change settings during commissioning and flight
- state: stalled
- worth: speculative: the one setting in S1 changed the outcome from recovery to loss
- model: designed
- obstacles: S1 names "an incorrect software setting" but the page does not say who made it or how; my addition: settings are numbers outside the code's proof, so a verified flight program can still behave badly with wrong constants. A design and tool question; no source says it is hard
- practice: manual review and simulation of the settings; S2 gives the small-satellite lesson to "test all the functional modes during the qualification phase"
- math: parametric verification: a decision procedure that says for which parameter ranges a closed-loop property holds, so a settings table can be checked against it
- mark: own
- source: S1, S2

### V: A small satellite whose attitude subsystem works after launch without months of troubleshooting
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: universities, start-ups and constellation builders using off-the-shelf modules
- state: works at cost
- worth: speculative: S2 reports that most mission modes failed; a failed attitude module spoiled the imager schedule and the tether experiment
- model: designed
- obstacles: S2: two sun sensors unusable, wrong processing of raw gyro data, attitude module rebooting repeatedly when the magnetic coil driver was switched on, wheels with inconsistent power readings, controlled spin-up not achieved; the authors' lesson is to buy modules early and test all modes. This is mainly engineering and test cost, so a weak leaf for a mathematical result; I record it plainly
- practice: firmware updates after launch, manual commissioning by the team; success after about eight months of work
- math: none seen (possibly interface contracts between modules that can be checked)
- mark: in source
- source: S2

### V: Magnetic-coil attitude control that works when the satellite carries an unknown magnetic moment of its own, including controlled spin-up for deploying a tether or spinning a sail
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: CubeSat and small-satellite builders, tether and drag-brake experiments, low-cost deorbit systems
- state: stalled
- worth: speculative: S2 says two CubeSat tether experiments (Aalto-1 and, as it recalls, ESTCube-1) did not deploy; deorbiting small satellites cheaply is a large debris-management benefit
- model: fitted (the magnetic environment and residual dipole are fitted)
- obstacles: S2: after detumbling the satellite spun up again once the controller was off and "the main cause remains unknown" (residual dipole, current loops or disturbance torque suggested); controlled spin-up was not achieved with magnetic coils alone; the tether failure itself was "somewhat unclear" and may be hardware. Mixed: modelling and control design for the dipole, hardware for the tether
- practice: the simple B-dot rule (switch coils against the measured change of magnetic field) to remove spin; it worked once the driver was fixed
- math: a controllability and robustness result for underactuated magnetic control with unknown constant dipole, with proved convergence to a stated spin rate
- mark: in source
- source: S2

### V: Satellites with a guaranteed orbit lifetime that stays valid across the plausible range of solar cycles, rather than relying on a forecast that can be wrong by a factor of two to three
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: constellation operators in low Earth orbit (Earth observation, communications), regulators who limit orbital lifetime
- state: stalled
- worth: speculative but concrete in S3: one company expected to lose six of seven operational satellites within about nine months of discovering the error, since density was two to three times the forecast
- model: fitted (atmosphere and drag coefficient models are fitted to data)
- obstacles: S3: forecasts of solar activity have "significant epistemic uncertainty"; lifetime tools should not be trusted blindly; lifetime should be a continuously monitored probabilistic quantity. The solar forecast is physics outside the design model, so only the response to it is a design question: how much propulsion, ballast and torque authority to build in. I believed beforehand that atmospheric drag models were good enough for design; S3 shows they were off by two to three times for a satellite with large deployable reflectors
- practice: manual re-planning with burn campaigns, a new flight mode, larger torque rods on later satellites, ballast mass (S3)
- math: robust design under a set of possible density histories: the minimum propulsion, area and torque margin for a lifetime guarantee over every history in a stated set, with an online update of the set from telemetry
- mark: in source
- source: S3

### V: Attitude profiles and flight modes (for drag, power, antenna pointing and data downlink) generated automatically with guaranteed margins, instead of developed by hand over months
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: constellation operators and satellite builders with asymmetric spacecraft; operators who must respond to new conditions quickly
- state: works at cost
- worth: speculative: S3 reports that its "low drag mode" bought 24% more life and 20 to 30% less accumulated momentum, at a cost in power and pointing, and was developed in about a year by one vertically integrated company
- model: designed
- obstacles: S3: it was done by hand; the stressing case (sun along the orbit normal) is where the pointing algorithm struggles; trade-offs between drag, power generation and downlink outages. Design question, with constraints on attitude that are hard for global control (S4)
- practice: engineers design a flight mode and validate on two satellites over months (S3)
- math: constrained attitude guidance: for a set of pointing, drag, power and momentum constraints, either a trajectory on the space of rotations satisfying them with a margin, or a proof that none exists
- mark: in source
- source: S3, S4

### V: Global attitude stabilisation (any starting orientation) with a smooth, noise-robust and flexible-structure-friendly torque, avoiding the jumps of switching controllers
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: builders of large flexible spacecraft, spacecraft with fuel slosh, and any spacecraft that may tumble after a fault
- state: works at toy scale
- worth: speculative: no cost figure; matters for recovery from tumbling
- model: designed
- obstacles: S4: topology of rotations excludes any continuous feedback that stabilises globally, so hybrid (switching) laws are needed; constructing a family of synergistic potential functions is challenging; switching discontinuities may excite flexible structure or fuel slosh. I assumed global attitude stabilisation was an open problem; S4 shows it is solved in theory by hybrid control, and the open issue is robustness and practicality. A mathematics question
- practice: flight systems use local controllers and large-angle manoeuvres planned by hand, with a safe mode for tumbling (my recollection, not in S4)
- math: a general construction of synergistic potential functions with a stated switching margin, plus a robustness theorem for flexible modes
- mark: in source
- source: S4

### V: Spacecraft whose onboard planner can be given a goal, with the ground able to predict the outcome and later explain each decision the planner made
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: deep-space science missions with long signal delays (outer planets, icy moons), constellation operators with few staff
- state: works at toy scale
- worth: speculative: S5 builds a case around a Neptune-Triton tour; the benefit is missions that cannot be flown with a ground-in-the-loop schedule
- model: designed
- obstacles: S5: this has "never been studied to a level of detail sufficient for consideration in mission concepts"; ground must reconstruct what the autonomy decided and find anomalies hidden by its decisions. Authors' tools are mock-ups tested in a user study with JPL operators, so evidence is thin. Design question (shared model between ground and onboard)
- practice: ground teams write fixed command sequences days ahead; autonomy limited to rover driving and target selection (S5)
- math: a formal intent language with decidable prediction of plan outcomes under stated uncertainty, plus a certificate that a logged decision follows from the model
- mark: in source
- source: S5

### V: Spacecraft sized from mission requirements by a method that closes mass, power, heat, pointing and propulsion budgets together and returns proved margins, replacing weeks of expert design sessions
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: space agencies, start-ups designing new satellites, constellation designers
- state: works at cost
- worth: speculative: no figure from a source
- model: designed
- obstacles: not discussed in S1 to S5; my addition: today's concurrent-design teams close budgets by iteration and expert judgement; S3 shows a failure to include margin on an uncertain environment (drag) and S2 shows subsystem interactions. Design question, probably with no new mathematics needed beyond interval analysis; a weak leaf recorded for completeness
- practice: concurrent engineering sessions with spreadsheets and heritage data; gains from Team X-type centres (from memory)
- math: a monotone budget-closure calculus with interval parameters that returns minimal feasible designs and the margins that remain
- mark: own
- source: prior

## Impressions
The strongest items are fault-protection leaves, where S1's account of Hitomi shows a complete chain from one bad sensor reading to destruction through logic that each looked reasonable alone. This is a verification-of-hybrid-logic task that a mathematical result could address directly, and I could find no existing leaf on it in the tree (V-082 concerns actuator failures, not sensor faults and mode logic). The constellation sources (S3) show a second type: a design lacking margin against an uncertain environment, where the obstacle is physics (solar activity) outside the model, so the leaf is only about the margin calculation. S4 overturned a belief: global attitude control is not an open topological obstruction, since hybrid laws exist; the residual is robustness and flexible modes. Weak leaves are recorded plainly: small-satellite commissioning failures are mostly engineering and test discipline (S2). Where mathematics would clearly not help: the cause of the Aalto-1 tether non-deployment, solar forecasting, and sensor hardware faults.

## Not covered
Star tracker and sensor fusion details, thermal design, reaction wheel life and micro-vibration, propulsion choices, large flexible-spacecraft control (touched in S4 only), debris and collision avoidance (held leaves), launch and re-entry. S5 and S1 were read only in part, as stated, and the JAXA investigation documents cited by S1 were not read, so the Hitomi chain is as relayed by Wikipedia.
