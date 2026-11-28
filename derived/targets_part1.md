# Derived targets: first four areas

Written 26 November 2026 by the coordinating model. These are targets that no source in our leads asks for in these words. Each came to mind when taking a known problem as context and thinking one or two steps on. They are kept apart from `stage1/categories.csv`, which holds only what sources state.

**How to read the status line.** "Searched" means one web search, read from its result summary. "Not searched" means the entry rests on my own knowledge, which ends in mid-2026 and is biased towards well-known work. Nothing here is verified, and for every entry the demand is argued by me, not stated by a user.

Four problem areas are covered: electricity grid operation, chip design tools, storage and databases, and quantum simulation (written up from the earlier discussion).

---

## A. Electricity grid operation

Context: each day a grid operator solves a very large optimisation with yes/no decisions to choose which plants run, under a time limit, stopping within a fraction of a percent of the best answer. Prices and payments are computed from that answer. The physics is simplified, and thousands of possible equipment failures are checked.

### A1. One theorem for both solve time and prices
- **Starting point:** rows R2-OPS-054 and R2-OPS-055 ask for the tightest mathematical description of a battery or a multi-turbine gas plant, to speed up the solve.
- **The step:** the same description is exactly what is needed to compute "convex hull prices", the pricing rule that minimises side payments to generators and does not depend on which near-best schedule the solver happened to find. So a tightness theorem for a unit type pays twice.
- **Target:** for each unit type with limits on how fast output can change, a tight description of polynomial size, or a proof that none exists together with the best approximation and its price error.
- **Would unblock:** exact prices for realistic units. Operators today use approximations whose errors are described as sometimes large.
- **Status:** searched. Exact prices are known without ramp limits; with ramp limits the known description is exponential in size, and with daily energy limits worse. No 2024 to 2026 result on ramps or storage was found.

### A2. How far ahead a battery schedule must look
- **Starting point:** real-time markets schedule batteries over a short look-ahead window chosen by convention (24 or 48 hours).
- **The step:** for many storage problems the best action now stops depending on the far future beyond some horizon. A bound on that horizon would turn a convention into a theorem.
- **Target:** a horizon length, as a function of battery duration, efficiency and a bound on price variation, beyond which the first decision is within a stated margin of optimal.
- **Would unblock:** shorter optimisation windows with a guarantee, and a principled way to value storage in real-time markets.
- **Status:** searched. Already posed: two groups (2024 and 2025) give checkable conditions for a given horizon, and one a bound under a contraction assumption. No general bound was found. So this is open but not new.

### A3. A proved error bound for the simplified network model
- **Starting point:** schedules are computed on a linear model of the network and then checked against the true alternating-current physics. One operator is recorded as carrying an 8% tolerance partly for modelling error.
- **The step:** the tolerance is a guess at a quantity that could be bounded.
- **Target:** for a stated class of networks and operating ranges, a proved bound on the line-flow error of the linear model, or a corrected linear model with a smaller proved bound.
- **Would unblock:** margins set by theorem, which means lines run closer to their limits.
- **Status:** searched. Partly covered: a 2016 method computes rigorous worst-case error bounds for a given network by optimisation, and a 2025 paper gives probabilistic bounds. No closed-form bound for a network class, and no corrected model with a proved smaller error, was found.

### A4. Failure cases that provably cover the others
- **Starting point:** R2-OPS-051 asks for a screen that never drops a failure case that matters.
- **The step:** a screen is run per schedule. A stronger object is computed once per network: a small set of failure cases proved to imply all the others for every schedule in an operating region.
- **Target:** an algorithm that returns such a covering set with a proof, and a bound on its size for realistic network structure.
- **Would unblock:** the security check shrinks permanently for a given network, not just per run.
- **Status:** searched. Partly covered: a method exists that is said to guarantee finding the full covering set, but sources note the set changes with operating conditions. A set proved valid for a whole operating region was not found.

