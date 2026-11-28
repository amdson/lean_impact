# CHEM.analytical.crystallography-and-diffraction: Crystallography and diffraction (result pass)

## Before reading
Crystallography is the inverse problem of recovering atom positions from scattered intensities, with the phases lost. Its theory has five parts. (1) Ambiguity (homometry): which different structures give the same diffraction, and for which classes there is none (the Patterson function, the covariogram problem, theta series of lattices, isospectral lattices and crystals). (2) Phasing: probabilistic direct methods, positivity and atomicity constraints (Karle-Hauptman, Caratheodory-Toeplitz), iterative projection and difference-map algorithms, and the geometry of isomorphous replacement. (3) Symmetry: the classification of crystallographic groups in every dimension, and the diffraction theory of aperiodic order (model sets, Pisot substitutions, pure point spectrum). (4) Computational inversion of experimental data: indexing as a lattice decoding problem and the geometric parameter-space reformulation. (5) What a measurement set can certify about global optimality. Already held in the parent note, not repeated: uniqueness in classical one-dimensional phase retrieval, the open multidimensional provable phase retrieval, low-resolution sparse phase retrieval, FROG, powder phase identification with solid solution; held elsewhere: ptychography uniqueness (RP-689), cryo-EM and phase retrieval by semidefinite relaxation (RP-282). Before reading I recalled Schiemann's result on theta series, Rosenblatt and Seymour, Cochran's triplet distribution, Elser's difference map, the Pisot conjecture status, and the Plesken-Schulz counts of crystallographic groups.

## Sources
- S1 | https://arxiv.org/pdf/2502.02819 (Wang and Torquato, Can one hear the shape of a crystal?, 2025) | read in full: no (read the abstract and the whole introduction, including the statement of known isospectrality results; skipped the algorithm, the proofs and the inverse design section) | which crystals share a theta series | new leaves: 2
- S2 | https://arxiv.org/pdf/0808.0094 (Grimm and Baake, Homometric point sets and inverse problems, 2008) | read in full: no (read the abstract, introduction, the homometry and covariogram sections and the start of the model set section; skipped the Bernoullisation construction in detail) | homometry of point sets and model sets | new leaves: 3
- S3 | https://arxiv.org/pdf/1210.3460 (Terauds and Baake, Some comments on the inverse problem of pure point diffraction, 2012) | read in full: no (read the abstract, the introduction and the first examples; skipped the later constructions) | classification of all structures with a given Bragg diffraction | new leaves: 1
- S4 | https://arxiv.org/pdf/2510.02755 (Zschornak et al., A review on the Parameter Space Concept and its use for crystal structure determination, 2025) | read in full: no (read the abstract, the introduction, the section on the dimension of parameter spaces up to the counting of grid points, and the conclusion and outlook; skipped most of the 2,400-line text) | geometric inversion without Fourier transform | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Crystallographic_group (Wikipedia, Space group) | read in full: no (read the introduction, history, and the table of counts by dimension) | classification of space groups by dimension | new leaves: 1
- S6 | https://arxiv.org/html/2511.22875 (Nasser, Poitevin, Dalton, Robust indexing for challenging serial X-ray diffraction patterns, 2025) | read in full: no (read the abstract, the introduction and challenges, and the conclusion; skipped the method details and experiments) | indexing as lattice decoding | new leaves: 1
- S7 | https://arxiv.org/pdf/2401.07771 (Nakaishi, Pisot substitution conjecture and Rauzy fractals, 2024) | read in full: no (read the abstract, the introduction and the outline; skipped the proofs) | claimed proof of the Pisot substitution conjecture | new leaves: 1

