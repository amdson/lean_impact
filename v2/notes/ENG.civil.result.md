# ENG.civil: Civil engineering (result pass)

## Before reading
Civil engineering theory is about large one-off designed systems that must be shown safe or efficient for all loads in a stated range. Its results come in five kinds. (1) Equilibrium and optimality results for structures: Maxwell-Cremona reciprocity between force diagrams and 3D surfaces, load-path invariants, the force-density method that makes cable-net form-finding linear, and the plastic bounds treated in the mechanical note. (2) Ground and fluid models: well-posedness of poroelastic soil, exact bearing capacity for weightless soil, loss of uniqueness (strain localisation) in soil models, wave-power limits, passivity of wave radiation. (3) Reliability and vibration: modal combination rules, rocking-block overturning, damper placement, structural reliability by design-point approximation, bounds on fatigue damage from random loads. (4) Network and scheduling algorithms: critical path and time-cost trade-off, hardness of resource-constrained scheduling, max-pressure traffic signal control with a proved stability region, the kinematic wave traffic model, equilibrium and tolls, quickest evacuation flows, facility location. (5) Building control and information: monotone thermal models that give comfort guarantees from extreme cases, aggregation of flexible loads, exact and robust geometry for building models. The recurring weakness is that guarantees are proved for idealised models (point queues with unlimited storage, ideal plasticity, linear waves, exact geometry), and the open problems are the same guarantees under realistic limits (finite road storage, imperfect interfaces, floating-point geometry).

## Sources
- S1 | https://arxiv.org/html/2509.01086 | read in full: no (abstract, contribution summary and technical overview read; proofs not) | hardness and online algorithms for precedence-constrained resource scheduling (Das and Sun 2025) | new leaves: 3
- S2 | https://arxiv.org/html/2611.04029 | read in full: no (assumptions, the maximum stability theorem and proof sketch, and the conclusion with research gaps read; the middle review sections not) | review of max-pressure traffic signal control (Asif, Tan, Gayah, Liu, Nov 2026) | new leaves: 2
- S3 | https://www.frontiersin.org/articles/10.3389/fbuil.2022.1034020/full | read in full: no (abstract, introduction and the conclusion table read) | review of concrete 3D printed structural members; table of open problems | new leaves: 1
- S4 | https://par.nsf.gov/servlets/purl/10392553 and National Academies report 23474 chapter 6 | read in full: no | search summary only; simplified liquefaction procedure limits | new leaves: 1
- S5 | https://eprints.whiterose.ac.uk/3397/1/gilbertm1.pdf | read in full: no | layout optimisation (search summary), see also the mechanical note | new leaves: 0
- S6 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7038520/ | read in full: no | fetch returned an empty page; damage identification review known only through the search summary | new leaves: 0
- Network note: curl worked for arxiv.org, and the WebFetch tool did not; one page (S6) came back empty. Leaves marked "own" are from memory.

## Result leaves
### R: Maxwell-Cremona correspondence. A planar frame is in equilibrium under given forces in the plane exactly when its force diagram (a reciprocal figure with each bar's force as a length) exists, and exactly when the frame is the projection of a piecewise-linear surface in space (a polyhedral lifting); a bar in tension corresponds to a convex edge and in compression to a concave one.
- topic: ENG.civil.bridges-and-long-span-structures
- status: proven
- detail: Maxwell 1864 and Cremona 1872 for graphic statics; the lifting statement is due to Maxwell, with modern proofs by Crapo and Whiteley (1993). Maxwell's load-path theorem states that for a truss in equilibrium under fixed loads the sum of force times length over tension bars minus the same over compression bars is the same for every such truss.
- type: duality between equilibrium and geometry
- used: graphic statics and computer-aided form-finding of shells and trusses; not widely in codes
- mark: own
- source: prior

### R: Force-density method. For a cable net or tension structure with prescribed connectivity, fixing for each cable the ratio of tension to length (its force density) makes the equilibrium positions of the free nodes the solution of a linear system, which has a unique solution when the fixed nodes anchor the net.
- topic: ENG.civil.bridges-and-long-span-structures
- status: proven
- detail: Schek 1974; Linkwitz. The choice of force densities that give a desired shape and also a feasible material use is open for general nets.
- type: linearisation of a form-finding problem
- used: cable roofs and tents
- mark: own
- source: prior

