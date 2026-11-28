# ENG.energy: Energy resources and nuclear engineering (result pass)

## Before reading
This subfield studies where energy comes from and how it is converted: nuclear reactors and fuel, wind turbines and farms, solar cells and concentrators, hydropower reservoirs, hydrogen, mines, and the planning models that decide what to build. Its own theory is of several kinds. There are limits proven from first principles (the Betz limit for a wind turbine, the detailed-balance limit for a solar cell, the sine law for sunlight concentration). There are structural results about designed systems (the existence of a criticality eigenvalue of the neutron transport operator, closed-form optimal technology mixes from a load-duration curve, the polynomial solvability of the ultimate open pit, concavity of water-value functions that makes stochastic dual dynamic programming exact). There are numerical-analysis results (a rational approximation of the matrix exponential for fuel burnup). And there are open problems where the engineering is ahead of the proofs: error bounds for the two-step reactor core calculation, global stability of xenon oscillations, exact global solution of wind-farm layout beyond small grids, certified wake steering, planning with tail risk. I wrote the leaves I could think of by topic first, then read pages: a 2026 survey of planning under uncertainty, a 2025 review of artificial intelligence in reactor physics (useful mostly for its list of reactor-physics challenges), a 2026 paper on exact wind-farm layout optimisation, an earlier paper on open-pit scheduling, and two Wikipedia pages on the Betz and Shockley-Queisser limits.

## Sources
- S1 | https://arxiv.org/html/2604.10795v1 | read in full: no (title, abstract, introduction start, section 5 "Challenges and Research Gaps" in full, parts of section 4 on power-gas coupling and tools; did not read sections 6 to 8) | survey of generation and transmission expansion under uncertainty, with open challenges | new leaves: 3
- S2 | https://arxiv.org/html/2503.02440v1 | read in full: no (abstract, introduction including the list of reactor-physics challenges, the "challenges" paragraph, parts of section IV on data and applications, including fuel reload; skipped method descriptions) | review of machine learning in reactor physics | new leaves: 3
- S3 | https://arxiv.org/html/2609.40157 | read in full: no (abstract, introduction, list of contributions, the full conclusions; skipped model derivations and computational tables) | exact mixed-integer wind-farm layout optimisation with a linear wake model | new leaves: 2
- S4 | https://arxiv.org/html/1706.08264 | read in full: no (abstract, introduction and background to the open-pit block scheduling problem; skipped the index-strategy sections) | open-pit scheduling, adaptive strategies | new leaves: 2
- S5 | https://en.wikipedia.org/wiki/Betz%27s_law | read in full: no (introduction, assumptions, the power coefficient result, the section on the limit not being universal, the Glauert refinement) | Betz limit and its assumptions | new leaves: 2
- S6 | https://en.wikipedia.org/wiki/Shockley%E2%80%93Queisser_limit | read in full: no (introduction and the multijunction section) | detailed-balance limits of solar cells | new leaves: 1
- S7 | web search summaries: wind farm control reviews (Meyers et al. 2022 and others), xenon oscillation stability literature (Canosa and Brooks 1966 and later), deterministic transport error analysis, ultimate pit and pseudoflow | read in full: no (search summary) | used to place leaves | new leaves: 3

## Result leaves
### R: Betz limit and its true scope: for an ideal actuator disc in open flow with transversely uniform axial velocity, the extracted power fraction is at most 16/27 (about 59.3 percent) of the kinetic power of the undisturbed stream through the disc area; a universal bound allowing variable axial velocity is 2/3 of the subtended wind energy, and a rotor with wake swirl (Glauert, 1934) is strictly below Betz and approaches it as tip-speed ratio tends to infinity
- topic: ENG.energy.wind-energy
- status: proven
- detail: Betz (1919). S5 states that the limit is not an unconditional bound: a two-disc arrangement downstream has non-uniform transverse profile and is outside the derivation, and a general bound of 2/3 under variable axial velocity is cited there. A page overturned a belief of mine: I had taken 16/27 as the absolute ceiling for any wind harvester. Missing: a tight bound for a whole farm per land area, and for devices with active flow control.
- type: first-principles upper bound with stated assumptions
- used: universally as design reference
- mark: in source
- source: S5

