# CHEM.materials.crystal-structure-prediction: Crystal structure prediction (result pass)

## Before reading
Crystal structure prediction asks: given a chemical formula (and sometimes pressure), find the periodic arrangement of atoms with the lowest energy. The mathematics around it falls into four groups. (1) Hardness and certificates: what can be proved about how hard the minimisation is, and what a proof of optimality would look like (integer programming on a grid, duality bounds). (2) Exact minimisers of model energies: the proved cases in which the best periodic arrangement is known for a whole family of potentials at once (universal optimality of the integer lattice, the hexagonal lattice, E8 and the Leech lattice), plus classical lattice-energy theorems (Montgomery, Rankin, Epstein zeta function). (3) The search space: space groups, site multiplicities (Wyckoff positions), the way a symmetry label constrains a formula. (4) What is not well defined: the Buckingham potential collapses at short range, the Coulomb sum depends on summation order, and a grid optimum is only an upper bound on the continuum optimum. The parent note (CHEM.materials.result.md) already holds: the crystallization conjecture, the Heitmann-Radin link to sphere packing and Kepler, the space-group classification, the missing stability certificate, and generic NP-hardness from memory. I do not repeat those. Method note: this unit was read from pages (see Sources). One page (the Nature paper on optimality guarantees, Gusev and co-authors 2023) is a publisher page and was not opened; what is said about it comes from a search summary and from a sentence in a survey. Two earlier beliefs were overturned (see end of Sources).

## Sources
- S1 | https://arxiv.org/pdf/1910.12026 (Adamson, Deligkas, Gusev, Potapov, "On the Hardness of Energy Minimisation for Crystal Structure Prediction", Fundamenta Informaticae 2021) | read in full: partly. Read: abstract, the whole introduction, the table of results, the whole conclusions and future work. Skipped: the proofs of sections 2 to 5 | the first formally proved NP-hardness results for variants of crystal structure prediction (removal problem) | new leaves: 3
- S2 | https://arxiv.org/pdf/2003.12442 (Antypov, Deligkas, Gusev, Rosseinsky, Spirakis, Theofilatos, "Crystal Structure Prediction via Oblivious Local Search", 2020) | read in full: partly. Read: abstract, introduction, section 2 (energy function, relaxation, the four problem definitions and Open Questions 1 to 5), the conclusions. Skipped: the local search algorithms and experiments | formal problem statements and five stated open questions | new leaves: 4
- S3 | https://arxiv.org/html/2611.17670v1 (Hu and Feng, "Crystal Structure Prediction from Search to Learning: A 30-Year Expedition", November 2026) | read in full: partly. Read: abstract, contents, sections 2.3, 4.3, 8.1, and the whole of section 15 (weaknesses, future directions, conclusions). Skipped: sections 3 to 7, 9 to 14 | what certificates exist, how symmetry enters the search, leaderboard facts | new leaves: 5
- S4 | https://arxiv.org/pdf/2611.06278 (Faulhuber and Petersen, "Uniqueness of the hexagonal lattice's universal optimality", November 2026) | read in full: partly. Read: abstract, sections 1 and 1.1 and 1.2 (definitions, theorem 1.2, corollary 1.5, related work), the reference list entry for the main cited result. Skipped: proofs in sections 2 to 6 | universal optimality in dimensions 1, 2, 8, 24, uniqueness in 2D, the Epstein zeta and theta function history | new leaves: 5
- S5 | https://arxiv.org/pdf/2110.08728 (Luo, Wei, Zou, "On universally optimal lattice phase transitions and energy minimizers of completely monotone potentials", 2021) | read in full: no. Read: abstract and the first three pages (setting of two competing species). Not read: the proofs | lattice minimisers for two-species systems | new leaves: 1
- S6 | search summary only: web search on certificates for crystal structure prediction (Gusev and co-authors, Nature 619, 2023, "Optimality guarantees for crystal structure prediction"; Chemistry World news item) | read in full: no (search summary) | integer programming with branch and cut on a discretised cell, tested on garnet and spinel | new leaves: 1