### R: Torsional instability of suspension bridges. Nonlinear models of a deck on hangers (hangers slack under compression) show that small torsional motions can grow by energy transfer from vertical to twisting modes; no accepted theorem gives, for a given bridge design and wind speed, a rigorous criterion on whether such a transfer can happen.
- topic: ENG.civil.bridges-and-long-span-structures
- status: open
- detail: Lazer and McKenna 1990 (multiple periodic solutions of a hanger model); Gazzola, Falocchi and co-workers 2015 (fourth-order plate model explaining torsional oscillations). A precise statement would specify the plate model and a stability threshold with proof.
- type: instability threshold with proof
- used: wind tunnel testing is used instead
- mark: own
- source: prior

### R: Poroelasticity (Biot) well-posedness. The coupled equations for deforming porous soil saturated with water (Biot's consolidation equations) have a unique weak solution for given loads and drainage conditions, and the classical one-dimensional Terzaghi consolidation is the exact diffusion special case; stable discretisations that keep fluid mass conserved locally and avoid pressure oscillation at the start of loading are known.
- topic: ENG.civil.geotechnical-engineering-and-foundations
- status: proven
- detail: Biot 1941; Showalter 2000 (existence, uniqueness); Phillips and Wheeler 2007 and later for locally conservative schemes. Missing: well-posed models with large strains and liquefaction.
- type: well-posedness plus stable discretisation
- used: settlement prediction in practice by simplified methods; full codes in research
- mark: own
- source: prior

### R: Prandtl's bearing capacity. For a strip footing on a weightless cohesive-frictional soil the collapse load is exactly the cohesion times a factor from a slip-line field (equal to 2 plus pi for undrained soil); with soil weight the third factor has no closed form but matching numerical lower and upper bounds from limit analysis agree to a small percentage.
- topic: ENG.civil.geotechnical-engineering-and-foundations
- status: partial
- detail: Prandtl 1920, Reissner 1924; Martin 2005 (characteristics method); Sloan 2013 (bound computation). Missing: closed-form or certified value of the weight factor; three-dimensional footing shapes and layered soils are only bounded numerically.
- type: exact solution plus certified bounds
- used: all foundation design codes
- mark: own
- source: prior

### R: Localisation criterion for soil models. A rate-independent elastoplastic soil with non-associated flow loses uniqueness before peak strength, and a band of concentrated strain can form when the determinant of the acoustic tensor (the stiffness restricted to a plane) becomes zero in some direction; once softening begins the boundary value problem loses well-posedness and finite element results depend on the mesh unless a length scale is added (gradient or nonlocal models).
- topic: ENG.civil.geotechnical-engineering-and-foundations
- status: partial
- detail: Hill 1958; Rudnicki and Rice 1975 (criterion); regularisation results for gradient models. Missing: a proved well-posed model of dynamic liquefaction with a calibration from standard tests; search summaries (S4) show the simplified triggering procedure rests on clean-sand case histories and is questionable for other regions and for fines.
- type: loss of well-posedness and its repair
- used: research constitutive models; design uses empirical charts
- mark: in source
- source: S4

### R: Complete quadratic combination. For a linear structure under ground motion modelled as a stationary random process with a smooth spectrum, the expected peak response is estimated from modal peaks by combining them with correlation coefficients that depend on mode frequency ratio and damping; the rule is exact for white-noise excitation and good for broad spectra.
- topic: ENG.civil.earthquake-engineering
- status: proven
- detail: Der Kiureghian 1981. Not exact for closely spaced modes under narrow-band excitation or for nonlinear response.
- type: combination rule from random vibration
- used: response-spectrum analysis in all seismic codes
- mark: own
- source: prior

### R: Rocking block overturning. A rigid block of width 2b and height 2h resting on rigid ground overturns under a constant ground acceleration pulse only if the acceleration exceeds g times b over h, and for a given pulse acceleration the larger of two geometrically similar blocks is more stable (size effect); exact overturn criteria for sine pulses are known; impact energy loss is described by a coefficient of restitution that depends on slenderness.
- topic: ENG.civil.earthquake-engineering
- status: partial
- detail: Housner 1963; Zhang and Makris 2001. Missing: an overturning criterion for stacked blocks, masonry arches, and 3D motion with sliding.
- type: closed-form safety threshold with scale effect
- used: heritage structure assessment, equipment anchoring
- mark: own
- source: prior