### A5. Exact merging of identical generators
- **Starting point:** fleets contain many identical units, and the optimisation wastes time exploring schedules that differ only in which twin runs.
- **The step:** if identical units could be merged into one variable and split again afterwards without loss, the symmetry disappears.
- **Target:** a merged formulation for identical units with ramp limits and minimum run times, with a proof that a valid split always exists, or a characterisation of when it does not.
- **Would unblock:** faster solves on fleets of identical units, including battery and gas-engine farms.
- **Status:** searched. Open, with a record of attempts: exact merging is proved without ramp limits (2018); a 2026 paper gives a counterexample to two merged formulations with ramp limits and says exact, efficient merging 'remains a challenge'.

### A6. A stability condition for solar inverters that is not conservative
- **Starting point:** R3-ETO-017 and R3-ETO-018 ask for stability conditions for the standard voltage rule in rooftop solar inverters. Known conditions are sufficient only.
- **The step:** a condition that is both necessary and sufficient gives the true limit, and the true limit is what sets how much solar a street can host.
- **Target:** an exact stability condition for the standard rule on branching networks, and from it the maximum hosting capacity.
- **Would unblock:** more rooftop solar connected without network upgrades.
- **Status:** searched. Only sufficient conditions were found for this rule. Exact conditions exist for other control schemes. No link to hosting capacity was found.

---

## B. Chip design tools

Context: a design goes through logic synthesis, placement, wiring, timing repair and verification, each step a heuristic. Optimisations that change when values are stored are held back because checking them afterwards is too hard.

### B1. Optimisations that hand over their own proof
- **Starting point:** R3-HW-022 says checking equivalence after such optimisations does not scale, and that this blocks a 2% area and 1.9% power gain.
- **The step:** checking after the fact means rediscovering what the optimiser already knew. If each transformation emitted a certificate, checking would be cheap and need no search.
- **Target:** a certificate format, and for each transformation class (moving storage elements, merging them, re-encoding state) a proof that a certificate of polynomial size always exists and can be emitted during the transformation.
- **Would unblock:** adoption of these optimisations in production flows.
- **Status:** searched. Certificates of this kind exist for model checkers, and a 2026 paper certifies one transformation. One source notes that some transformations destroy the simple certificate. No full proof-producing flow was found. Open and active.

### B2. Multipliers that come with their correctness proof
- **Starting point:** R2-CHP-030 asks for a complete verification method for multiplier circuits. Current algebraic methods blow up on optimised designs.
- **The step:** the generator knows the structure the verifier is trying to recover.
- **Target:** a multiplier generator that emits, with each circuit, an algebraic certificate whose size is proved polynomial for every architecture it can produce.
- **Would unblock:** aggressive arithmetic optimisation without verification risk.
- **Status:** searched. Partly covered: verifiers produce certificates of quadratic length for simple multipliers. No generator that emits a certificate of guaranteed size for optimised designs was found.

### B3. A theorem for how much overlap mask tiles need
- **Starting point:** R2-CHP-001 asks for consistent results when a chip's mask pattern is computed in millions of parallel tiles.
- **The step:** inconsistency arises because each tile's answer depends on its surroundings. If that influence provably decays with distance, the overlap needed for any target consistency follows.
- **Target:** a bound on how far a change in the pattern can affect the optimised mask, as a function of the optical model and the number of optimisation steps, giving the minimum overlap for a stated tolerance.
- **Would unblock:** overlaps sized by theorem. One patent says they are "frequently larger than would seem necessary", and overlap is recomputed work in a step that takes over 100 hours per chip.
- **Status:** searched. Only empirical rules and patents were found, and no theorem.

