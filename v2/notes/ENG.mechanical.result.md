# ENG.mechanical: Mechanical engineering (result pass)

## Before reading
Mechanical engineering theory is mostly stated as optimal-shape and certificate results about designed objects. For structures the classical results are bounds that turn a found equilibrium into a proof of safety (limit analysis, shakedown), exact optimal layouts (Michell trusses), relaxations of shape optimisation by composites, and theory of locking and instability in finite elements. For fluids it is closed-form optimal shapes (Sears-Haack body, elliptic wing, Stokes-flow bodies), stable discretisations, and an incomplete mathematics of turbulence models. For heat it is existence and criticality theorems (thermal runaway), optimal fins and branched networks. For mechanisms it is classification and counting results (Kempe universality, up to 40 positions of a Stewart platform, overconstrained linkages) and certified algorithms for singularity-free workspace. For manufacturing it is geometric decidability and hardness results: whether a part can be cast in a two-piece mould, whether an assembly can be taken apart by translations, how hard a milling path is, stability of cutting vibration. Vehicles and refrigeration contribute control theorems: shortest paths for cars, platoon string stability, extremum seeking, hybrid-vehicle optimal energy split. Acoustics gives causality bounds on absorbers, tuned damper formulas and wave-number-explicit finite element theory. Most guarantees assume an ideal model; the open problems are guarantees that survive uncertain parameters, imperfections and floating-point arithmetic.

## Sources
- S1 | https://hal.sorbonne-universite.fr/IMJ/hal-04821252v1 | read in full: no | certified kinematic tools for parallel robots (2025), abstract only through search | new leaves: 1
- S2 | https://arxiv.org/pdf/cs/0203025 | read in full: yes for the definitions, lemmas and the first cases of the proof (about three of five pages) | Bremner and Golynski 2002, sufficiently fat convex polyhedra are not 2-castable | new leaves: 1
- S3 | https://arxiv.org/abs/2009.12369 | read in full: no (abstract only) | Agarwal, Aronov, Geft, Halperin: connected assembly partitioning is NP-complete even for unit squares; fixed-parameter algorithm | new leaves: 1
- S4 | https://people.tamu.edu/~guermond/PUBLICATIONS/guermond_oden_prudhomme_JMFM_2004.pdf | read in full: no | review of the mathematics of large eddy simulation, search summary only | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Kempe%27s_universality_theorem and https://arxiv.org/abs/2502.16855 | read in full: yes for the Wikipedia article (short), abstract only for the arXiv paper | Kempe universality: statement, history, impracticality of the construction; Miranda 2025 polyhedral generalisation | new leaves: 1
- S6 | https://link.springer.com/content/pdf/10.1007/s11431-019-1469-1.pdf and the Duffin optimal fin discussion | read in full: no | optimal fin shape and constructal heat sinks, search summary only | new leaves: 1
- S7 | https://eprints.whiterose.ac.uk/3397/1/gilbertm1.pdf | read in full: no | layout optimisation and Michell trusses; statically determinate optimum for a single load, search summary only | new leaves: 1
- Network note: this note was first written when arxiv.org was blocked, from search summaries and memory; after the coordinator opened a host list, pages S2, S3 and S5 were fetched by curl (WebFetch still failed on arxiv.org) and the matching leaves revised. Only S2 and the Wikipedia page were read beyond the abstract. Leaves marked "own" come from memory and were not re-checked. About ten searches were run for this subfield, slightly over the budget of eight, because several returned little.

## Result leaves
### R: Michell truss theory. For a single load, a fixed material volume and a given region, the lightest bar frame (truss) with given allowable stress is given by a field of orthogonal curved bars whose strain field is compatible with a virtual displacement (Michell 1904); a numerical linear-program version over a dense set of candidate bars converges to it, and the single-load optimum can always be taken statically determinate.
- topic: ENG.mechanical.structural-mechanics-and-finite-elements
- status: proven
- detail: Michell 1904; Hemp 1973; Gilbert and Tyas 2003 (layout optimisation as a convex linear program). Multiple load cases were a long-open extension, partly solved by recent stress-based extensions; buildability constraints make the problem non-convex.
- type: global optimum by convex dual certificate
- used: truss and bridge concept design; not used for 3D solid structures
- mark: in source
- source: S7

