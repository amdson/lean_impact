# Patch 3 (trial of a wide patch): fourteen leaves from fourteen subfields

Written 28 November 2026 by the coordinating model, as a trial of the owner's suggestion: load a dozen or so nodes at once and propose links across all of them, instead of pairing two notes.

**What was loaded:** seven value leaves and seven result leaves, full csv rows (description, state, obstacles, practice, the `math` and detail lines), no note files. They were drawn at random (fixed seed) from leaves that have no link yet, one per subfield, values restricted to designed-model leaves that are stalled, abandoned or toy scale.

- Values: V-232 clay printing without collapse; V-300 nuclear plant that follows wind and solar; V-190 nanoimprint for logic chips; V-086 navigation with a proved error bound when satellite signal is lost; V-181 waveguide displays for glasses; V-211 autonomous laboratory that makes any predicted solid; V-355 quantum network stack for repeaters from different makers.
- Results: RP-106 exact linear control and filtering; RP-188 codes for DNA storage; RP-171 polygon triangulation and the hardness of guard placement; RP-011 session types (a global protocol split into local rules, with no deadlock); RP-074 reversible computation and the pebble game; RP-304 the counting rule for rigidity of bar frameworks; RP-231 fold patterns with a single motion.

**Method:** considered all 49 value-result pairs and any grouping of three or more, wrote what came to mind, one search each for four ideas, summaries only. Nothing is verified. Worth statements are guesses.

## Candidates, in my order

### W1. Building a structure with no scaffolding, in an order where every intermediate stage stands, and the fewest reusable props when that is impossible (L-081)

- **Nodes used:** V-232 (its `math` line: "ordering rules that keep the unfinished part stable"), RP-304 (rigidity count), RP-074 (pebble game).
- **Where it came from:** the rigidity count has a known companion: every minimally rigid planar framework can be built bar by bar through two kinds of step, with every intermediate rigid (Henneberg, 1911). That is a build order. The pebble game added the second half: a temporary prop is a pebble that must be placed, used and removed, and the pebble game is the theory of how few pebbles a dependency order needs.
- **Capability:** robots build trusses, vaults and printed shells with no falsework, or with a proved minimum number of reusable props.
- **Model:** designed (geometry, joint types, the order of placement). Gravity loading on a known structure is exact statics.
- **Failure:** inside the model. A good final structure can have no stable build order.
- **Target:** (a) for three-dimensional frameworks under gravity, decide whether an order exists in which every stage is stable, and produce it; (b) when none exists, the fewest temporary supports, as a pebbling number of the structure, with a schedule that meets it.
- **Search result:** part (a) is partly done. A Princeton group designs triangulated space frames that are stable through every stage of two-robot assembly, using exactly the Henneberg steps; MIT work plans sequence and robot motion jointly with stiffness as a constraint; a Kyoto paper learns stable orders. All are design methods or planners for particular families. I found nothing on part (b), the minimum number of reusable supports.
- **Worth:** moderate. Falsework is a large share of the cost of vaults and bridges (from memory, unchecked).
- **Honest weak point:** half already published.

### W2. A certified error bound for vehicles that navigate by ranging to each other (L-082)

- **Nodes used:** V-086, RP-304, RP-106.
- **Where it came from:** a set of vehicles that measure distances to each other can be located uniquely exactly when the graph of measurements is rigid in a strong sense. So "can the fleet still navigate, and detect a faulty ranger" is a graph property that can be checked, not an estimate.
- **Capability:** aircraft or drones keep a certified position bound through a satellite-navigation outage by ranging to each other and to a few known points.
- **Target:** a formula for the largest undetected position error ("protection level") of a ranging network, in terms of ranging noise and a computable rigidity margin of the graph, with a rule for which links to add to reach a required level.
- **Search result:** more is done than I expected. Stanford work (2024, 2025) proves a satellite constellation can detect a faulty member exactly when its link graph stays rigid after removing any two vertices; another group gives a distributed monitor for robot swarms with no fixed anchors. The search found no protection-level formula.
- **Worth:** moderate. The gap left is a quantitative bound on top of a known structural theorem, which is closer to undone work than to a missing idea.

