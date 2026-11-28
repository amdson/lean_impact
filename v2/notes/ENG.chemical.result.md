# ENG.chemical: Chemical and process engineering (result pass)

## Before reading
Chemical engineering theory is mostly about designed systems built from a few standard parts (reactors, columns, heat exchangers, adsorbers, extruders) and about the mathematics that connects them: the thermodynamics that says what a mixture will do, the optimisation that chooses what to build, and the control that keeps it running. The results it produces fall into five kinds. First, exact limits and targets: minimum vapour flow in a distillation column (Underwood), minimum utility use of a heat-exchange network (pinch analysis), the geometry of what reactions can reach (attainable region), the critical dimensionless number for a thermal explosion (Frank-Kamenetskii). Second, classifications and topological constraints (residue curve maps of azeotropic mixtures). Third, hardness results for the design problems (heat-exchanger network synthesis and the pooling problem in refineries are NP-hard). Fourth, stability and guarantee results for control (dissipativity-based economic model predictive control). Fifth, numerical algorithms with proofs (global stability test for phase splitting; moment closure for crystal populations). The sharpest open gaps are in the step from ideal to real: minimum energy for non-ideal mixtures, a gap-certified flowsheet, global optimisation of rigorous models at plant size, and guarantees for control and observers of distributed processes. Unaided I wrote the leaves from my own knowledge by topic, then read five pages (a review of dynamic-operation model predictive control, a paper on intrinsic limits of adsorption cycles, a paper on a branch-and-bound method for process synthesis, a paper on the convex-envelope method for phase equilibrium, and a paper on observers for pharmaceutical dryers) and added what they stated.

## Sources
- S1 | https://arxiv.org/html/2307.03004 | read in full: no (abstract, introduction and the three challenges of dynamic operation, the "open issues" subsections for terminal-constraint, economic and artificial-reference model predictive control; skipped proofs and examples) | overview of model predictive control for dynamic operation, including economic model predictive control | new leaves: 3
- S2 | https://arxiv.org/html/2501.04825 | read in full: no (abstract, introduction, the cycle description, conclusion) | thermodynamic upper limits on adsorption cycles for direct air capture | new leaves: 1
- S3 | https://arxiv.org/pdf/2109.07379 | read in full: no (abstract, introduction, conclusion; skipped algorithm details and four case studies) | homotopy-enhanced branch and bound for strongly nonconvex process synthesis problems | new leaves: 1
- S4 | https://arxiv.org/html/2502.09402 | read in full: no (abstract, introduction, discussion of limitations, start of conclusion) | convex envelope method for phase equilibrium calculations | new leaves: 2
- S5 | https://arxiv.org/html/2206.05983 | read in full: no (abstract, introduction, conclusion) | reduced-order observer for a pharmaceutical fluid-bed dryer | new leaves: 1
- S6 | web search summaries: Underwood and Petlyuk minimum energy (Halvorsen and Skogestad), attainable-region reviews, economic model predictive control reviews (Faulwasser, Gruene, Mueller) | read in full: no (search summary) | pages from hosts that do not open here | new leaves: 4

## Result leaves
### R: Underwood minimum vapour flow: for a multicomponent ideal mixture with constant relative volatilities, constant pressure and constant molar flows, the minimum vapour flow needed to split a feed into specified products at an infinite number of stages is given in closed form through the roots of the Underwood equation; for the generalised Petlyuk arrangement (all components separated into pure products) the minimum energy equals that of the most difficult split inside it, expressed by the common Underwood roots
- topic: ENG.chemical.separation-processes-and-distillation
- status: proven
- detail: Underwood (1948); Halvorsen and Skogestad (2003 and later, including a 2025 extension to liquid-only transfer in dividing-wall columns). From a search summary only. A finite-stage column typically needs about 10 percent more energy.
- type: closed-form lower bound for a designed system under idealisations
- used: shortcut design in process simulators
- mark: in source
- source: S6

