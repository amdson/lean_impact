# CHEM.soft.liquid-crystals: Liquid crystals (result pass)

## Before reading
Liquid crystals are fluids whose rod-like molecules share a common direction, the director, so the material has direction-dependent optics, elasticity and flow. The theory has four layers. Continuum energy theories: the Oseen-Frank energy for a unit director and the Landau-de Gennes energy for a symmetric traceless matrix (the Q-tensor), whose mathematics (existence, limits, defect structure, multiple equilibria in confinement) is a mature branch of the calculus of variations. Exact device-level results from solving the director equations in a cell: the Freedericksz threshold, twisted-nematic optics, bistable states. Geometry and topology of defects and layers: homotopy classification, Pontryagin-Thom surfaces for defect lines, parallel surfaces for smectic layers. Geometric mechanics of liquid crystal elastomers (rubbers with a built-in director) where director patterns program shape change. On top of these sit dynamics (Ericksen-Leslie, Beris-Edwards, active nematics) where the theory is much less complete. The parent note (CHEM.soft.result.md) already holds the Onsager rod result, Oseen-Frank minimisers and their point-defect singular set, the Landau-de Gennes small-elastic-constant limit, the elastomer non-Euclidean-sheet limit, and homotopy classification of defects. This note does not repeat those; it adds designed-system results (thresholds, bistable cells, optics, programmed shape) and the precisely stated open problems that the 2020 to 2026 sources name.

## Sources
- S1 | https://arxiv.org/pdf/2606.13721 (Islam, Kawaguchi, Ashida, June 2026, controlling defects and probing dynamics in active nematics with deep reinforcement learning) | read in full: no (read abstract, the whole introduction, the reachability-optimality passage and the whole summary and discussion; skipped the lattice Boltzmann methods, training details and appendices) | which positions of a +1/2 defect in a channel are reachable in finite time under patterned activity; what fails in junctions; what is not guaranteed | new leaves: 2
- S2 | https://arxiv.org/pdf/2006.01589 (Feng, Biggins, Warner 2021, evolving complex topography from combining centres of Gaussian curvature) | read in full: no (read abstract, whole introduction, the cone construction and degrees-of-freedom passage for four-fold and connected three-fold intersections, and the whole discussion; skipped the derivation of the hyperbolic interfaces and the pixel-image algorithm details) | exact elastomer sheet constructions from circular director patches; where relaxation and shape selection are not covered | new leaves: 3
- S3 | https://arxiv.org/pdf/2007.02187 (Lavrentovich, Phil. Trans. R. Soc. A 2020, design of nematic liquid crystals to control microscale dynamics) | read in full: no (read summary, the directron and flexoelectric passage, the electrokinetics paragraph, the whole elastomer section including inverse design, the active-matter passages on splay and bend, and the whole conclusion; skipped the plasmonic photoalignment methods and the colloid-dynamics sections) | the mathematical problems in director dynamics that the author says are open; the one vector built from splay and bend that appears in flexoelectricity, elastomer activation and active force | new leaves: 4
- S4 | https://arxiv.org/pdf/2603.01015 (Rajamanickam, Han, Alhinai, Majumdar, March 2026, nematic equilibria in isosceles triangles) | read in full: no (read abstract, the first part of the introduction and the concluding remarks; skipped the asymptotic derivations and numerics) | corner classification of nematic equilibria by angle; multistability; the conjecture of uniqueness | new leaves: 2
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8201031/fullTextXML (Polymers 2021, liquid crystal elastomers for smart robotics, state of the art and challenges) | read in full: no (read the conclusions and outlook only) | the stress-strain trade-off and the missing molecular-to-response theory | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Fr%C3%A9edericksz_transition | read in full: yes (short page; derivation for the twist geometry) | the exact threshold field | new leaves: 1
- S7 | arXiv abstracts only, through the query interface: 1606.06575 (order reconstruction on squares), 0812.3131 (Landau-de Gennes, Oseen-Frank limit and beyond), 1307.8065 (biaxiality in 2D), 2112.03453 (new Landau-de Gennes energy, existence of minimisers) | read in full: no (abstracts only) | five proven statements about Landau-de Gennes minimisers | new leaves: 3
- S8 | no page read for several leaves marked source "prior" (Ball-Zarnescu orientability, Ericksen-Leslie and Beris-Edwards well-posedness, DeSimone-Dolzmann relaxation, focal conics, Pontryagin-Thom for defect lines, Pancharatnam-Berry optics); all from memory | read in full: no (memory, not checked against a page) | | new leaves: 7