### R: Optimal rotor with finite blades under the Joukowsky model: the power coefficient of the optimal rotor with a finite number of blades is below the Betz limit and increases to it with blade number and tip-speed ratio, with a closed-form expression for the optimal circulation distribution
- topic: ENG.energy.wind-energy
- status: proven
- detail: Joukowsky (1912), Okulov and Sorensen (2008), from memory; S5 references the Glauert refinement and the Joukowsky limit. Missing: exact optimum under structural and noise constraints.
- type: closed-form optimum for a designed device
- used: reference in blade design
- mark: own
- source: S5

### R: Exact wind-farm layout optimisation: with a linear "endogenous" wake model (wind speed at every grid cell is a decision variable propagated by linear constraints from upwind neighbours), the layout problem is a mixed-integer linear program whose linear relaxation gives the trivial bound (number of turbines times rated power); a family of "band" inequalities lowers the root gap on a 24 by 24 grid from 21.8 to 10.0 percent, and branch-and-check with an exact linear-time second-stage oracle certifies optimality on the largest instances tried
- topic: ENG.energy.wind-energy
- status: partial
- detail: S3 (2026). Sizes closed exactly remain an order of magnitude below an industrial farm; oblique wind sectors and irregular sites are open; the bridge to industrial size is a heuristic. A search summary I saw also reports that another formulation of the same family leaves a 7.3 percent bound gap after three hours on a 16 by 16 grid.
- type: exact method with a dual bound
- used: research
- mark: in source
- source: S3

### R: Layout of turbines under pairwise wake interference is NP-hard in general
- topic: ENG.energy.wind-energy
- status: open
- detail: I believe by reduction from maximum independent set when the interference matrix is arbitrary, but this is my own statement and was not found in any page I read. What is missing: a classification of which wake-model structures (for example a wind rose that orders cells by direction, as in S3) make the problem polynomial, and an approximation ratio.
- type: complexity classification
- used: not used
- mark: own
- source: S3

### R: Closed-loop wake steering with a proved guarantee: a controller that adjusts turbine yaw angles from measured wind and power, never produces less total farm power than greedy operation (up to a stated tolerance) for any wake model error within a stated set, and converges to a farm-level optimum in a simplified wake model
- topic: ENG.energy.wind-energy
- status: open
- detail: Search summaries of reviews (Meyers and co-authors 2022; a 2025 review of yaw-based wake steering) say most field implementations are open loop, depend on accurate analytic wake models, and show strong sensitivity to the wake model. I did not read these reviews. What is missing: the guarantee and a field-verified gain.
- type: robust control guarantee
- used: field trials, open loop
- mark: in source
- source: S7

### R: Existence of the criticality eigenvalue: the neutron transport operator with fission has a positive principal eigenvalue (k-effective) with a positive eigenfunction, unique up to scale, under irreducibility conditions (Krein-Rutman theorem applied to the transport operator)
- topic: ENG.energy.nuclear-reactor-physics-and-design
- status: proven
- detail: Classical (Vidav, Jorgens; Larsen and Zweifel 1974), from memory. Missing: robust bounds on k-effective in terms of uncertain nuclear data with proof, and for strongly heterogeneous cores.
- type: existence and uniqueness
- used: foundation of every core code
- mark: own
- source: prior

### R: Error bound for the two-step core calculation: an a priori or a posteriori bound relating the multigroup diffusion calculation of a whole core, using cross sections homogenised from assembly-level transport, to the heterogeneous transport solution of the same core
- topic: ENG.energy.nuclear-reactor-physics-and-design
- status: open
- detail: S2 lists, among recommendations of Marguet, resolving a 3D core with fine deterministic transport "in one go", killing the two-step procedure, and new schemes replacing two-group diffusion with simplified transport. Equivalence theory (superhomogenisation) forces reaction rates to match for the reference case but gives no bound elsewhere. Missing: the bound, or a scheme that avoids homogenisation with provable convergence at a cost lower than direct Monte Carlo.
- type: error bound for a multiscale approximation
- used: not used
- mark: in source
- source: S2

