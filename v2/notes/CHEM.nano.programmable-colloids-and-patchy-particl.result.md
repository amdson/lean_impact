# CHEM.nano.programmable-colloids-and-patchy-particl: Programmable colloids and patchy particles (result pass)

## Before reading
This topic is about particles a few nanometres to a few micrometres across, designed to bind in chosen ways: spheres with sticky spots (patches) at chosen angles, DNA-coated beads whose coating sets which pairs attract, DNA-origami plates and triangles. The theory is much less formal than in tile assembly. Most results are (1) counting and capacity statements (how many particle species are needed for a target; how many structures a shared set of species can store), (2) energy-landscape arguments (the target is the lowest-energy state; competing structures; kinetic traps), (3) inverse-design methods (satisfiability solvers, gradient descent through simulation) that return designs without guarantees, and (4) a few symmetry constructions (Caspar-Klug for virus shells). I already hold leaves on short-range local rules, inverse design as satisfiability, and crystallisation (RP-377 and neighbours; T-P06 for a coupled-block construction), so I looked for quantitative statements that are precise enough to turn into theorems. From memory I expected: the Caspar-Klug count, the multifarious (shared-species) capacity estimate, sticky-sphere cluster enumeration, and the entropy cost of information-rich structures.

## Sources
- S1 | https://arxiv.org/pdf/2311.01383 (Videbaek, Hayakawa, Grason, Hagan, Fraden, Rogers, "Economical routes to size-specific assembly of self-closing structures", 2023) | read in full: no (abstract, introduction, the results paragraph on the economical threshold, the conclusions; about 3,000 of 17,800 words; supplementary derivations not read except the scaling lines) | how many particle species are needed for exact-size tubules, theory and DNA-origami experiment | new leaves: 4
- S2 | https://arxiv.org/pdf/1408.6893 (Murugan, Zeravcic, Brenner, Leibler, "Multifarious assembly mixtures", 2014) | read in full: no (abstract, introduction, model and storage capacity paragraph, discussion; about 2,500 of 11,700 words) | shared-species storage of many structures | new leaves: 3
- S3 | https://arxiv.org/pdf/2604.15021 (Stevens, van der Sluis, Voets, Moerman, "Multispecific DNA coatings for self-assembly", April 2026) | read in full: no (abstract, introduction, conclusions; about 2,000 of 12,000 words; the experimental sections not read) | what limits the number of independent interactions on DNA-coated beads, an experimental page | new leaves: 3
- S4 | https://arxiv.org/pdf/2312.05360 (King, Du, Zhu, Schoenholz, Brenner, "Programmable patchy particles for materials design", 2023) and https://arxiv.org/pdf/2510.08881 (Snyder and Du, "Patchy particles design: from floppy modes to sloppy dimensions", 2025) | read in full: no (abstracts and introductions, about 1,500 words each of 6,000 and 7,500; the second also its list of earlier methods) | differentiable design of patchy particles | new leaves: 2
- S5 | https://export.arxiv.org/api/query (abstracts only: arXiv 2312.08619, 2304.06390, 2111.04717, 2506.11856, 1505.07501, 2312.13479, 2410.23784, 2501.02220, 2509.23440, and titles of 2407.17212, 2408.05003, 2304.06647) | read in full: no (abstract only) | further design results | new leaves: 8

## Result leaves
### R: Economical number of species for exact-size tubules: for a tubule built from triangular subunits, thermal bending fluctuations make nearby wrong widths and helicities accessible; with a periodic colouring of the subunits into N species, selectivity for the target rises roughly linearly in N and reaches full selectivity when N times B over C squared is about 1 or more, where B is the bending rigidity in units of thermal energy and C the target circumference in subunit edges; so fixing both pitch and width needs a number of species growing like C squared (the cavity area), while fixing only the width needs a number growing like C.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: Videbaek and others (S1): a Helfrich-energy argument checked against simulation and DNA-origami experiments with up to 16 species. Not a theorem: assumes a quadratic bending energy and a disk-shaped growing patch. Missing: a rigorous lower bound on the number of species needed for a stated yield and a proof that the colouring achieving it exists for every target.
- type: minimum number of component types for a stated yield
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: a minimum-species rule for exact-size shells and triply periodic surfaces. The Caspar-Klug construction gives the least number of subunit types needed for an icosahedral shell of any allowed size by symmetry, but with finite bending rigidity defective shells appear; the proposal is that adding species around the five-fold and three-fold points beyond the Caspar-Klug minimum removes the defects, with a counting law like the tubule law above.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: open
- detail: Stated as an expectation in S1's conclusions ("we anticipate"); no result. Missing: a model, a count, and a proof or simulation for shells.
- type: component count for size-controlled closed structures
- used: not used
- mark: in source
- source: S1