Something a page contradicted: I expected an exact inverse-design theorem for elastomer shapes (a director pattern for any target surface). S3 and S2 say otherwise: surfaces of revolution can be produced by one-variable director fields (Aharoni, Sharon and Kupferman) and arbitrary shapes only approximately by mesh construction (Aharoni and co-workers), and the same director pattern can actuate into several shapes whose bend energies differ (S2). I also expected active-nematic defect control to have a simple local rule; S1 finds local activity patterns fail at channel junctions (they succeed in free domains), so it needs global patterns or defect-pair creation, and no optimality guarantee exists. And the Landau-de Gennes energy used in physics, when the fourth elastic constant is non-zero, can fail to have a minimiser at all (Ball and Majumdar 2010, via S7), which I had taken to be settled.

## Result leaves
### R: Freedericksz threshold, exact: for a nematic between parallel plates with strong planar anchoring, in the twist geometry with the field perpendicular to the director, the undistorted state is stable below the field E_t equal to (pi over the plate gap d) times the square root of (twist elastic constant over (vacuum permittivity times dielectric anisotropy)), and above it the director distorts continuously (a supercritical pitchfork); the threshold voltage (E_t times d) is independent of the gap. The splay and bend geometries have the same form with the splay or bend constant (with a correction for the bend geometry's coupling when anisotropy is large).
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: Derived by integrating the Euler-Lagrange equation to an elliptic integral and setting its modulus to zero (S6, twist case read; splay and bend forms recalled). Missing for design: threshold and switching time with finite anchoring, flexoelectric terms and director-dependent permittivity in non-uniform cells.
- type: exact bifurcation threshold of a designed cell
- used: used in every nematic display; also to measure elastic constants
- mark: in source
- source: S6

### R: Gooch-Tarry minima for a twisted nematic cell: for a twist of 90 degrees and gap d, birefringence Delta n and wavelength lambda, with u equal to twice d times Delta n over lambda, light leaking through an analyser crossed to the output director has transmission sin squared of (pi over 2 times square root of (1 plus u squared)) over (1 plus u squared), which is zero at u equal to square root of 3, square root of 15 and so on (u equal to square root of (4 m squared minus 1)); the first minimum, d times Delta n equal to (square root of 3 over 2) times lambda, is the design point for a thin, fast cell with the best dark state.
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: Exact in the adiabatic-free (Jones matrix) solution for a uniformly twisted director profile (Gooch and Tarry 1975). Recalled from memory, not read here. Missing: the same closed form for the real, field-distorted profile (done numerically, by the Berreman 4 by 4 method).
- type: closed-form optical design rule
- used: used in the design of twisted nematic displays
- mark: own
- source: prior

### R: The physical Landau-de Gennes energy can lack a minimiser: when the fourth elastic constant L4 is non-zero, the form used in physics is not bounded below on Q-tensors in a way that gives coercivity (Ball and Majumdar 2010), so existence of energy minimisers cannot be proved; a replacement energy density equivalent to the original on uniaxial tensors satisfies coercivity for all Q-tensors, and solutions of the corresponding system approach solutions of the Q-tensor Oseen-Frank system without using energy minimisers (arXiv 2112.03453).
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Both statements are from the abstract of 2112.03453 (S7), not the proof. Missing: whether the replacement density reproduces measured elastic anisotropy and defect structure quantitatively, and an existence theorem for the original physical energy with L4 non-zero in any class of boundary data.
- type: well-posedness of a continuum energy and a repair
- used: not used outside the field
- mark: in source
- source: S7