Overturned by pages: (a) In the parent note a leaf said that NP-hardness of crystal structure prediction was proved by Wille and Vennik in 1985 (from memory). S1 says the opposite: computational chemistry papers repeatedly called the problem "NP-hard" without proof, and S1 gives "the first set of formally proven NP-hardness results", for a removal variant on a grid; S2 says that for the full problem (choose any cell and any arrangement) "there are no correct NP-hardness results in the literature". So full hardness is open, not proven. (b) I expected the universal-optimality programme (Cohn-Kumar) to be stuck at dimensions 1, 8 and 24. S4 reports that the planar hexagonal lattice was shown universally optimal in a preprint by OpenAI dated 23 September 2026 (I could not open that preprint; the claim is taken from S4), and S4 itself adds uniqueness among periodic configurations. (c) S3's abstract says that, within its audit of 68 examined materials, no deep generative model predicted a structure before experiment; I had expected at least one.

## Result leaves
### R: The removal variant of crystal structure prediction is NP-complete: given charged ion positions on a three-dimensional grid and a pair energy from a broad class (containing the Buckingham-Coulomb potential), deciding whether removing a charge-neutral set of ions with a stated total positive charge leaves a configuration with energy below a threshold is NP-complete, even with two ion species of charge plus and minus one and Buckingham-Coulomb energy (reduction from independent set on penny graphs), and with the plain Coulomb potential when charges are unbounded (reduction from knapsack). For energies in the broad class the problem cannot be approximated within a factor n to the power 1 minus epsilon in polynomial time unless P equals NP.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Adamson, Deligkas, Gusev and Potapov (conference version 2020, journal 2021). Table of theorems 3.1 to 3.4, 4.5, 5.1 in S1. The proof works inside one unit cell and ignores the infinite periodic sum.
- type: hardness of a grid variant
- used: not used outside the field; theorem 4.5 was later reused to show hardness of a related optimal-transport problem for density functional theory (as stated in S1)
- mark: in source
- source: S1

### R: Open: the full crystal structure prediction problem is NP-hard. Writing every grid position as occupied by every possible ion turns the removal problem into the full problem on a grid, so S1 argues hardness is likely, but the periodic infinite Coulomb sum, realistic charges and continuous positions are not covered, and the four problems MinEnergy, MinStructure, AvgEnergy and AvgStructure (a unit cell with n ions below a given energy; the best such cell; the same with any n and average energy per ion) have no correct hardness proof and no proved bounds.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: S1 conclusions and S2 Open Question 4. Missing: a hardness proof for the periodic Coulomb sum with bounded charges and species, or a polynomial algorithm for some restricted family (for example fixed small cell, two species).
- type: complexity classification gap
- used: not used outside the field
- mark: in source
- source: S1, S2

### R: Open: a purely combinatorial approximation to the lattice energy. S2 defines a "depth energy" (count only interactions out to k shells of neighbours using the charges and Buckingham coefficients) and conjectures that the arrangement minimising the depth-1 or depth-2 energy is the same as the arrangement minimising the full energy computed by the standard code GULP. Numerical evidence is given; no proof, and no statement of which potentials the claim would cover.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: S2 Open Question 1 and the conclusion. Missing: a theorem that, for a class of potentials and compositions, the minimisers of a finite-range truncation are minimisers of the full energy, or an error bound for how far the truncation can mislead.
- type: conjecture on truncation
- used: not used
- mark: in source
- source: S2

### R: Open: learn the pair-potential parameters from few energy evaluations. Given a composition and an oracle that returns the energy of any structure, recover the Buckingham coefficients A, B and C for every pair of species using a number of oracle calls polynomial in the number of species, with a stated accuracy. S2 poses this and notes that several coefficient sets exist for one composition.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: S2 Open Question 2. Missing: identifiability analysis (which structures to query so that the coefficients are determined), query complexity bound, noise tolerance.
- type: query complexity of parameter learning
- used: fitted by hand or least squares in practice
- mark: in source
- source: S2

### R: Open: a faster method for an approximate local minimum of the energy of a crystal with three variants: cell shape fixed and atoms free; atoms fixed and cell free; both free. S2 asks for a provable guarantee that is cheaper than running gradient descent against an energy oracle.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: S2 Open Question 3. Missing: a convergence rate to an approximate stationary point that exploits the explicit pair-sum form; known gradient-descent rates apply but with constants that depend on the smallest atom distance.
- type: algorithmic open problem
- used: gradient-based relaxation is used everywhere, without proved rates for this energy
- mark: in source
- source: S2