### W3. The efficiency and uniformity that a glasses waveguide can reach, as a proved frontier (L-083)

- **Nodes used:** V-181 alone; RP-171 only suggested the question "where is the boundary of exact design".
- **Capability:** designers of display glasses know the best achievable brightness and evenness for a given field of view and stop optimising when they reach it, or learn that a different architecture is required.
- **Target:** in the ray model of a waveguide that copies the image many times across the eye box, the exact trade-off between light efficiency and uniformity over all viewing angles and colours, with grating strength maps on the frontier.
- **Search result:** a geometric cap on efficiency for a given field of view is published (a 28 percent coupler against a 29 percent cap). A 2025 paper explores the efficiency against uniformity trade-off numerically. No bound including uniformity turned up.
- **Worth:** small to moderate. Optimisation already gets close on the half that has a bound.

### W4. Repeater protocols written once as a global script and split into per-device programs that cannot deadlock or hold a quantum bit too long (L-084)

- **Nodes used:** V-355, RP-011.
- **Where it came from:** session types forbid copying or dropping a resource, which is exactly the rule quantum bits obey.
- **Target:** a type discipline for repeater networks, with memory lifetime as a timing constraint, such that devices conforming to their local type jointly deliver entanglement with no deadlock.
- **Search result:** "Towards quantum multiparty session types" (2024) does the first step for teleportation and key distribution; repeaters and timing are not covered.
- **Worth:** small. The leaf's own obstacle is absence of agreed standards between makers, which is coordination, not design.

## Considered and not written up

- **Nuclear load following (V-300) with exact linear control (RP-106):** xenon oscillation control by this method dates from the 1970s, and French plants load-follow; the leaf's obstacles are not from a source.
- **Navigation integrity (V-086) with the Kalman filter (RP-106):** bounding filter error under non-Gaussian faults is an active, partly solved line (from memory).
- **Nanoimprint (V-190):** no result in the set bears on particles or overlay. Bit-patterned media with deletion codes (RP-188) is an existing application.
- **Autonomous laboratory (V-211):** nothing in this set; the nearest idea is patch 2's seeded assembly.
- **Guard placement (RP-171) with beacons for navigation; fold patterns (RP-231) with any value here:** nothing beyond the obvious.
- The other pairs, roughly 40 of 49, brought nothing to mind.

## What the trial shows

- **It works mechanically, and it is cheap:** 14 leaves are about 8,000 characters against 40,000 for two notes.
- **Yield was lower than the two-note patches:** four candidates, and the searches found substantial prior work on three. Random leaves from fourteen subfields mostly have nothing to say to each other.
- **What it did that a two-note patch cannot:** W1 and W2 each needed three nodes from three subfields. The rigidity leaf fired twice, on unrelated values. A result of a clean type pays off against many values at once.
- **What it lost:** the csv row keeps the obstacle but drops the source's account of how the thing fails, which is what triggered the best ideas in patches 1 and 2. Two of the seven values had obstacles marked as not from a source, and both gave nothing.
- **Suggested next form:** do not draw at random. Take one or two results of a clean type (rigidity counts, thresholds, local-rule-gives-global-property) and about ten values chosen from different fields, and pull the note section for any value that looks live. That keeps the width and restores the detail.

## Sources for the searches

- https://par.nsf.gov/servlets/purl/10384327 , https://arxiv.org/abs/2105.11438v1 , https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/283358/1/j.iass.2022.016.pdf (scaffold-free assembly)
- https://arxiv.org/html/2406.09759v2 , https://arxiv.org/pdf/2505.03820v3 , https://arxiv.org/html/2408.11155v1 , https://arxiv.org/pdf/1502.01699 (rigidity and fault detection in ranging networks)
- https://lcd.creol.ucf.edu/Publications/2025/oe-33-16-34568-2025.pdf , https://par.nsf.gov/biblio/10309690-compact-stereo-waveguide-display-based-unidirectional-polarization-multiplexed-metagrating-coupler (waveguide limits)
- https://arxiv.org/pdf/2409.11133 (quantum session types)