### R: Discretisation of heterogeneous transport (discrete ordinates in angle, finite elements in space): a stability bound on the discretisation parameters and an error estimate for the combined spatial and angular discretisation, extended to probabilistic bounds when cross sections are random with stated statistics
- topic: ENG.energy.nuclear-reactor-physics-and-design
- status: partial
- detail: A thesis found by search (core.ac.uk) states these results; I saw only a search summary. Missing: sharp a posteriori estimates usable to adapt meshes in multiphysics (neutronics coupled with heat and flow) and bounds for eigenvalue problems with feedback.
- type: error estimate
- used: not used
- mark: in source
- source: S7

### R: Fuel burnup by the matrix exponential: depletion is a stiff linear system dN/dt = A N whose solution exp(At)N0 is computed with a best rational approximation (Carathéodory-Fejér, CRAM) of order 14 or 16 with error near double-precision rounding for all spectra relevant to burnup (eigenvalues near the negative real axis)
- topic: ENG.energy.nuclear-fuel-cycle-and-waste
- status: proven
- detail: Pusa (2010), from memory. The approximation is tied to the spectrum lying near the negative real axis; extension to coupled burnup with changing flux and to molten-salt reactors with online fuel flow (A depends on time and flow) needs error control.
- type: numerical algorithm with accuracy proof
- used: in the Serpent and other depletion codes
- mark: own
- source: prior

### R: Fuel loading-pattern optimisation of a boiling-water reactor (placing assemblies to maximise cycle energy subject to power-peaking and margin limits) is a combinatorial problem for which no method has a proved gap to the optimum
- topic: ENG.energy.nuclear-fuel-cycle-and-waste
- status: open
- detail: S2 calls it NP-complete combinatorial optimisation needing an accurate simulator, and notes that expert systems, genetic algorithms and machine-learning surrogates are used. Missing: a relaxation or bound against which a pattern can be certified, and a bounded-error surrogate.
- type: gap in optimality certificate
- used: heuristics at utilities
- mark: in source
- source: S2

### R: A validated bound on long-term repository safety: for the coupled model of canister corrosion, release and radionuclide transport through a fractured rock, a rigorous enclosure of the peak dose over uncertain parameters (not a statistical sample), holding over thousands of years
- topic: ENG.energy.nuclear-fuel-cycle-and-waste
- status: open
- detail: My own statement; no page read covered repositories. Existing safety cases combine sampling and argument by analogy. Missing: interval or sum-of-squares enclosures for the coupled partial differential equations with parameter uncertainty and the proof that the model itself covers the relevant processes.
- type: guaranteed enclosure
- used: not used
- mark: own
- source: prior

### R: Xenon oscillations: linear stability analysis rigorously predicts the onset of spatial xenon oscillations in a core with temperature feedback (criteria and neutral-stability periods), but says nothing about amplitude; a multiple-time-scales amplitude equation and Hopf bifurcation analysis give the parameter range of bounded periodic oscillations; a rigorous global stability proof for the nonlinear coupled model is not known
- topic: ENG.energy.nuclear-reactor-physics-and-design
- status: partial
- detail: Canosa and Brooks (1966), a 2021 PHYSOR amplitude-equation paper and a later bifurcation analysis of large heavy-water reactors, from search summaries only. Missing: a Lyapunov-style certificate that a load-following power schedule keeps oscillations bounded below a stated limit, using control rods.
- type: stability certificate gap
- used: operators use design margins and computed tables
- mark: in source
- source: S7