### R: Certificates from integer programming exist only on a grid: if atoms are restricted to sites of a discretised periodic cell, the energy (a sum of pair terms over occupied sites) is a quadratic binary optimisation problem, and branch and cut then gives upper and lower bounds on the best grid energy and a proof of optimality when they meet. This was done for garnet-type and spinel-type compounds (the spinel cell has 62 distinct atomic positions and took about an hour; search summary).
- topic: CHEM.materials.crystal-structure-prediction
- status: partial
- detail: Gusev and co-authors, Nature 2023 (S6 only; S3 section 4.3 says the guarantee "holds for the discretized formulation" and does not carry over to the continuous relaxation). Missing: a proved relation between the grid optimum and the continuum optimum (next leaf), and a pair-potential model accurate enough that the grid optimum is meaningful.
- type: exact optimisation on a discretisation
- used: research use only
- mark: in source
- source: S6, S3

### R: A grid optimum is an upper bound on the continuum optimum, not a lower bound, so it certifies nothing about the continuous problem by itself. To turn it into a lower bound one needs a modulus of continuity: if every atom of the true minimiser is within delta of a grid site and the energy has Hessian norm at most L on the relevant set, then grid optimum minus continuum optimum is at most one half L delta squared per atom (because the gradient vanishes at the minimiser). That bound depends on the smallest allowed distance, and without a hard core the Buckingham energy has no useful L (next leaf).
- topic: CHEM.materials.crystal-structure-prediction
- status: partial
- detail: Elementary argument, own; not found written for crystals in the pages read. Missing: an explicit L for Buckingham-Coulomb energy with a stated minimum distance, a proof that the continuum minimiser keeps that minimum distance, and a version for the cell parameters (which the grid fixes).
- type: certificate transfer from grid to continuum
- used: not used
- mark: own
- source: prior

### R: The Buckingham potential has no global minimum without a cutoff: the attractive term minus C over r to the sixth beats the repulsive A times exp(minus B r) at small distance, so the energy of two ions tends to minus infinity as the distance goes to zero (the Buckingham catastrophe). Any statement of "the global minimum of a Buckingham-Coulomb structure" therefore needs a hard core or a minimum distance, and the global search problems MinEnergy and AvgEnergy of S2 are ill posed unless such a restriction is added.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Elementary and well known to modellers; S2 and S1 do not mention it, and S1 handles overlapping ions by removal. Missing: a standard well-posed formulation (minimum distance as a stated constraint) for which complexity and certificate results are stated.
- type: well-posedness of the model
- used: handled in codes by a short-range cutoff
- mark: own
- source: prior

### R: The periodic Coulomb sum depends on the order of summation: for a charge-neutral periodic cell the sum over pairs of charges converges only conditionally, and the value differs by a term proportional to the square of the cell dipole moment divided by the volume between summation by growing spheres and by growing slabs or in vacuum; Ewald summation fixes the choice (conducting boundary). A crystal energy comparison between two structures is therefore well defined only for a stated boundary condition, and structures with a net cell dipole can change rank with the choice.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: de Leeuw, Perram and Smith 1980 for the dipole term (from memory, not read); S1 and S2 state conditional convergence ("converges conditionally") without the dipole term. Missing: for search methods, a rule that makes candidate ranking independent of the choice, or a bound on the effect.
- type: well-posedness of the energy function
- used: handled in all periodic codes by a convention
- mark: own
- source: S1

### R: Universal optimality in one dimension: the integer lattice is the unique periodic arrangement of density 1 on the line that minimises, among all periodic arrangements of equal density, every energy given by a completely monotone function of squared distance (every Gaussian energy, every inverse power, every superposition of Gaussians). Proved by Cohn and Kumar (2007); an earlier proof for a wide class of potentials is by Ventevogel and Nijboer.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: S4 section 1.2 for the statement and history. A potential is completely monotone if it is nonnegative, decreasing, convex and so on for all derivatives; by the Bernstein-Widder theorem such potentials are exactly mixtures of Gaussians, so it is enough to prove optimality for all Gaussian widths. Missing: potentials with an attractive part (Lennard-Jones, Buckingham) are not completely monotone, so the theorem does not cover them.
- type: exact minimiser for a family of potentials
- used: not used outside mathematics
- mark: in source
- source: S4