### R: Order reconstruction on a square (Canevari, Majumdar, Wang 2016): in a square of edge lambda with tangent boundary conditions, there is a Landau-de Gennes critical point with a uniaxial cross of negative scalar order along the diagonals (the well order reconstruction solution), constructed as a saddle of a scalar variational problem; it is globally stable for small lambda and undergoes a supercritical pitchfork bifurcation in the associated scalar problem as lambda grows; the construction extends to the regular hexagon with numerical stability estimates.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Stability for small lambda and the bifurcation are proven for the scalar reduction; the full Q-tensor stability range is numerical (abstract only, S7). Missing: sharp stability thresholds in terms of material constants for the full problem, and in three dimensions (shallow wells).
- type: stable defect-free-in-the-interior state in a confined cell, with a bifurcation
- used: relevant to planar bistable nematic display designs; not used for design thresholds
- mark: in source
- source: S7

### R: Nematic equilibria on isosceles triangles (Rajamanickam, Han, Alhinai and Majumdar 2026): for small triangles and tangent boundary conditions, each vertex is classified by its opening angle as splay, bend or singular (a universal table), and if all vertex angles are below 90 degrees the limiting solution has three splay vertices and an interior minus-one-half defect (the trefoil solution); for large triangles there are four candidate minimisers (three rotated solutions with two splay vertices and one bend vertex, and the trefoil), and for acute apex angles the trefoil is stable for small edge lengths and its interior defect migrates to a base vertex and is expelled as the edge length grows.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Proven or asymptotic in the two limits; the large-domain list of candidates is "not a proof, but simply a construction based on asymptotic arguments and heuristics" (S4, concluding remarks). Missing: a proof that these are all the stable states.
- type: classification of equilibria by domain geometry
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: uniqueness of the trefoil solution on the equilateral triangle for all edge lengths and of the rotated solution on isosceles triangles with wide apex angle. S4 states numerical evidence only; a proof would settle the number of stable states, which sets how many "memory" states a triangular cell offers.
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: The equilibria are minimisers (or critical points) of a reduced two-dimensional Landau-de Gennes energy, a system of two coupled elliptic equations with Dirichlet data. Missing: a uniqueness or a count of solutions as a function of edge length and apex angle, and the corresponding statement for parallelograms and other polygons.
- type: counting solutions of a nonlinear elliptic system
- used: not used outside the field
- mark: in source
- source: S4

### R: Biaxiality at defect cores in two dimensions (Canevari 2013, S7): for the Landau-de Gennes problem on a bounded two-dimensional domain with smooth Dirichlet data, minimisers are maximally biaxial near the singularities (the biaxiality parameter reaches its maximum value 1), and convergence of minimisers in the vanishing elastic constant limit is discussed in a general setting that includes the Landau-de Gennes problem as a special case.
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: From the abstract only. Missing: the three-dimensional analogue for line defects and the structure of the biaxial region in the core as a function of temperature.
- type: structure of the defect core
- used: not used outside the field
- mark: in source
- source: S7

### R: Orientability and lifting: a Q-tensor field of fixed uniaxial order (Sobolev regularity) can be written as a vector field n with Q equal to s times (n tensor n minus identity over three) exactly when a topological condition holds (for example on simply connected domains, Ball and Zarnescu 2011); on domains with non-trivial loops, a line field may not be liftable to an orientable director, which is why half-integer line defects occur in nematics and not in polar fluids.
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: From memory, not read here. Missing: quantitative energy bounds for minimisers with the non-orientable lifting obstruction in three dimensions.
- type: topological obstruction to lifting
- used: not used outside the field
- mark: own
- source: S8

