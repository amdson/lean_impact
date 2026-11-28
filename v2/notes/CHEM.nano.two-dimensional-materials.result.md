# CHEM.nano.two-dimensional-materials: Two-dimensional materials (result pass)

## Before reading
Two-dimensional materials (graphene, boron nitride, transition-metal dichalcogenides such as molybdenum disulphide, MXenes, and stacks of them with a twist) yield three kinds of result. (1) Mathematical physics of the electronic structure: exact flat bands in twisted bilayer graphene (the chiral Bistritzer-MacDonald model), their topology, multiplicity and small-angle limit, and older exact results on designed lattices (Lieb, Mielke line-graph flat bands, the Haldane model). (2) Symmetry and kinetics arguments for growth: why a two-dimensional crystal with no inversion symmetry grows as two antiparallel orientations that make twin boundaries, why a vicinal (stepped) substrate fixes this, when a growing island is compact and when dendritic. (3) Impossibility and bound results for devices: Mermin-Wagner and the escape by anisotropy, Landauer limit on contact resistance, geometric lower bound on the superfluid weight of a flat band. The parent note already has the magic angle discreteness (RP-380) and Lieb's theorem, so I take the later and finer results. Unaided I listed: first magic angle simple, multiplicity, topology (Chern number minus one), Wannier obstruction, Mielke line graphs, Haldane model, Mermin-Wagner, Mullins-Sekerka, symmetry rule for epitaxy, Landauer contact bound, superfluid weight bound. Reading added the twenty open problems of Zworski's survey, the 2026 counterexample resolving one of them, and the growth and transfer challenges from the 2025 roadmap.

## Sources
- S1 | https://arxiv.org/pdf/2310.08266 | read in full: no (abstract, introduction, section 2.1 to 2.3 on single-crystal graphene, hBN and the start of TMD growth, and section 5 outlook; device sections skipped) | Zhang et al 2023 review of single-crystal growth of 2D materials | new leaves: 5
- S2 | https://arxiv.org/pdf/2310.20642 | read in full: no (introduction, the statements of Theorems 5 to 17 and all twenty open problems, sections 5 to 8 skimmed for definitions; proofs and the appendix not read) | Zworski 2023 mathematical survey of the chiral model of twisted bilayer graphene | new leaves: 11
- S3 | https://arxiv.org/pdf/2608.31147 | read in full: no (abstract, introduction and the statement of the main theorems; proofs skimmed) | Huang and Stubbs, 31 August 2026, exact flat bands beyond the chiral limit | new leaves: 2
- S4 | https://arxiv.org/pdf/2503.22476v1 | read in full: no (the table of contents; sections on large-scale growth of transition-metal dichalcogenides, transfer-induced inhomogeneity, computational discovery, and electronics of twisted materials: challenges and concluding remarks; the other twenty sections not read) | 2025 roadmap of 2D materials by many authors | new leaves: 4

## Result leaves
### R: Exactly flat bands beyond the chiral limit (resolving Open Problem 3 of Zworski's survey): there is an explicit family of non-chiral tunnelling potentials in the usual symmetry class for which the Bistritzer-MacDonald Hamiltonian has at least two zero-energy states at every Bloch momentum for every real value of the non-chiral coupling, every admissible potential with this property belongs to the family (complete characterisation), while for the standard model with first-harmonic tunnelling potentials exact flatness at a magic angle is possible only at a discrete set of non-chiral couplings with no finite accumulation point
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Huang and Stubbs, 31 August 2026 (S3). The counterexample search was assisted by an AI coding tool (the authors say so). Proof of the second part uses an explicit invertibility criterion (the projected perturbation must have a nonzero scalar coefficient at some Bloch momentum); for the family the projected perturbation vanishes at every momentum. This contradicts the usual belief that flatness is special to the chiral limit.
- type: counterexample plus classification
- used: not used outside the field
- mark: in source
- source: S2, S3

### R: Rigorous first real magic angle: in the chiral model with the standard tunnelling potential the smallest positive magic parameter is about 0.586, it exists (computer-assisted proof by Watson and Luskin; independent proof by Becker, Humbert, Zworski via sums of powers of magic parameters from traces of the Birman-Schwinger operator) and it is simple (flat band of multiplicity one)
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Theorem 8 of S2. It is not known whether more than one physical magic angle survives (random perturbations of Becker, Oltman and Vogel suggest high instability of all but the first). Open: show the multiplicity statement for any nonzero admissible potential (Open Problem 10).
- type: existence and simplicity
- used: not used outside the field
- mark: in source
- source: S2