### R: Conjecture that the generalised Petlyuk arrangement needs the least energy among all adiabatic distillation configurations (no internal heat exchange), for ideal mixtures and any number of components
- topic: ENG.chemical.separation-processes-and-distillation
- status: open
- detail: Halvorsen and Skogestad state it as a conjecture (search summary). Missing: a proof, or a counter-example; and, for the larger question V-088 asks, a lower bound that also covers membranes and heat integration.
- type: optimality conjecture over a class of designs
- used: not used
- mark: in source
- source: S6

### R: Minimum energy of multicomponent separation of strongly non-ideal (azeotropic) mixtures has no closed form; a lower bound valid for all column configurations, as opposed to one configuration, is unknown
- topic: ENG.chemical.separation-processes-and-distillation
- status: open
- detail: The search summary notes that ideal-mixture theory does not carry over and that non-ideal multicomponent separations need simulations of columns with many plates. Missing: an entropy or Gibbs-energy bound tight enough to be useful for a given mixture, and a proof that a stated configuration reaches it.
- type: gap in a lower bound
- used: not used
- mark: in source
- source: S6

### R: Residue-curve maps: for the boiling of an ideal or azeotropic mixture, the numbers of pure-component and azeotrope stationary points (stable nodes, unstable nodes, saddles) satisfy a Poincare-Hopf index relation (Doherty and Perkins, 1979), and the maps of ternary mixtures fall in a finite list of topological classes (Serafimov, Zharov, Matsuyama and Nishimura); the map determines which product splits are feasible at infinite reflux
- topic: ENG.chemical.separation-processes-and-distillation
- status: proven
- detail: From memory; exact counts of classes not stated here. Missing: the classification for four or more components and the extension of feasibility results to finite reflux and to columns with side streams.
- type: topological constraint and classification
- used: used for azeotropic distillation sequencing
- mark: own
- source: prior

### R: Equilibrium theory of adsorption separation: the equations for a multicomponent adsorbent bed with Langmuir isotherms form a hyperbolic system with explicitly solvable Riemann problems (Temple class), so breakthrough fronts and idealised pressure-swing cycles can be found in closed form
- topic: ENG.chemical.carbon-capture-processes
- status: proven
- detail: Rhee, Aris and Amundson (1970s onward), from memory. Missing: a proof that the cyclic steady state of a pressure- or vacuum-swing cycle exists, is unique and is reached by cycle iteration (a search summary says convergence to cyclic steady state is the main computational bottleneck of design loops), and a globally optimal cycle with a proved bound.
- type: exact solution of a model of a designed cycle
- used: used in cycle design for gas separation
- mark: own
- source: S6

### R: Idealised upper limits on adsorption cycles for capturing carbon dioxide from air: derived from the thermodynamic energy balance, the capture efficiency and purity of any temperature-pressure swing cycle are bounded in terms of the sorbent's equilibrium uptake along the cycle path and its heat capacity; it is the change of relative uptake along the path, not selectivity at one point nor working capacity, that sets performance, and starting the cycle cold is favourable
- topic: ENG.chemical.carbon-capture-processes
- status: partial
- detail: S2 (2025); evaluated on 11,660 metal-organic frameworks using approximate uptakes (ideal adsorbed solution theory and simulated Henry constants) and a fitted heat capacity, so the numbers are estimates and the bound is "idealised". A page overturned a belief of mine: I had assumed selectivity and working capacity were adequate screening measures. Missing: proof of tightness, inclusion of mass transfer and pressure drop.
- type: thermodynamic upper bound on a designed cycle
- used: research screening
- mark: in source
- source: S2

### R: Minimum thermodynamic work of extracting carbon dioxide at concentration y from a gas is RT ln(1/y) per mole in the dilute limit (about 20 kilojoules per mole for air at 400 parts per million), independent of the process
- topic: ENG.chemical.carbon-capture-processes
- status: proven
- detail: Second law (Gibbs free energy of mixing); number from memory and approximate. Missing: a bound that includes the finite-rate and contactor pressure-drop penalty, which is what V-096 asks for.
- type: second-law bound
- used: universal benchmark
- mark: own
- source: prior