### R: Universal optimality in dimensions 8 and 24: the E8 lattice and the Leech lattice minimise every completely monotone energy of squared distance among all periodic point arrangements of the same density in dimension 8 and 24 respectively, and are the unique periodic arrangements that do so. The proof builds an auxiliary ("magic") function whose Fourier transform saturates a linear programming bound; the same method gave the sphere packing proofs in dimensions 8 and 24.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Cohn, Kumar, Miller, Radchenko and Viazovska (2022, arXiv 1902.05438; statement from S4 section 1.2, the paper itself not opened). Missing: any such theorem in dimension 3, the one that matters for crystals; no universally optimal configuration is expected there (from memory, face-centred and body-centred cubic each win for some Gaussian width among lattices).
- type: exact minimiser certified by dual (linear programming) bound
- used: not used in crystallography; used in coding theory
- mark: in source
- source: S4

### R: Universal optimality of the planar hexagonal lattice: among all periodic point arrangements in the plane of density 1 the hexagonal (triangular) lattice minimises every Gaussian energy and hence every completely monotone energy of squared distance (the Cohn-Kumar conjecture 9.4). S4 attributes the proof to an OpenAI preprint of 23 September 2026, built from an auxiliary function with a numerical certificate, error bounds and Fourier complementation, and notes the preprint proves minimality but not uniqueness.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Stated in S4 sections 1 and 4 (references there to equation 6.4 of the preprint). I could not open the preprint and have not checked the proof; the proof relies on a certificate whose numerical part would be a candidate for machine checking. Missing: a machine-checked version; the three-dimensional analogue.
- type: exact minimiser certified by a dual function with computed certificate
- used: not used outside mathematics
- mark: in source
- source: S4

### R: Uniqueness of the hexagonal lattice: every periodic configuration in the plane with density 1 satisfies the Gaussian energy inequality against the hexagonal lattice, and if equality holds for even one Gaussian width, or for every width, the configuration is the hexagonal lattice up to Euclidean motion. For every nonzero completely monotone potential of squared distance with finite hexagonal energy, equality holds only for configurations congruent to the hexagonal lattice. Uniqueness cannot be asked among all point sets because deleting finitely many points keeps density and energy.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Faulhuber and Petersen, November 2026 (S4, theorem 1.2 and corollary 1.5; proofs not read). Part (A) uses only the decay of the Gaussian energy and the uniqueness of the densest periodic sphere packing in the plane; part (B) uses properties of the auxiliary functions of the preprint it builds on.
- type: uniqueness of a minimiser
- used: not used outside mathematics
- mark: in source
- source: S4

### R: Lattice minimisers (restricted class): among lattices of fixed density, the hexagonal lattice uniquely minimises the lattice theta function sum of exp(minus pi alpha times squared length) for every alpha greater than zero (Montgomery 1988); by the Mellin transform identity it minimises the Epstein zeta function (the sum of the inverse 2s-th power of lengths) for every real s greater than zero except s equals one handled by a difference of zeta values (Rankin, Cassels with a gap repaired by Ennola, simplified by Diananda).
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: S4 section 1.2. This is the lattice-only version, strictly weaker than the universal optimality leaf above. Missing: a version with a motif (several atoms per cell) for two-species ionic energies, where the interactions have opposite signs and the completely monotone argument fails.
- type: exact minimiser among lattices
- used: used to justify lattice choices in Wigner-crystal and vortex-lattice theory
- mark: in source
- source: S4

### R: Two competing species on a lattice: for energies that are the sum of two completely monotone functions of squared distance, the minimum over two-dimensional lattices lies exactly on a particular curve that is part of the boundary of the fundamental region of lattice shapes, and over one interval of the parameter the square lattice is optimal; this gives the hexagonal, rhombic, square, rectangular sequence of lattice shapes seen in two-component condensates and superconductor models. The result also locates minimisers of sums of two Eisenstein series.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Luo, Wei and Zou 2021 (S5, abstract and setup only; proofs not read). Missing: three dimensions, general numbers of species, non-lattice arrangements, and potentials with both signs, which is the case for ionic crystals.
- type: lattice phase transition theorem
- used: not used in structure search
- mark: in source
- source: S5