### R: Limit analysis bounds. Lower bound: if a stress field exists that is in equilibrium with the loads and nowhere exceeds the yield limit, the structure will not collapse. Upper bound: if a failure mechanism's work by loads exceeds its dissipation, collapse occurs. For a perfectly plastic material the two bounds meet at the true collapse load, and both are computed by convex (second-order cone) optimisation.
- topic: ENG.mechanical.structural-mechanics-and-finite-elements
- status: proven
- detail: Drucker, Greenberg, Prager 1951; computational form by Andersen and others 2000s. Assumes ideal plasticity and small displacements; the bound is lost with softening and large deformation.
- type: certificate: a feasible equilibrium inside the strength limit implies safety
- used: limit state design in civil and pressure vessel codes
- mark: own
- source: prior

### R: Melan's shakedown theorem. If there is a time-independent self-equilibrated residual stress field such that its sum with the elastic stress from every load in the stated load range stays within the yield limit, then the structure under repeated loading never ratchets and ends in purely elastic response; the converse (Koiter) is the kinematic bound.
- topic: ENG.mechanical.structural-mechanics-and-finite-elements
- status: proven
- detail: Melan 1938, Koiter 1960. Gives a convex test for low-cycle failure that needs only the load range, not the load history. Does not cover high-cycle fatigue (crack growth) or creep.
- type: certificate for all load histories in a range
- used: pressure vessel and pavement codes, rolling-contact design; not used for additive-manufactured parts
- mark: own
- source: prior

### R: Relaxation of compliance minimisation. The problem of distributing a fixed amount of material to make a structure as stiff as possible under a given load has in general no optimal shape, but it has an optimum once fine-scale composites are allowed: rank-N laminates of the material and void attain the optimal energy, and the optimal composite design problem is convex in the free-material form.
- topic: ENG.mechanical.structural-mechanics-and-finite-elements
- status: proven
- detail: Kohn and Strang 1986; Francfort and Murat 1986; Allaire and Kohn 1993; Kocvara, Zowe, Nemirovski 2000 for the convex free-material formulation. Missing: a manufacturable shape that reaches the bound; the penalised designs used in practice (SIMP) carry no such guarantee.
- type: relaxation by composites
- used: topology optimisation software uses penalisation instead; free-material design in composite laminates
- mark: own
- source: prior

### R: Locking-free plate and shell elements. For the Reissner-Mindlin plate, mixed finite elements (MITC family, Arnold-Falk) converge with error bounds independent of the plate thickness; for general shells, uniform-in-thickness convergence of the elements in use (MITC shells) is supported by numerical tests but is not proved.
- topic: ENG.mechanical.structural-mechanics-and-finite-elements
- status: partial
- detail: Bathe and Dvorkin 1985; Arnold and Falk 1989 for plates; Chapelle and Bathe for the shell conjecture and benchmark tests. Missing: a proof of thickness-uniform convergence for a general shell element.
- type: uniform convergence of a discretisation
- used: every structural analysis code, plates; shells on the basis of tests
- mark: own
- source: prior

### R: Existence of contact solutions. The frictionless contact problem (Signorini) for an elastic body has a unique solution, found by a variational inequality; with Coulomb friction a solution exists when the friction coefficient is small enough, and uniqueness is open.
- topic: ENG.mechanical.structural-mechanics-and-finite-elements
- status: partial
- detail: Fichera 1964 (Signorini); Necas, Jarusek, Haslinger 1980; Eck and Jarusek 1998 (friction, small coefficient). Missing: existence and uniqueness for realistic friction coefficients, and convergence of contact solvers.
- type: well-posedness
- used: implicit structural solvers, with no guarantee for friction
- mark: own
- source: prior