### R: Attainable region: for a given feed and reaction kinetics, the set of concentration vectors reachable by any network of ideal flow reactors and mixers is convex and satisfies boundary conditions (no reaction vector at the boundary points outward, none in the complement points inward after extension); in two dimensions it can be built constructively from plug-flow and mixed-flow reactors, and for a single reaction the best structure is a mixed-flow reactor followed by a plug-flow reactor
- topic: ENG.chemical.reactor-design
- status: partial
- detail: Horn (1964), Glasser, Hildebrandt and Godorr (1987), Feinberg and Hildebrandt (1997); search summaries of reviews confirm that targets and ideal reactor structures are outputs and that costs are often neglected. Missing: a general algorithm for three or more dimensions and a theory with non-ideal mixing, heat and separation integrated.
- type: geometric characterisation of optimal designs
- used: used for targeting in reactor synthesis
- mark: in source
- source: S6

### R: Thermal explosion criticality: for the steady heat balance of a reacting body with Arrhenius-type heating, in the Frank-Kamenetskii approximation a steady state exists only if the dimensionless parameter delta is below a critical value (0.878 for a slab, 2 for an infinite cylinder, 3.32 for a sphere), above which the body ignites
- topic: ENG.chemical.reactor-design
- status: proven
- detail: Frank-Kamenetskii (1939), Gelfand (1963) for the Liouville-Bratu-Gelfand equation, values from memory. Missing: criteria for finite activation energy, convective boundaries and non-uniform reactivity with a proved safe margin; this is what battery pack and storage safety (V-154) would use.
- type: exact critical parameter for a designed vessel
- used: safe storage and transport
- mark: own
- source: prior

### R: Heat exchanger networks: pinch analysis yields the exact minimum hot and cold utility of any network (the problem is a transportation or linear program), and Euler's relation gives the minimum number of units as streams plus independent loops minus separate components; but synthesis of a network of minimum total annual cost is strongly NP-hard
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- status: proven
- detail: Linnhoff and Hindmarsh (1983); Hohmann (1971); Papoulias and Grossmann (1983); Furman and Sahinidis (2001) for hardness, from memory. Missing: a polynomial approximation with a proved factor and a tight relaxation for the area cost.
- type: exact target plus hardness
- used: pinch analysis is standard industrial practice
- mark: own
- source: prior

### R: Complete flowsheet synthesis from a reaction list with a proved gap to the best design does not exist: strongly nonconvex mixed-integer models with rigorous unit models are solved by local methods or stochastic search, and spatial branch and bound can produce search trees too large to finish
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- status: open
- detail: S3's introduction states this directly (stochastic algorithms give no optimality guarantee; deterministic spatial branch and bound builds huge trees for large strongly nonconvex problems) and proposes a homotopy method that finds the same optimum from different starting points on four published problems, but only as a local search ("the same locally optimal solution"). Missing: a relaxation of rigorous column and reactor models strong enough to close the gap at plant size.
- type: gap in a global-optimality certificate
- used: not used
- mark: in source
- source: S3

### R: Reduced-space global optimisation of flowsheets: relaxations of the output of an algorithm (an implicit function defined by a model solved to convergence) can be built automatically from McCormick relaxations of its steps, with a quadratic convergence of the relaxation gap in the box width
- topic: ENG.chemical.process-synthesis-and-flowsheet-optimisa
- status: proven
- detail: Mitsos, Chachuat and Barton (2009); Scott, Stuber and Barton (2011) for implicit functions; Bompadre and Mitsos (2012) for convergence order; from memory and a hint in a search summary naming the Bongartz and Mitsos flowsheet work. The general facts of McCormick branch and bound are already held as RP-286. Missing: scaling to dozens of units with phase-equilibrium models.
- type: relaxation construction with proved order
- used: academic solvers (MAiNGO)
- mark: own
- source: S6

