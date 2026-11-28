# ENG.control.multi-robot-systems-and-swarms: Multi-robot systems and swarms (value pass)

## Before reading
This topic covers groups of robots that share a job: warehouse fleets, drone teams, farm and construction robots, and "swarms" of many simple machines following local rules with no central controller. The money is in logistics (warehouse fleets are already large business, but run from a central computer), agriculture, inspection, search and rescue, and construction. The welfare case is cheap, robust coverage of large areas by many small machines. Capabilities I expected to be stalled before reading: (1) swarms that do any useful job outside a lab, since to my knowledge there is still no commercial swarm; (2) a way to turn a task description into individual robot rules with a predicted group result; (3) controllers that move from one robot platform to another; (4) fleet planning for thousands of robots that does not break when a robot is late; (5) group localisation and mapping without satellite navigation that never double-counts shared information; (6) safety guarantees that hold up under lost messages and changing group membership; (7) swarms of micro- or nano-scale machines. Existing leaves already held (V-124, V-419, V-424, V-426 and the first-round notes) cover completion-time bounds, compiling a swarm from a mission, fleets of different machines, and emergent-property validation, so the leaves below aim at other gaps: moving between platforms, programming without fixing swarm size, safe learned control under real communication, actuator limits, and consistent shared estimation.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/2410.22478 (Garzon Ramos and Hauert, "Designing robot swarms: a puzzle, a problem, and a mess") | read in full: yes (whole short paper, introduction to conclusion) | authors say real-world large swarms are a "mess": open, unpredictable environments, interaction with people and other machines, regulation and trust, cost; automatic design methods still treat the swarm as a closed system | new leaves: 1
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12202227/fullTextXML (Kegeleirs and Birattari 2025, Frontiers in Robotics and AI, "Towards applied swarm robotics") | read in full: sections 1, 2.1, 2.2 and the start of 2.3 (about two thirds of the article); the rest of 2.3, the discussion and the conclusion not read | new leaves: 4. Authors: no commercial or industrial swarm has been reported; blame lack of affordable, capable, robust robots (hardware cost and scale), a "deployment gap" (a design that works on one platform can fail on another), formal verification that does not scale (state explosion), and rigid ideas of what a swarm must be. Mixed: platform cost is economics, the deployment gap and verification are design questions
- S3 | https://hal.science/hal-03362864/document (Dorigo, Theraulaz, Trianni 2020, Science Robotics, "Reflections on the future of swarm robotics") | read in full: introduction, history, lessons learned, open problems, new directions up to heterogeneity and the start of human-swarm interaction (about two thirds); application section only skimmed | new leaves: 3. Authors: the "micro-macro problem" (design group behaviour while programming only the individual) is the hardest part; design methods show limits as task complexity grows; need performance bounds that meet market verification standards, swarm size set at configuration time not design time; properties such as fault tolerance are not automatic and need design
- S4 | https://arxiv.org/pdf/2311.13714 (Garg, So, Dawson, Fan et al., "Learning Safe Control for Multi-Robot Systems: Methods, Verification, and Open Challenges") | read in full: abstract, section 6 introduction and 6.2, 6.5, section 7 (open problems) and conclusion; sections 2 to 5 not read | new leaves: 3. Authors: no existing method is at once provably safe, scalable, tractable and widely applicable; guarantees from learned certificates and safe multi-agent reinforcement learning "do not hold in practice due to unrealizable assumptions"; neural network checking intractable above a few hundred neurons; the quadratic programme behind control barrier functions can become infeasible once actuator limits are included; safe methods are "unpopular" because they are complicated. Design questions throughout
- Searches used: 2 (swarm deployment review; arXiv multi-robot survey list). Pages read in full counted at the level stated above: four.