### R: Optimal damper placement in a shear building. For a multistorey shear building with added viscous dampers of given total size, the placement that minimises the largest interstorey drift in the sense of the transfer function can be found by an algorithm of sensitivity-based redesign, which converges in practice to a design with uniform maximum drift in all storeys.
- topic: ENG.civil.earthquake-engineering
- status: partial
- detail: Takewaki 1997 and later; convergence is shown by examples, with proofs only for restricted models. Missing: a proof of global optimality and extension to nonlinear structures.
- type: optimal design algorithm with partial proof
- used: dampers in tall buildings, by search
- mark: own
- source: prior

### R: Reliability by design point. For a structure whose failure region has a smooth boundary in standard normal space, the failure probability is asymptotically exactly the probability computed by a hyperplane (first order) or a paraboloid (second order) at the point nearest the origin when the distance beta grows, with an error bound that goes to zero.
- topic: ENG.civil.earthquake-engineering
- status: proven
- detail: Hasofer and Lind 1974; Breitung 1984. The asymptotics hold for single failure modes; with several modes, rare random fields and non-smooth boundaries only simulation methods (subset simulation) carry statistical, not deterministic, guarantees.
- type: asymptotic exactness
- used: code calibration of partial safety factors
- mark: own
- source: prior

### R: Time-cost trade-off. The critical path of a project network (a directed acyclic graph of tasks) is its longest path and is found in linear time; shortening tasks at linear cost per day to reach a target duration at least cost is solved exactly in polynomial time by a minimum-cost flow, and with discrete choices of speed it is NP-hard.
- topic: ENG.civil.construction-planning-and-scheduling
- status: proven
- detail: Kelley and Walker 1959; Fulkerson 1961 and Kelley 1961 for the linear case; De, Dunne, Ghosh, Wells 1997 for hardness.
- type: exact algorithm and hardness
- used: project scheduling software
- mark: own
- source: prior

### R: Bias of the mean-duration estimate. With random task durations the expected completion time of a project is at least the completion time computed from the mean durations, and the gap can be arbitrarily large; computing the exact distribution of completion time is hard (counting-hard).
- topic: ENG.civil.construction-planning-and-scheduling
- status: proven
- detail: Fulkerson 1962 and the Jensen inequality for the lower bound; Hagstrom 1988 for hardness of computing the distribution. Practical bounds (Kleindorfer 1971, Dodin) are not tight.
- type: bias bound and hardness
- used: explains why schedules slip; PERT method still used
- mark: own
- source: prior

### R: Scheduling with a shared resource is hard. For jobs with precedence constraints, durations and resource demands under a resource budget, no polynomial algorithm guarantees a ratio better than a power of the log of the longest job duration unless P equals NP (and a power of log of the number of jobs under a stronger assumption), even with one resource type; a fast constant-factor approximation, long open, is therefore ruled out.
- topic: ENG.civil.construction-planning-and-scheduling
- status: proven
- detail: Das and Sun 2025 (arXiv 2509.01086, also SPAA 2025): the hardness is by chains of short and full-resource jobs; it also links the problem to shortest common super-sequence, so a better ratio than log of the longest job would imply a better ratio for that problem.
- type: inapproximability
- used: shows limits of resource-levelling in construction scheduling
- mark: in source
- source: S1

### R: Online resource scheduling is matched. When jobs are revealed as they become ready, a deterministic algorithm achieves competitive ratio of order the number of resource types plus the smaller of the log of the number of jobs and the log of the longest job; no online algorithm, even with randomisation, can beat the smaller of those two logs, and with three or more resource types none can reach (d minus 1) over 2.
- topic: ENG.civil.construction-planning-and-scheduling
- status: proven
- detail: Das and Sun 2025; independent work by Perotin, Sun, Raghavan. Greedy rules can be much worse. The model has no deadlines, uncertainty in durations or release times.
- type: tight competitive ratio
- used: not used in construction planning
- mark: in source
- source: S1

### R: Preemption gap. For the resource-constrained project scheduling problem, the best makespan with jobs that may be interrupted is conjectured to be at least half of the best makespan without interruption (a ratio below two).
- topic: ENG.civil.construction-planning-and-scheduling
- status: open
- detail: The conjecture was recalled in the search summary; I did not find its resolution. Statement needs checking against the original paper.
- type: bound between two problem versions
- used: not used
- mark: in source
- source: prior