### R: Pooling problem (blending raw streams through intermediate pools to meet product quality specifications at minimum cost) is strongly NP-hard even for restricted network layouts, and its standard bilinear formulation has no known polynomial approximation with a constant factor
- topic: ENG.chemical.refining-and-petrochemicals
- status: proven
- detail: Alfaki and Haugland (2013) for strong NP-hardness; the statement on approximation is from memory and may be partly wrong. Missing: tight relaxations and an approximation algorithm with a proved factor for common layouts.
- type: hardness result
- used: refinery planning uses local solvers
- mark: own
- source: prior

### R: Exact lumping of reaction networks: for a first-order reaction network, a lumped system of fewer species reproduces exactly the lumped concentrations if and only if the lumping matrix satisfies an algebraic invariance condition (Wei and Kuo, 1969); approximate lumping with an error bound has results for linear systems only
- topic: ENG.chemical.refining-and-petrochemicals
- status: partial
- detail: From memory. Missing: a lumping with proved error bound for nonlinear networks such as cracking and reforming with many hundreds of species.
- type: exact reduction condition, with gap
- used: used in kinetic lumping for refinery models
- mark: own
- source: prior

### R: Economic model predictive control with terminal constraints and strict dissipativity of the economic cost is asymptotically stable at the optimal steady state, and its average performance is no worse than steady-state operation
- topic: ENG.chemical.process-control-and-scheduling
- status: proven
- detail: Diehl, Amrit and Rawlings (2011); Angeli, Amrit and Rawlings (2012), from memory; S1 and a search summary of Faulwasser, Gruene and Mueller state that stability theory is mature in these settings. Missing: see the next two leaves.
- type: stability and performance guarantee for a controller
- used: some industrial use without the proof conditions
- mark: own
- source: S1

### R: Transient and regret guarantees for economic model predictive control: a bound on the loss, relative to the best possible operation, when the optimal mode of operation is not a steady state or periodic orbit and when the cost changes unpredictably online
- topic: ENG.chemical.process-control-and-scheduling
- status: open
- detail: S1 section 5.8: performance guarantees beyond periodic optimal operation remain largely open; transient performance and regret bounds relative to the optimum are practically relevant and theoretically challenging, especially with unpredictable cost changes. A stated limiting factor of terminal-ingredient methods is the cost of the offline design for high-dimensional systems.
- type: performance bound for a controller under uncertainty
- used: not used
- mark: in source
- source: S1

### R: Model predictive control without terminal constraints or cost is stable if the prediction horizon exceeds an explicit bound computed from a controllability growth bound
- topic: ENG.chemical.process-control-and-scheduling
- status: proven
- detail: Gruene and Pannek (2011), listed in S1 as a framework for dynamic operation; from memory for the horizon formula. Missing: bounds for economic costs without turnpike structure and for large distributed processes.
- type: horizon bound for stability
- used: used in teaching and some applications
- mark: in source
- source: S1

### R: Short-term scheduling of multipurpose batch plants (assign tasks to units over time with material balances) is NP-hard, and integration of scheduling with control and design as a mixed-integer dynamic optimisation has no solution method with a guarantee
- topic: ENG.chemical.process-control-and-scheduling
- status: partial
- detail: State-task and resource-task network models of Kondili, Pantelides and Sargent (1993) and Pantelides (1994), from memory. A search summary (Burnak, Diangelakis and Pistikopoulos) names the integration as an open challenge. Missing: strong relaxations and a proof of bounded suboptimality for rolling schedules.
- type: complexity result and gap
- used: used in industry via MILP with heuristics
- mark: own
- source: S6