### R: Degenerate magic angles are protected: for the Bistritzer-MacDonald potential infinitely many complex magic parameters have multiplicity greater than one, a magic parameter of multiplicity two cannot be split into simple ones by any deformation of the potential within the symmetry class, and for a generic set of potentials in a slightly enlarged class only multiplicities one and two occur
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Theorems 11, 12 and 14 of S2 (Becker, Humbert, Zworski 2023). Open: whether the generic statement holds in the original symmetry class (Open Problem 15) and what happens for multiplicity above two (Open Problem 14).
- type: rigidity and generic classification
- used: not used outside the field
- mark: in source
- source: S2

### R: Topology of the flat band: the flat-band eigenfunctions form a holomorphic line bundle over the momentum torus (a theta bundle) for a simple magic angle, with Chern number minus one; for twisted stacks of n layers of graphene the Chern number is minus n; and nontrivial topology forces moments of the Wannier functions to blow up, so a topologically nontrivial flat band has no exponentially localised Wannier basis
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: S2 section 8 (Ledwith et al for physics, Becker-Humbert-Zworski and Tao-Zworski for proofs, Yang for n layers). Open: whether the Chern number computation holds without the extra assumption used (Open Problem 17).
- type: topological invariant
- used: guides the search for correlated flat-band states and quantum anomalous Hall states
- mark: in source
- source: S2

### R: Exponential squeezing in the small-angle limit: in the semiclassical limit (twist angle to zero, coupling parameter inversely proportional to the semiclassical parameter h) the bands near zero energy are exponentially close to zero, the number of exponentially small eigenvalues is at least of order one over h, and the protected zero-mode states are exponentially small in the classically forbidden region (Theorem 17 of Becker et al); a uniform exponential decay estimate near the centre of the hexagon of stacking points is shown for the chiral model (Theorem 18) and open for the non-chiral operator
- topic: CHEM.nano.two-dimensional-materials
- status: partial
- detail: S2 section 10. Open: relate the geometry of level sets of the principal symbol bracket to where protected states concentrate (Open Problem 19) and show the exponential decay for the non-chiral operator (Open Problem 20).
- type: semiclassical spectral estimate
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: an asymptotic quantisation rule for magic angles: the real magic parameters of the chiral model with the standard potential are numerically spaced by about 1.515 (older estimate 3 halves), and the spacing of the scalar-model parameters should be twice the asymptotic spacing of the chiral ones; no convincing argument or proof exists
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: Open Problems 1 and 9 of S2. Upper bound: the number of magic parameters of modulus at most r is at most a constant times r squared; the lower bound is open (Open Problem 11), as is the asymptotic of sums of powers (Open Problem 12). Missing: asymptotics of the eigenvalues of a non-self-adjoint compact operator that is pseudospectrally unstable.
- type: asymptotic law
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: whether the upper and lower bands of the Bistritzer-MacDonald Hamiltonian have conic singularities (Dirac points) at both K points for all real values of the twist parameter and tunnelling ratio, and whether the Jacobian of the band function at K is nonzero at a magic angle
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: Open Problems 2 and 5 of S2. Known for the chiral model; Open Problem 4 asks why, in the numerics, the first band rescaled by its maximum barely depends on the twist parameter and follows the absolute value of the tunnelling potential.
- type: band touching
- used: not used outside the field
- mark: in source
- source: S2