### R: Well-posedness of nematic flow models: global weak solutions of the Beris-Edwards Q-tensor system exist in two and three dimensions (Paicu and Zarnescu 2011 and 2012), and of the simplified Ericksen-Leslie system in two dimensions with partial regularity and uniqueness results (Lin, Lin and Wang); for the Ericksen-Leslie flow in three dimensions finite-time singularity examples have been constructed. Open: global regularity and uniqueness of Beris-Edwards in three dimensions, and any existence theory for the active (activity-forced) Beris-Edwards system in a bounded channel with the anchoring used in microfluidics.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Recalled from memory, not read here. The active-matter case is the one S1 simulates (hybrid lattice Boltzmann solution of the Beris-Edwards equations) without any proof.
- type: existence and regularity of a nonlinear fluid-director system
- used: not used outside the field
- mark: own
- source: S8

### R: Open: reachable-set theory for active nematic defect control. In a channel with homeotropic walls, which positions can a +1/2 defect be steered to within a given time by patterned activity (a spatiotemporal control field in the active stress)? S1 finds, by simulation and random-sampling estimates of reachable sets (10 thousand random control steps), that local activity patterns steer defects in free domains but fail at channel junctions, global patterns open some junction turns, some goals are reachable only by creating a defect pair and controlling the new defect, and a trained reinforcement-learning controller sits on the boundary of the estimated reachable set in free geometry, which is the Pontryagin maximum principle picture for minimum time. A statement with a proof of reachability or of its failure is missing.
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: Reachable sets are under-estimated by sampling (S1 notes defects beyond the estimated hulls "is evidence of strong performance"). Missing: a controllability theorem for the controlled Beris-Edwards system with defects (singular set changes topology at pair creation), and a theory that unifies classical and learned control, which S1 says is not available.
- type: controllability and reachability for a nonlinear PDE with topology change
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: certified robustness of defect controllers in active nematics against delay, noise, imperfect anchoring and blurred light patterns. S1 states robustness and experimental feasibility remain open: simulations use ideal rectangular activity patterns and deterministic mean-field dynamics; closed-loop controllers "should be able to compensate for moderate imperfections".
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: Missing: a robustness margin (a bound on tolerated delay and pattern-edge smoothness) with proof, for a feedback law acting on a PDE state observed through a camera. S1's simulations show history-dependent persistent distortions (a guided defect writes high-energy path memory that a later minus-one-half defect partially erases), so the dynamics are not memoryless, and any theorem must account for it.
- type: robust control of a nonlinear PDE
- used: not used outside the field
- mark: in source
- source: S1

### R: Cone construction for liquid crystal elastomer sheets: a thin sheet with a circular director pattern (director along concentric circles, a +1 defect) contracts along the director by a factor lambda and expands across it by lambda to the power minus nu on heating (nu is the optothermal Poisson ratio), so the circumference shrinks by lambda while radii grow by lambda to the minus nu; the sheet can only reconcile this by becoming a cone of opening angle phi with integrated Gaussian curvature 2 pi (1 minus sin phi) concentrated at the tip and zero elsewhere (Modes, Bhattacharya and Warner; S2, S3). Two circular patches meeting along a hyperbolic or elliptical interface (in the flat reference) deform into geometrically compatible cones, and a four-fold intersection (charge minus one) can split into two connected three-fold intersections (charge minus one half each) with total charge preserved.
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: Exact analytic embeddings from a generalised metric compatibility condition (S2). The number of free parameters is two for a four-fold intersection and three for two connected three-fold intersections, which S2 uses to set relative cone heights in an inverse design of a 142 by 37 pixel image. Missing: the same exactness when the sheet is allowed to bend (see the shape-selection leaf).
- type: exact metric construction with degrees of freedom counted
- used: used to design arrays of cones in load lifters and pixel displays at laboratory scale
- mark: in source
- source: S2

