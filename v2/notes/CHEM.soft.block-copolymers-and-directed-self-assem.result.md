# CHEM.soft.block-copolymers-and-directed-self-assem: Block copolymers and directed self-assembly (result pass)

## Before reading
Block copolymer theory produces five kinds of result. (1) Mean-field limits: the self-consistent field theory (the field theory where each chain feels an average field made by all others) and its two simplifications, weak segregation (Leibler) and strong segregation (stretched chains with minimal interface). (2) Scaling laws for period and for the smallest possible feature. (3) Geometric optimisation: which shapes of domain pack space best (spheres, networks, Frank-Kasper lattices). (4) Design problems for directed self-assembly: where to put guide patterns so the equilibrium is a target pattern. (5) Defect thermodynamics and kinetics. The existing notes already hold the Ohta-Kawasaki computed minimisers, the 1D and strong-segregation limits, the directed self-assembly tolerance-and-defect leaf (open), living copolymerisation, drift, chain length laws, Flory-Huggins and compatibiliser design, so I skip those. I wrote leaves from memory and then read four pages. Two things changed. I had thought the double gyroid network phase was known to be unstable in strong segregation theory (older results put its free energy above lamellae and cylinders); the 2021-2023 medial packing papers relax those upper bounds and report that, with this refinement, strong segregation theory and the numerical self-consistent field theory agree, and that the gyroid window widens for both small and large elastic asymmetry of the blocks. I had also assumed guide design was a hard global search; S1 shows a second-order optimiser with iterations nearly independent of the number of guide posts, but only inside one basin of attraction of the free energy.

## Sources
- S1 | https://arxiv.org/html/2208.01193 | read in full: no (abstract, introduction, model description headings, the second-order optimality conditions paragraph and the full conclusion read; algorithm derivations and numerical sections not read) | Luo, Cao, Chen, Ghattas, Oden 2022, PDE-constrained optimal design of chemoepitaxial guide posts with Ohta-Kawasaki phase field and inexact Newton-CG | new leaves: 3
- S2 | https://arxiv.org/html/1902.04753 | read in full: no (abstract, introduction, result on swelling ratio and conclusions read; model and the evaporation-rate results skimmed) | Xu, Man, Doi, Ou-Yang, Andelman 2019, defect removal by solvent vapour annealing in lamellar films | new leaves: 2
- S3 | https://arxiv.org/html/2306.02598 | read in full: no (abstract, introduction, conclusions and outlook read; middle sections on mSST computations not read) | Dimitriyev, Reddy, Grason 2023, medial strong segregation theory of network phases and packing frustration | new leaves: 2
- S4 | https://arxiv.org/abs/1806.01726 and https://arxiv.org/abs/2112.06977 | read in full: no (abstract pages only) | Frank-Kasper phase stability from strong stretching theory (Reddy, Buckley, Arora, Bates, Dorfman, Grason 2018) and double gyroid stability (Reddy, Dimitriyev, Grason 2021) | new leaves: 2
- S5 | https://en.wikipedia.org/wiki/Block_copolymer | read in full: no (introductory sections only: reactivity ratios, Mayo-Lewis equation, nomenclature; no theorem not already in the parent note) | background | new leaves: 0

## Result leaves
### R: Guide-pattern design as PDE-constrained optimisation: choosing the locations of circular or strip-shaped chemical guide posts to make the minimiser of the Ohta-Kawasaki free energy match a target morphology can be solved with an adjoint-based inexact Newton conjugate-gradient method whose outer iteration count is nearly independent of the number of posts, with continuation from the previous design's equilibrium so the objective stays smooth, giving a speed-up by about five orders of magnitude over earlier work and designs in two and three dimensions.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: partial
- detail: Luo and others 2022; convergence observed numerically, not proved. The free-energy minimisation has many equilibria, so the objective jumps whenever a design change moves the system between branches; continuation avoids this by staying within one basin. Missing: a guarantee that the designed target is the global minimiser for the final design, and a convergence theorem for the outer iteration.
- type: algorithm for inverse design with partial guarantee
- used: research only
- mark: in source
- source: S1