### R: Pressure-robust discretisation of incompressible flow. A finite element method for Stokes and Navier-Stokes whose velocity error does not depend on the pressure (reconstructing the test functions to be exactly divergence-free) has velocity error bounds independent of the viscosity and of large gradient fields, whereas classical Taylor-Hood elements have an error that grows as viscosity falls.
- topic: ENG.mechanical.computational-fluid-dynamics-for-design
- status: proven
- detail: Linke 2014; John, Linke, Merdon, Neilan, Rebholz 2017 review. Missing: extension to turbulent flow and compressible cases.
- type: error bound free of a bad constant
- used: research codes; not in commercial design codes
- mark: own
- source: prior

### R: Closed-form optimal shapes in flow. (a) A wing of fixed span with an elliptic lift distribution has the least induced drag (Prandtl); with a bound on the root bending moment the optimum lift distribution is bell-shaped with larger span. (b) In Stokes flow the minimum-drag body of given volume has pointed ends with a 120 degree angle (Pironneau 1973). (c) In linearised supersonic flow the minimum wave drag body of given length and volume is the Sears-Haack body.
- topic: ENG.mechanical.computational-fluid-dynamics-for-design
- status: proven
- detail: Prandtl 1920s; Jones 1950 (bending constraint); Pironneau 1973; Sears 1947, Haack 1941. All rest on linear models; no analogous exact optimum is known for separated or turbulent flow.
- type: exact optimum for a simplified model
- used: aircraft wing design benchmarks and concept studies
- mark: own
- source: prior

### R: Turbulence modelling mathematics. Regularised models of large eddy simulation (Leray, approximate deconvolution, Lagrangian-averaged alpha) have existence, uniqueness and regularity of strong solutions and a proved bound on modelling error for homogeneous turbulence; no complete mathematical theory for the models used in engineering (Smagorinsky, dynamic, Reynolds-stress closures) exists, and no a priori error bound for separated flow near walls is known.
- topic: ENG.mechanical.computational-fluid-dynamics-for-design
- status: open
- detail: Guermond, Oden, Prudhomme 2004 review; Layton and co-workers on approximate deconvolution; a 2024 note bounds data-driven closure error and finds exponential growth with rollout time. Missing: error bound for wall-bounded separated flow under any closure.
- type: well-posedness and modelling-error bound
- used: no use for design guarantees
- mark: in source
- source: S4

### R: Thermal runaway threshold (Frank-Kamenetskii). For heat conduction with heat generation increasing exponentially with temperature in a body of given shape, a steady temperature exists if and only if a dimensionless parameter (heat generation rate times size squared) is below a critical value, with known critical values for slab, cylinder and sphere; above it no steady state exists and the temperature runs away.
- topic: ENG.mechanical.heat-transfer-and-thermal-management
- status: proven
- detail: Frank-Kamenetskii 1939; Gelfand 1963 for the mathematical problem (existence of a critical value, minimal solution branch). Exact for the single-reaction model; no corresponding bound for coupled multi-layer devices with changing material properties.
- type: threshold with exact value
- used: chemical storage and battery safety rules of thumb
- mark: own
- source: prior

### R: Optimal cooling fin shape and branched networks. For a single fin with given volume the optimum shape is a concave profile found exactly (Duffin 1959, equivalent formulations); for transport of heat or fluid from a volume to a point with a cost that grows slowly with flow (concave cost), an optimal branching network exists, and Steiner-tree-like structures minimise cost.
- topic: ENG.mechanical.heat-transfer-and-thermal-management
- status: partial
- detail: Duffin 1959; Xia 2003; Maddalena, Morel, Solimini 2003; Bernot, Caselles, Morel for branched transport. Missing: proof of the best heat exchanger or cold-plate layout for real conduction and convection coupling; constructal-law claims are numerical comparisons and not theorems.
- type: existence of optimal network
- used: pin fins and microchannel layouts designed by search; not by these theorems
- mark: in source
- source: S6

### R: Rayleigh step bearing. Among all film thickness profiles for a one-dimensional slider bearing with given minimum thickness and fixed length (Reynolds lubrication model), the load capacity is greatest for a stepped profile with a particular ratio of step position and height ratio.
- topic: ENG.mechanical.tribology-and-wear
- status: proven
- detail: Rayleigh 1918 (step bearing); calculus of variations proofs; Reynolds equation with cavitation is a variational inequality with unique solution (Cimatti and others). Missing: optimal texture for real two-dimensional surfaces with wear.
- type: exact optimal profile
- used: thrust bearings and surface texture design
- mark: own
- source: prior