## Value leaves
### V: A controller or swarm behaviour developed on one robot platform runs on a different, more capable platform with a performance level predicted in advance
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: swarm researchers and any firm that wants to move from cheap research robots to field robots; makers of robot fleets that replace hardware over time
- state: stalled
- worth: speculative: it is the step between the 2014 thousand-robot laboratory demonstrations and any product; one sentence of S2 says "none has resolved these trade-offs well enough to gain widespread adoption"
- model: designed
- obstacles: S2 reports a "deployment gap": a method that succeeds on one physical platform can fail on another, even when it is robust to the simulator-to-real gap. Authors blame the design methods and the toy robots (Kilobot, E-puck) used for development, partly cost. Design question mostly, hardware cost partly
- practice: test on the target robots, use a "pseudo-reality" (a second, different simulator to test transfer), or use a small robot as a proxy; S2 says these reduce but do not guarantee transfer
- math: a robustness notion over a family of robot models (sensor noise, actuation, speed, communication) with a transfer theorem: performance on the family implies a bound on any member
- mark: in source
- source: S2

### V: Swarm programs written once without fixing the number of robots, with the group size chosen at deployment time and the performance for that size computed beforehand
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: anyone who would deploy a swarm for coverage, transport or monitoring and does not know the robot count until the job is bought
- state: stalled
- worth: speculative: removes a re-design for each customer and job size; S3 asks for it explicitly
- model: designed
- obstacles: S3 says design methods "rapidly show their limits as problem complexity increases" and that scaling in swarm size should be a configuration choice; S2 cites results that scalability, though assumed, has practical limits even in systems built for it. Design question: scalability is assumed, not designed or proved
- practice: simulate several sizes and run small experiments; scalability is shown by trying a few sizes, not guaranteed
- math: a size-parametrised model (mean-field or Markov models in the limit of many robots) with an explicit finite-size error bound, so that the behaviour for n robots is computed rather than simulated
- mark: in source
- source: S3, S2

### V: Checking that a decentralised swarm program is correct (never deadlocks, always finishes, tolerates robot loss) at the size of a real swarm
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: swarm builders who must show a regulator or customer something other than a demo; operators of drone teams
- state: stalled
- worth: speculative: S3 says the lack of performance bounds that meet "market verification and validation standards" is a main barrier; S2 says regulators hold UAV swarms to waivers because swarm behaviour is uncertain
- model: designed
- obstacles: S2: temporal-logic model checking suffers state explosion; probabilistic and statistical model checking scale better but lack a consistent system model; newer methods need expert knowledge, cover only software, or bring scalability problems back; researchers "fall back on qualitative demonstrations". Design and mathematics question
- practice: show stable performance over a few swarm sizes and fault patterns in simulation and small experiments
- math: compositional or symmetry-reduced verification for large numbers of identical agents: a proof for any size from a check on a small cut-off size, or a probabilistic guarantee with a stated error
- mark: in source
- source: S2, S3

### V: Robot teams under learned control that are provably safe and also reach their goals (no deadlock), with safety and goal-reaching guaranteed together
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: warehouse and drone fleets, autonomous mining and port vehicles, any many-robot site where learned control currently needs a human fallback
- state: works at toy scale
- worth: speculative: the fleet logistics market is large, but the leaf rests on the claim in S4 that no method has all of safe, scalable, tractable and widely applicable
- model: designed (the safety filter is designed; the learned part is fitted)
- obstacles: S4 section 7.1: safety (no collisions) and liveness (goals reached) trade off; getting both with high performance is open especially with partial observation and distributed algorithms. Learned certificates and safe reinforcement learning "do not hold in practice due to unrealizable assumptions". Design and mathematics question
- practice: add a safety filter that is conservative, which often produces robots that stop and block each other (deadlock); test in simulation
- math: a joint certificate that proves collision-free and eventual goal reaching, for example a barrier function plus a ranking function whose combined feasibility is proved for any number of agents
- mark: in source
- source: S4