### R: Quasi-symmetry cannot hold exactly throughout a three-dimensional volume of a stellarator magnetic field (Garren-Boozer overdetermination), but can hold to arbitrary order on a single magnetic surface, and precisely quasi-symmetric fields on a surface to near machine precision have been found numerically (Landreman and Paul, 2022)
- topic: ENG.energy.nuclear-reactor-physics-and-design
- status: partial
- detail: From memory. Missing: a proof that exactly quasi-symmetric fields with nested surfaces exist in a volume or cannot; an existence theorem for coils producing a given field to a stated tolerance with a stated minimum coil distance.
- type: obstruction plus construction
- used: used in stellarator design codes
- mark: own
- source: prior

### R: Point kinetics with delayed neutrons and negative temperature feedback is globally bounded and stable, and a power-tracking rod controller has Lyapunov-based guarantees in the point model
- topic: ENG.energy.nuclear-reactor-physics-and-design
- status: partial
- detail: Many papers (Lyapunov and Popov criterion applications), from memory. Missing: guarantees in the spatial model (several modes) with xenon, bridging to load-following.
- type: control stability in a reduced model
- used: foundation of reactor control design
- mark: own
- source: prior

### R: Ultimate pit limit: choosing the set of mine blocks to dig that maximises value subject to slope precedence constraints is a maximum-weight closure problem, solvable in polynomial time by a minimum cut or maximum flow; nested pits for decreasing block values are subsets of each other
- topic: ENG.energy.mining-engineering
- status: proven
- detail: Lerchs and Grossmann (1965); Picard (1976) for the cut formulation; pseudoflow algorithm by Hochbaum (2008) from search summaries. S4 states the two properties (efficient algorithm; shrinking with value reduction). Missing: nothing; this is a clean result that is used in industry.
- type: polynomial-time exact algorithm
- used: mine planning software
- mark: in source
- source: S4

### R: Multi-period open-pit scheduling with capacity and blending constraints (maximise discounted value, respecting slope, tonnage and grade limits) has a linear-programming relaxation solvable for million-block instances by specialised algorithms, but the gap between that bound and the best integer schedule has no worst-case guarantee
- topic: ENG.energy.mining-engineering
- status: partial
- detail: Johnson (1968) formulation (S4); Bienstock and Zuckerberg (2010) and Chicoisne, Espinoza, Goycoolea, Moreno and Rubio (2012) for large-scale solutions and rounding, from memory. S4 adds index strategies that give upper and lower bounds on discounted value. Missing: a rounding with a proved approximation factor and a treatment of uncertainty and learning (block grades revealed as one digs) with performance guarantee.
- type: relaxation plus heuristic with empirical gap
- used: widely
- mark: in source
- source: S4

### R: Water-value functions and exact stochastic dual dynamic programming for hydrothermal scheduling: the expected future cost as a function of reservoir levels is convex piecewise linear when inflows are stagewise independent, cuts from dual solutions are valid, and the algorithm converges with probability one in finitely many iterations
- topic: ENG.energy.hydropower-and-dams
- status: proven
- detail: Pereira and Pinto (1991); convergence by Philpott and Guan (2008), from memory. Missing: convergence guarantees with head-dependent (nonconvex) hydropower, correlated inflows, and risk-averse chains with a bound on bias, and convergence rate bounds for a given horizon.
- type: exact decomposition algorithm
- used: used by system operators in Brazil, Norway and others
- mark: own
- source: prior

### R: Convex relaxation of head-dependent hydropower (generation depends on both flow and reservoir level, a bilinear term) with a proved bound on the gap, valid in a cascade of reservoirs
- topic: ENG.energy.hydropower-and-dams
- status: open
- detail: My own statement; used heuristics are piecewise-linear approximations and sequential linear programming. Missing: relaxation with provable gap, and the monotonicity property of optimal policies in this setting.
- type: gap in relaxation
- used: not used
- mark: own
- source: prior

