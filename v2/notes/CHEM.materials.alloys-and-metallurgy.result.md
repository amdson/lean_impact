# CHEM.materials.alloys-and-metallurgy: Alloys and metallurgy (result pass)

## Before reading
Alloy and metallurgy theory produces four kinds of result. (1) Exact laws inside a stated model: the Scheil-Gulliver solidification law, the Rosenthal moving-heat-source solution, the Nabarro-Herring creep law, the von Mises count of slip systems. (2) Geometric and variational theorems about microstructure: the Ball-James compatibility theory of martensite and the newer cofactor and extreme-compatibility conditions, the Kohn-Mueller branching law, the Read-Shockley grain-boundary energy, the Frank-Kasper classification. (3) Statements about computing: ground states and equilibria of lattice models, how to build a small periodic cell that imitates a random alloy. (4) Open problems where a design rule is wanted but only correlations exist: hysteresis width, hot-cracking, dendrite spacing, grain-size limits under particles. Already held in the tree for this topic are Cahn-Hilliard coarsening bounds, Ball-James compatibility, JMAK kinetics and an open leaf on reachable microstructures (T-P72); in neighbouring topics the Wulff shape, cluster-expansion ground states, Pirogov-Sinai theory, Kirkendall/Darken and the CALPHAD extrapolation error. I do not repeat those. Unaided list before reading: Scheil-Gulliver; Mullins-Sekerka stability and tip selection; five slip systems; Frank-Kasper phases; Read-Shockley; Mackenzie misorientation distribution and coincidence-site lattices; Kohn-Mueller branching; quasicrystal ground states; Rosenthal; Nabarro-Herring and Coble creep; correlation factor of vacancy diffusion; Zener pinning; Maier-Paape and Wanner spinodal decomposition; Cahn-Hilliard to Mullins-Sekerka limit; solid-solution strengthening theory; hot-cracking criteria; Ellingham limit on scrap refining.

## Sources
- S1 | https://arxiv.org/html/2503.24224v2 (Gu and Feng, lattice parameter engineering with simplified cofactor conditions, revised August 2026) | read in full: no (abstract, introduction, the cubic-to-monoclinic-II section and the conclusion; the cubic-to-tetragonal and orthorhombic derivations and the supplement not read) | cofactor conditions as design rules for reversible martensite | new leaves: 3
- S2 | https://arxiv.org/abs/2611.13816 (Tahseen and Dabade, elastic Landau states, November 2026) | read in full: no (abstract only) | closed stress-free martensite nuclei from simple shear | new leaves: 1
- S3 | https://arxiv.org/abs/2506.04754 (extreme compatibility conditions for compound domains) | read in full: no (abstract only) | conditions removing transition layers at austenite-martensite interfaces | new leaves: 1
- S4 | https://arxiv.org/pdf/2604.20287 (Scardia and Tolotti, Read-Shockley formula for a general Bravais lattice in two dimensions, April 2026) | read in full: no (abstract, introduction and literature review, setting; the construction and proofs not read) | grain-boundary energy from a dislocation model | new leaves: 1
- S5 | https://arxiv.org/pdf/2107.07683 (Shinohara, Seko, Horiyama, Tanaka, special quasirandom structures by decision diagram) | read in full: no (abstract, introduction, conclusion) | exhaustive search for periodic cells imitating random alloys | new leaves: 1
- S6 | https://arxiv.org/pdf/2109.15274 (Ghoussoub et al., alloy composition and additive manufacturability of nickel superalloys) | read in full: no (abstract, introduction, section 2.1 alloys, section 6 conclusions) | cracking criteria in laser powder bed printing; found Clyne-Davies, Rappaz and Kou criteria have only some predictive power | new leaves: 2
- S7 | https://arxiv.org/html/2502.09402v2 (convex envelope method for phase equilibria) | read in full: no (abstract, introduction, conclusion) | tangent-plane and convex-hull computation of equilibria; lists deterministic global methods (Mitsos and Barton 2007) | new leaves: 1
- S8 | https://arxiv.org/abs/cond-mat/9301017 (Miekisz, stable quasicrystalline ground states) | read in full: no (abstract only) | | new leaves: 1
- S9 | https://en.wikipedia.org/wiki/De_Bruijn_torus and https://en.wikipedia.org/wiki/Zener_pinning | read in full: no (de Bruijn torus: opening sections and size table; Zener pinning: pinning-force derivation and the simulation remark) | | new leaves: 2
- Search summary only: one web search on global Gibbs-energy minimisation (results: Otis, Emelianenko and Liu 2017 sampling paper; Snider et al. 2015; Oak Ridge review) | read in full: no (search summary) | said heuristic sampling, not guaranteed global methods, dominates CALPHAD software | new leaves: 0
- Contradicted belief: I expected the cofactor conditions to be the end of the compatibility story. S2 and S3 say they do not guarantee that a closed nucleus can form, and that a stronger set (extreme compatibility) is needed for that. S1 also shows cubic-to-tetragonal transformations cannot satisfy the cofactor conditions at all.