### R: Max-pressure maximum stability. In a network of signalised intersections with queues on each turning movement, the controller that at each step picks the signal phase maximising the sum over movements of (upstream queue minus downstream queue) times saturation flow stabilises the network (queue lengths remain bounded on average) for every demand for which any controller could, and needs only local queue counts and turning ratios, by a Lyapunov drift argument.
- topic: ENG.civil.transport-infrastructure-and-traffic-eng
- status: proven
- detail: Varaiya 2013; extended to cycle-based control (Aggarwal et al. 2018), delay-based and coordinated variants. The proof assumes a store-and-forward model with point queues of unlimited storage, a separate queue per turning movement and no lost time at phase switches (S2).
- type: local rule that guarantees a global property
- used: pilots; commercial signal control rarely uses it
- mark: in source
- source: S2

### R: Max-pressure under realistic limits. Open: a stability region (or a bound on worst-case queues) for max-pressure control when links have finite storage so queues spill back, when lanes are shared among movements, when green changes cost lost time, and when only a fraction of vehicles are sensed; the 2026 review lists these as gaps in the theory.
- topic: ENG.civil.transport-infrastructure-and-traffic-eng
- status: open
- detail: Known: stability is checked by simulation under a few demand scenarios; a cycle-based version needs slightly stronger demand restrictions. Missing: a proof for finite storage and shared lanes.
- type: stability proof under realistic constraints
- used: not covered by guarantees
- mark: in source
- source: S2

### R: Equilibrium traffic and tolls. A user equilibrium (no driver can lower travel time by changing route) minimises a convex potential for separable increasing travel-time functions, so it exists and is computable; with affine travel times the equilibrium costs at most 4/3 of the best possible total time (price of anarchy), the bound being tight; charging each road its marginal congestion cost makes the equilibrium equal the social optimum.
- topic: ENG.civil.transport-infrastructure-and-traffic-eng
- status: proven
- detail: Beckmann, McGuire, Winsten 1956; Roughgarden and Tardos 2002 (4/3 bound); Pigou 1920 (tolls). Missing: guarantees with route choice by many types of user, with uncertainty and dynamics in time.
- type: potential function and bound on loss from selfish choice
- used: planning models and congestion pricing design
- mark: own
- source: prior

### R: Kinematic wave traffic model. The one-dimensional model of traffic as a conservation law (density changes by flow divergence, flow a function of density) has a unique entropy solution for given initial data, the Godunov scheme converges to it, and the cell transmission model is exactly that scheme.
- topic: ENG.civil.transport-infrastructure-and-traffic-eng
- status: proven
- detail: Lighthill and Whitham 1955, Richards 1956; Kruzhkov 1970 (uniqueness); Daganzo 1994 (cell transmission model). The model has no second-order effects such as stop-and-go waves from driver delays.
- type: well-posed model with a convergent scheme
- used: macroscopic traffic simulation and ramp metering
- mark: own
- source: prior

### R: Junction conditions. For roads meeting at a junction, mass conservation does not determine how flow splits and merges; several models (priority, maximising flux, with supply and demand) give different solutions, and no rule of this kind is proved to be the one drivers produce or to give a well-posed, convergent network model for all junction types.
- topic: ENG.civil.transport-infrastructure-and-traffic-eng
- status: open
- detail: Garavello and Piccoli 2006; Coclite, Garavello, Piccoli 2005; existence for specific rules, uniqueness and stability depend on the junction rule. Missing: a rule validated by data and provably well-posed with queue spillback.
- type: well-posedness of a network model
- used: network models use heuristic merge rules
- mark: own
- source: prior

### R: Monotone thermal dynamics. A building's heat balance modelled as a network of thermal capacities and resistances is a monotone system (more heat input or higher outside temperature never lowers any zone temperature), so the highest and lowest possible zone temperatures for any disturbance within given bounds are given by two simulations with extreme disturbances.
- topic: ENG.civil.building-energy-and-climate-control
- status: proven
- detail: standard property of positive (Metzler) systems; used in some robust control papers. Does not hold with humidity, ventilation switching or nonlinear radiation unless extra conditions are added.
- type: extreme-case guarantee
- used: little; comfort guarantees in practice rely on margins
- mark: own
- source: prior

### R: Aggregation of flexible loads. The total power that can be drawn by many thermostat-controlled devices (heaters, cooling, batteries) while each stays within its own constraints is the sum of their individual sets of feasible power profiles; computing this sum exactly is hard in high dimension but it can be bounded from inside and outside by simple shapes (zonotopes, a generalised battery model) with error that is bounded.
- topic: ENG.civil.building-energy-and-climate-control
- status: partial
- detail: Hao, Sanandaji, Poolla, Vincent 2015; Barot and Taylor 2017; Zhao et al. 2017 (zonotope approximations). Missing: tight approximations with a bound that does not grow with the number of devices.
- type: set sum with inner and outer approximations
- used: demand response pilots
- mark: own
- source: prior