### R: Detailed-balance limits of solar cells: a single-junction cell has maximum efficiency about 33 percent (33.16 percent at band gap 1.34 electron-volts under standard sunlight with a back mirror); an infinite stack of junctions has 68.7 percent under ordinary sunlight and 86.8 percent under full concentration; an intermediate-band cell has 77.2 percent in the infinite-band limit
- topic: ENG.energy.solar-thermal-and-photovoltaic-systems
- status: proven
- detail: Shockley and Queisser (1961); De Vos (1980) for stacks; S6 states values and notes that a silicon-perovskite tandem exceeded the single-junction limit in 2023 (33.9 percent). The limits assume radiative recombination only; the limit for imperfect crystals is a different quantity (reference in S6). Missing: a tight bound with material-defect statistics (what the best achievable cell is with realistic defect physics).
- type: first-principles efficiency limit
- used: universal reference
- mark: in source
- source: S6

### R: Sine law of concentration: no passive optical system can concentrate sunlight beyond C = n squared divided by sin squared of the half-angle of the light source as seen from the receiver in three dimensions (about 46,000 for the sun in air; in two dimensions the bound is n divided by sin, about 215), and compound parabolic concentrators reach the two-dimensional limit
- topic: ENG.energy.solar-thermal-and-photovoltaic-systems
- status: proven
- detail: Winston and others, from etendue conservation; numbers from memory and not re-derived. Missing: tolerance-aware designs reaching the limit in three dimensions at fabrication tolerance, and concentrators with tracking error bound.
- type: conservation-law bound plus construction
- used: in nonimaging optics design
- mark: own
- source: prior

### R: Adsorbent hydrogen storage has an optimal binding enthalpy near 15 to 25 kilojoules per mole for storage between a few and a hundred bar at ambient temperature, within the Langmuir model; materials binding at about 4 to 8 kilojoules per mole (physisorption on carbon) are too weak at ambient temperature
- topic: ENG.energy.hydrogen-production-and-storage
- status: proven
- detail: Bhatia and Myers (2006), from memory. Missing: a proof or construction of a material family that reaches that window with a stated capacity; the result bounds the target but does not construct it.
- type: design target from a model
- used: guides screening
- mark: own
- source: prior

### R: Closed-form optimal technology mix from the load-duration curve: with a piecewise-linear cost for each technology (fixed cost per capacity plus variable cost per energy) and no other constraints, the optimal capacity of each technology is set by where the cost lines intersect the load-duration curve (the screening-curve result); no closed form is known when storage and ramping are included
- topic: ENG.energy.energy-system-planning
- status: partial
- detail: Turvey, Phillips and others (1960s), from memory. Missing: closed-form or bounded-error solution with storage, ramp limits and network, and a proof of when the load-duration-curve compression is exact.
- type: closed-form optimum
- used: textbook; practical models solve linear programs
- mark: own
- source: prior

### R: Temporal aggregation error: a bound on the loss in optimal investment cost from replacing a full year of hourly operation with a small set of representative days (and with spatial aggregation of nodes)
- topic: ENG.energy.energy-system-planning
- status: open
- detail: S1 says many models use coarse granularity or representative periods for tractability, and that aggregation smooths peak loads, masks extreme events and biases cost and reliability estimates; the survey calls the decision value of added fidelity "theoretically motivated but empirically unverified". Missing: any bound relating the optimum with k representative periods to the full optimum, even for convex capacity models.
- type: approximation-error bound for a model reduction
- used: not used
- mark: in source
- source: S1

### R: Planning with tail risk and cascades: a capacity-expansion method that certifies resilience to a large set of contingencies including cascades and to extreme-weather chains, rather than only N-1 and N-2 failures
- topic: ENG.energy.energy-system-planning
- status: open
- detail: S1 reports studies enforcing only N-1 and N-2 because of computational limits, one tailored level-bundle method handling billions of potential line contingencies on 1,493 nodes and 52 weekly scenarios, and a decomposition solving two-stage instances of 8,000 nodes and 360 representative days. A page contradicted my earlier note: I had recorded that stochastic expansion could be solved only on 6 to 24 bus systems; S1 shows two-stage stochastic problems at thousands of nodes, though multistage with integer investments is still small. Missing: a method certifying robustness against cascading, data-poor tail events and an error bound for the decomposition.
- type: certificate under extreme uncertainty
- used: not used
- mark: in source
- source: S1