### R: Dirac points of twisted bilayer graphene move along straight lines when an in-plane magnetic field is applied, in the chiral model, and the motion is described by an explicit function of the field and the simple magic parameter; Open Problem 18 asks for a dynamical system that explains the clean structure of the pattern and its persistence in the full model
- topic: CHEM.nano.two-dimensional-materials
- status: partial
- detail: Becker-Zworski results in S2 (section 9, Theorem 16): proven for the chiral model; numerics show a similar picture for the full Bistritzer-MacDonald model with the physical coupling, unproved.
- type: control of band touching by field
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: a rigorous mechanism connecting flat-band topology to superconductivity: S2 states that weak localisation from nontrivial band topology can lead to superconductivity in a way that is not understood mathematically; as a quantitative bridge, the superfluid weight of an isolated flat band with Chern number C is bounded below by a quantity proportional to the absolute value of C in mean-field theory (through the lower bound of the trace of the quantum metric by the Berry curvature), and a corresponding result beyond mean field is missing
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: The mean-field geometric bound is due to Peotta and Torma (2015) and later authors (from memory, not in S1 to S4); S2 makes the mathematical-mechanism remark in its introduction; S4 lists the roles of electron-phonon and electron-electron interactions and the common mechanism across twisted graphene and TMD systems as open. Missing: a theorem for the interacting problem.
- type: lower bound with mean-field proof
- used: not used outside the field
- mark: own
- source: S2, S4

### R: Symmetry rule for unidirectional epitaxy: a monolayer without inversion symmetry (hexagonal boron nitride, the transition-metal dichalcogenides) grown on a substrate surface with the same or higher symmetry has two antiparallel domain orientations of equal formation energy, so merged domains form twin (inversion) boundaries; breaking the degeneracy with step edges that lower the surface symmetry (vicinal Cu(110) with steps along the 211 direction, C-plane sapphire with a miscut toward the A axis rather than the M axis, A-plane sapphire) gave more than 99 percent unidirectional alignment and wafer-scale single crystals; a centrosymmetric monolayer such as graphene needs only a substrate that couples to it
- topic: CHEM.nano.two-dimensional-materials
- status: partial
- detail: S1 introduction and sections 2.2 and 2.3 (Wang et al 2019, Li et al 2021 and others). Formation energies from calculations show the two antiparallel zigzag edges differ by about 0.1 eV per ångström when the step is chosen correctly. This is a symmetry argument verified by calculation and experiment, not a theorem; missing: a predictive rule for which substrate and step orientation gives alignment for a given material without trial.
- type: symmetry-breaking design rule
- used: single-crystal hBN and transition-metal dichalcogenide wafers
- mark: in source
- source: S1

### R: Open: single-crystal wafers of thick multilayers: single-crystal graphene has been made up to four layers (on silicon-copper alloy) but single-crystal MoS2 only to two layers on miscut sapphire, and single-crystal heterostructures need nucleation on a dangling-bond-free surface of another 2D crystal without defects; the missing piece is control of the surface energy of the dangling-bond-free surface for layer-by-layer epitaxy while keeping it defect-free
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: S4 (the TMD synthesis section) says two routes are thickness-controlled islands that then coalesce, or layer-by-layer epitaxy, and that techniques to precisely tune the surface energy are highly desired; S1 outlook says the same for thickness, stacking order and twist angle, and also notes that thermodynamic phase segregation prevents uniformly doped films.
- type: growth design problem
- used: not used outside the field
- mark: in source
- source: S1, S4

### R: Nucleation density and growth mode of graphene domains: reducing the nucleation density by passivating copper (oxygen exposure to about 0.01 nuclei per square millimetre giving centimetre domains) or by dilute precursor supply (methane flow ratio lowered from 20/400 to 4/700 grew domains from 50 to 1300 micrometres) trades growth speed for domain size; oxygen shifts growth from edge-attachment-limited to carbon-diffusion-limited and the domain shape from hexagonal to dendritic; a single-nucleus strategy is too slow for production, a multi-nucleus strategy needs aligned seeds that merge seamlessly
- topic: CHEM.nano.two-dimensional-materials
- status: partial
- detail: S1 section 2.1, empirical results. No predictive theory of the nucleation density as a function of flux and surface state is given. Missing: a growth model with proved scaling giving domain size and domain shape from flux and temperature (see the Mullins-Sekerka leaf).
- type: empirical trade-off
- used: roll-to-roll graphene on single-crystal Cu(111)
- mark: in source
- source: S1

### R: Mullins-Sekerka instability: a circular or flat growth front controlled by diffusion of the building units to the edge is linearly unstable to perturbations above a critical wavelength set by the capillary length and the diffusion length, so diffusion-limited 2D islands grow as branched or dendritic shapes while attachment-limited growth gives compact faceted (hexagonal) shapes
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Mullins and Sekerka 1963 for the linear stability of a front; applied to 2D islands this explains the hexagon-to-dendrite change in S1 when oxygen makes growth diffusion-limited. Missing for design: the full nonlinear selection of shape and the effect of anisotropy of edge energy for hexagonal lattices.
- type: instability criterion
- used: interpretation of shapes in chemical vapour deposition
- mark: own
- source: S1