### B4. Proofs that a region cannot be wired
- **Starting point:** R3-HW-001 and R3-HW-039 concern wiring and placement tools that run for hours before failing.
- **The step:** for some classes of graph, simple counting conditions are known to be both necessary and sufficient for wiring to exist.
- **Target:** a class of wiring regions on chips for which a counting condition is exact, and for the rest a short checkable certificate of impossibility.
- **Would unblock:** early exit with a reason, in place of hours of failed search.
- **Status:** searched. Nothing on exact counting conditions for chip wiring regions. Logic solvers can prove a region unwirable, without a size guarantee.

### B5. A precise definition of low-precision accumulation
- **Starting point:** R2-CHP-024 and R2-CHP-025 concern arithmetic units for the low-precision number formats used in machine learning hardware.
- **The step:** this is a case where the target itself is undefined. Vendors implement the accumulation differently, so results differ between chips.
- **Target:** a formal definition of the operation with a proved error bound, and a reference implementation proved to meet it.
- **Would unblock:** identical results across hardware, which the rows on reproducible numerical kernels also ask for.
- **Status:** searched. Confirmed as a real gap: vendors choose different accumulator precisions, one study reports accuracy loss when following the published format specification, and simulators do not yet match hardware. A 2026 revision of the specification exists and was not read.

### B6. Best adders under a realistic cost model
- **Starting point:** R3-HW-051 asks for provably smallest adder networks, counting gates and levels.
- **The step:** real cost depends on how many gates each output drives and on wire length, and under that model even the shape of the trade-off is unknown.
- **Target:** lower bounds and matching constructions under a cost model with a limit on how many gates an output may drive.
- **Would unblock:** adder generators with a proved distance from the best possible.
- **Status:** searched. Partly covered: a December 2025 preprint gives the minimum depth under a limit on gates driven. A joint bound on depth, size and that limit was not found.

---

## C. Storage and databases

Context: query planners guess at data sizes, caches and storage engines run on tuned heuristics, and storage codes are limited by known lower bounds.

### C1. Storage codes that go around the alphabet-size wall
- **Starting point:** R2-DAT-023 asks for wide codes that survive every failure pattern that can be survived, over one-byte symbols. Lower bounds on alphabet size may make this impossible.
- **The step:** if the wall is real, ask how close one can get. Losing a tiny fraction of survivable patterns may cost almost nothing in reliability.
- **Target:** for the stripe widths in use, the largest fraction of survivable failure patterns that a one-byte code can recover, with a construction that reaches it and the resulting reliability figure.
- **Would unblock:** a deployable code with a proved, quantified gap to the ideal, in place of waiting for a construction that may not exist.
- **Status:** searched. A relaxed code family was defined in 2015 and small-alphabet constructions exist for special cases. No result quantifying the recoverable fraction was found.

### C2. A theory of why simple caches win
- **Starting point:** R2-DAT-029, R2-DAT-051 and R2-DAT-052. Recent cache designs built from plain queues beat the long-standard design on thousands of recorded workloads, and worst-case theory says all such designs are equal.
- **The step:** the missing object is a model of real workloads under which the simple designs are provably near the best.
- **Target:** a workload model that fits the recorded traces, a proof that queue-based designs are near-optimal under it, and the best design under it.
- **Would unblock:** design by theorem in place of trace benchmarking, and a principled answer to when the simple design fails.
- **Status:** searched. The published justification is empirical, and no analysis was found. The search targeted systems papers, so theory venues need a second look.

### C3. A storage engine with a proved bound on write pauses
- **Starting point:** R2-DAT-011 asks for predictable background reorganisation in the storage engine behind most modern databases. Its known cost bounds are averages, and in practice writes stall.
- **The step:** averaging hides the pauses. The object wanted is a worst-case bound per write.
- **Target:** a reorganisation policy with a proved worst-case bound on write delay at a stated write rate, with the cost in read speed and space made explicit, or a proof of the trade-off that prevents it.
- **Would unblock:** latency guarantees for databases, which today are met by over-provisioning.
- **Status:** searched. Papers describe stalls as partly unavoidable and offer heuristics. One 2026 talk bounds the work needed to unblock writes. No worst-case theorem was found.