### R: Open: the body-centred cubic lattice minimises the energy of point charges in a uniform neutralising background (the Wigner crystal energy) among all periodic arrangements of equal density, not only among lattices. Among lattices body-centred cubic is the minimiser (Ennola 1964, from memory); no proof for all periodic arrangements is known, and by the universal optimality results above the planar analogue (hexagonal lattice) is now a theorem only for completely monotone potentials, which the Coulomb potential with background is not.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: From memory (Ennola for lattices; Cohn and Kumar list the question; Bétermin and Sandier for related two-dimensional logarithmic and Coulomb cases). Not found on the pages read. Missing: an extension of the linear programming (dual function) method to the Coulomb case, where the potential is long range and not completely monotone.
- type: open conjecture with a proved restriction
- used: used as an assumption in plasma and white-dwarf physics
- mark: own
- source: prior

### R: Aperiodic ground states can be forced by short-range rules: the Penrose tilings are the only tilings obeying a finite set of matching rules (Penrose; Socolar and Taylor for single tiles), and an energy that rewards matched edges has them as its minimisers, so there are finite-range interactions whose ground states have no translation symmetry. For pair potentials with radial symmetry this has not been settled: quasicrystal-like ground states are found numerically for double-well potentials but no proof exists that a radial pair potential has an aperiodic minimiser of positive density.
- topic: CHEM.materials.crystal-structure-prediction
- status: partial
- detail: From memory (Penrose 1974 and de Bruijn; Socolar and Taylor 2011; numerical work on double-well potentials by Engel and Trebin 2007 and by Dotera and co-workers). Not found on pages read; S3 states that the crystallographic framework assumes periodic cells and that the concern about aperiodic and disordered phases is largely outside CSP codes. Missing: a theorem either way for radial potentials in two dimensions.
- type: existence of aperiodic minimisers
- used: matching rules guide quasicrystal tilings in design
- mark: own
- source: prior

### R: Symmetry labels constrain but do not determine a structure: for a fully ordered, fully occupied cell with a given space group, the chosen site orbits must satisfy multiplicity balance, the sum of orbit multiplicities of species alpha equals the required count N_alpha, but balance is necessary and not sufficient because distinct orbits must not collide, special sites cannot be occupied twice and distance constraints must hold. Balance alone is a small integer knapsack problem whose item sizes are the (few) site multiplicities of the group, so it is solvable in time polynomial in the cell size (dynamic programming, own remark); the hard part is the geometric part.
- topic: CHEM.materials.crystal-structure-prediction
- status: partial
- detail: S3 section 8.1 states the balance condition and its insufficiency. Missing: a count of the symmetry-distinct feasible assignments for a given formula and cell size, and a decision procedure for the geometric feasibility with a hardness classification.
- type: search-space structure
- used: used in random structure generators (RandSpg, PyXtal)
- mark: in source
- source: S3

### R: Open: a complete symmetry-adapted enumerator with a count: for a given formula, cell volume range and distance constraints, list all combinatorial types (space group, assignment of species to site orbits) and bound how many continuous parameter families each contributes, so that a search over symmetry can be declared exhaustive at the discrete level. Present generators sample such types at random with no coverage statement.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: Own; combines S3 section 8.1 (variables are a discrete choice plus continuous parameters) with the finite classification of 230 space groups already held. Missing: an exact generating-function count of site-orbit combinations per group, and for the continuous part a bound on the number of local minima per type (known only empirically and for toy energies).
- type: finite combinatorial enumeration with a coverage claim
- used: not used
- mark: own
- source: S3

### R: Stopping rule for random structure search, proved and open parts: if a local minimum has relaxation basin occupying a fraction p of the proposal distribution, then after N independent random starts the probability of never reaching it is (1 minus p) to the N, so N at least ln(1/delta) over p gives confidence 1 minus delta. This is exact but useless without a lower bound on p for the global minimum; no such lower bound for the basin of the ground state exists, and S3 observes that the proposal distribution and the basin volumes together decide what is found.
- topic: CHEM.materials.crystal-structure-prediction
- status: partial
- detail: The probability statement is elementary (own). S3 section 5 gives the qualitative point. Missing: a bound on basin volume of the ground state as a function of cell size and energy gap to the next minimum for a stated model, or a data-driven estimator of unseen basins (a species-richness estimator) with coverage guarantee.
- type: probabilistic coverage with missing parameter
- used: used informally (searches stopped when the lowest structure stops changing)
- mark: own
- source: S3