### R: Open: a transfer or stacking process with a guarantee on interface cleanliness and twist-angle homogeneity: trapped contaminants segregate into bubbles leaving clean regions of tens of micrometres at most in the simplest three-layer stacks, the clean area shrinks with every added layer, polymer carriers cause wrinkles and cracks through thermal expansion mismatch, and twisted structures are very sensitive to local variations of the angle; contamination is pinned instead of segregated if one surface is not atomically flat
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: S4 section 7 (transfer-induced inhomogeneity). What is missing is a quantitative model of segregation (surface cleanliness, interface adhesion energy, temperature) that gives the stack size above which the clean fraction is guaranteed, and a method to hold the twist angle.
- type: manufacturing guarantee
- used: not used outside the field
- mark: in source
- source: S4

### R: Continuum limit and lattice relaxation of twisted bilayers: for incommensurate two-dimensional heterostructures the relaxed atomic configuration minimises an energy over a displacement field and, for small twist, converges to a continuum energy in which the stacking-dependent interlayer energy is a periodic function of the local shift; the Bistritzer-MacDonald Hamiltonian has been derived from tight-binding in a small-angle regime with error estimates
- topic: CHEM.nano.two-dimensional-materials
- status: partial
- detail: Work of Cazeaux, Luskin and Massatt (energy minimisation of incommensurate bilayers) and of Watson, Kong, MacDonald and Luskin (derivation of the effective Hamiltonian), from memory and not in S1 to S4; S4 says first-principles treatment of the thousands of atoms per cell of twisted structures is out of reach and machine-learned interatomic potentials give only energies and forces. Missing: error bounds that hold at the physical angle with relaxation included.
- type: homogenisation with error bounds
- used: continuum models used for flat-band predictions
- mark: own
- source: S4

### R: Open: criteria for synthesizability of computer-predicted 2D crystals that go beyond low formation energy and no soft vibrational mode: conditions for stability say nothing about reaching the minimum, high-throughput screening and generative models risk flooding the field with hypothetical materials, property-conditional structure generation is in its infancy, and machine-learned potentials cannot yet give electronic or magnetic properties
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: S4 computational discovery section. Missing: an energetic and kinetic criterion (nucleation barrier, substrate, growth pathway) with a validated accuracy.
- type: screening criterion
- used: not used outside the field
- mark: in source
- source: S4

### R: Mermin-Wagner theorem and its design escape: a two-dimensional system with short-range interactions has no spontaneous breaking of a continuous symmetry at nonzero temperature, so an isotropic Heisenberg ferromagnet monolayer has no magnetic order, and 2D magnets (chromium triiodide and relatives) exist only because magnetic anisotropy opens a spin-wave gap, with ordering temperature growing only logarithmically with the exchange-to-anisotropy ratio; crystalline membranes escape the analogous result by rippling (out-of-plane flexural fluctuations)
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Mermin and Wagner 1966, Hohenberg 1967, rigorous lattice versions by Frohlich and Pfister; the logarithmic dependence is from spin-wave arguments (Bruno 2001). A rigorous theory of the flat phase of membranes is missing. Not in S1 to S4.
- type: impossibility with escape route
- used: design of 2D magnets, interpretation of stability of graphene
- mark: own
- source: prior

### R: Landauer bound on contact resistance: the resistance of a contact to a 2D semiconductor cannot be below the quantum limit set by the number of conducting channels per unit width, which grows as the square root of the carrier density, so low-resistance contacts need high doping under the contact, and the minimum width-normalised contact resistance falls as the inverse square root of the density
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Landauer formula for a ballistic contact (standard). S4 lists contact and p-type Ohmic contacts as unresolved device barriers and S1 notes that low-temperature bismuth contacts give Ohmic n-type contact to MoS2 while p-type contacts are at an early stage. Missing: a design rule that attains the bound for p-type contacts.
- type: lower bound
- used: benchmarking of 2D transistor contacts
- mark: own
- source: S1

