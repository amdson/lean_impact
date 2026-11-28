# ENG.power: Electrical power and energy storage (result pass)

## Before reading
Power engineering produces a particular kind of theory. Much of it is about guarantees for a network of many interacting devices: when does a power-flow problem have a solution, when is a hard non-convex dispatch problem secretly convex (so a global optimum can be checked), when does a swarm of converters stay synchronised, when does a local control rule give a good global outcome. A second stream is about optimisation structure: unit commitment (which generators to switch on) has well-studied convex hulls, expansion planning has decomposition algorithms, and market prices have impossibility results when costs are non-convex. A third stream is the design of converters and machines, where there are exact formulas (output-impedance bounds for switched-capacitor converters, harmonic-elimination equations solved by algebra, flatness of motor models). Many of these results are clean and proven but live inside one community (control theory, optimisation, or power electronics) and have not met the other two. Unaided, the leaves I could think of by topic were: transmission planning (hardness of AC power flow and N-k, Braess-type paradox, stochastic dual dynamic programming for integer problems, relaxations of optimal power flow on meshes), converters (impedance-based stability, switched-capacitor bounds, harmonic elimination), stability and protection (synchronisation conditions, droop as an optimisation algorithm, complex droop, power domination for measurement placement, volt-var control convergence), markets (convex hull pricing, non-existence of supporting prices, revenue adequacy), batteries (observer convergence, identifiability, monotone-system charging), charging (decentralised valley filling), machines (Halbach arrays, sensorless observability limit), hydrogen and wind and solar (threshold policy, maximum power point tracking). Then I read five pages (see Sources) and added what they stated or overturned.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/1405.0814 | read in full: no (read the introduction, the statements of the sufficient conditions for radial, phase-shifter, direct-current and general alternating-current networks, and the conclusion; skipped the proofs in the appendix) | Low's tutorial on when convex relaxations of optimal power flow are exact | new leaves: 2
- S2 | https://arxiv.org/html/2310.09933v3 | read in full: no (read abstract, introduction with the table of earlier stability results, the remark on current limiting, section IV opening, the conclusion; skipped appendix proofs) | He, Huang, Subotic, Haeberle, Doerfler: quantitative global-stability conditions for complex droop (dispatchable virtual oscillator) control of grid-forming converters | new leaves: 2
- S3 | https://arxiv.org/html/2301.07461 | read in full: no (read abstract, erratum, introduction, problem set-up, monotonicity definition, conclusion) | Drummond et al: necessary conditions for fast-charging protocols from monotone control systems | new leaves: 1
- S4 | https://arxiv.org/html/2404.04358v1 | read in full: no (abstract, introduction and literature review, conclusion and future work) | Lu et al: model predictive control for fast charging plus thermal management | new leaves: 0 (confirms that there is no aging guarantee: the method is validated by simulation only)
- S5 | https://arxiv.org/html/2505.01331 | read in full: no (abstract, introduction, formulation summary, the limitations section, and the results discussion for the small test case) | Multistage stochastic transition planning for a power system solved by stochastic dual dynamic programming | new leaves: 1
- S6 | https://www.osti.gov/biblio/1721727 | read in full: no (abstract page only; the full-text download was blocked) | NREL research roadmap on grid-forming inverters (2020) | new leaves: 0
- S7 | web search summaries for the grid-forming stability literature, the conic-relaxation survey of Zohrizadeh et al., and fast-charging reviews | read in full: no (search summary) | used only to choose pages | new leaves: 0

## Result leaves
### R: AC power flow feasibility is NP-hard even on tree (radial) networks with voltage and power limits
- topic: ENG.power.transmission-planning-and-grid-expansion
- status: proven
- detail: Lehmann, Grastien and Van Hentenryck (2016) and Bienstock and Verma (2019) show that deciding whether a set of loads and voltage limits is feasible for the alternating-current power-flow equations is NP-hard in general, and remains so on trees. Stated from memory; I did not re-read the papers.
- type: hardness result that bounds what any certificate method can promise
- used: justifies relaxations and heuristics in grid software
- mark: own
- source: prior