## Result leaves
### R: Scheil-Gulliver law: for a binary alloy solidifying with no diffusion in the solid, complete mixing in the liquid and a constant partition coefficient k, the solid composition at solid fraction f is k c0 (1 - f)^(k - 1), so the last liquid reaches the eutectic composition for any k below 1 and a non-equilibrium eutectic fraction appears even when the equilibrium phase diagram has none; with finite solid diffusion the Brody-Flemings and Clyne-Kurz formulas replace it, and the Scheil law is the upper bound on segregation.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Closed form inside the stated model (Gulliver 1913, Scheil 1942); the segregation bound holds because any back-diffusion only reduces the gradient. Multicomponent versions need numerical integration over a thermodynamic database.
- type: exact law with stated model
- used: yes, inside CALPHAD software to predict non-equilibrium phases and freezing range
- mark: own
- source: prior

### R: Mullins-Sekerka linear stability: a planar solidification front moving at speed V into a melt with temperature gradient G is linearly unstable to ripples of some wavelength exactly when the gradient is below a threshold set by liquidus slope, concentration, partition coefficient and diffusivity (the constitutional supercooling criterion is the long-wave limit; surface tension stabilises short waves).
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Mullins and Sekerka 1964 (from memory, not read); it is a statement about the linearised model only. Nothing in it fixes the final cell or dendrite spacing.
- type: stability threshold
- used: yes, to choose growth conditions for single crystals and directional solidification
- mark: own
- source: prior

### R: Dendrite tip selection: for a needle crystal growing in a supercooled melt, the Ivantsov solution gives a one-parameter family of tip radius and speed; the unique physical member is selected by crystal anisotropy of surface energy (microscopic solvability theory, Kessler-Koplik-Levine, Ben Amar-Pomeau, early 1980s to 1990s). A proof, at the level of a theorem, that the selected speed is given by the solvability condition and that it is stable, is not known; the primary arm spacing in a dense array has no closed-form selection rule at all.
- topic: CHEM.materials.alloys-and-metallurgy
- status: open
- detail: Missing: a rigorous existence-and-uniqueness theorem for steady needle solutions with anisotropic capillarity, and any proved law for the spacing of arrays under a given gradient and speed. Phase-field simulations agree with solvability theory for single tips (from memory, not read).
- type: selection problem
- used: not used outside the field; it is the gap behind process maps for directionally solidified and printed single crystals
- mark: own
- source: prior

### R: Von Mises criterion: an arbitrary small isochoric (volume-preserving) deformation of a crystal needs five independent slip systems; face-centred cubic metals have twelve slip systems and satisfy this, body-centred cubic likewise, but hexagonal close-packed metals with only basal slip have two independent systems and need twinning or non-basal slip, which is why they are hard to form.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Linear algebra on the five-dimensional space of traceless symmetric strains (von Mises 1928, Taylor 1938). Taylor's average orientation factor for random face-centred cubic texture, about 3.06, is a numerical result of the model, not a closed form.
- type: counting theorem
- used: yes, in texture and forming models
- mark: own
- source: prior

### R: Frank-Kasper classification: tetrahedrally close-packed alloy structures (Laves, sigma, A15, mu, and others) are exactly the structures in which every atom has coordination 12, 14, 15 or 16 and all faces of the Voronoi cells are pentagons or hexagons, with the coordination-14, 15 and 16 atoms lying on networks of disclination lines; the reason is geometric frustration: twenty regular tetrahedra around a point do not fit in flat space (five around an edge leave a gap of about 7.4 degrees). The Weaire-Phelan foam is the dual of the A15 structure.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Frank and Kasper 1958, 1959 (from memory, not read); what is not settled is which compositions and size ratios choose which phase. The ideal radius ratio of the Laves phases is the square root of 3/2, about 1.225 (a geometric fact).
- type: classification
- used: yes, to recognise brittle topologically close-packed phases in superalloys and the A15 phases in soft matter
- mark: own
- source: prior