### R: Assembly time grows with the number of species: in a multi-species growth front the chance that the correct monomer finds the binding site falls like one over the number of species, so the economy of species is paid for in time (or in monomer concentration); a lower bound on assembly time as a function of species count and yield is not known.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: open
- detail: Observation in S1's conclusions and supplement (the supplementary section was not read); the lower bound as a theorem is my formulation. Hierarchical pathways are suggested as a way round it.
- type: trade-off between component count and speed
- used: not used
- mark: own
- source: S1

### R: Multifarious storage capacity: in a solution of N component species with binding energies built by superposing the interaction matrices of the stored structures (as Hopfield neural networks store memories), about (N over M) to the power N times (z minus 2) over z structures of size M and average contacts per component z can be stored, instead of N over M if each species served one structure; any stored structure is retrieved by a supercritical nucleation seed, or by changing the chemical potentials or interactions of only a few species, a number that depends only weakly on structure size; in a square-lattice simulation the capacity follows a power law with exponent about one half in N.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: Murugan, Zeravcic, Brenner and Leibler 2014 (S2): statistical estimate in a lattice model, structures assumed independent (random permutations of the same components, like orthogonal memories). Missing: capacity proofs, correlated structures with shared modules, and the lifetime of the unassembled mixture (the paper defines a lifetime t star that must be long) in terms of design.
- type: storage capacity of a designed mixture
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: a certificate for multifarious mixtures: a design rule for N species with a proved guarantee that (a) each of m stored structures is the unique lowest-energy state of its seed-completed system, (b) no chimera (mixed structure) forms spontaneously within a stated time, and (c) the unassembled mixture is stable for a stated time.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: open
- detail: S2 gives the framework and numerical evidence; the conditions on free-energy barriers for chimeras and for the unassembled solution are only characterised qualitatively. This is the guarantee that would make "one mixture, many stored structures" usable (V-360).
- type: stability and retrieval guarantee
- used: not used
- mark: own
- source: S2

### R: Signal-passing (allosteric) particles reduce the number of species: if each binding patch of a patchy particle can be switched on or off irreversibly by binding on another patch of the same particle, 3D multicomponent assemblies can be designed so that mis-assembled states are disallowed, yield is higher, and the smallest number of species needed is lower, and a swarm that stores several targets and recalls one on an external trigger can be designed.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 2312.13479 (S5 abstract only): simulations and design, with a sketch of a DNA-nanotechnology realisation. Missing: a theorem comparing the minimum number of species with and without signal passing, analogous to the tile assembly case.
- type: component-count reduction by activation rules
- used: not used
- mark: in source
- source: S5

### R: Two-stage proofreading for patchy-particle assembly: particles that raise their binding strength only when they sense a local environment of the target (stage one) plus a reverse pathway removing remaining errors in the manner of kinetic proofreading (stage two) improve yield, remove kinetic traps, widen the temperature range with high yield, and tolerate quenched disorder in the components.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 2312.08619 (S5 abstract only): simulation results. Missing: a proof that the error probability falls with the number of stages as in Hopfield's proofreading bound (compare RP-1116), and of the energy cost.
- type: error correction for a designed assembly
- used: not used
- mark: in source
- source: S5