## Result leaves
### R: Theta series of lattices: in dimension 3 or less, a lattice (a set of all integer combinations of a basis) is determined up to rotation and reflection by its theta series (the lengths of all lattice vectors with their multiplicities); in dimension 4 there are different lattices with the same theta series, and the first examples were 16-dimensional (Milnor 1964)
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Schiemann proved the dimension three case (no isospectral lattices in d at most 3); examples in dimension four are due to Schiemann and to Conway and Sloane (S1 cites a 4D example and Milnor's 16D one). A powder diffraction pattern gives the lengths of reciprocal lattice vectors with multiplicity, so this fixes the unit cell of a crystal with one lattice point in principle, in three dimensions, from line positions alone.
- type: uniqueness theorem and counterexample dimension
- used: indexing of powder patterns relies on it implicitly; not stated as a theorem in the practice literature that I saw
- mark: in source
- source: S1

### R: Conjecture: the smallest number n_min(d) of atoms in the basis of two inequivalent crystals (not related by isometries) that have the same radial distribution function, hence the same powder diffraction line positions and multiplicities, is 4, 3 and 2 in dimensions 1, 2 and 3 respectively
- topic: CHEM.analytical.crystallography-and-diffraction
- status: partial
- detail: Wang and Torquato 2025 found by a numerical search isospectral crystals with 4-, 3- and 2-atom bases in 1, 2 and 3 dimensions and proved no example exists in 1D with 3 atoms or fewer; they prove by a theorem that many of the examples have identical theta function out to infinite distance, and show a pair-potential whose low-temperature configurations form both of two isospectral 2D structures. Missing: proof that smaller bases are impossible in 2D and 3D, and the full classification.
- type: minimal ambiguity example (counterexample size)
- used: shows that pair statistics alone cannot fix a crystal; relevant to inverse design of pair potentials
- mark: in source
- source: S1

### R: Homometric point sets: two finite point sets with the same multiset of difference vectors give the same diffraction (Patterson function) and need not be congruent; an explicit pair of 15-point sets in the plane lattice is given by S2, whose difference sets agree with multiplicities (so the corresponding polyominoes have equal covariogram); two crystallographic (periodic) point sets can be homometric only if they share the same lattice of periods, and are then mutually locally derivable from each other
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Stated in S2; the pair was constructed in an earlier paper cited by S2 and verified by direct comparison of the difference multisets. The statement on periodic sets means a crystal's ambiguity under diffraction is confined to rearrangements within a common period lattice.
- type: ambiguity classification
- used: homometric mineral structures are known in practice
- mark: in source
- source: S2

### R: Open: Matheron's covariogram problem and homometry of model sets: determining a window W (a compact set) from its covariogram, vol(W intersect (x + W)), is equivalent to the homometry problem for the model set built from it by cut and project; the answer is known to be unique up to translation and inversion for convex polytopes in dimension 3 or less and for windows with inversion symmetry, but distinct homometric windows (non-convex) exist in the plane, and the general case, including convex bodies in higher dimension, is not settled
- topic: CHEM.analytical.crystallography-and-diffraction
- status: open
- detail: S2 gives the equivalence and the known uniqueness classes and the plane polyomino counterexample. The statement about higher dimensions is my reading of S2's remark that the general reconstruction is difficult; I recall that counterexamples for convex polytopes in dimension four or more have been published but did not verify this. Missing: a complete characterisation of homometric windows, and from it of the structure of quasicrystals from diffraction.
- type: reconstruction from an autocorrelation
- used: no
- mark: in source
- source: S2

### R: Perfect diffraction does not fix entropy: in one dimension there is a continuous family of mixed-spectrum systems (obtained by 'Bernoullisation' between the Rudin-Shapiro sequence and the Bernoulli coin-flipping chain, which are known to be homometric) with the same diffraction image and different entropy, and the construction extends to higher dimensions
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Grimm and Baake 2008. The consequence is that even a perfect, infinite diffraction measurement with both Bragg and diffuse parts cannot separate an ordered-looking sequence from a random one in this class; a structure of unknown randomness cannot be certified from diffraction alone.
- type: impossibility of inferring disorder from diffraction
- used: no
- mark: in source
- source: S2

### R: Solution classes of pure point diffraction: for a given pure point diffraction measure, the set of all real structures (measures) that produce it can be parametrised abstractly (Lenz and Moody, through the Halmos-von Neumann theorem and point processes); even for the simple periodic diffraction of the integers one obtains solutions that are not measures, and for the single Bragg peak at zero the real solutions among measures are plus or minus Lebesgue measure, with finite measures adding trivially
- topic: CHEM.analytical.crystallography-and-diffraction
- status: partial
- detail: Terauds and Baake 2012 explain the Lenz-Moody construction without the formalism and give one-dimensional examples; they say many questions remain, in particular whether non-measure solutions have a physical interpretation. Missing: explicit classification for aperiodic structures, and which solutions are physically realisable.
- type: classification of all structures with given diffraction
- used: no
- mark: in source
- source: S3

### R: Pisot substitution conjecture: a substitution tiling or sequence whose inflation matrix has an irreducible characteristic polynomial with a Pisot number as the leading root (all other roots inside the unit circle) has pure point diffraction (pure discrete spectrum); proven for two letters (Barge and Diamond 2002; Hollander and Solomyak 2003), and a 2024 preprint claims a proof for any number of letters by showing that the Rauzy fractal subtiles form a tiling
- topic: CHEM.analytical.crystallography-and-diffraction
- status: partial
- detail: S7 (arXiv, January 2024, one author) claims both the conjecture and the strong coincidence conjecture for general n; I did not read the proofs and I do not know whether it has been refereed or checked, so the general case should be treated as claimed, not settled. This contradicts my belief that the conjecture was open for three or more letters.
- type: classification of when aperiodic order diffracts sharply
- used: justifies the sharp diffraction of Fibonacci-type quasicrystals
- mark: in source
- source: S7

### R: Model sets (cut and project sets with a nice compact window of zero boundary measure) have pure point diffraction, and the diffraction peaks sit on the projection of the dual lattice (the Fourier module) with intensities given by the Fourier transform of the window
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Hof 1995; Schlottmann; Baake and Moody; recalled from memory and not read in the pages (S2 uses the framework). Needed for quasicrystal structure: the window determines the structure, and the homometry problem above is about whether diffraction determines the window.
- type: diffraction of aperiodic order
- used: structure analysis of quasicrystals
- mark: own
- source: prior

### R: Counts of crystallographic groups: the number of types of space groups in dimensions 1, 2, 3, 4, 5 and 6 is 2, 17, 219 (230 counting mirror-image pairs separately), 4,783 (4,894 with mirror-image pairs), 222,018 (222,097) and 28,927,915 respectively, and each dimension has finitely many (Bieberbach); the dimension 3 list of 230 was completed by Fedorov and Schoenflies by 1892
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: S5 table: 17 wallpaper groups (proof of completeness only given in 1891), 4,783 in 4D by Brown et al. 1978 (corrected 2002), the 5D and 6D counts by Plesken and Schulz 2000; the table gives the 6D number of enantiomorphic pairs as unknown. Enumerations are by computer in 4D and above.
- type: complete classification
- used: all of crystallography; symmetry-based design of metamaterials and codes
- mark: in source
- source: S5

### R: Direct methods: for a structure of N equal atoms, the phase of the triplet of structure factors E(h), E(k), E(h-k) is distributed around zero with the probability density proportional to exp(kappa cos(phase)), kappa = 2 |E(h) E(k) E(h-k)| / sqrt(N) (Cochran 1955), which together with the Sayre equation and the tangent formula determines phases from intensities alone for small structures; the Karle-Hauptman determinant inequalities state that matrices of structure factors of a non-negative density are positive semidefinite
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Hauptman and Karle (Nobel prize 1985), Cochran; recalled from memory and not read in the pages. A previous note read says direct methods are the preferred way to phase small molecules of up to about 1000 atoms in the asymmetric unit and are generally not feasible for typical proteins. Probabilistic result: the distribution of the triplet phase assumes random atom positions and fails for strong correlations.
- type: probabilistic phase relation and necessary positivity constraint
- used: all small-molecule structure solution
- mark: own
- source: prior

### R: Caratheodory-Toeplitz: in one dimension, a finite sequence of Fourier coefficients (structure factors) comes from a non-negative measure exactly when the Toeplitz matrix of the coefficients is positive semidefinite, and if that matrix has rank r less than its size the measure is unique and is a sum of r point atoms with positive weights, whose positions are the eigenvalue angles of a pencil of the matrix; in dimension two or more positive semidefiniteness is necessary but not sufficient
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Caratheodory 1911, Toeplitz, Fejer; the algorithm is the Prony or Pisarenko method. It gives exact phase-aware inversion for point-atom structures when the phases are known, and is the reason that 2m + 1 coefficients fix m atoms; the multi-dimensional failure is why the crystallographic phase problem has no simple closed solution. Recalled from memory, not in the pages.
- type: exact inversion theorem with a rank certificate
- used: signal processing; implicit in direct methods
- mark: own
- source: prior

### R: Open: a convergence or success theory for iterative phasing by projection (charge flipping, hybrid input-output, Elser's difference map, shake-and-bake) in crystallography, with atomicity and positivity constraints: under what condition on the number of reflections, resolution and number of atoms the iteration reaches the true structure from random start, and why these methods succeed for small structures and fail for large ones
- topic: CHEM.analytical.crystallography-and-diffraction
- status: open
- detail: Fixed points of Elser's difference map are known to satisfy both constraints (a solution of the constraint problem is a fixed point and conversely, as recalled) but convergence to a fixed point is not guaranteed; the parent note lists the same gap for multi-dimensional phase retrieval in general. S5's page statement that direct methods stop working beyond about 1000 atoms is practice, not a theorem. Missing: a proof of success or a hardness result for the constrained feasibility problem.
- type: algorithm analysis
- used: charge flipping is in routine use for small-molecule and incommensurate structures
- mark: own
- source: prior

### R: Parameter Space Concept: a crystal structure with m atoms is a point in an m-dimensional parameter space of coordinates (one-dimensional projections); each observed amplitude or ratio defines a piecewise analytic isosurface there, and the structure, with all its homometric partners and the non-homometric alternatives, lies where the isosurfaces intersect, so the structure is found by a geometric intersection without Fourier inversion; grid search over a three-dimensional structure needs n^(3m) points against n^m for projections
- topic: CHEM.analytical.crystallography-and-diffraction
- status: partial
- detail: Review by Zschornak, Vallinayagam, Nentwich, Meyer and Fischer 2025 (S4): resolution of picometres with few reflections, tested on synthetic structures and some realistic crystals. Limits stated: symmetry only P1 and P-1, linear equations grow like 2 n^m so m above 10 is out of reach, false minima from linearisation error, and the choice of the order of reflections is unsettled.
- type: reformulation of inversion as intersection of hypersurfaces
- used: research method
- mark: in source
- source: S4

### R: Indexing a diffraction pattern (finding the crystal orientation and assigning integer Miller indices to its few measured peaks) is a closest vector problem in the reciprocal lattice; the Babai nearest-plane algorithm on a reduced basis assigns integers in polynomial time within a factor of order 2^(n/2) of the closest lattice point, closest vector search is NP-hard in general dimension but polynomial in fixed dimension such as three, and the symmetry-aware version with outlier trimming outperforms two established indexers on three XFEL protein datasets, with the largest gains for patterns with few peaks and skewed cells
- topic: CHEM.analytical.crystallography-and-diffraction
- status: partial
- detail: Method and experiments from S6 (assumes approximate unit cell known, uses differential evolution for orientation, which is slow). The Babai bound and complexity statements are classical lattice results recalled from memory, not stated in S6. Missing: a theorem giving the number of peaks and noise level for which the indexing is unique and found, and a fast version fit for online use.
- type: reduction of a data analysis step to a known lattice problem
- used: serial crystallography pipelines
- mark: in source
- source: S6

### R: Open: a guarantee that a crystal structure refinement has found the globally best-fitting model, such as a branch-and-bound certificate over positions and occupancies for a given diffraction data set, or the full list of all structures within the data noise (value pass question)
- topic: CHEM.analytical.crystallography-and-diffraction
- status: open
- detail: My formulation. The Parameter Space Concept (S4) enumerates all solutions within an error envelope for small m but not for larger structures; ordinary refinement is local least squares from a starting model. Missing: certified global search for m atoms with the diffraction forward model, with a bound that grows slowly in m; hardness is plausible because the underlying inversion contains subset-sum-like sign problems.
- type: certificate of global optimality
- used: no
- mark: own
- source: S4

### R: Isomorphous replacement geometry: for a reflection, the known heavy-atom structure factor and the measured amplitudes of the native and derivative crystals fix the protein phase to two values (the intersection of two circles in the Harker construction), and a second derivative with a non-collinear heavy-atom contribution (or anomalous scattering) selects one, so that two derivatives give a unique phase for every reflection when the data are exact
- topic: CHEM.analytical.crystallography-and-diffraction
- status: proven
- detail: Classical (Harker 1956, Perutz), recalled from memory, not in the pages. In practice errors leave residual ambiguity, which is why phase probability distributions and density modification are used. A designed-experiment type of result: add a measurement to remove an exact two-fold ambiguity.
- type: experiment design that removes an ambiguity
- used: heavy-atom and anomalous phasing of proteins
- mark: own
- source: prior

## Link hints
- Theta series result and the isospectral crystal conjecture with V-212: automatic identification of phases from powder line positions and multiplicities
- Isospectral crystals with V-050: particle interaction rules that assemble one target crystal and not an isospectral rival
- Homometry and model sets with V-816: an icosahedral quasicrystal assembled from programmed particles and verified by diffraction
- Pisot substitution conjecture with V-815: designed aperiodic or diamond-type photonic structures with sharp diffraction
- Crystallographic group counts with V-005: crystal structure prediction with a guarantee that no stable form was missed (enumerating symmetry classes)
- Crystallographic group counts with V-199: a complete list of the crystal forms a drug molecule can adopt
- Indexing as closest vector problem with V-572: single-molecule imaging from coherent X-ray pulses needs orientation recovery of sparse patterns
- Caratheodory-Toeplitz inversion with V-571: recovery from diffraction intensities by an algorithm with a proof
- Direct methods and projection algorithm gap with V-571: phase retrieval algorithms with provable convergence
- Isomorphous replacement geometry with V-800: DNA crystals holding proteins at known positions for X-ray structure
- Certified global refinement with V-582: predicting the stable crystal forms with a computed certificate
- Perfect diffraction not fixing entropy with V-212: honest error bars on identification from diffraction

## Impressions
The crystallographic literature holds a surprising number of clean negative results (homometry, isospectrality, entropy not fixed by diffraction) and a few classification theorems that are used daily but are not framed as results outside the field. The theta-series result in dimension three, together with the new conjecture on bases, bears directly on how much a powder pattern can ever determine. The open phasing question (why projection algorithms succeed and what limits them) is a precise algorithmic problem with no theory. Transfers I see: the covariogram and homometry theory to any inverse problem from a correlation function; the lattice decoding view of indexing to other lattice-based measurement problems; the Caratheodory-Toeplitz rank certificate to line spectra in other fields. A page (S7) contradicted my belief that the Pisot substitution conjecture was open for three or more letters; it claims a proof, which I could not check.

## Not covered
Dynamical (multiple) scattering and electron diffraction forward models; maximum entropy and Bayesian density modification; Laue and time-resolved diffraction; total scattering and pair distribution function inversion; neutron diffraction and magnetic structure; Bragg coherent diffraction imaging; the Bragg-peak statistics (Wilson distributions); small-angle scattering uniqueness. S5 was read only in part; the proofs in S1 to S4 and S7 were not read.