### R: Read-Shockley law in a dislocation model: for two crystal grains with a small misorientation angle theta, the energy of a tilt boundary built from evenly spaced dislocations is of order theta times (A - log theta) times the lattice scale, with A depending on the dislocation core size; an upper bound of this form is proven for a general two-dimensional Bravais lattice (2026), and a matching lower bound and compactness (a limit in the sense of Gamma-convergence) are proven for the square lattice by Lauteri and Luckhaus and a follow-up.
- topic: CHEM.materials.alloys-and-metallurgy
- status: partial
- detail: Missing: a lower bound for general lattices, three-dimensional boundaries, and non-tilt (twist and mixed) boundaries. Read and Shockley's formula dates from 1950; the proofs use semi-discrete models with the core energy as a parameter.
- type: scaling law with matched bounds
- used: not used outside the field
- mark: in source
- source: S4

### R: Misorientation statistics and coincidence lattices: for grains with uniformly random cubic orientations the distribution of the smallest misorientation angle is known in closed form (Mackenzie 1958), with maximum angle about 62.8 degrees; special boundaries have a coincidence-site lattice of index Sigma, which for cubic crystals is always an odd integer, and the rotations producing each Sigma around any axis are listed by a parametrisation by integers (Ranganathan 1966).
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Exact geometry. A converse is open: which boundaries are low in energy in a general five-parameter space (misorientation plus boundary plane), where low energy is observed to correlate poorly with small Sigma.
- type: exact distribution and classification
- used: yes, to count special boundaries in grain-boundary engineering
- mark: own
- source: prior

### R: Cofactor conditions and extreme compatibility: for a cubic austenite and a twinned martensite, the interface is stress-free for every volume fraction of the twins exactly when the middle eigenvalue of the transformation stretch is 1 plus a second equality (the cofactor conditions) and an inequality; for transformation type cubic to tetragonal the conditions can never hold because two stretches coincide, cubic to orthorhombic admits only Type I and II twins (curves in the plane of the largest and smallest stretches), and cubic to monoclinic adds the monoclinic angle as a free parameter and in one variant gives finite admissible regions for compound twins. A stronger set (extreme compatibility conditions) removes transition layers for compound twins as well.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Algebraic reformulation in the eigenspace of the stretch (Gu and Feng, revised 2026); the original conditions are by James and Zhang (2005). The cubic-to-monoclinic-II case (the Zn45Au30Cu25 alloy) has no compound-twin solutions.
- type: design conditions for a designed system
- used: yes, to pick alloy compositions for low hysteresis (Ti-Ni-Cu, Zn-Au-Cu thin films and bulk)
- mark: in source
- source: S1, S3

### R: Closed stress-free martensite nuclei: the cofactor conditions give stress-free planar and curved interfaces but do not guarantee that an interface closes on itself; two-parameter families of deformations exist for which closed, stress-free martensite islands of arbitrary shape sit in austenite (elastic Landau states), the main case being cubic-to-monoclinic-II transformations whose average deformation is a simple shear; such states can also arise in alloys that do not satisfy supercompatibility if hierarchical twinning averages to simple shear.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Tahseen and Dabade, November 2026 (abstract read). The predicted deformation gradients are said to match those reconstructed from observed microstructures; the energy of nucleation including surface and kinetics is not covered.
- type: existence of zero-energy microstructure
- used: not used outside the field
- mark: in source
- source: S2

### R: No theory predicts hysteresis width: the width of the thermal hysteresis of a martensitic transformation correlates with how far the middle eigenvalue of the stretch is from 1 (Cui et al., 2006; the Ti-Ni-Cu thin-film composition spread), and alloys satisfying the full cofactor conditions show near-zero hysteresis and 10^5 to 10^7 cycles of stability; a theorem or calibrated bound giving hysteresis (and fatigue life) as a function of the stretch tensor, lattice parameters and defect density is missing.
- topic: CHEM.materials.alloys-and-metallurgy
- status: open
- detail: Missing: a model of nucleation barrier and interface motion in which the width is derived rather than fitted; a bound on the number of cycles tolerated at a given distance from compatibility. S1 states the aim (design maps in lattice-parameter space) but gives geometric conditions, not a hysteresis law.
- type: quantitative design law
- used: the correlation is used as a search heuristic
- mark: in source
- source: S1