### R: Facility location with approximation guarantees. Placing k facilities (shelters, hospitals, depots) to minimise the farthest or the total distance to demand points has polynomial algorithms within factor two of optimal for the farthest distance (tight unless P equals NP) and within a factor under three for the total distance (best known about 2.6, lower bound about 1.7).
- topic: ENG.civil.urban-planning
- status: proven
- detail: Hochbaum and Shmoys 1985; Gonzalez 1985; Cohen-Addad, Grandoni, Lee, Schwiegelshohn 2023 (about 2.6 for k-median); numbers quoted from memory.
- type: approximation guarantee
- used: siting studies by heuristics
- mark: own
- source: prior

### R: Quickest evacuation flows. For a network with arc capacities and travel times, the fastest way to move people from several sources to exits, with flow over time allowed to wait, is found by a polynomial algorithm (quickest transshipment), and time-expanded networks give exact answers for a given time horizon; the number of repeated pieces needed is bounded.
- topic: ENG.civil.urban-planning
- status: proven
- detail: Ford and Fulkerson 1958 (maximum flow over time); Hoppe and Tardos 2000 (quickest transshipment, polynomial). Assumes known capacities with no crowd behaviour, congestion-dependent speed or road failures.
- type: exact algorithm
- used: evacuation planning tools, mostly heuristic
- mark: own
- source: prior

### R: Wave power absorption limit. In linear wave theory a single axisymmetric body heaving in waves of wavelength lambda cannot absorb more power than the wave power carried by a crest width of lambda over 2 pi, whatever its shape or control, and a body that both heaves and surges can absorb up to three times that width.
- topic: ENG.civil.offshore-and-coastal-structures
- status: proven
- detail: Budal and Falnes 1975; Evans 1976; Newman 1976 (the width lambda over 2 pi in linear theory, from the radiation and diffraction properties). The limit assumes linear waves and unlimited motion; real devices are constrained by motion limits and nonlinear drag.
- type: fundamental limit
- used: wave-energy converter benchmarks
- mark: own
- source: prior

### R: Passivity of wave radiation. For a floating body, the force from waves it radiates is a linear passive system (a positive real transfer function), so the memory (convolution) term of the equations of motion can be replaced by a finite-order state-space model that keeps passivity, and then the motion model is stable for any wave input.
- topic: ENG.civil.offshore-and-coastal-structures
- status: proven
- detail: Cummins 1962 (equation); Falnes (energy balance); Perez and Fossen 2008-2011 (identification with passive realisations). Not covered: nonlinear viscous drag and mooring contact.
- type: passivity of a subsystem
- used: marine control and simulation
- mark: own
- source: prior

### R: Narrow-band bound on rainflow fatigue damage. For a stationary Gaussian load process, the expected fatigue damage computed by counting cycles with the rainflow method is at most the damage computed as if the process were narrow-band (every maximum paired with the following minimum of the same amplitude), and at least a lower bound from level crossings; the rainflow count equals the exact decomposition into closed hysteresis loops.
- topic: ENG.civil.offshore-and-coastal-structures
- status: proven
- detail: Rychlik 1987 (rainflow and loops), 1993 (upper bound). Used by spectral fatigue methods for offshore platforms. Missing: tight bounds for non-Gaussian loads and for loads with changing spectrum, and for nonlinear stress-load links.
- type: bound on expected damage
- used: spectral fatigue design of offshore structures
- mark: own
- source: prior

### R: Generalised winding number. For any closed triangle mesh the generalised winding number is 1 inside and 0 outside; for a mesh with holes, gaps or overlaps it is a smooth harmonic function of space, so inside and outside are well defined by thresholding, and Boolean operations of solids stay well defined for imperfect models.
- topic: ENG.civil.building-information-modelling
- status: proven
- detail: Jacobson, Kavan, Sorkine-Hornung 2013; Zhou et al. 2016 for robust Booleans; the harmonic property is a theorem, the choice of threshold for open meshes is heuristic.
- type: robust inside-outside test
- used: geometry processing; not in building model checkers
- mark: own
- source: prior