### R: Open: shape selection for programmed elastomer sheets. A director pattern fixes the actuated metric but not the shape: the same pattern can actuate into several isometric landscapes with different bending energies (for the three-by-one strip of cones either all three pop the same way or the middle or an end cone pops the other way), and bending relaxation blunts the sharp creases and cone tips that the stretch-only theory predicts (S2 gives the example of a concentric square director field relaxing from a square pyramid towards a circular cone). The missing statement is which of the compatible shapes minimises total energy for a given pattern and thickness, and how a small bias (a twist of the director across thickness, a load) selects one.
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: S2 says the question is returned to in future work with finite element analysis; the sheet-to-metric limit is held in the parent note, but the selection among isometries (the bending-energy tie-break at the next order) is not. S3 notes that Aharoni, Sharon and Kupferman removed the up-or-down bulging degeneracy by a twist of the director between top and bottom surfaces.
- type: energy minimisation among isometric immersions of a prescribed metric
- used: not used outside the field
- mark: in source
- source: S2

### R: Inverse design of shape from director pattern, state of the art: for surfaces of revolution (spheres, pseudo-spheres, tori) a smooth director field depending on one coordinate suffices (Aharoni, Sharon and Kupferman 2014); for an arbitrary target surface, a triangulated mesh is flattened to a two-dimensional mesh whose triangles carry director orientations, and heating produces a surface that approximates the target (Aharoni and co-workers 2018, the example being a face). An exact existence and uniqueness theorem for arbitrary target surfaces, with an error bound, is not stated in S3.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Exact for surfaces of revolution; numerical for general surfaces. Because every director field gives a metric whose two principal stretches are the fixed values lambda and lambda to the minus nu, only target surfaces carrying such a metric are reachable exactly; the characterisation of that set is the missing piece, together with the bending correction.
- type: inverse problem for a metric-programmed sheet
- used: used for laboratory shape-morphing demonstrations
- mark: in source
- source: S3

### R: One vector links flexoelectricity, elastomer activation and active force: the splay-bend vector n times div n minus n cross curl n appears (i) in Meyer's flexoelectric polarisation P equal to e1 n div n minus e3 n cross curl n, whose induced charge density and Coulomb force drive directrons (particle-like solitary waves in electrically driven nematics); (ii) in the out-of-plane force that moves an elastomer coating when order weakens, f equal to m times (n div n minus n cross curl n), with m set by the step-length anisotropy (circular bend raises the coating, radial splay lowers it); (iii) in the active force on a director distortion, where splay condenses pusher swimmers into polar jets and bend guides them.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: S3's central claim is that these three bodies of work share one vector; each use has a derivation at the level of scaling (for example a flexoelectric force of about 5 times 10 to the minus 10 newton for a directron at 50 volts, matching viscous drag) but none a mathematical theory. Missing: a variational or kinetic derivation that treats all three with the same nonlinear equation, and a description of the dynamic three-dimensional director field with anisotropic elasticity, finite anchoring and the electric coupling (dielectric anisotropy, flexoelectricity, ion conductivity anisotropy and surface polarisation).
- type: shared vector field across three phenomena
- used: used qualitatively in design of patterned alignment
- mark: in source
- source: S3

### R: Open: mathematical description of directrons (electrically driven particle-like solitary waves in nematics) and of liquid-crystal enabled electrokinetics (the flow around a particle in a patterned nematic, where the induced charge density is proportional to the director gradient, the anisotropy of conductivity and permittivity and the field, and the velocity around a sphere of radius a is set by balancing the bulk force against viscous drag). S3 says most of these "are still awaiting their detailed mathematical description"; most electrokinetics models freeze the director and ignore its response and charge injection.
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: What is missing is a model in which the director responds to the field through dielectric, flexoelectric and surface-polarisation mechanisms and charge injection is included, with a stated range of validity; a first-principles derivation of the soliton's speed and size is not given.
- type: modelling gap for a nonlinear electro-hydrodynamic soliton
- used: not used outside the field
- mark: in source
- source: S3

### R: Soft elasticity of elastomers by relaxation: the macroscopic energy of a nematic elastomer with the neo-classical (Warner-Terentjev) microscopic energy is its quasiconvex envelope, which has been computed explicitly for a class of rotation-invariant energies (DeSimone and Dolzmann 2002), and it predicts a stress plateau (a range of imposed stretch with almost no stress) and fine stripe domains, in agreement with experiment.
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: From memory, not read here. Missing: the relaxed energy for thick sheets with spatially varying director and the dynamics of the stripe domains (which explain the slowness of some actuators).
- type: relaxation of a non-convex elastic energy to an explicit effective energy
- used: used to explain soft elasticity; not used to design actuators
- mark: own
- source: prior