### R: Kempe universality. Every bounded part of a plane algebraic curve is traced by some joint of a planar linkage of rigid bars (rotating about hinges); in three or more dimensions, polyhedral linkages are also universal with an embedded (non-self-crossing) construction.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Kempe 1876 (his proof was flawed; Kempe himself said the method would not be practical because of the complexity of the linkwork); first complete proof by Kapovich and Millson 2002; embedded (non-self-crossing) version by Abbott and co-authors 2016; Miranda 2025 states the result for semi-algebraic sets and polyhedral linkages in dimension three and above (abstract read). The constructions use huge numbers of bars; Kempe's call for the simplest linkage for a given curve is still open in general.
- type: universality of a mechanism class
- used: not used in practice
- mark: in source
- source: S5

### R: Number of positions of a Gough-Stewart platform. The forward kinematics of the general six-legged platform (find the position of the platform from the six leg lengths) has at most 40 complex solutions, and this number is attained (with 40 real solutions found by computer for specific designs).
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Raghavan 1993 (40 complex solutions generic), Husty 1996 (a degree-40 univariate polynomial), Dietmaier 1998 (40 real solutions). Certified algorithms to tell which of them are reachable inside the workspace without singularity exist only for restricted classes.
- type: exact count and algorithm
- used: parallel-robot kinematics software
- mark: own
- source: prior

### R: Certified singularity-free workspace. For a parallel mechanism with given parameter uncertainty, interval analysis and symbolic computation can certify that a stated region of the workspace has no singular position and compute the largest such circle or sphere; the algorithms scale to three degrees of freedom and become very expensive for six.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: partial
- detail: Merlet; Kaloorazi, Masouleh, Caro 2014; Le, Rouillier, Rance, Chablat 2025 (certified tools, with a control rule keeping the robot inside the certified region). Missing: a polynomial-size certificate for the six-degree-of-freedom case.
- type: certified computation of a safe region
- used: design of a few parallel kinematic machines
- mark: in source
- source: S1

### R: Classification of overconstrained linkages. Four-bar spatial linkages with a single freedom beyond the count of Gruebler (Bennett linkage) are classified; the full list of single-loop overconstrained six-bar (6R) linkages is open, with only some families (Bricard, Wohlhart, Goldberg, Waldron) known.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: open
- detail: Bennett 1903; Bricard 1927; Delassus 1922 for four-bar; Mavroidis and Roth 1995 gave an extended list for 5R and 6R. Missing: a proof that the list of 6R families is complete.
- type: classification
- used: deployable structure and robot design by hand
- mark: own
- source: prior

### R: Nine-point four-bar synthesis. A planar four-bar linkage whose coupler passes through nine prescribed points has exactly 4326 solution families (counted in the complex numbers), found by homotopy continuation, and the count of solutions for fewer precision points follows classical Burmester theory.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Wampler, Morgan, Sommese 1992 (computer-assisted count); Roberts-Chebyshev theorem (three cognate four-bars trace the same coupler curve). Missing: which solutions are real, free of branch defects and singularity.
- type: exact solution count for a design problem
- used: linkage synthesis software
- mark: own
- source: prior

### R: Chatter stability. The cutting process is a delay differential equation with periodic coefficients; the border of stable spindle speeds and depths of cut is computed by approximating the delay map with finite matrices (semi-discretisation, full discretisation), whose convergence as the step shrinks is proved with known rates; certified bounds with uncertain tool dynamics are not available.
- topic: ENG.mechanical.machining-and-numerical-control
- status: partial
- detail: Insperger and Stepan 2002, 2004; Altintas et al. 2008 (surveys); convergence analysis comparisons of the methods; the fast algorithms carry no rigorous enclosure of the true border.
- type: convergent numerical stability test
- used: machining software
- mark: in source
- source: prior