### R: Kohn-Mueller branching law: for a two-variant martensite with a stress-free interface to austenite, the minimum energy of the geometrically linear model on a sample of length L scales as (twin-boundary energy)^(2/3) times (elastic modulus)^(1/3) times L^(1/3) per unit interface area, achieved by twins that refine toward the interface in a branching pattern, and no coarser or finer simple laminate does as well.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Kohn and Mueller 1992, 1994; sharp scaling proven by later work (Conti and others) (from memory, not read). Gives twin spacing as a function of sample size.
- type: scaling law with matching upper and lower bounds
- used: yes, to estimate twin spacing in shape-memory and ferroelectric films
- mark: own
- source: prior

### R: Finite-range lattice models with stable quasiperiodic ground states: there are classical lattice-gas models with translation-invariant finite-range interactions whose unique ground state is quasiperiodic and which stay that way under small perturbation of the two-body potentials; a criterion for stability of non-periodic ground states is given.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Miekisz 1993 (abstract only). The models are artificial lattice gases; whether pair potentials of the kind between metal atoms (smooth, isotropic) can have only quasicrystalline ground states in three dimensions is not known.
- type: existence of designed ground state
- used: not used outside the field
- mark: in source
- source: S8

### R: Aperiodic monotile: there is a single tile (the hat, found 2023 by Smith, Myers, Kaplan and Goodman-Strauss) that tiles the plane but never periodically; for the metallurgy question the missing link is an interaction between atoms or clusters whose ground-state tilings are exactly the tilings by such a tile (matching rules realised as energies).
- topic: CHEM.materials.alloys-and-metallurgy
- status: partial
- detail: The tiling theorem is proven (computer-assisted and hand proofs, 2023, from memory, not read here); the realisation as a physical energy with a gap is not known.
- type: existence plus open realisation
- used: not used outside the field
- mark: own
- source: prior

### R: Exact periodic imitation of a random alloy: the strongest possible special quasirandom structure for a binary alloy at 50 percent and a chosen set of local windows would be a periodic cell in which every pattern of that window occurs equally often (a de Bruijn torus); these exist for several small windows (the 4 by 4 torus for 2 by 2 windows was built explicitly, and one dimensional de Bruijn sequences exist for every window length), but existence for every window shape, lattice and composition is not settled, and in practice cells are found by search (Monte Carlo or exhaustive decision-diagram search over more than 10^12 candidates) and only approximately match random correlations.
- topic: CHEM.materials.alloys-and-metallurgy
- status: partial
- detail: Missing: an existence theorem with cell size for arbitrary cluster shapes on face-centred cubic and hexagonal lattices, with any concentration; and a bound on the error in a property (energy, lattice distortion) in terms of the correlation mismatch.
- type: combinatorial design of a model cell
- used: yes, special quasirandom structures are widely used with density functional calculations of solid solutions
- mark: in source
- source: S5, S9

### R: Computing equilibria with a guarantee: for stoichiometric compounds the equilibrium at fixed temperature and composition is a linear programme (lower convex hull of formation energies) and is exact; with solution phases whose Gibbs energy is non-convex in composition, deterministic global optimisation (interval and branch-and-bound methods, a dual extremum principle by Mitsos and Barton 2007) can certify the global minimum for a given database but cost grows with the number of components, while the convex-envelope method grids composition space and is approximate; commercial codes use sampled starting points and local solvers with no guarantee.
- topic: CHEM.materials.alloys-and-metallurgy
- status: partial
- detail: Missing: a certified-global algorithm that scales to eight to ten components and tens of phases (high-entropy alloy sizes) and returns the answer together with a proof of optimality that a machine could check; the model (the database) is a separate matter.
- type: global optimality certificate
- used: partly; sampling heuristics are standard
- mark: in source
- source: S7