### R: Open: robust guide design that minimises the probability of defective morphologies over the distribution of initial states (a stochastic optimisation) with an efficient estimator of that probability, in place of the deterministic design plus a posteriori check; the observed trend that more guide posts give fewer defective samples is empirical.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: S1's conclusion says the robustness of designs was not part of the optimisation and names the stochastic extension and the estimation of statistics during optimisation as the new challenge. Missing: a theorem relating the number and spacing of posts to the size of the basin of attraction of the target.
- type: robust design under multiple equilibria
- used: not used outside the field
- mark: in source
- source: S1

### R: Second-order certificate for a designed morphology: a target density field u is a strict local minimiser of the Ohta-Kawasaki energy (with the substrate term) if the first variation vanishes and the second variation, written with the non-local term sigma times inverse Laplacian, is bounded below by a positive constant a times the squared H1 norm; both can be checked for a computed state, but this shows only local stability.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: proven
- detail: Standard calculus of variations, stated in S1. Combined with the computer-assisted proof tools held in the parent note's Ohta-Kawasaki leaf, a proved local-minimiser certificate for a given design is feasible; a proved global-minimality certificate is not.
- type: local certificate
- used: used in numerical continuation
- mark: in source
- source: S1

### R: Open: a certificate that a given guide design makes the target pattern the global (not only a local) minimiser of the free energy, with margin against the nearest competing defect-containing state (a computable lower bound on the energy gap), for arbitrary 2D layouts including bends and junctions; and a classification of which layouts can be global minimisers for some guide at all.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: Own formulation from S1's non-uniqueness finding and the parent note's open tolerance leaf. Missing: any lower bound on the energy of all states other than the target; lamellar line-space layouts with matched period are the only class where the minimiser is believed to be defect free.
- type: global optimality certificate for design
- used: not used outside the field
- mark: own
- source: S1

### R: Defect removal by solvent annealing (Xu, Man, Doi, Ou-Yang, Andelman 2019): in a two-fluid model of a symmetric lamellar film, whether a single defect heals depends on two controls, the swelling ratio R (volume of swollen film over dry film, equal to 1 over (1 minus the solvent volume fraction)) and the normalised solvent evaporation rate; for strength N chi equal to 30 and long annealing with very slow evaporation, defect-free order appears only in the narrow window 2.5 below R below 2.86, with kinetic trapping below it and loss of order (the order-disorder transition) above it; the efficient route is to swell until defects are unstable and then evaporate rapidly while they almost heal.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: partial
- detail: Result of a phenomenological two-fluid model simulated numerically, with one defect and two system sizes, perpendicular lamellae on a neutral substrate; the authors state that a quantitative understanding of solvent annealing has not been established and that there is no rigorous understanding of the nanostructure evolution from swollen to dry film. Missing: a theory of the barrier, finite-size dependence, coupling of swelling rate to morphology, and variation of structure through film thickness.
- type: kinetic window for defect removal
- used: used qualitatively in laboratory processing
- mark: in source
- source: S2

### R: Open: a lower bound on the time (or free-energy barrier) for annihilating a dislocation pair or bridge defect in a lamellar block copolymer film as a function of segregation strength N chi, film thickness and boundary conditions, so that the achievable defect density after any annealing protocol is bounded.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: S2 states that at large effective N chi defects are metastable and must cross free-energy barriers, and that annihilation occurs without barriers close to the order-disorder transition. Missing: a barrier formula derived with a proof, which is what the capability list items V-032 and V-048 need.
- type: metastability bound
- used: not used outside the field
- mark: in source
- source: S2