### R: Milling and lawn-mowing paths are hard. Finding the shortest tool path that covers a polygon (with holes) with a tool of given size is NP-hard; constant-factor approximation algorithms exist.
- topic: ENG.mechanical.machining-and-numerical-control
- status: proven
- detail: Arkin, Fekete, Mitchell 2000. Treats a flat tool with no cutting forces; the 3D five-axis case with collision and surface error bounds has no comparable guarantees.
- type: hardness and approximation
- used: pocketing heuristics
- mark: own
- source: prior

### R: Castability. A polyhedron with n vertices can be tested for whether it can be made in a two-part mould (with the two parts pulled apart in opposite directions, the parting surface being a plane) in time of order n squared times log n; there are convex polyhedra, with as few as six vertices, that cannot be cast this way, and sufficiently fat polyhedra cannot be.
- topic: ENG.mechanical.metal-forming-and-casting
- status: proven
- detail: Bose, Bremner, van Kreveld 1997 (test in time of order n squared log n; a 12-vertex convex counterexample found by exhaustive computer search); Majhi, Gupta, Janardan (six vertices); Bremner and Golynski 2002 prove that a convex polyhedron in general position that fits between two concentric spheres with radius ratio below 1.07 cannot be made from two cast parts (volume argument: a castable piece has volume at most its mould-face area times its thickness). Missing: decision rules for curved parts and moulds with cores and undercuts.
- type: decision algorithm and counterexample
- used: injection mould design software, by search
- mark: in source
- source: S2

### R: Solidification (Stefan problem). The mathematical model of melting and freezing with a moving boundary has a unique weak solution for given data (Kamenomostskaya, Oleinik; Friedman); an open question is a geometric rule that guarantees no isolated pocket of last-to-freeze liquid (shrinkage porosity), for example that the freeze-time field has no local maximum except at feeders.
- topic: ENG.mechanical.metal-forming-and-casting
- status: open
- detail: The existence theory is classical (1960s); the porosity condition is checked by simulation. A precise statement needs a rule linking mould geometry to the local maxima of the freezing time.
- type: well-posedness plus open design rule
- used: casting simulation software
- mark: own
- source: prior

### R: Assembly partitioning. Deciding whether a collection of polyhedra can be separated into two groups by translating one group is NP-complete; with a bounded number of allowed translations it is polynomial; the general ordering of assembly steps is PSPACE-hard even for polygons with few vertices; for polyomino-shaped parts, a 2020 result shows NP-completeness of a connected-subassembly variant.
- topic: ENG.mechanical.assembly-and-factory-layout
- status: proven
- detail: Natarajan 1988; Wilson et al. 1995; Goldwasser and Motwani 1999; Agarwal, Aronov, Geft, Halperin 2020 (abstract read): requiring both subassemblies to be connected makes the problem NP-complete even for unit squares, settling a 25-year-old question of Wilson et al.; plain assembly partitioning by one translation is efficiently solvable, and for polygons in the plane with a subassembly of k parts a fixed-parameter algorithm runs in time of order 2^k n^2. Missing: any structural condition (such as an acyclic blocking graph) that makes the problem easy for real products.
- type: hardness with polynomial special cases
- used: assembly planning heuristics
- mark: in source
- source: S3

### R: Johnson's rule. In a two-machine flow shop (every job visits machine one then machine two) a sequence minimising the total completion time is found by ordering jobs by comparing processing times; for three or more machines the problem is NP-hard.
- topic: ENG.mechanical.assembly-and-factory-layout
- status: proven
- detail: Johnson 1954; Garey, Johnson, Sethi 1976 (hardness). Extensions to buffers and breakdown have no exact rules.
- type: optimal rule and hardness
- used: textbook scheduling; factory systems use heuristics
- mark: own
- source: prior

### R: Dally-Seitz deadlock criterion. A network where packets are routed by a fixed rule is deadlock-free if and only if the graph of dependencies between channels (a channel depends on another if a packet can hold the first while waiting for the second) has no cycle; this gives a design method of routing rules and virtual channels with a proved guarantee.
- topic: ENG.mechanical.assembly-and-factory-layout
- status: proven
- detail: Dally and Seitz 1987; Duato 1993 extended it to adaptive routing. Stated for packet networks; the same structure applies to automated guided vehicles in a factory, but a factory-specific theorem with moving obstacles and breakdowns is not known to me.
- type: local rule that guarantees a global property
- used: chip and data-centre network design; not used for factory transport
- mark: own
- source: prior