### R: Open: calibrated ranking. Search methods often contain the right structure without ranking it first (on a 46-target benchmark the best method recovers 35 targets as top choice and 41 within its top 20, per S3), and competing forms differ by a few millielectronvolts per atom. A guarantee of the form "the true minimum of the reference energy is among the returned k candidates with probability at least 1 minus delta" would need the model error to be bounded or conformally calibrated across structure types; no such statement has been proved or even stated for crystal energy ranking.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: S3 sections 15.1 and 15.2 (the benchmark numbers and the call for evaluators that combine free-energy corrections with calibrated uncertainty). The distribution-free coverage method of conformal prediction is held under another leaf; the difficulty here is exchangeability across structure types. Missing: a probabilistic guarantee for the top-k set, with a tested coverage rate.
- type: missing statistical guarantee
- used: not used
- mark: in source
- source: S3

### R: Open: a generator of crystal structures with a coverage property: output distribution exactly invariant under the space-group action and with positive probability on every feasible site-orbit assignment of the requested formula. Learned generators trained on cells of at most 20 atoms cannot represent larger cells, and controlled tests link recovery to structure types seen in training, so none has a coverage guarantee, and within S3's audit of 68 examined materials none predicted a structure before it was found by experiment.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: S3 abstract and section 15.1. Missing: a construction and proof of support (every feasible assignment has non-zero density) and a measure of distance to the target distribution beyond recovery rates on known structures.
- type: missing guarantee for generative models
- used: not used
- mark: in source
- source: S3

## Link hints
- Integer programming on a grid, with the grid-to-continuum transfer bound, with V-005: a certificate that no more stable form was missed, for a stated energy model and cell.
- Hardness of the removal problem and open full-hardness question with V-005 and V-028: tells how much any prediction-then-synthesis rule can promise on the search side.
- Universal optimality of E8, Leech, hexagonal lattices with V-037 and V-342: photonic and structured crystals designed as minimisers of a family of potentials, with a proof of which arrangement is best for all widths at once.
- Universal optimality and uniqueness theorems with V-050 and V-012: designing interaction rules so that one chosen crystal is the unique minimiser, extended from completely monotone (purely repulsive) potentials to ones with attractive parts.
- Two-species lattice minimisers with V-623 and V-626: how few component types are needed and which lattice a two-component mixture adopts.
- Penrose matching rules (aperiodic ground states from local rules) with V-189 and V-624: local rules for assembly that force a chosen pattern, and the open case for radial potentials.
- Symmetry-adapted enumerator with V-199 and V-582: listing the crystal forms of a molecule by symmetry type with a stated count.
- Calibrated ranking with V-582 and V-583: a computed certificate that a drug form is the most stable, which needs error control on the energy ranking.
- Generator coverage with V-579 and V-578: target selection for a planner that goes from target crystal to precursors needs targets that are not only known structure types.
- Coulomb sum order dependence with V-198 and V-621: energy comparisons for ionic materials and for whether a predicted layered crystal can form depend on a stated boundary condition.

## Impressions
The strongest material here is on the "exact minimiser" side: the dual-function method (linear programming bound with an explicit auxiliary function) has just produced complete proofs in dimensions 1, 2, 8 and 24, and the planar proof uses a numerical certificate with error bounds, which is a natural thing for a machine to re-check or extend. Dimension 3 is the one that matters for chemistry and is the open case; the realistic energies (attractive and repulsive, charged) fall outside the completely monotone class, so a theorem for the ionic case would be a new object. The hardness literature turned out to be much thinner than my earlier note assumed: the first proofs date from 2020 and cover only a grid removal variant, so a clean complexity classification of the periodic problem is open and probably approachable. Two small but real gaps (ill-posed Buckingham energy; grid optimum is an upper bound only) are the kind of elementary issue that blocks a certificate and would have to be fixed before any claim of "global minimum" can be machine-checked.

## Not covered
Molecular-crystal specific theory (conformer packing, polymorph free energies); first-principles free-energy methods; high-pressure structure prediction results; the details of generative-model architectures and benchmarks (S3 sections 9 to 14); the proof of the planar universal optimality (preprint not opened); the proofs inside S1, S2, S4 and S5; tilings and quasicrystal mathematics beyond the Penrose statement.