### R: Solidification-cracking criteria have no proved predictive form: the Clyne-Davies, Rappaz-Drezet-Gremaud (a pressure-drop criterion: cavitation occurs when shrinkage and strain draw the interdendritic liquid below a cavitation pressure) and Kou (steepness of the temperature versus square root of solid fraction curve near the end of freezing) criteria each rank some alloys correctly, but on twelve nickel superalloys printed by laser powder bed fusion they have only partial predictive power and miss the effect of composition-dependent stress relaxation near the solidus; a modified Clyne-Davies criterion was proposed.
- topic: CHEM.materials.alloys-and-metallurgy
- status: open
- detail: Missing: a criterion, derived from a stated model of grain-boundary liquid films and creep, that gives a threshold in composition and local cooling rate with an error bound; the paper also finds solid-state (ductility-dip) cracking is a separate mode with no such criterion at all.
- type: threshold rule
- used: used as heuristics when screening printable alloys
- mark: in source
- source: S6

### R: Rosenthal solution: the temperature field of a point heat source of power Q moving at constant speed v on a half-space of conductivity k and diffusivity a, in the steady state, is T - T0 = Q/(2 pi k r) exp(-v (r + x)/(2a)) (r the distance to the source, x along the motion), giving closed forms for melt-pool length and cooling rate on the centreline (about 2 pi k (T - T0)^2 / (Q/v)).
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Rosenthal 1946 (from memory, not read); valid for constant properties and a point source on an infinite body, so a baseline for printing and welding, not for keyholes or thin parts.
- type: exact solution of a model
- used: yes, as a fast estimate in welding and powder-bed printing
- mark: own
- source: prior

### R: Zener pinning limit: particles of radius r and volume fraction f stop grain growth at a grain radius of order 4r/(3f) (Zener-Smith), derived from the maximum drag of a single particle and random placement; simulations and experiments give limiting grain size laws with exponents on f ranging from about 1/3 to 1, and whether any single exponent follows from the model (curvature flow of boundaries with obstacles) is not settled.
- topic: CHEM.materials.alloys-and-metallurgy
- status: open
- detail: Missing: a proven asymptotic law for boundary motion by curvature through a random array of small obstacles, giving the stagnation size as a function of f, with correlation between particles and boundaries accounted for.
- type: scaling law
- used: yes, in design of grain-refined steels and aluminium alloys
- mark: in source
- source: S9

### R: Vacancy diffusion correlation factors: a tracer atom moving by vacancy jumps is correlated with its own previous jump; the correlation factor f in D = f times (uncorrelated value) is exactly 1/3 for the honeycomb lattice and 1/2 for the diamond lattice, and numerically 0.7815 (face-centred cubic), 0.7272 (body-centred cubic), 0.6533 (simple cubic) and 0.4669 (square lattice, two dimensions), with no closed form known for the face-centred cubic and body-centred cubic values; for dilute alloys the five-frequency model (Lidiard, Le Claire) gives solute diffusion in closed form only approximately for the correlation part.
- topic: CHEM.materials.alloys-and-metallurgy
- status: partial
- detail: Values from memory, not read. Missing: exact expressions for the three-dimensional cubic lattices, and an exact treatment of concentrated random alloys (the Onsager matrix), where only self-consistent approximations exist.
- type: exact values with numerical gaps
- used: yes, in interpreting tracer diffusion data
- mark: own
- source: prior

### R: Creep by diffusion: for a polycrystal with grain size d, stress sigma and atomic volume Omega, creep by lattice diffusion through grains (Nabarro-Herring) has strain rate proportional to D_lattice sigma Omega/(k T d^2), and creep by grain-boundary diffusion (Coble) to D_boundary sigma Omega delta/(k T d^3); a coarse-grained design therefore trades off which mechanism dominates by temperature.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Derived for the diffusion model (Nabarro 1948, Herring 1950, Coble 1963). Missing for alloys: a proved bound on the creep rate of a polycrystal with solute drag and precipitates; there are only fitted constitutive laws.
- type: exact scaling law inside model
- used: yes, for grain-size choices in high-temperature alloys
- mark: own
- source: prior

### R: Spinodal decomposition and the Cahn-Hilliard to Mullins-Sekerka limit: starting from small random perturbations of a uniform mixture in the unstable region, solutions of the Cahn-Hilliard equation follow the fastest linear mode for long enough that a pattern with the wavelength predicted by the linear theory appears (Maier-Paape and Wanner, 2000 and later), and, as the interface width goes to zero, Cahn-Hilliard solutions converge to the Mullins-Sekerka free-boundary problem (Alikakos, Bates and Chen, 1994).
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: From memory, not read here. The proofs are for the model equation, not for a real alloy with elasticity and composition-dependent mobility.
- type: derivation of a sharp-interface law
- used: not used outside the field
- mark: own
- source: prior

