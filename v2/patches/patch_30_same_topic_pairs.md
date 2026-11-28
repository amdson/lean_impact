# Patch 30: open result leaves paired with value leaves of the same topic

Written 28 November 2026 by the coordinating model.

**Form:** not a free-association patch. The single-topic notes of pass 4 hold open result leaves that already name the capability they would unlock, and value leaves in the same topic, with no link between them. I listed the open result leaves and all value leaves of five topics (hybrid systems, multi-robot systems, deployable structures, mechanism design, motion planning) and paired them from the leaf texts.

**What was read:** the leaf statements in the csv files (about 30 open results, 60 values), not the note sections. **No search was run.** Each result is "open" on the word of the worker who wrote the leaf from a source. Nothing is verified. Ratings are mine.

## Pairs, in my order

### S1. Warehouse and delivery fleets of a thousand or more robots whose plans stay valid and efficient when some robots are late, slow or blocked

- **Value leaf:** V-904. **Result leaf:** RP-1609: Stable throughput of a lifelong multi-robot system. For tasks arriving at rate lambda on a given warehouse graph with n robots, find the largest lambda for which the number of waiting tasks stays bounded, and a decentralised policy that is stable for every lambda below a fixed fraction of that maximum.
- **Target:** A decentralised dispatch and routing rule for a thousand-robot warehouse with the largest stable task rate proved, so plans need not be recomputed when robots are late. Kin of L-023.
- **My rating:** mid; a new rule with a capacity theorem, close to L-023

### S2. Robot teams under learned control that are provably safe and also reach their goals (no deadlock), with safety and goal-reaching guaranteed together

- **Value leaf:** V-896. **Result leaf:** RP-1625: No local decentralised collision avoidance rule is known that, for any number of agents in the plane, any start and goal positions, guarantees at once no collision, no deadlock and arrival in bounded time, with no communication beyond sensing neighbours' positions.
- **Target:** A local collision-avoidance rule with no collision, no deadlock and bounded arrival time together, for any number of robots. The ground-robot form of the air-traffic link the owner graded strong.
- **My rating:** mid-high; the open statement is exactly what the capability lacks

### S3. Folded structures at metre scale that deploy by one controlled motion and then carry real structural loads (a bridge, shelter or space boom), reconfigurable bet

- **Value leaf:** V-865. **Result leaf:** RP-1558: Deployability versus shape stability. Open: a single large origami (or kirigami) structure that is deployable by a simple motion and, once open, keeps its shape under external load without extra supports, with the stable states and load capacity proved from the crease pattern. Rigid and curved-crease origami lack shape stability
- **Target:** One large fold-out structure that opens by a simple motion and then holds its shape under load with no added supports. U1 in patch 29 is one route.
- **My rating:** mid; open and named by the source, route unclear

### S4. Controllers synthesised from a safety specification for plants with tens or hundreds of state variables, by composing small verified pieces

- **Value leaf:** V-888. **Result leaf:** RP-1577: Abstraction by Lyapunov sublevel sets with a number of abstract states independent of the state dimension. Open: construct a sound finite abstraction of a stochastic system whose states are the annuli between sublevel sets of a Lyapunov function, with the required strict-decrease condition relaxed to stochastic dynamics, giving 
- **Target:** A finite abstraction whose size does not grow with the number of state variables, so controllers with a probability-of-safety proof can be synthesised for plants with hundreds of states.
- **My rating:** mid; would remove the stated scaling wall, but it is a guarantee on control that already works

### S5. Robot swarms compiled automatically from a mission statement, working at low robot density in real places

- **Value leaf:** V-419. **Result leaf:** RP-1627: Heterogeneous teams designed by theory rather than by hand. Open: given a task and a library of robot types, an algorithm that outputs the team composition and roles with a guarantee on task completion under a stated failure model, instead of hand-designed teams.
- **Target:** Given a mission and a library of robot types, an algorithm that outputs team composition and roles with a completion guarantee under stated failures.
- **My rating:** low-mid; loosely posed

### S6. A method that either finds a safety certificate (barrier function) for a nonlinear stochastic system or proves no certificate of that form exists

- **Value leaf:** V-889. **Result leaf:** RP-1581: Existence of barrier certificates for stochastic hybrid systems. Open: necessary and sufficient conditions for a control barrier certificate to exist for a given stochastic hybrid system (the known conditions are sufficient only), and a method to construct them for nonlinear dynamics that are not polynomial.
- **Target:** Necessary and sufficient conditions for a barrier certificate to exist, giving a method that either finds one or proves none of that form exists.
- **My rating:** low; a guarantee, and incomplete methods already work in practice

## Considered and not paired

- The open decision problems (Skolem, piecewise-affine reachability, sum of square roots): no capability in the tree waits on them.
- RP-1560 (a certificate that a fold pattern cannot jam): already linked as L-011 and L-067.
- RP-1605 (a planner with a certified solve time on a cheap chip): no value leaf fits closely.

## What I noticed

- This form costs almost nothing and could be run over every topic that has both a result note and a value note. Its links are only as good as the leaf texts, and they lean toward guarantees, because that is what review papers list as open.