### R: Planning with delays and endogenous uncertainty: a multistage planning model in which construction and interconnection delays and decision-dependent uncertainty (investment changes prices, demand and success rates) are modelled exactly, with a solution method with a proved gap
- topic: ENG.energy.energy-system-planning
- status: open
- detail: S1: delays are rarely modelled endogenously; one deterministic model limits additions by predicted success rate; decision-dependent uncertainty is mostly replaced by fixed distributions. Known theory exists for decision-dependent stochastic programming (Apap and Grossmann 2017), but not at network scale.
- type: model class without tractable guarantee
- used: not used
- mark: in source
- source: S1

### R: Accuracy of the direct-current power-flow approximation in expansion planning under uncertainty: a bound on the investment-cost error and on constraint violations when the planning model uses lossless or linearised flows, compared with alternating-current feasibility
- topic: ENG.energy.energy-system-planning
- status: open
- detail: S1 states that direct-current models may underestimate investment costs and violate alternating-current constraints in some studies and approximate well in others; a systematic assessment under uncertainty is missing.
- type: approximation error bound
- used: not used
- mark: in source
- source: S1

## Link hints
- Ultimate pit as maximum closure with V-124: precedence-constrained closure is a template for planning dig sequences for many machines without deadlock.
- Exact wind-farm layout with V-292: layout and control designed together needs bounds that the exact method begins to give.
- Betz limit caveats with V-166: a farm-level upper bound for guaranteed output despite wakes.
- Closed-loop wake steering (open) with V-291: wind farms as one controlled machine with gains that reliably appear.
- Xenon oscillation stability with V-300: a nuclear plant that follows wind and solar output.
- Two-step core calculation error bound with V-293: licensing a new reactor from a computed, checked safety case.
- Burnup matrix exponential with V-294: molten-salt fuel chemistry predicted well enough to license (depletion with online fuel flow).
- Stellarator obstruction results with V-002: simpler coils and looser tolerances for stellarators.
- Stellarator exact quasi-symmetry with V-295: consistent fusion plant design.
- Repository enclosure (open) with V-301: safety over thousands of years from a validated model.
- Exact stochastic dual dynamic programming with V-297: planning models trusted under uncertainty.
- Tail-risk planning with V-297 and V-162: rare cascades and long-range plans with provable near-best.
- Sine law of concentration and detailed-balance limits with V-364: indoor farms and lighting-energy limits (photon accounting).
- Hydrogen binding-enthalpy window with V-027: porous materials designed from a specification, with a target window from theory.
- Temporal aggregation error with V-162: a bound on how much a reduced model loses.
- Fuel loading optimisation (open) with V-003: a certificate of gap to the best design for a designed discrete system.

## Impressions
The most transferable results here are the exactly solvable structure results (maximum closure; convex water value; screening-curve closed forms) and the first-principles limits that show where a target sits (Betz, detailed balance, sine law). Two pages overturned my assumptions: the Betz limit is conditional on uniform transverse flow, and stochastic expansion planning has been pushed to much larger scales than I had recorded, while multistage integer planning remains small. The recurring gap is a missing error bound for a model reduction (two-step reactor core, representative days, direct-current power flow, wake models), where the practice depends on approximations whose loss is known only empirically.

## Not covered
Hydropower mechanics (water hammer, dam structural safety), geothermal, nuclear thermal hydraulics and criticality safety, enrichment cascade theory, combustion, coal and oil reservoir engineering, solar tracking and heliostat fields, energy-storage materials. The 2025 reactor-physics review was not read beyond its challenges and applications sections.