### R: Shortest paths for a car. A car that can only go forward turning with bounded curvature has a shortest path between two poses made of at most three pieces, each a circular arc of minimum radius or a straight line (Dubins 1957); when the car can reverse, at most five pieces are needed (Reeds and Shepp 1990). Systems of a car with trailers are differentially flat, so paths can be planned algebraically.
- topic: ENG.mechanical.vehicle-dynamics-and-powertrains
- status: proven
- detail: Dubins 1957; Reeds and Shepp 1990; Boissonnat et al. 1994; Fliess, Levine, Martin, Rouchon 1995 for flatness. Missing: shortest paths with obstacles and with limits on steering rate.
- type: closed-form optimal paths
- used: robot and parking planners
- mark: own
- source: prior

### R: String stability of vehicle platoons. For a platoon with a constant time gap between vehicles and a lag of tau in the engine response, disturbances shrink along the string if the time gap exceeds about twice tau (linear model); a platoon with constant distance and only the preceding vehicle measured is not string-stable for any decentralised linear controller of the usual form.
- topic: ENG.mechanical.vehicle-dynamics-and-powertrains
- status: proven
- detail: Seiler, Pant, Hedrick 2004 (disturbance growth in strings); Ploeg et al. 2011-2014 (time-gap condition). Assumes linear identical vehicles; heterogeneous strings and nonlinear brake limits are not covered.
- type: stability condition for an interconnection of many parts
- used: adaptive cruise control design
- mark: own
- source: prior

### R: Optimal energy split for hybrid cars. For a vehicle with a battery and engine over a known drive cycle, minimising fuel subject to the battery ending at its starting charge is solved by minimising at each instant fuel plus a constant price times battery power (the equivalent consumption minimisation rule), with the constant chosen so the final charge is right; this is optimal under convexity of the engine map.
- topic: ENG.mechanical.vehicle-dynamics-and-powertrains
- status: proven
- detail: Serrao, Onori, Rizzoni 2011 (Pontryagin proof). Optimal for a known cycle only; unknown future driving gives no proved guarantee.
- type: local rule that guarantees a global optimum
- used: production hybrid controllers (adapted)
- mark: own
- source: prior

### R: Extremum seeking. A controller that perturbs a setting with a small sinusoid and follows the measured gradient drives a plant with an unknown static map to the neighbourhood of its optimum, with stability proved by averaging.
- topic: ENG.mechanical.heating-ventilation-and-refrigeration
- status: proven
- detail: Krstic and Wang 2000. The neighbourhood size depends on the perturbation and dynamics; convergence time is slow, and with many variables the theory gives little.
- type: model-free optimisation with stability proof
- used: tuning of chilled water and compressor settings in demonstrations
- mark: own
- source: prior

### R: Causal bound on sound absorbers. For a passive absorber of thickness d backed by a rigid wall, the thickness cannot be smaller than a limit determined by the absorption over wavelength: the integral of the logarithm of one minus the reflection magnitude over all wavelengths is at most a constant times d.
- topic: ENG.mechanical.acoustics-and-vibration
- status: proven
- detail: Rozanov 2000 for electromagnetic absorbers; Yang, Sheng and others 2017 for sound. Assumes linear time-invariant passive materials. The bound is attained only asymptotically; designs that reach it are not known in general.
- type: fundamental limit from causality
- used: absorber and metamaterial design as a benchmark
- mark: own
- source: prior

### R: Tuned mass damper formulas. For an undamped main structure with a small attached mass-spring-damper, tuning the attached frequency to a ratio of one over one plus the mass ratio and damping to a given formula minimises the peak of the frequency response and makes the two peaks equal height (Den Hartog); for a damped main structure an exact closed-form optimum for the peak is known.
- topic: ENG.mechanical.acoustics-and-vibration
- status: proven
- detail: Den Hartog 1947; Asami and Nishihara 2002 (exact solution). Assumes a single mode; many modes and earthquake loads have only numerical designs.
- type: closed-form optimal tuning
- used: skyscraper dampers, bridges
- mark: own
- source: prior