### V: A safety filter for many robots with real motor limits that never becomes infeasible, so the safe action always exists
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: drone, mobile robot and vehicle makers whose safety filter (a quadratic programme enforcing a control barrier function) is the last line of defence
- state: works at toy scale
- worth: speculative: such filters are the standard way to add collision avoidance to unverified controllers; failure of the filter means the robot has no safe command
- model: designed
- obstacles: S4 section 7.3: with torque and acceleration limits "the quadratic programme may become infeasible"; guaranteeing feasibility is open (the authors cite several attempts). Pure mathematics and design: it is a question of constructing a barrier function that is compatible with the input limits for the whole group
- practice: tune gains and slack variables, which weakens the guarantee at exactly the moment it is needed
- math: a construction of barrier functions that are valid under input constraints for multi-agent dynamics, or a certificate of feasibility of the quadratic programme over the whole safe set
- mark: in source
- source: S4

### V: Safe multi-robot control that is checked under lost messages, delays and robots joining or leaving, rather than assuming perfect communication
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: drone teams, platooning trucks, robot fleets on poor radio links, factory and mine sites
- state: stalled
- worth: speculative: in S4 this is named as a gap that blocks transfer of guarantees to practice
- model: designed
- obstacles: S4 6.2.2, 6.2.3, 6.5 and 7.3: group membership and connections change at run time, and delay can in the worst case stop consensus or destabilise the group; methods "either ignore communication effects or rely on domain-specific information". Design and mathematics question
- practice: test with simulated packet loss; add margins
- math: certificates stated over a family of communication graphs with delay bounds, with a compositional check whose cost does not grow with the number of possible topologies
- mark: in source
- source: S4

### V: A group of robots that builds a shared map and positions without satellite navigation and never claims more certainty than it has (no double counting of shared information)
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: search and rescue in buildings and mines, underground and underwater inspection, planetary exploration
- state: works at toy scale
- worth: speculative: S2 says swarm localisation without GPS "remains a significant challenge" and that swarm mapping works only under "constrained, highly structured conditions"
- model: designed
- obstacles: S2 2.1.3: only recently have swarm mapping methods shown results, and only in structured conditions; reliable localisation without global positioning remains difficult; also weak sensors on cheap robots. My own addition (from memory, not in S2): when robots swap estimates through several hops, the same measurement can arrive twice by different routes and the group becomes over-confident; fixes exist (conservative fusion methods) but are loose. Design question for the fusion rule; hardware for the sensors
- practice: use fixed beacons or a central computer, which defeats the swarm; or accept loose bounds
- math: an information-fusion rule for a changing communication graph with a consistency guarantee (the stated uncertainty is never smaller than the true error) that is tight, not just safe
- mark: own (the double-counting point); in source for the localisation difficulty
- source: S2

### V: Programming swarms whose individual machines cannot be controlled precisely (active particles, living cells, millimetre robots) so that the group still reaches a stated shape or task
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: targeted drug delivery, micro-assembly, environmental clean-up inside confined spaces
- state: works at toy scale
- worth: speculative: S3 projects drug delivery inside a rat body for 2030 to 2050 in its timeline
- model: designed (the model is a stochastic model of individuals; the machines are physically fitted to it)
- obstacles: S3: conventional perception and action cannot be fitted at that size, and different physics applies, so "steering self-organisation can be more rewarding than direct control". Largely physics and fabrication, but the design of group rules that tolerate an unknown spread of individual behaviour is a design question
- practice: field-driven control of whole populations (magnetic or light) with no individual control; works for simple shapes
- math: guarantees for global fields acting on a population with a distribution of individual properties (controllability of ensembles)
- mark: in source
- source: S3