### R: Strengthening of random solid solutions: for a random alloy the Labusch-Fleischer picture gives strength as a function of solute misfit volume and concentration, and the parameter-free theory of Varvenne, Luque and Curtin (2016) predicts yield strength of random face-centred cubic and body-centred cubic alloys (including high-entropy alloys) from elastic constants and the misfit volumes of each element, matching measurements within tens of percent; no bound controlling the error of such a prediction, and no theory for composition-dependent short-range order effects, exist.
- topic: CHEM.materials.alloys-and-metallurgy
- status: partial
- detail: From memory, not read. Missing: a derivation from a stated atomistic model with a proved error bound; Hall-Petch and Taylor hardening are fitted laws with no rigorous derivation.
- type: predictive model with no error bound
- used: yes, to screen compositions of concentrated alloys
- mark: own
- source: prior

### R: Ellingham limit on refining scrap: elements whose oxides are less stable than iron oxide (copper, tin, nickel, molybdenum) cannot be removed from molten steel by oxidation, so in a closed recycling loop their concentration only grows unless diluted with clean metal; in aluminium, elements nobler than aluminium (iron, copper) likewise cannot be removed by oxidation and the only exits are dilution, a different separation or tolerance by design.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Thermodynamic ordering of oxide stabilities (Ellingham diagrams), from memory. Missing: the design theorem the owner would want, namely a composition window of an alloy that tolerates a stated tramp-element accumulation and still meets a property specification, with a guarantee over cycles of recycling.
- type: impossibility of removal; open design question
- used: yes, in scrap-grade rules
- mark: own
- source: prior

## Link hints
- Cofactor and extreme compatibility conditions with V-1235: the conditions are the "closed-form theory" for reversible shape memory; the missing step is a hysteresis and fatigue law.
- Closed stress-free martensite nuclei with V-1236: elastocaloric alloys designed by microstructure; zero-energy islands are the geometry behind low hysteresis.
- No theory predicts hysteresis width with V-1235: the capability needs this open leaf.
- Computing equilibria with a guarantee with V-1240 (and V-1190): a database that returns error bars needs a certified global minimiser underneath it.
- Computing equilibria with a guarantee with V-029: schedules with a proved phase mix rest on a certified equilibrium and kinetic model (with T-P72).
- Solidification-cracking criteria with V-1232 and V-581: composition and process windows for printing hinge on a proved cracking threshold.
- Rosenthal solution with V-581: fast analytic melt-pool baseline from which a window could be certified.
- Dendrite tip selection with V-1234: single-crystal printing needs a competing-grain-growth law that includes spacing and selection.
- Read-Shockley law and misorientation statistics with V-1243: hydrogen traps and cracks sit on grain boundaries; boundary energy as a function of character would feed immunity prediction.
- Frank-Kasper classification with V-1242: glass-forming rules need frustration and local-order theory; Frank-Kasper is the proven part.
- Ellingham limit on refining scrap with V-1238: an alloy tolerant of tramp copper has to be designed inside the proven limit.
- Special quasirandom structures with V-1240 and V-200: finite cells with proved match to random correlations would give error control to computed phase diagrams of alloys.
- Zener pinning limit with V-029: schedules that reach a target grain size need a proved pinning law.
- Stable quasiperiodic ground states with V-051: programmed assembly of particles into prescribed (including aperiodic) structures needs interaction rules whose only ground state is the target; the lattice-gas result is the existence case.

## Impressions
The most transferable pieces are the compatibility conditions (a design rule in lattice parameters that already yields materials with ten million cycles) and the finite-cell and certified-equilibrium problems, which are algorithmic and checkable. The cofactor theory is also an example of a theory of designed systems where the missing idea is quantitative: hysteresis from geometry. Hot-cracking and Zener pinning are honest open problems where only fitted rules exist. Claims marked "from memory, not read" were not verified in this pass.

## Not covered
Texture and polycrystal plasticity bounds (Taylor, self-consistent), fatigue and fracture, precipitation models (Langer-Schwartz, Kampmann-Wagner), electronic-structure rules for alloys, and corrosion.