### R: Convex (second-order cone or semidefinite) relaxation of optimal power flow is exact on tree networks under any one of three families of conditions (power injections not both binding at both ends of a line; upper voltage bounds not binding; voltage angle differences small), and exactness also holds for meshes with tunable phase shifters and for direct-current meshes with positive voltages
- topic: ENG.power.transmission-planning-and-grid-expansion
- status: proven
- detail: Surveyed with unified proofs in S1 (original results by Lavaei, Low, Farivar, Zhang, Tse, Sojoudi, Bose, Gayme, Chandy and others, 2012 to 2014). For trees with convex cost the optimum is unique. A tight relaxation gives a certificate of global optimality and a bound on any feasible solution's gap.
- type: certificate of global optimality for a non-convex design problem
- used: research and some distribution-network tools; large market clearing still uses linear approximations
- mark: in source
- source: S1

### R: For general alternating-current mesh networks no sufficient condition for exactness of the semidefinite relaxation is known beyond special cases (a lossless cycle, a lossless cycle with one chord, a three-node weakly cyclic network), and counterexamples where it is inexact exist
- topic: ENG.power.transmission-planning-and-grid-expansion
- status: open
- detail: S1 says the difficulty is relaxing the "cycle condition" that ties voltage angles around loops. What is missing: a checkable condition (on topology, line parameters, limits) that guarantees exactness on meshes, or a repair procedure with a proved cost bound. Hierarchy methods (Lasserre) and branch-and-bound give global optima at much higher cost.
- type: gap in a certificate
- used: not used outside the field
- mark: in source
- source: S1