### R: Doi-Edwards tube model of entangled polymer melts predicts a steady shear stress that rises, reaches a maximum near the inverse of the reptation time, and then falls with shear rate, which implies an unstable flow; the instability is removed in the models with convective constraint release and chain stretch, whose own stability in strong extensional flow is not proved
- topic: ENG.chemical.polymer-processing
- status: partial
- detail: Doi and Edwards (1979); Marrucci and Ianniruberto for convective constraint release; from memory. V-045 asks for a flow law that is thermodynamically consistent and stable. Missing: a constitutive equation for entangled melts for which well-posedness, positivity of the conformation tensor and bounded stress in strong stretching are proved, and which matches data.
- type: instability result and gap
- used: used in molecular rheology
- mark: own
- source: prior

### R: Polymer chain-length distributions: for step-growth polymerisation at extent of reaction p the number-average degree of polymerisation is 1/(1-p) (Carothers), the distribution is the Flory most-probable distribution with polydispersity near 2 at high conversion, and living polymerisation with fast initiation gives a Poisson distribution with polydispersity 1 + 1/(degree of polymerisation)
- topic: ENG.chemical.polymer-processing
- status: proven
- detail: Carothers (1936), Flory (1940s); from memory. Missing: guarantees on sequence and branching distribution for processes with side reactions and recycled streams, as asked in V-058 and V-047.
- type: closed-form distribution
- used: textbook
- mark: own
- source: prior

### R: The tangent plane criterion: a mixture of overall composition z at fixed temperature and pressure is stable (one phase) if and only if the tangent plane to the Gibbs free-energy surface at z lies on or below the surface everywhere; consequently a phase split is the global minimum of Gibbs energy exactly when the tangent plane distance is non-negative for all compositions
- topic: ENG.chemical.thermodynamic-property-models
- status: proven
- detail: Gibbs; Baker, Pierce and Luks (1982); Michelsen (1982), as cited in S4. Guaranteed global methods built on it (interval Newton, branch and bound by Stadtherr, McDonald and Floudas, Mitsos and Barton) are in the introduction of S4 as references. Missing: nothing structural; the difficulty is cost.
- type: necessary and sufficient test
- used: standard in simulators
- mark: in source
- source: S4

### R: Convex envelope method for phase equilibrium: compute the Gibbs-energy graph over a discretised composition space once, take its convex hull, and solve any flash for any feed by a small linear problem; the method determines the number of phases itself, handles vapour, liquid and solid phases, and is deterministic, but its accuracy is limited by the discretisation near phase boundaries (for example near azeotropes) and its cost grows with the number of components (about one second for a ternary full-space flash)
- topic: ENG.chemical.thermodynamic-property-models
- status: partial
- detail: S4 (2025). Missing: an a priori error bound on the phase boundary in terms of the grid and model smoothness, and scaling to many components. A caution in S4: the thermodynamic models themselves are fitted, so a guarantee on the flash does not give a guarantee on the physical mixture.
- type: robust algorithm with discretisation error
- used: research and flowsheet synthesis codes
- mark: in source
- source: S4

### R: Mixing rules that give the correct quadratic composition dependence of the second virial coefficient (statistical-mechanical requirement) can be combined with excess-Gibbs-energy models (Wong-Sandler, 1992), so an equation of state also describes polar mixtures; no mixing rule is known that is thermodynamically consistent over the whole composition and density range with a bound on error
- topic: ENG.chemical.thermodynamic-property-models
- status: partial
- detail: From memory. Missing: the error bound and consistency over all conditions.
- type: consistency condition and construction
- used: used in process simulators
- mark: own
- source: prior

### R: Reduced-order observer with a proved error bound for a distributed continuous pharmaceutical process: a state observer for a dryer modelled by a partial differential equation coupled to algebraic and ordinary equations, built on a model reduced by a structure-preserving method, whose estimation error is bounded by the reduction error
- topic: ENG.chemical.pharmaceutical-and-fine-chemical-manufac
- status: open
- detail: S5 constructs the model reduction (H2-norm method on the bilinear form of the discretised PDE; relative error below 0.3 percent, up to 40 times faster) and an extended Kalman filter observer, and shows convergence by Monte Carlo simulation regardless of initialisation, not by proof. Its introduction notes that data-driven reduction methods typically have no guarantees. Missing: a proof of observer convergence with a bound including the reduction error, for the nonlinear coupled model.
- type: guarantee gap
- used: not used
- mark: in source
- source: S5