### C4. Which query features can be kept up to date cheaply
- **Starting point:** R3-SYS-025 asks for an analysis that decides whether a query can be updated incrementally or must be recomputed.
- **The step:** for one class of queries theory gives an exact dividing line. Engines need the same line for the features real queries use.
- **Target:** a classification, for queries with aggregates, ordered windows and outer joins, of which can be maintained in small time per change and which cannot under standard hardness assumptions.
- **Would unblock:** a sound basis for the "incremental or recompute" decision that cloud data platforms now make by heuristics.
- **Status:** searched. The dividing line is known for the basic class and for unions; nothing was found for aggregates, windows or outer joins.

### C5. Query plans that are safe for every database consistent with the statistics
- **Starting point:** R2-DAT-002, R2-DAT-006 and R2-DAT-008 concern planners that pick badly when size estimates are wrong.
- **The step:** in place of estimating sizes, bound them from simple statistics and choose the plan that is best in the worst case.
- **Target:** a planner with a proved bound on its plan's cost relative to the best plan for any database matching the statistics, and the smallest set of statistics that makes a constant bound possible.
- **Would unblock:** no more catastrophic plans, the main reason users hand-tune queries.
- **Status:** searched. Partly covered: one line of work gives a proved worst-case bound that depends only on the query, by running several plans; another gives guaranteed size bounds. A guarantee on the single chosen plan under those bounds was not found.

### C6. Similarity search with a guarantee under a checkable data condition
- **Starting point:** R3-FMR-063 and R3-FMR-055. The graph indexes used for similarity search have no explanation for why they work.
- **The step:** a guarantee cannot hold for all data, so find the condition on the data under which it does, and make the condition checkable.
- **Target:** a condition that can be tested on a dataset, under which a graph index of stated size answers every query to a stated accuracy, with an index builder that meets it.
- **Would unblock:** similarity search usable where a missed result matters.
- **Status:** searched. Already posed and active (2023 to 2025): guarantees exist for graphs with a stated property, but the graphs built by the tools in use do not provably have it. That gap is the open part.

---

## D. Quantum simulation

Context: the general problem is proved intractable, so every target is a restricted class. These come from the discussion with the user and the four lead files in `leads/run4/`.

### D1. A learnable family of functionals in which every member satisfies the exact constraints
- **Starting point:** PHY-018, kept at the user's request. Learned functionals are encouraged towards known exact properties by their training, not held to them.
- **Target:** a parametrised family, such as a network architecture, with a proof that every member satisfies a stated list of exact constraints.
- **Would unblock:** learning that cannot leave the physically valid region, which addresses the finding that fitted functionals improve energies while degrading densities.
- **Status:** searched. Partly done: a 2021 architecture enforces some exact constraints by construction, and a 2022 study says the constraints outside that subset are 'more challenging to enforce'. The remaining constraints are the open part.

### D2. A proof that the sparsity behind fast coupled cluster exists
- **Starting point:** lead L-QMS01-004. Reduced-cost versions of the most trusted method rely on dropping small terms, and one source says there is "no mathematical result" that the needed sparsity exists.
- **Target:** a decay theorem for the method's amplitudes in systems with an energy gap, and from it a truncation rule with a proved error.
- **Would unblock:** certified accuracy for calculations on proteins and materials that today rely on convergence tests.
- **Status:** searched. Nothing found for this method. Decay theorems exist for ground-state correlations in systems with a gap, which is the nearest precedent. The search did not reach the chemistry literature.