### R: Exact Boolean operations. Boolean operations on polyhedra (union, intersection, difference) can be carried out exactly in rational arithmetic using Nef polyhedra (a class closed under the Boolean operations and boundary), but it is slow; a fast Boolean method with a proved error bound in floating-point arithmetic does not exist for general curved solids.
- topic: ENG.civil.building-information-modelling
- status: partial
- detail: Bieri and Nef 1988; Hachenberger and Kettner 2005 (CGAL implementation). Missing: floating-point Booleans with guaranteed result, and exact Booleans of curved surfaces in building models.
- type: exact computation versus speed
- used: geometry kernels use tolerances
- mark: own
- source: prior

### R: Stability of the medial axis. A shape's lambda-medial axis (the part of the medial axis of points with a large enough circumscribing ball) changes in a bounded way under Hausdorff-small perturbation of the shape, whereas the full medial axis does not; this gives a robust skeleton from which beam-and-slab analysis models can be derived from solid building models.
- topic: ENG.civil.building-information-modelling
- status: proven
- detail: Chazal and Lieutier 2005. The choice of lambda is manual; no theorem links the skeleton to structural-analysis accuracy.
- type: stability of a geometric descriptor
- used: skeleton extraction research
- mark: own
- source: prior

### R: Capacity model for printed concrete members. Open: a design equation that gives the bending and tension capacity of a 3D printed concrete member from the strength of layer interfaces, the direction of printing, and the reinforcement, with a stated safety margin; current reviews list bond strength between layers, between rebar and printed concrete, and mix variability as unresolved, and note that added strength measured so far is material-level not structure-level.
- topic: ENG.civil.building-information-modelling
- status: open
- detail: Raphael et al. review (2023): reinforcement cannot be placed easily during printing; fibre orientation, layer interlock and printing time interact; standards and equivalence to reinforced concrete need testing. A precise statement needs a failure model of a layered material.
- type: certified design equation for an anisotropic layered material
- used: only architectural and compression elements are printed
- mark: in source
- source: S3

## Link hints
- Max-pressure maximum stability with V-271: states the stability property V-271 wants; the open leaf is the part that is missing (finite storage).
- Max-pressure under realistic limits with V-225: safe learning agents for traffic lights share the missing proof.
- Scheduling hardness leaves with V-064 and V-140: the same inapproximability bears on job and factory scheduling.
- Scheduling hardness with V-297: hard problems of this kind appear in planning with delays.
- Quickest evacuation flows and facility location with V-279: proved properties of a city plan for evacuation time and access.
- Equilibrium traffic and tolls with V-279 and V-271: price-of-anarchy bounds for plans.
- Maxwell-Cremona correspondence with V-276: equilibrium certificates for shapes that engineers can approve and builders make.
- Force-density method with V-276: form-finding made linear.
- Capacity model for printed concrete with V-272: the missing design equation is the capability.
- Prandtl bearing capacity and localisation leaf with V-273: soil failure prediction.
- Narrow-band fatigue bound with V-278: bounds on expected fatigue from random wave loads.
- Passivity of wave radiation with V-278 and V-310: guarantees for the floating-structure model.
- Reliability by design point with V-077 and V-024: failure probability from stated requirements.
- Monotone thermal dynamics with V-270 and V-129: comfort guarantees for building control from extreme-case runs.
- Aggregation of flexible loads with V-161: coordination of many devices as one plant, with bounds.
- Generalised winding number and exact Booleans with V-016 and V-275: robust geometry for model exchange and code checking.
- Medial axis stability with V-269: derivation of analysis models from design models.
- Contracts for buildings: the existing contract-algebra leaves (RP-005, RP-006) bear on V-269.

## Impressions
The strongest transfer is the Lyapunov-drift style of max-pressure: a rule using only local information with a proof that the whole network is stable. It looks transferable to any network of queues (logistics, data centres, factory floors); its weakness, unlimited storage, is the same open problem in each. The inapproximability results for scheduling say that some project scheduling goals cannot be had as guarantees, so the capability must be reframed with structure. Equilibrium certificates (Maxwell-Cremona, limit analysis, thrust networks in the graphics note) are the group most useful for V-276 and V-272. The geometry-robustness leaves are old results that the building model world does not use.

## Not covered
Only three pages were partly read; the rest is from memory. Not covered: concrete creep and shrinkage theory, durability models, wind loading codes, pavement mechanics, tunnel excavation, slope stability beyond the limit analysis in the mechanical note, hydraulics of pipe networks, flood routing, structural health monitoring identifiability (search found no theorem; the PMC page returned empty), earthquake ground motion prediction, and architecture design grammar. Urban planning is covered through network algorithms only; Schelling-type segregation theory and land-use models were left out as models of nature.