### R: Flexibility index and design space: the largest uncertainty region (box or ellipsoid) around the nominal parameters inside which the process can be operated feasibly by adjusting control variables is computed exactly by a vertex-enumeration or mixed-integer formulation for linear constraints, and the problem is nonconvex and hard for nonlinear models
- topic: ENG.chemical.pharmaceutical-and-fine-chemical-manufac
- status: partial
- detail: Swaney and Grossmann (1985), from memory. Missing: an efficient certified computation for nonlinear coupled continuous steps, which is what a quality-by-design guarantee needs (V-099).
- type: exact for linear case
- used: used in pharmaceutical design-space research
- mark: own
- source: prior

### R: Realisable moment sets and quadrature closure for population balances: a sequence of moments of a crystal-size distribution is realisable by a positive distribution if and only if the Hankel matrices are positive definite, and then the product-difference algorithm yields positive quadrature nodes and weights, closing the moment equations (QMOM)
- topic: ENG.chemical.pharmaceutical-and-fine-chemical-manufac
- status: proven
- detail: Hamburger and Stieltjes moment problems; Wheeler (1974); McGraw (1997) for the closure, from memory. Missing: realisability-preserving numerics for processes with nucleation, breakage and agglomeration at proved accuracy, relevant to the crystal clogging problem in continuous flow.
- type: existence criterion plus algorithm
- used: used in crystallisation and aerosol simulation
- mark: own
- source: prior

## Link hints
- Pinch analysis and heat-network hardness with V-003: chemical plants designed with a known gap to the best design (what is exact and what is NP-hard).
- Flowsheet global-optimisation gap with V-100: automatic synthesis from a reaction list needs the missing relaxations.
- Attainable region with V-090: reactor networks with a proved best structure.
- Minimum-energy theory (Underwood, Petlyuk conjecture) with V-088: provably minimum-energy separation systems.
- Adsorption equilibrium theory with V-096: cycle design for carbon capture contactors with minimal pressure drop and energy.
- Thermal explosion criticality with V-154: guaranteed temperature limit in battery packs.
- Economic model predictive control with V-140: process control with proved bounds on cycle time and yield loss in factories.
- Observer gap with V-099: continuous modular drug manufacture with quality guaranteed by design.
- Convex envelope flash with V-195: automatic mapping of a reaction network needs robust phase behaviour to be correct for each guess.
- Doi-Edwards instability with V-045: a stable flow law for entangled polymer melts.
- Chain-length distributions with V-058 and V-047: guaranteed product spec for polymer recycling and sequence drift bounds.
- Moment realisability with V-205: crystals and slurries in flow reactors.
- Pooling hardness with V-003 and V-162: bounds for mixed-integer designs and plans.
- Flexibility index with V-207: multistep continuous synthesis checked on paper to fit together.

## Impressions
The most transferable results are the ones that give a target with an exact value and a known set of assumptions (Underwood, pinch, attainable region, the thermal-explosion criterion), because each is the starting point of a stronger result when its assumptions are relaxed: non-ideal mixtures for distillation, non-ideal mixing for reactors. The opposite kind, hardness proofs (heat-exchanger synthesis, pooling, batch scheduling), tells where a polynomial guarantee should not be expected. A page contradicted a belief of mine on selectivity and working capacity as adsorbent measures. The weakest area is guarantees for controllers and observers of distributed processes: the cited papers rely on simulation for convergence.

## Not covered
Membrane separation theory, crystallisation kinetics beyond moment closure, catalysis design, electrochemical engineering, safety instrumented systems, life-cycle analysis, microreactor design, distillation dynamics and control stability, supercritical fluids.