### R: Thermodynamic cost of information-rich structures and the hierarchical way out: a structure in which every one of its N components is of a distinct type is thermodynamically stable only if the inter-component interaction energies grow logarithmically with N (to offset the mixing entropy of the types in solution), but strong interactions cause kinetic trapping; a two-dimensional hierarchical scheme, in which the structure size grows exponentially with the stage, is immune to traps caused by the designed ("native") interactions, but is susceptible to traps from unintended ("non-native") interactions, so the realisable size is set by how well those can be suppressed.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 1505.07501 (S5 abstract only): numerical study. Missing: a bound on the largest structure assemblable at a given level of unintended interaction.
- type: scaling law plus trade-off
- used: not used
- mark: in source
- source: S5

### R: Open: synchronisation of reversibility windows. For DNA-coated beads the binding between a pair of species is reversible only in a temperature window of about one degree, and the window of each interaction shifts steeply with the grafting density of its strand type; with composition variation of about 10 percent (achieved with the better of two grafting methods, 30 percent for the other) designing more than two simultaneous equilibrium interactions on one bead is, by the authors' conclusion, not currently feasible. A design rule giving the largest number of interactions that can be simultaneously reversible as a function of composition tolerance and bead coating is not known.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: open
- detail: S3 conclusions; the information capacity of a bead is quoted at about 100 orthogonal interactions after geometry, entropy and sequence overlap. The proposed rule is my formulation. The authors suggest sequential assembly pathways with coating composition setting the order of binding.
- type: feasibility bound from experimental tolerances
- used: not used
- mark: in source
- source: S3

### R: Programmed pathway by time-dependent binding: with a DNA-encoded set of reactions setting the time-dependent binding strength of each subunit type independently, the same building blocks form clusters of different final structure and tunable core-shell composition, with feature sizes much larger than a building block; this steers assembly to kinetically stabilised states rather than free-energy minima.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 2509.23440 (S5 abstract only): an experimental demonstration. Missing: a theory predicting which final state a given reaction schedule reaches.
- type: pathway design by schedule
- used: not used
- mark: in source
- source: S5

### R: Inverse design is shown to find free-energy minima but not pathways: methods based on satisfiability, evolutionary search, or neural networks find interactions that make the target lowest in energy but do not guarantee that the system reaches it; gradient descent through molecular dynamics for patch positions, patch sizes and the patch interaction matrix includes kinetics implicitly, and the landscape of design parameters depends on how floppy the target is, with stiff and sloppy parameter directions identified by Hessians; for target triangles and squares the optimised binding energies change little.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: King and others 2023 and Snyder and Du 2025 (S4). Open: a guarantee of reaching the target from a random start within a stated time for a gradient-designed particle; the gradient method has no convergence theorem for the physical objective.
- type: design method with no pathway guarantee
- used: not used
- mark: in source
- source: S4

### R: Lowering the symmetry of the building blocks reduces competing structures: for patchy particles with five patches designed by satisfiability to assemble the icosahedron, snub cube and snub dodecahedron, lowering the symmetry of patch arrangement and interactions reduced the number of competing structures and considerably raised the yield of the target.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 2304.06390 (S5 abstract only); simulation. Complements the held leaf on satisfiability design. Missing: a count of competing structures as a function of symmetry that could be proved.
- type: design principle with simulation evidence
- used: not used
- mark: in source
- source: S5

### R: Inverse thermodynamics: with patchy-particle mixtures, bonding topology and bond energies can be chosen so that the mixture shows azeotropy (a liquid mixture that evaporates without changing composition) at any prescribed composition, checked in Gibbs-ensemble simulation; the target is a phase behaviour, not a structure.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 2506.11856 (S5 abstract only). Missing: a theorem giving the whole set of phase diagrams reachable by the model.
- type: design of phase behaviour
- used: not used
- mark: in source
- source: S5