### V: Swarms that finish tasks made of several dependent sub-tasks with deadlines, not just aggregation or foraging, with a computed performance bound
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: construction, assembly, farm and disaster-response customers; every real job has sequence and timing rules
- state: stalled
- worth: speculative: S3 and S2 both say the tasks shown in the field are too simple to matter
- model: designed
- obstacles: S3: "a straight divide-and-conquer approach is not sufficient", methods are needed that handle interrelations between sub-tasks; S2: aggregation is easy and unimportant, foraging is shown without carrying real objects. Design question, with hardware (carrying real objects) as a partial block
- practice: a human cuts the job into steps and assigns robots by hand; or a central planner is used
- math: a decentralised task-allocation rule for dependency graphs with time windows and a proved competitive ratio against the best central plan
- mark: in source
- source: S3, S2

### V: Controllers for sparse swarms (few robots over a large area, little contact between neighbours) with a proved coverage or connection result
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: ocean clean-up, forest monitoring, planetary exploration, agriculture
- state: stalled
- worth: speculative: S2 notes that real applications are sparse while almost all experiments are dense, and sparse swarms need different strategies
- model: designed
- obstacles: S2 2.1.1: lab swarms are dense; sparse use "calls for different control strategies"; overlaps with the held leaf on swarms at low density (V-419) and is recorded as a narrower version. Design question, plus cost of testing at large scale
- practice: run many robots in one room; sparse behaviour is tested only in simulation
- math: coverage and rendezvous bounds for random-walk and flocking rules when the contact graph is almost always disconnected (percolation-type results)
- mark: in source
- source: S2

### V: A person can give commands to a swarm and read what it is doing, and the swarm's reply to a command is predicted and shown before it is issued
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: firefighters, farmers, inspection teams, regulators who must be able to supervise
- state: stalled
- worth: speculative: S2 says regulators hesitate because of "a lack of transparency and explainability" in swarm decisions; S1 asks for tools to "monitor, explain and verify"
- model: designed
- obstacles: S3: it is hard to "read" a swarm; direct control is complicated; an interface needs a model of collective behaviour that predicts the outcome of an order. Design question; also human factors
- practice: remote control of a few robots at a time, or one operator per small group
- math: a reduced model of group state that is exact enough to predict the effect of a command, with an error bound
- mark: in source
- source: S3, S2, S1

### V: Warehouse and delivery fleets of a thousand or more robots whose plans stay valid and efficient when some robots are late, slow or blocked
- topic: ENG.control.multi-robot-systems-and-swarms
- wants: warehouse, port and parcel operators, who today run central planners that replan or stop
- state: works at cost
- worth: speculative: fleet capacity is limited by planning and congestion at high robot density; no figure taken from a source
- model: designed
- obstacles: not discussed in S1 to S4; from memory: path plans assume exact timing, so delay forces replanning of everything; research on delay-tolerant plans exists but at modest size. Design question
- practice: central replanning, traffic rules, extra aisle space
- math: plan execution policies for multi-robot path problems that provably keep deadlock freedom and near-optimal throughput under bounded random delays, computable at the scale of thousands of robots
- mark: own
- source: prior

## Impressions
The strongest message across all four pages is that the field itself says swarms are stuck on design, not on physics of the group: no commercial swarm exists, and the missing parts are a method to design group behaviour with performance bounds, a way to carry a design across platforms, and verification that scales. Two things I believed that the pages changed. I thought the "swarm" label stood for something already commercial in drone shows; S2 and S3 say no real swarm application exists, and that industry often uses the word without swarm algorithms (this last claim was in a search summary only). I also expected formal verification of swarms to be the obvious gap; S2 shows the older methods exist but each fails on scale or use. Where mathematics looks decisive: size-parametrised models with error bounds, feasibility of barrier-function filters under actuator limits, consistent shared estimation, and transfer theorems across robot models. Where it would not help: affordable capable hardware, regulation of drone swarms, public trust.

## Not covered
Nano-scale physics, swarm cryptographic security (excluded), human-robot teaming outside swarms, drone traffic management (held elsewhere), sections 2 to 5 of S4 (learning methods), the end of S2 section 2.3 and the application section of S3. Only two web searches were used for this unit.