### R: Open: molecular-recipe-to-response theory for liquid crystal elastomer actuators. S5 states there is a trade-off between actuation stress and actuation strain, that "there are still many doubts about the basic understanding of the relationship between molecular arrangement and action property", and that mass production is unsolved. A precise form: given crosslink density, mesogen shape and order parameter, a theorem or calibrated bound for the maximum work per cycle (stress times strain) and the response time.
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: The neo-classical theory gives the shape of the stress-strain-order relation; what is missing is a bound relating stress and strain at fixed network, so that the trade-off is a statement rather than an observation, and the effect of fillers that phase separate. S5 is a conclusions-only read.
- type: bound on work per cycle for an active elastomer
- used: not used outside the field
- mark: in source
- source: S5

### R: Smectic layers are parallel surfaces: in a smectic (a fluid stacked in layers of fixed thickness) the layers in the bulk must remain equidistant, so they are parallel surfaces of one another, and the singular set of such a family is its focal set (the surfaces' centres of curvature); with the constraint of layers meeting flat plates the standard singular textures are focal conic domains, built on an ellipse and a hyperbola in perpendicular planes through each other's foci, whose layers are portions of Dupin cyclides; such domains can fill space (Apollonian-type packing of circles and cyclides) at constant layer thickness.
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: Classical geometry (Friedel; Bragg; Kleman). Not read here. Missing: a design theory for arrays of focal conic domains that gives a prescribed lattice of domains and a prescribed optical function (a lens array) from the boundary data, and a minimum-energy ordering of competing domain sizes.
- type: geometric constraint with exact singular set
- used: used in templated micro-lens arrays at laboratory scale
- mark: own
- source: prior

### R: Pancharatnam-Berry phase optics: a thin half-wave retarder whose fast axis lies at angle theta(x, y) to the x axis sends circularly polarised light into the opposite handedness with phase shift twice theta (the sign set by the input handedness), so any desired phase profile phi(x, y) can be written exactly as a director angle pattern theta equal to phi over two; a q-plate with director angle q times the azimuth imparts orbital angular momentum two q, and flat lenses and gratings follow the same rule; the bandwidth limitation (an exact half-wave condition holds at one wavelength) is lifted by stacking retarders with chosen angles (Pancharatnam's achromatic design), the same mathematics as composite pulses.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: The mapping is exact in Jones calculus; recalled from memory, not read. Missing: the minimum number of layers (and the angle schedule) for a given bandwidth and efficiency under a thickness limit, stated as a theorem; for composite pulses the optimal-length result is partial (held as RP-1736).
- type: exact phase-writing construction; bandwidth by composite design
- used: used in commercial patterned-retarder devices (vortex plates, flat lenses)
- mark: own
- source: prior

### R: Open: blue phase (cubic defect lattice) stability and display parameters. The Landau-de Gennes theory predicts cubic blue phases built from double-twist cylinders with disclination networks, and a blue-phase mode display needs no alignment layers; whether a cubic lattice is the global minimiser of the Landau-de Gennes energy in the temperature window where it is observed has no proof, and the engineering condition (a high Kerr constant that lowers the driving voltage) is a question of the material's response function.
- topic: CHEM.soft.liquid-crystals
- status: open
- detail: The cubic-lattice stability statement is from my memory of the Landau theory (Meiboom, Sethna and co-workers), not checked against a page. The display side (15-inch 240 hertz prototype 2008, "driving voltage remains slightly too high") is from the value-pass read of Wikipedia (see value2 note S5). Missing: a rigorous minimisation statement, and a computed relation from molecular constants to the Kerr constant.
- type: phase stability of a defect-lattice phase
- used: not used outside the field
- mark: own
- source: prior