### D3. A bound on memory for a system in a bath
- **Starting point:** the user's question about the environment. Leads L-QMS04-001 to 003: solvers that exploit finite bath memory have no error bound.
- **Target:** for a system coupled to a bath with a stated spectrum and temperature, a proved bound on the memory time and on the size of the compressed representation, giving cost linear in simulated time with a known constant.
- **Would unblock:** a guarantee, before running, that a simulation of a molecule in solvent is affordable and accurate.
- **Status:** searched. Largely done for the standard model: a 2023 paper proves the compressed representation grows polynomially with time (fourth power) for a two-level system in a bath of oscillators. Other baths, and whether the growth can be made linear, are open.

### D4. What no quantum-classical method can do
- **Starting point:** surface hopping has no agreed definition of correct (leads L-QMS04-007 and 018).
- **The step:** when the target is undefined, an impossibility result can define it: show which desirable properties cannot all hold at once.
- **Target:** a theorem that no method using independent classical paths can satisfy a stated list of properties together, such as correct thermal equilibrium and correct loss of coherence, and the largest subset that can be satisfied.
- **Would unblock:** an end to decades of ad hoc corrections, by saying what is achievable.
- **Status:** searched. No theorem of this kind was found. The tension is documented: one analysis says that once decoherence is added the paths 'can no longer rigorously be independent', and a 2025 paper reports correct rates with wrong thermal populations.

### D5. Classes where the sign problem can be reduced, with a guarantee
- **Starting point:** leads in `leads/run4/QMS-02.md`. Removing the sign problem is intractable in general, and numerical attempts gain a factor of 2 to 5.
- **Target:** a named class of models and a polynomial-time change of basis with a proved bound on the remaining sign problem.
- **Would unblock:** exact simulation for that class of materials.
- **Status:** searched. Partly covered: whether the sign problem can be removed by local basis changes is decidable in polynomial time for one two-body class and intractable in general. Reduction with a guarantee, as opposed to removal, was not found.

### D6. The temperature at which simulation becomes easy
- **Starting point:** leads L-QMS04-013 to 022. Thermal states are proved easy to simulate above some temperature.
- **Target:** the exact threshold for a stated class of models, or bounds that close in on it, and what happens just below it.
- **Would unblock:** knowing which finite-temperature problems need no quantum computer.
- **Status:** searched. Active: results from 2024 to 2026 show a constant temperature above which simulation is easy and constant temperatures at which quantum advantage holds. No exact threshold for any model was found.

---

## Summary

See `derived/README.md` for the ranking across all nine areas.

## Sources for the first eight searches

- A1: https://arxiv.org/pdf/1605.05002, https://nrel.gov/docs/fy21osti/77090.pdf, https://pdf.arxiv.org/pdf/1910.12994
- A2: https://arxiv.org/pdf/2411.17463, https://arxiv.org/html/2511.12029
- B1: https://arxiv.org/pdf/2607.27498, https://research-explorer.ista.ac.at/download/17413/17414/2024_LNCS_Froleyks.pdf, https://alcom.ee.ntu.edu.tw/assets/publications/iccad07-ts.pdf
- B3: https://www.cse.cuhk.edu.hk/~byu/papers/C213-DAC2024-MS-ILT.pdf, https://proceedings.spiedigitallibrary.org/conference-proceedings-of-spie/12954/129541E/Tackling-data-inconsistency-and-runtime-issues-in-inverse-lithography-technology/10.1117/12.3007748.full
- C1: https://arxiv.org/pdf/1501.07130, https://arxiv.org/pdf/2212.12123, https://arxiv.org/pdf/2011.13606
- C2: https://www.pdl.cmu.edu/PDL-FTP/Storage/FIFOqueues-SOSP23.pdf, https://www.usenix.org/conference/nsdi24/presentation/zhang-yazhuo
- C3: https://arxiv.org/pdf/1906.09667, https://arxiv.org/pdf/2609.14370, https://cheops-workshop.github.io/talks2026/cheops26-xanthakis.pdf
- C4: https://arxiv.org/html/2312.09331v3, https://arxiv.org/pdf/1709.10039.pdf, https://arxiv.org/pdf/2603.14754