### R: Adding a transmission line to a network can lower total welfare (a Braess-type paradox), so expansion planning cannot be done by independently evaluating each candidate line
- topic: ENG.power.transmission-planning-and-grid-expansion
- status: proven
- detail: Shown by examples in direct-current power-flow models with generation dispatch by market (Blumsack, Lave, Ilic and others, 2000s; Braess's original for traffic is 1968). Not a deep theorem; the open piece is a characterisation of networks and dispatch rules where adding capacity is guaranteed never to hurt.
- type: counter-example class
- used: standard caution in planning studies
- mark: own
- source: prior

### R: Stochastic dual dynamic integer programming converges in finitely many iterations to the exact optimum of multistage stochastic mixed-integer problems when the state variables are binary, using Lagrangian cuts
- topic: ENG.power.transmission-planning-and-grid-expansion
- status: proven
- detail: Zou, Ahmed and Sun (2019) from memory. S5 reports that exact multistage stochastic expansion planning had been limited to systems of 6 to 24 buses and 3 to 6 scenarios, and solves a 144-bus case only by a decomposition heuristic with linearised physics. What is missing: convergence rates, bounds for continuous capacity (non-binary) states, and a guarantee that the decomposition's gap is small at real network size.
- type: exact decomposition algorithm with finite termination
- used: research solvers; planning agencies use deterministic or scenario-based studies
- mark: own
- source: S5

### R: Contingency set selection: finding the k lines whose loss sheds the most load (the N-k problem) is NP-hard even in the direct-current model, but a bilevel mixed-integer formulation with valid cuts solves moderate cases exactly
- topic: ENG.power.power-system-stability-and-protection
- status: proven
- detail: Bienstock and Verma (2010), from memory. Missing for real use: a safe screening rule that never misses a binding contingency in the alternating-current model, and a certificate that a grid survives any single credible failure within a time limit.
- type: hardness result plus exact method
- used: research; operators use N-1 lists
- mark: own
- source: prior

### R: Existence and uniqueness of a high-voltage power-flow solution holds when loads are small enough: a checkable inequality on the network admittance matrix and load sizes guarantees a unique solution in a stated voltage region, found by fixed-point iteration
- topic: ENG.power.power-system-stability-and-protection
- status: proven
- detail: Bolognani and Zampieri (2016) for networks with constant-power loads, from memory. The number of solutions is bounded by a binomial count for the lossless case (Baillieul and Byrnes, 1982). Missing: a sharp (necessary and sufficient) condition for meshes with generators of both kinds.
- type: existence and uniqueness certificate
- used: occasionally in distribution studies
- mark: own
- source: prior

### R: Synchronisation of a power network of swing-equation machines: if the largest "worst-case flow along any path" quantity of the natural frequencies is below sin of the largest phase-angle difference, there is a stable synchronous state; for tree networks the condition is exact
- topic: ENG.power.power-system-stability-and-protection
- status: proven
- detail: Duerfler, Chertkov and Bullo (2013) and Jafarpour and Bullo (2019, exact conditions on cyclic networks), from memory. Used to size line capacity so that synchrony survives. Missing: conditions that keep the network synchronised through large faults (transient, not equilibrium).
- type: local-rule-to-global-property threshold
- used: academic; operators simulate
- mark: own
- source: prior

### R: Complex droop control (dispatchable virtual oscillator control) of a grid-forming converter always has an equilibrium and is globally asymptotically stable against grid disturbances under explicit parameter inequalities; when it fails to be stable, trajectories stay bounded as a limit cycle. Classical droop control can lack an equilibrium and has only local stability proofs except in special cases (inductive lines, fixed voltage magnitude)
- topic: ENG.power.power-system-stability-and-protection
- status: partial
- detail: Proved in S2 for a converter connected to a grid at a point, for second-order dynamics and extended to full-order dynamics inside a wide region of attraction. Missing (stated by S2): behaviour with the direct-current bus voltage, many converters in a mesh with line dynamics, and behaviour under current limiting (handled in a companion paper). A page overturned a belief of mine: I had taken classical droop control to be well-proved stable in the large; S2's table shows global results exist only under inductive-network assumptions.
- type: global stability certificate for a designed controller
- used: prototypes; the control is a research design, not shown to be deployed
- mark: in source
- source: S2

### R: Decentralised stability criterion for many converters from many vendors: a local test on each converter (for example, a passivity-like bound on its output admittance in a frequency band) that guarantees the combined network is stable for any interconnection satisfying a stated network condition, with the test not requiring knowledge of other devices
- topic: ENG.power.power-system-stability-and-protection
- status: open
- detail: Passivity gives such a guarantee for feedback of passive parts (classical result), but converters are not passive at all frequencies; impedance-based criteria (Middlebrook 1976, Sun 2011 for multi-input multi-output systems) are exact for one device against one grid impedance. What is missing is a compositional rule over many devices with controller code treated as a black box. The grid-forming roadmap abstract in S6 names the system view as the knowledge gap.
- type: compositional stability certificate
- used: not used
- mark: own
- source: S6

### R: Impedance-based stability: a grid-connected converter that is stable alone connected to an ideal grid stays stable on a grid of impedance Z_g if and only if the generalised Nyquist curve of (Z_g times converter admittance) does not encircle -1
- topic: ENG.power.power-electronics-and-converters
- status: proven
- detail: Middlebrook (1976, direct-current systems) and Sun (2011, alternating-current with matrix-valued impedance), from memory. Missing: guarantees when many such converters share a node, and when the converter model is only measured at finite frequencies with noise.
- type: frequency-domain certificate, an if-and-only-if test
- used: standard in industry for converter-grid interaction studies
- mark: own
- source: prior

### R: Switched-capacitor converters: the output resistance in the slow-switching limit is R_SSL = sum over capacitors of (charge multiplier)^2 divided by (capacitance times frequency), and for a fixed total capacitance the optimal capacitor allocation and the optimal topology within a family are computable in closed form; the fast-switching limit has an analogous switch-resistance formula
- topic: ENG.power.power-electronics-and-converters
- status: proven
- detail: Seeman and Sanders (2008), from memory. The conversion ratios reachable with n capacitors are bounded (the Fibonacci topology reaches ratio F(n+1), with a performance-limit analysis by Makowski and Maksimovic, 1995). Missing: a proof that a given topology is optimal over all topologies for a target ratio and efficiency (search over topologies is exhaustive only for small n).
- type: closed-form bound for a designed circuit
- used: widely used in on-chip converters
- mark: own
- source: prior

### R: Selective harmonic elimination: the switching angles that cancel chosen harmonics of a multilevel inverter waveform solve a system of polynomial equations, and all solutions can be found by resultants or homotopy continuation
- topic: ENG.power.power-electronics-and-converters
- status: proven
- detail: Chiasson, Tolbert, McKenzie and Du (2004) from memory. Missing: bounds for the number of cells beyond which no solution exists for a given modulation index; extension to optimising efficiency with minimum switching losses.
- type: exact enumeration of designs
- used: used in some medium-voltage drives
- mark: own
- source: prior

### R: Power-electronics design by exhaustive search with a proved optimum (converter topology, filter, switching schedule) does not exist: the design space is a mixed discrete and continuous non-convex problem and no lower bound on loss for a specification is known except in restricted families such as the switched-capacitor class above
- topic: ENG.power.power-electronics-and-converters
- status: open
- detail: What is missing: a bound (for instance through a convex relaxation of the converter's switched model) that certifies that no topology of a stated size can beat a stated efficiency and volume.
- type: gap in a lower bound
- used: not used
- mark: own
- source: prior

### R: Load-side primary frequency control: droop control of demand is exactly a primal-dual algorithm for an optimisation (minimise total disutility of load change subject to power balance), and it is asymptotically stable on the network
- topic: ENG.power.power-system-stability-and-protection
- status: proven
- detail: Zhao, Topcu, Li and Low (2014), from memory. Missing: guarantees with delays, discrete devices and ramp limits.
- type: local control law that solves a global optimisation
- used: pilots
- mark: own
- source: prior

### R: Local volt/var control on a radial distribution feeder has a unique equilibrium and converges if the slopes of the volt/var curves are below a threshold set by the feeder impedances; the threshold is sufficient but not tight
- topic: ENG.power.power-system-stability-and-protection
- status: partial
- detail: Farivar, Chen and Low (2013), from memory. Missing: an exact (necessary and sufficient) condition on branching networks and the largest solar hosting capacity it implies.
- type: local rule gives global stability
- used: grid codes use conservative slopes
- mark: own
- source: prior

### R: Placing phasor measurement units (synchronised voltage-angle sensors) to make a grid observable is the power-domination problem, which is NP-complete on general graphs and solvable in linear time on trees, with approximation and tree-width-based algorithms
- topic: ENG.power.power-system-stability-and-protection
- status: proven
- detail: Haynes, Hedetniemi, Hedetniemi and Henning (2002) from memory. Missing: placement with sensor failures and line outages guaranteed.
- type: sensor placement algorithm with guarantee
- used: used as a model in research
- mark: own
- source: prior

### R: Protection settings for networks with inverter sources that limit fault current: a setting rule proved to detect and isolate every fault on every line and never trip a healthy line, for fault currents near the rated current
- topic: ENG.power.power-system-stability-and-protection
- status: open
- detail: Overcurrent relay coordination is a linear program for fixed pickup values in a known radial feeder, but with two-way flow and limited fault current the signals are weak and no coordination guarantee is known. Missing: a proved scheme (current-differential or distance-based) with bounds on misdetection under measurement noise and converter control action.
- type: coordination guarantee
- used: not used
- mark: own
- source: S6

### R: Convex hull of a single generator's operating set with minimum up and down times, start-up costs and ramp limits can be described by an explicit polynomial-size family of inequalities in the time-indexed model (for minimum up/down times, a complete description; for ramp limits with minimum run time, partial)
- topic: ENG.power.electricity-market-design
- status: partial
- detail: Rajan and Takriti (2005) for minimum up and down times; Damci-Kurt, Kuecuekyavuz, Rajan and Atamtuerk (2016) and Pan and Guan (2016) for ramping; from memory. Missing: the convex hull of the whole market-clearing problem with network and reserve constraints.
- type: tight formulation
- used: used in all commercial unit-commitment solvers in part
- mark: own
- source: prior

### R: Convex hull pricing: among all uniform prices, the ones from the Lagrangian dual of unit commitment minimise the total side payments (uplift) needed to make every generator willing to follow its dispatch; computing them is a convex problem
- topic: ENG.power.electricity-market-design
- status: proven
- detail: Gribik, Hogan and Pope (2007), from memory. No uniform price removes uplift in general: with non-convex costs a competitive equilibrium need not exist. Missing: a tractable, incentive-compatible, non-discriminatory price with a bound on uplift in the alternating-current network.
- type: impossibility plus optimal compromise
- used: approximations (extended locational marginal pricing) at some market operators
- mark: own
- source: prior

### R: Revenue adequacy of locational marginal pricing: in a lossless direct-current network, congestion revenue collected equals the sum over lines of price differences times flows and covers the payouts of financial transmission rights that pass the simultaneous feasibility test
- topic: ENG.power.electricity-market-design
- status: proven
- detail: Hogan (1992) and later treatments, from memory. Missing: the version with losses and with alternating-current constraints, and with uncertainty in the network state.
- type: accounting identity under a model
- used: used in all markets with transmission rights
- mark: own
- source: prior

### R: Decentralised electric-vehicle charging by iterating prices and local scheduling converges to the optimal valley-filling schedule (the schedule that flattens total demand) when all vehicles are price-taking
- topic: ENG.power.electric-vehicle-charging
- status: proven
- detail: Gan, Topcu and Low (2013), from memory. Missing: guarantees with network limits on each feeder, with vehicles arriving at random, and with strategic owners.
- type: decentralised protocol with an optimality guarantee
- used: pilots only
- mark: own
- source: prior

### R: Online charging schedule of vehicles with deadlines and a total power cap: a rule that never misses a deadline whenever any schedule could (earliest-deadline-first or least-laxity-first variants) exists under stated conditions, with competitive bounds for the cost objective
- topic: ENG.power.electric-vehicle-charging
- status: partial
- detail: The single-resource unit-rate case is the 1973 earliest-deadline-first theorem of Liu and Layland; the version with a power cap and different charging rate limits has results by Xu, Low and others (2016); stated from memory and the precise conditions need checking. Missing: optimality with stochastic arrivals and with feeder-level network constraints.
- type: scheduling rule with guarantee
- used: some commercial charging managers
- mark: own
- source: prior

### R: Battery state-of-charge and internal-state observers for the single-particle model: a partial-differential-equation observer with output injection converges exponentially to the true state in the model; aging parameters (loss of lithium inventory, loss of active material) are not simultaneously identifiable from voltage and current alone in general
- topic: ENG.power.battery-management-systems
- status: partial
- detail: Moura, Krstic and Chaturvedi (2012 to 2013) for the observer; non-identifiability results for aging parameters are mostly numerical, from memory. Missing: a proved identifiability criterion with excitation conditions that a charging protocol can enforce.
- type: observer with convergence proof; identifiability gap
- used: simplified observers are in vehicles; the full one is not
- mark: own
- source: prior

### R: Fast charging of a monotone battery model: any optimal fast-charging current must engage some constraint (voltage, temperature, plating limit) at some time in the remaining window; a current that never engages any constraint cannot be optimal
- topic: ENG.power.battery-management-systems
- status: partial
- detail: S3 proves the necessary condition for monotone control systems and checks that several common battery models satisfy the monotonicity assumption. The first version had an error in a corollary and was withdrawn from review; the current version corrects it, so earlier citations are unreliable. Missing: a sufficient condition (the structure of the optimum), robustness to model error, and an aging constraint. S4, a recent method paper, uses model predictive control validated by simulation and states no guarantee, which supports the gap.
- type: structure of optimal control
- used: not used
- mark: in source
- source: S3

### R: A robust charging controller with a proved bound on cumulative aging under bounded uncertainty in the aging model (a reference governor or tube-based controller enforcing an electrochemical safety constraint by design)
- topic: ENG.power.battery-management-systems
- status: open
- detail: Search results state that most protocols satisfy plating and temperature constraints only in practice by conservative tuning; constrained model predictive control papers like S4 give no aging bound. Missing: a controller whose constraint satisfaction is proved for every cell inside a stated parameter set and which drops the conservatism.
- type: robust control guarantee
- used: not used
- mark: own
- source: S4

### R: Sensorless control of permanent-magnet synchronous motors: from voltage and current measurements alone the rotor position is not observable at zero speed (the system loses observability at standstill), and a globally convergent position and speed observer exists for non-zero speed under an excitation condition
- topic: ENG.power.electric-machines-and-drives
- status: proven
- detail: Ortega, Praly, Astolfi, Lee and Nam (2011), from memory. Missing: a controller design that provably starts and holds torque from standstill without signal injection, with a bounded position error.
- type: impossibility plus observer
- used: standard sensorless drives rely on high-frequency injection at low speed
- mark: own
- source: prior

### R: Halbach magnetisation: a cylinder with magnetisation direction rotating at twice the angle produces a perfectly uniform field in its bore and zero field outside; segmented approximations have computable error
- topic: ENG.power.electric-machines-and-drives
- status: proven
- detail: Mallinson (1973), Halbach (1980), from memory. Missing: optimal shapes of permanent-magnet machine rotors under a manufacturing constraint with a proved torque bound.
- type: ideal construction with exact field
- used: used in motors, magnetic couplings and imaging magnets
- mark: own
- source: prior

### R: Optimal operation of an electrolyser fed by uncertain wind or solar power has a threshold structure: with a start-up penalty and a degradation cost that increases with load, a two-threshold policy (start above a high power level, stop below a low level) is optimal in a Markov model of the power supply
- topic: ENG.power.hydrogen-and-electrolysers
- status: open
- detail: My own guess of a clean statement, not found in any source I read; no page I read covered electrolysers. Missing: the proof, the degradation law under which it holds, and a proved lifetime bound. The value-pass sources (cited in the earlier note on this subfield, not re-read) say degradation under cycling is poorly understood, so the law itself may be unavailable.
- type: structure of optimal policy
- used: not used
- mark: own
- source: prior

### R: Maximum power point tracking by perturb-and-observe or extremum seeking converges to the maximum power point of a photovoltaic panel under stated conditions, with an explicit tracking error bound
- topic: ENG.power.solar-and-wind-plant-design
- status: partial
- detail: Convergence proofs exist for single-peak curves (averaging and singular perturbation analysis); with partial shading the curve has several peaks and global tracking guarantees are missing. From memory.
- type: online optimisation guarantee
- used: universal in inverters (without proof under shading)
- mark: own
- source: prior

## Link hints
- Convex relaxation exactness on trees with V-158: a proved-correct screening of generator connection requests could use exact relaxation to certify feasibility of many requests at once.
- Convex relaxation gap with V-162: certified lower bounds for long-range expansion plans.
- Complex droop global stability with V-013: a grid of inverters alone with no minimum conventional generation needs exactly such large-signal certificates.
- Complex droop with V-306: a restart of an inverter-only grid after blackout requires global stability from a de-energised state.
- Decentralised stability criterion (open) with V-168: plug-in stability rule for converters of unknown vendors.
- Impedance-based stability criterion with V-307: re-certifying a software update fast if the update changes only the converter admittance.
- Monotone-system charging condition with V-160: structure of optimal charge currents under constraints.
- Robust aging-bound charging with V-160 and V-154: the same control law gives a guaranteed temperature and aging limit.
- Decentralised EV charging with V-161: coordination of millions of devices with feeder limits.
- N-k hardness and load-side droop with V-165: real-time survival certificates against any single credible failure.
- Switched-capacitor bounds with V-169: the one converter family where a proved optimum exists, a template for exhaustive search with bounds elsewhere.
- Protection setting gap with V-164: grids with weak fault current.
- Electrolyser threshold policy with V-163 and V-296: operating rules that guarantee stack life under on-off power.
- Sensorless observability limit with V-311: high-power-density machines relying on position-sensor-free drives.
- Stochastic dual dynamic integer programming with V-297: planning under uncertainty with build delays.
- Power domination with V-165: measurement placement so that failures are detectable.

## Impressions
The most transferable results are certificates: relaxation exactness (a global optimality check for a non-convex problem), Lyapunov-type conditions for converters, and the frequency-domain criteria for interconnections. They bear on the capabilities that are blocked by "no way to show that a grid of devices from different makers is stable". The sharpest gap seen in sources is the one between local and global stability for grid-forming control, and between certificate on a single converter and on a many-vendor mesh. The battery and charging results are weaker: the monotone-control paper had an error in its first version, and the other source offered no guarantee. A page contradicted my memory on classical droop control (only local proofs in general).

## Not covered
Direct-current meshed grid fault clearing, superconducting cables, wireless charging placement, flow batteries, power transformer design, harmonics in distribution networks. No page about electrolyser or hydrogen mathematics was read.