### R: Wave-number-explicit finite element theory for Helmholtz. For the Helmholtz equation at wave number k, the finite element method of fixed polynomial degree loses accuracy because of the pollution effect (error grows faster than the best approximation, and in two or more dimensions this cannot be avoided in the h-version), while the hp version with polynomial degree growing like log k is quasi-optimal under mesh size proportional to 1/k.
- topic: ENG.mechanical.acoustics-and-vibration
- status: proven
- detail: Babuska and Sauter 1997 (unavoidability); Melenk and Sauter 2010, 2011 (hp quasi-optimality, for the scatterer geometries that admit wave-number-explicit stability). Missing: fast solvers (see existing leaf RP-248).
- type: sharp error theory for wave problems
- used: acoustic and vibration codes with rules of thumb for points per wavelength
- mark: own
- source: prior

## Link hints
- Michell trusses and limit analysis with V-276: optimised structural shapes with a checkable equilibrium certificate.
- Michell trusses with V-144: truss layouts are printable by lattice but the convex certificate is lost with printing constraints.
- Shakedown theorem with V-143: a load-range certificate against low-cycle failure of printed parts (high-cycle fatigue is not covered).
- Relaxation of compliance minimisation with V-020 and V-230: laminates reach the bound, and the open task is a printable design reaching it.
- Michell and laminate relaxation with V-087: lightweight shell and lattice designs; relation to buckling is not covered by either.
- Pressure-robust discretisation with V-142: step toward an error bound for flow solvers, still lacking turbulence.
- Turbulence mathematics leaf with V-142 and V-084: no error bound for separated flow exists in any model.
- Thermal runaway threshold with V-132 and V-328: a criticality bound for heat generation in stacked devices and magnets.
- Branched transport with V-153: optimal cooling networks and heat exchanger shapes.
- Certified singularity-free workspace with V-157: states the capability and the gap (six degrees of freedom).
- Kempe universality and overconstrained classification with V-157 and V-019: mechanism design theory that never reached design tools.
- Castability with V-147: a decision rule for moulds, curved parts missing.
- Solidification open rule with V-147: no-isolated-liquid design rule.
- Assembly partitioning hardness with V-149: the guaranteed assembly-sequence capability runs into NP-hardness unless structure is imposed.
- Dally-Seitz criterion with V-150 and V-242: deadlock-free design of vehicle fleets and of lossless Ethernet.
- Johnson's rule with V-140: flow-shop scheduling bounds for factories.
- Chatter stability with V-145: the capability needs certified bounds with uncertain dynamics.
- Milling hardness with V-146: toolpaths with proved surface error and collision freedom.
- Platoon string stability with V-225 and V-015: bounds for many vehicles obeying local rules.
- Extremum seeking with V-155 and V-270: stable model-free tuning of refrigeration and building control.
- Causal absorber bound with V-022: floors on performance for metamaterial design.
- Tuned mass damper with V-278: closed-form damper tuning bears on fatigue life of floating foundations.

## Impressions
The strongest transfers are certificates that replace testing: limit analysis, shakedown, and the Michell dual (a feasible stress field proves a bound). Their weakness is the ideal model: ideal plasticity, linear flow. A result that carries a shakedown-type certificate to printed lattices with random defects, or to cyclic thermal load, would address several capabilities at once. Counting and decidability results (Stewart platform, nine-point synthesis, castability, assembly partitioning) show where computation is hard but few have been turned into guarantees for real designs. Deadlock-freedom by an acyclic dependency graph looks transferable from networks to factories and fleets, and the string-stability condition from vehicles to other chains of controllers.

## Not covered
No page was read in full. Not covered: combustion, additive-manufacturing process theory (apart from path leaves in the graphics note), gears and cam profiles, rotor dynamics, fatigue-crack growth laws, welding, seals, turbomachinery, aeroelastic flutter theory, wear laws, and reduced-order modelling. Tribology is thin (one leaf). Results from the 2020s were searched for only through search summaries; no new theorem from after 2023 was verified beyond the cited preprints.