### R: Nonspecific interactions decide which crystal forms: for binary mixtures of equal-sized DNA-coated micrometre beads, changing nonspecific steric and van der Waals interactions gives a family of binary body-centred tetragonal crystals including cesium-chloride and copper-gold types, so the DNA pairing rule alone does not fix the crystal; a model of the balance between specific and nonspecific forces reproduces the experiments.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: arXiv 2501.02220 (S5 abstract only). Missing: a design rule that includes nonspecific forces and predicts the polymorph from the full set of potentials.
- type: refinement of what a design target determines
- used: not used
- mark: in source
- source: S5

### R: Valency of linker particles: for programmable atoms (DNA-coated beads) linked by multivalent electron-equivalent particles, the effective interaction mediated by linkers of arbitrary valency can be computed by a statistical-mechanical framework, converges at large valency, and there is an optimal valency maximising the interaction difference between targeted and non-targeted pairs.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: proven
- detail: arXiv 2410.23784 (S5 abstract only): derived and compared with simulations; proof status is physical derivation, not mathematical theorem.
- type: closed-form interaction for a design
- used: not used
- mark: in source
- source: S5

### R: One-component quasicrystals and open lattices from patchy particles: a single type of patchy particle can assemble an icosahedral quasicrystal and a three-dimensional octagonal quasicrystal in simulation; colloidal diamond (a diamond lattice with a photonic gap) remains a long-pursued target not yet assembled at high yield by direct design.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: titles of arXiv 2407.17212, 2408.05003 and 2304.06647 only (S5); the diamond statement is from the title "Pursuing colloidal diamond" and the broader field, not read. Link to V-037.
- type: constructions in simulation
- used: not used
- mark: own
- source: S5

### R: Sticky-sphere clusters: for N hard spheres with very short-range attraction the low-energy states are rigid clusters; a generic rigid cluster has at least 3N minus 6 contacts; the complete lists of rigid clusters are known for small N, and the equilibrium probability of each depends on its number of contacts (energy) and its symmetry and vibrational entropy; there is no proved formula for how the number of rigid clusters grows with N.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: from memory (Arkus, Manoharan and Brenner; Meng, Arkus, Brenner and Manoharan; Holmes-Cerfon), not covered by any page I read. Treat details as unverified.
- type: enumeration and counting
- used: not used
- mark: own
- source: prior

## Link hints
- Economical species count for tubules with V-522: protein or origami building blocks assembling into large specified structures with a stated yield, via a component count.
- Economical species count with V-051: programmable assembly into prescribed finite structures with provable yield.
- Multifarious capacity and certificate with V-360: one stock mixture from which any of many stored structures grows when its seed is added.
- Signal-passing particles with V-360: a trigger-recalled swarm is a multifarious mixture with hardware.
- Two-stage proofreading with V-051: yield beyond the equilibrium limit by error correction.
- Reversibility-window synchronisation with V-189: building large crystals from many parts needs pathway control since equilibrium windows overlap too little.
- Reversibility-window synchronisation with V-193: placing DNA-origami and molecular components at scale.
- Programmed pathway by time-dependent binding with V-189: design of the pathway rather than the bonds.
- Colloidal diamond with V-037: self-assembled photonic crystals with a complete bandgap.
- Hierarchical assembly cost with V-009: error rates in tile-like assembly of information-rich patterns.
- Inverse design without pathway guarantee with V-194: compiling a layout into a fabrication sequence verified in simulation.
- Cluster counting with V-558: replicators and self-replicating cluster designs.

## Impressions
Nothing here is a clean theorem; the value for the owner is that a number of design rules are stated as scaling laws with a stated mechanism, which a careful model could turn into proved statements: the species-count law for exact-size self-closing structures, the multifarious capacity with lifetime, and the window-synchronisation limit for DNA-coated beads. The count-versus-time trade-off appears in every source (more species means better yield and slower growth), so a proved trade-off curve is the most transferable object. The pages are explicit that inverse design returns free-energy minima without a pathway guarantee, which marks the gap.

## Not covered
Active and driven colloids, depletion and entropic assembly, colloidal photonic design (band-gap theory), liquid-crystal colloids, and the theory of DNA-brush interactions. The Zlotnick/Hagan capsid kinetics and the Hopfield-style capacity proofs were not opened. The sticky-sphere leaf rests on memory.