### R: Disclination loops and links in chiral nematics via Pontryagin-Thom: the topology of a nematic director field with defect lines is captured by a surface construction (a Pontryagin-Thom surface, generally non-orientable) whose boundary-like structure encodes the linking of the defects, so the possible knots and links of disclination lines in a chiral nematic and their allowed transformations can be classified (Machon and Alexander 2013).
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: From memory, not read. Missing: for a given knot, a proved construction of a boundary condition (a colloid or a confining surface) that stabilises it, and an energy ordering of competing knot types.
- type: topological classification of defect lines
- used: used to interpret experiments on knotted nematic colloids
- mark: own
- source: prior

## Link hints
- Order reconstruction on squares and polygons with V-835: defect-free layers in a bistable ferroelectric or nematic cell need a stable-state classification
- Freedericksz threshold with V-832: threshold and driving voltage of the blue-phase mode versus conventional modes
- Nematic equilibria on triangles with V-054: designing defect layouts in confined cells needs a count and classification of equilibria
- Cone construction for elastomer sheets with V-053: the exact forward part of exact inverse design
- Cone construction for elastomer sheets with V-830: the metric-compatibility theory is the geometric core; shape selection is the missing piece
- Shape selection for programmed sheets with V-830: names the missing energy-minimisation theorem
- Inverse design state of the art with V-628: thick elastomers actuating with no leftover stress need the inverse step in three dimensions
- Splay-bend vector across flexoelectricity, elastomers and active matter with V-833: the vector is the common input of a predictive model of electrokinetics
- Directron description gap with V-833: names the missing model
- Defect reachable sets with V-829: the stated reachability and guarantee goal
- Robustness of defect control with V-829: the open guarantee against delay and blur
- Reachable-set theory with V-054: steering defects to trap, route or sort particles uses the same control problem
- Molecular-recipe-to-response bound with V-831: the stress-strain trade-off is a bound waiting to be stated
- Soft elasticity by relaxation with V-831: stripe-domain relaxation explains slow actuators and sets a time scale
- Pancharatnam-Berry phase optics with V-989: a per-pixel phase writer; the same exact mapping on a nanostructured pixel
- Pancharatnam-Berry phase optics with V-022: a tolerance statement for the written phase is the natural missing piece
- Pancharatnam achromatic stacking and composite pulses with RP-1736: the same design mathematics in a different field
- Smectic parallel-surface geometry with V-054: layered fluids with designed singular sets as a template for trapping
- Elastomer light-switch actuators with V-606 and V-532: shape from director plus a new photo-switch needs the same metric theory
- Existence of minimisers for the physical energy with V-053: any inverse design uses the energy that may lack a minimiser when elastic constants are unequal

## Impressions
The most transferable pieces are the metric-compatibility constructions for elastomer sheets (an exact theory of how a director pattern programs a metric, with explicit freedom counts) and the Pancharatnam-Berry mapping from director angle to optical phase, because both are exact, designed-system statements that carry over to any "pattern a local axis to write a global function" problem, for example composite materials and metasurfaces. The open problems with the sharpest statements are shape selection among isometries, uniqueness of equilibria in confined cells, and reachability in controlled active nematics. The last is a control-theory problem for a PDE whose singular set changes topology, which is the unusual feature; I did not find a precedent in the sources. The Landau-de Gennes energy form that lacks a minimiser is a reminder that the standard model used by physicists needs a mathematical repair before a prover can use it.

## Not covered
Cholesteric and blue-phase mathematics beyond one open leaf; ferroelectric nematic fluid (S3 notes its 2020 discovery; no theorem found); chromonic and lyotropic phases; active nematic hydrodynamics theory beyond what S1 and S3 state (for example the scaling of the active length and the defect density in active turbulence); light-driven alignment (photoalignment) and surface anchoring theory; colloids in nematics beyond the Euler-characteristic charge (held as RP-324); the molecular simulation results on phase diagrams. Four searches were allowed; one was used for unit 2, none here.