### R: Designed flat bands from lattice structure: for tight-binding models on line graphs (kagome, pyrochlore) a macroscopically degenerate flat band exists at the bottom of the spectrum with localised states on closed loops, and the repulsive Hubbard model at the right filling has ferromagnetic ground states (Mielke 1991, Tasaki 1992); bipartite lattices with sublattice imbalance have |A minus B| zero modes (Lieb); flat bands of this kind are non-topological, unlike the twisted-bilayer flat bands
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Classical results, not repeated from the existing Lieb leaf except as a family; relevant to 2D metal-organic frameworks and photonic or cold-atom lattices. Missing: design rules that keep exact flatness under realistic longer-range hopping (S3 shows that for twisted bilayers non-chiral perturbations destroy flatness except in special families).
- type: construction of flat bands
- used: designed lattices in photonic and atomic systems
- mark: own
- source: prior

### R: Haldane model: a honeycomb tight-binding model with complex next-nearest-neighbour hopping of phase phi and sublattice mass M has Chern number plus or minus one when the absolute mass is below three times root three times the next-nearest hopping times the absolute sine of phi and zero otherwise, giving a quantum Hall state without a magnetic field; this was realised as the quantum anomalous Hall effect in moire stacks (twisted MoTe2 and rhombohedral graphene on boron nitride), including fractional states
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Haldane 1988 for the exact phase boundary; S4 reports the observed integer and fractional quantum anomalous Hall states and states that predicting the correlated phases across moire platforms, and determining their ground state ordering, remain outstanding.
- type: exact phase diagram
- used: topological band design
- mark: in source
- source: S4

### R: Open: reliably reproducing correlated states that are seen in a single sample (superconductivity, strange-metal behaviour, Kondo-lattice signatures, fractional quantum anomalous Hall states) across devices and across moire platforms, and a theory of whether a common mechanism underlies superconductivity in twisted graphene and twisted transition-metal dichalcogenides
- topic: CHEM.nano.two-dimensional-materials
- status: open
- detail: S4 section on electronics of twisted 2D materials. Ties to S2 homogeneity requirements. Missing: a predictive model of device-to-device variation in twist angle and strain that explains which properties are robust.
- type: reproducibility question
- used: not used outside the field
- mark: in source
- source: S4

## Link hints
- Exact flatness beyond the chiral limit with V-326: structural lesson that exact flat bands can be engineered, relevant to superconducting transition-temperature predictors from structure
- Flat-band superfluid weight bound with V-326: a design bound relating band geometry to transition temperature
- Topological flat-band obstruction with V-323: computer-designed devices whose intended topological state is the only state
- Exact flat-band classification with V-325: flat-band and Hubbard-model exactly solvable limits for simulation benchmarks
- Symmetry rule for unidirectional epitaxy with V-578: transferable growth recipes from a symmetry argument
- Synthesizability criterion (open) with V-028: a rule deciding which predicted materials can be made
- Single-crystal multilayer growth with V-189: crystals from many parts by designing the assembly pathway
- Transfer cleanliness guarantee with V-430: superlubricity at engineering size needs interface cleanliness at area
- Landauer contact bound with V-186: yield and logic from 2D or tube transistors needs the contact floor
- Mermin-Wagner and rippling with V-430: stability of flat layers and superlubric contacts
- Mullins-Sekerka with V-039: growth-front instability criteria are the same tool as size and shape control of nanoparticles

## Impressions
This topic has the cleanest machine-checkable pipeline in the whole chemistry sweep: a survey with twenty numbered open problems, one of which was answered within three years by a counterexample found with an AI tool, and a classification theorem that overturned the prevailing belief that exact flatness needs the chiral limit. The remaining open problems of the survey (quantisation of magic angles, Dirac points for all couplings, exponential localisation, counting of magic parameters) are statements about a non-self-adjoint compact operator and are precise enough for formal proof. On the growth side the useful objects are symmetry arguments, not theorems, and a proof that a given substrate step orientation selects one domain orientation from the energies would be a new design rule.

## Not covered
MXene chemistry and etching, 2D polymers and covalent organic frameworks, optical properties and excitons, polaritons, spin and valley devices, strain engineering, thermal transport, graphene derivatives, the 3D-integration and device scaling sections of the roadmap, electrochemistry and membranes (held elsewhere), and the proofs inside the twisted-bilayer theorems.