### R: Equilibrium defect budget: if a defect costs free energy dF and the pattern has one site per area A, the equilibrium probability of a defect per site is exp(minus dF over kT), so a defect density below 0.01 per square centimetre at a 20 nanometre pitch (area 4 times 10^-12 square centimetre per site) needs dF of at least about 32 kT; and since defect energy rises with N chi while the minimum feature falls with it, the two requirements compete.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: proven
- detail: Arithmetic from the Boltzmann factor (my calculation, assumes independent sites). A defect formation energy of about 50 kT near a contact-hole guide size of about 10 radii of gyration was reported in a self-consistent field calculation known to me only through a search summary of a patent, not read. Missing: the corresponding barrier for removing defects, and the required density target for production (taken from the value list, not verified).
- type: required free-energy margin
- used: used informally in assessing lithography options
- mark: own
- source: prior

### R: Smallest period from mean field: for a symmetric diblock the mean-field order-disorder transition (Leibler 1980) is at N chi of about 10.5, so a period cannot be made smaller than about a times the square root of 10.5 over chi (a the segment length, chi the interaction parameter) in weak segregation, and in strong segregation the period grows as a times N to the 2/3 times chi to the 1/6 (Semenov 1985); thus sub-10-nanometre features need either a very large chi or accepting strong segregation near the transition.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: proven
- detail: Recalled from memory (constants should be checked). These are mean-field results; fluctuation corrections to the transition point scale as a power of 1 over the invariant degree of polymerisation (Fredrickson and Helfand 1987). Missing: a proved statement of the achievable minimum pitch including fluctuations and finite-size effects.
- type: scaling bound on minimum feature
- used: guides choice of high-chi block copolymers for lithography
- mark: own
- source: prior

### R: Medial strong segregation theory: for the double-gyroid network phase in strongly segregated diblock melts, a geometric strong-stretching theory in which chains fill space along paths to the medial surface of the network (so chain ends spread in the nodal regions) lowers earlier upper bounds on the network free energy, agrees with self-consistent field theory for the dependence on elastic asymmetry at large N chi, and shows that the gyroid is stabilised over the double-diamond and double-primitive by quasi-lamellar packing that those structures cannot form because of interior corners in their medial geometry; the stability window widens for both small and large elastic asymmetry.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: partial
- detail: Reddy, Dimitriyev, Grason 2021 and Dimitriyev, Reddy, Grason 2023. Free energies are computed numerically from an ansatz of straight chain paths; the ansatz, not the theory, differs from self-consistent field results in the interface shape. Missing: a kinked-path formalism working with medial surfaces, inclusion of guest molecules, and any proof of an ordering of free energies.
- type: packing-geometry stability theory
- used: not used outside the field
- mark: in source
- source: S3

### R: Open: a rigorous ordering of the strong-segregation free energies of competing network and sphere phases (gyroid, diamond, primitive, lamellae, cylinders; A15, sigma and body-centred cubic spheres) in terms of geometry alone, or a computer-assisted proof of the stable one at given volume fraction and conformational asymmetry.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: S3 lists remaining optimal-packing questions; S4 reports that the strong stretching theory with a diblock foam model of space-filling domains predicts the sigma Frank-Kasper lattice over A15 and also the unequal domain volumes (seen from the abstract page only); the connection to the Kelvin and Weaire-Phelan foam problem (parent note RP-316) is not proved. Missing: any proof of optimality among all arrangements.
- type: ranking of competing structures
- used: not used outside the field
- mark: in source
- source: S4

### R: Packing frustration: every block copolymer morphology except lamellae is frustrated, because the preferred local chain packing motif (a wedge-like volume) cannot tile space at uniform density (spheres and cylinders leave gaps), so equilibrium structures must be distortions of the preferred motif, and the cost of the distortion is what keeps windows of network phases narrow.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: partial
- detail: Stated as established by "elementary considerations" in S3 with references (Shi 2021, Grason 2006); a precise theorem of non-tilability with a free-energy lower bound was not found. Missing: a quantitative lower bound on frustration energy for each morphology.
- type: qualitative principle
- used: used to rationalise phase diagrams
- mark: in source
- source: S3

### R: Small volume fraction limit as Coulomb crystal: the Ohta-Kawasaki energy for a minority phase of small spheres reduces (by Gamma-convergence, Choksi and Peletier 2010) to the energy of point charges in a neutralising background, so the conjecture that the body-centred cubic lattice is the global minimiser in three dimensions is a Coulomb crystallisation problem; among lattices body-centred cubic is known to be the minimiser (Ennola 1964, as I recall) and among all configurations it is open.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: Recalled from memory and not checked on a page. Missing: a proof of minimality among all periodic and non-periodic arrangements; the parent note holds the 2D hexagonal lattice statement and the general crystallisation question as RP-758 and RP-379.
- type: reduction to a known open problem
- used: not used outside the field
- mark: own
- source: prior

### R: Modified diffusion equation and its discretisation: for ideal Gaussian chains in an external field w, the probability of a chain segment at position r after contour length s satisfies dq/ds equal to (b squared over 6) times the Laplacian of q minus w q, which exactly gives all densities in self-consistent field theory; pseudo-spectral operator-splitting along the contour with Richardson extrapolation achieves fourth order accuracy in the contour step (Ranjan, Qin, Morse 2008).
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: proven
- detail: Recalled from memory. Missing: global convergence proofs for the usual mixing iterations that find the saddle point of the field theory, whose action is complex-valued in the fields.
- type: exact equation and high-order solver
- used: used in all self-consistent field codes
- mark: own
- source: prior

### R: Open: a mathematical proof that self-consistent field theory is the limit of the many-chain particle model (Edwards model with excluded-volume interaction) as the invariant degree of polymerisation tends to infinity, with a proved rate of convergence of free energies and the fluctuation correction of order one over its square root, for periodic phases.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: Mean-field behaviour is widely used and its fluctuation corrections to the order-disorder transition were derived perturbatively, but I did not find a rigorous limit theorem for the many-chain model; the difficulty is that the field-theoretic weight is complex. Missing: a statement and proof.
- type: justification of a mean-field model
- used: used as the foundation of the whole subfield
- mark: own
- source: prior

## Link hints
- Guide design by PDE-constrained optimisation with V-048: provides the algorithm half of a defect-free guide design.
- Open global optimality certificate with V-048: the capability asks for provably defect-free guides, this leaf states the certificate.
- Open dislocation annihilation lower bound with V-032: a bound on achievable defect rate after annealing.
- Equilibrium defect budget with V-032: gives the numerical free-energy requirement (about 32 kT at 20 nm pitch).
- Smallest period from mean field with V-032: the other half of the trade-off (small pitch against defect cost).
- Medial strong segregation theory with V-049: block copolymer architecture and blend design for rare phases from the chain model.
- Open ranking of competing phases with V-049: states the missing geometric theorem.
- Open robust design under multiple equilibria with V-022: performance floor over variation, in the polymer setting.
- Solvent annealing window with V-032: defect-healing route at the order-disorder boundary.
- Small volume fraction Coulomb crystal reduction with V-050: single-target crystal with polymorph selection (BCC versus others).
- Medial strong segregation theory with V-037: bicontinuous networks give photonic crystals from self-assembly (gyroid).
- Open justification of self-consistent field theory with V-049: the foundation for design of rare phases without trial.

## Impressions
The most transferable pattern is the pair of inverse-design leaves (S1): an optimiser with a clean second-order structure plus a clean, still-missing certificate of global minimality. It applies to any equilibrium self-assembly design with several competing states (V-051, V-189). The strong-segregation geometric theories are the only place where a purely geometric argument ranks competing structures, and there the mathematics is still a numerical ansatz. The defect budget arithmetic is simple and, as far as I could tell, not stated anywhere in the pages read; it makes the V-032 requirement a number. I did not read any page on the older Matsen-Schick phase diagram or Leibler theory; those leaves are from memory.

## Not covered
Triblock and star terpolymer morphologies (a 2025 preprint on two-dimensional strong segregation theory for ABC stars appeared in search only), polymer brush theory, micellisation kinetics, line-edge roughness, rheology of block copolymer melts, and machine-learned guide design.
