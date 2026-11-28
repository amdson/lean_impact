# CHEM.analytical.mass-spectrometry: Mass spectrometry (result pass)

## Before reading
A mass spectrometer weighs charged molecules or their fragments, so its mathematics is mostly about reconstruction from partial mass information. Four result families belong to the topic. (1) Reconstruction problems: recover a sequence or a set of positions from the multiset of masses of its pieces (substring compositions, the turnpike problem, partial digests). These are clean combinatorial statements with proofs and open cases, and they are directly the problem of sequencing a polymer by breaking it. (2) Counting and complexity of interpretation: how many chemical formulas fit a mass, how hard is it to compute the best fragmentation tree, how the isotope pattern is computed. (3) Confidence statements: false discovery rate control with decoys, and what replaces them when the answers are generated rather than looked up. (4) Instrument-side theory: the Fourier uncertainty limit on resolving two close peaks, super-resolution beyond it, ion trap stability, multiplexing by codes (Hadamard, coin weighing), and mass sensing by mechanical resonators. Before reading I recalled the string reconstruction results of Acharya, Das, Milenkovic, Orlitsky and Pan; the Rosenblatt and Seymour factorisation view of homometric sets; the maximum colorful subtree hardness of fragmentation trees; the IsoSpec optimal isotopologue set; conformal selection (Jin and Candes); Lindstrom and Cantor-Mills coin weighing; Candes and Fernandez-Granda super-resolution; Mathieu stability. The parent note already holds target-decoy false discovery rate control and molecular formula decomposition by dynamic programming; those are not repeated.

## Sources
- S1 | https://arxiv.org/pdf/1403.2439 (Acharya, Das, Milenkovic, Orlitsky, Pan, String reconstruction from substring compositions, 2014) | read in full: no (read the abstract, the whole motivation and definitions, the summary of results, the relation to other work, and the conclusions with open questions; skipped the proofs of sections 4 to 14) | exact lengths for which every string is determined by substring compositions | new leaves: 6
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12715313/fullTextXML (Sachsenberg et al., Perspectives in computational mass spectrometry, Bioinformatics Advances 2025) | read in full: no (read the introduction, the instrument and acquisition sections, the whole section on statistical confidence, the machine learning passage and the conclusions; skipped the repository, privacy and community sections) | field-wide challenges; mostly infrastructure and confidence estimation | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3648359/fullTextXML (Scheubert, Hufsky, Boecker, Computational mass spectrometry for small molecules, J. Cheminformatics 2013) | read in full: no (read the introduction, the mass accuracy passage, the whole molecular formula identification section, the in silico fragmentation and fragmentation tree sections and the conclusion; skipped experimental setups, networks and software lists) | de novo structure elucidation state of the art | new leaves: 4
- S4 | https://arxiv.org/pdf/1804.02340 (Dominguez-Medina et al., Charge-independent mass spectrometry of single virus capsids above 100 MDa with nanomechanical resonators, 2018) | read in full: yes, except the methods supplement | mass of single particles from two resonator modes; 105 megadalton capsids weighed | new leaves: 2
- S5 | https://arxiv.org/pdf/1904.05946 (Driver et al., Partial covariance two-dimensional mass spectrometry for determination of biomolecular primary structure, 2019) | read in full: no (read the abstract and the introduction up to the statement of the identifiability gap; skipped methods and results) | one-dimensional fragment mass lists cannot separate some isomers even at infinite accuracy | new leaves: 1
- S6 | https://export.arxiv.org/api/query?id_list=2201.09955 and 2208.14963 (algebraic algorithm for string reconstruction, 2022; reconstruction from prefix and suffix compositions, 2022) | read in full: no (abstract pages only) | follow-up results on algorithms and codes | new leaves: 3

## Result leaves
### R: Reconstruction of a sequence from the masses of all its contiguous pieces: if every substring's composition can be read from its mass and every substring appears once, then every binary string of length 7 or less, and of every length n for which n + 1 is a prime or twice a prime, is determined up to reversal by the multiset of its substring compositions, while for every length n with n + 1 a product of two integers each at least 3 (n = 8, 11, 14, ...) there are two non-reversal strings with the same multiset (for example 01001101 and 01101001); over larger alphabets the recursive reduction to binary strings carries the result over
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Acharya, Das, Milenkovic, Orlitsky and Pan 2014, motivated by protein sequencing from fragment masses. The two idealising assumptions are that composition follows from mass and that all pieces are seen equally often; real spectra violate both.
- type: exact reconstruction threshold for a measurement scheme
- used: not used in instrument software; cited in coding theory for polymer data storage
- mark: in source
- source: S1

### R: Equicomposable strings are characterised algebraically: writing a binary string s as a two-variable polynomial P_s, two strings have the same substring composition multiset exactly when P_s times its reciprocal equals P_t times its reciprocal, and the set of strings equicomposable with s corresponds exactly to the products formed by choosing, for each irreducible factor of P_s over the integers, that factor or its reciprocal
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Acharya et al. 2014, extending the Rosenblatt and Seymour factorisation theory of turnpike solutions. This turns the question of how many confusable strings exist into a question of the factorisation of 0-1 polynomials.
- type: algebraic classification
- used: not used outside the field
- mark: in source
- source: S1

### R: Counting confusable strings: with n + 1 = 2^e0 p1^e1 ... pk^ek, the largest number E_n of mutually equicomposable strings of length n satisfies 2^(floor(e0/2) + e1 + ... + ek) <= E_n <= min( 2^((e0+1)(e1+1)...(ek+1) - 1), (n+1)^1.23 ), the lower bound is tight when n + 1 is a prime power or twice a prime power, and for n = 3^k - 1 it equals (n+1)^(log base 3 of 2)
- topic: CHEM.analytical.mass-spectrometry
- status: partial
- detail: Acharya et al. 2014, by interleaving constructions (lower bound) and cyclotomic polynomials (upper bound). Open whether the lower bound is always tight, which would mean every string is confusable with at most a sublinear number of others.
- type: extremal count
- used: not used
- mark: in source
- source: S1

### R: Open: whether most strings of a given length are reconstructable from their substring composition multisets, and whether the interleaving construction describes all confusable strings
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: The authors link the first question to the open problem of whether most polynomials with 0 and 1 coefficients are irreducible over the integers, and to whether the number of distinct composition multisets is close to 2^n. Also open: the ring version (upper bounds), whether some errors in the compositions can be tolerated, and what happens when only a fraction of the substrings is given.
- type: typical-case reconstruction
- used: not used
- mark: in source
- source: S1

### R: Random strings over an alphabet of at least four letters are reconstructed from their substring compositions by a backtracking algorithm in time O(n^2 log n) with high probability, and an algebraic algorithm that needs no backtracking under stated factorisation conditions runs in O(n^2) and reconstructs larger classes of strings than the earlier code construction of Pattabiraman et al. by a linear factor in codebook size
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Acharya et al. 2014 (random strings, via transience of high-dimensional random walks); the 2022 follow-up (abstract only read). Both are typical-case or conditional, not worst-case, results; the generic reduction to the turnpike problem gives some polynomial algorithm but of high degree.
- type: algorithm with probabilistic or conditional guarantee
- used: not used
- mark: in source
- source: S1, S6

### R: Reconstruction from prefix and suffix compositions only (the pieces a polymer gives when read from its two ends): for every length n >= 6 there is a string that cannot be reconstructed up to reversal; all reconstructable strings of each length are described explicitly, the set of strings sharing a prefix-suffix composition multiset is constructed with a size formula, a composition code of maximal size is built, and two code classes correct missing compositions and mass-reducing substitutions
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: 2022 preprint (abstract page only read, statements as in the abstract). It raises two new problems: reconstruction when a constant number of substring compositions is lost, and when only substrings of length up to r are given; codes are given only under some conditions.
- type: reconstruction codes for a mass readout
- used: motivated by polymer-based data storage; not used in practice
- mark: in source
- source: S6

### R: Open: reconstruction of a sequence when only a fraction of the substring compositions is observed, or when some masses are wrong (the real situation in fragmentation, where some bonds rarely break and masses carry error); a theorem giving how many pieces and what error rate still determine the sequence, with a decoder
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: S1 poses missing fraction and errors as open; S6 begins the case of a constant number of lost compositions and bounded substring length. Missing: sharp thresholds, and a decoder that tolerates the unequal cut probabilities of real fragmentation methods.
- type: robust reconstruction
- used: not used
- mark: in source
- source: S1, S6

### R: Turnpike problem (recover the positions of n points on a line from the multiset of all their pairwise distances): solutions are not unique in general (homometric sets exist), a backtracking algorithm solves it in time polynomial in the largest distance and exponential in the worst case, and it is open whether there is an algorithm polynomial in n alone
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: S1 states the polynomial-in-largest-distance algorithm and that polynomial time in n is not known. The problem arose in crystallography and is used in DNA restriction mapping; the string-composition problem is a combinatorial simplification of it. The exponential worst case of backtracking (Zhang 1994) and the factorisation description of homometric sets (Rosenblatt and Seymour 1982) are from memory.
- type: classic reconstruction problem
- used: restriction mapping software uses backtracking
- mark: in source
- source: S1

### R: Counting law for molecular formulas: the number of formulas over k elements with masses m_1 ... m_k whose total mass lies in a window of width w near mass m grows like w m^(k-1) / ((k-1)! m_1 ... m_k), so for the six elements C, H, N, O, P, S the number of candidates in a fixed relative accuracy window grows roughly with the sixth power of the mass, and the naive search for them takes time proportional to m^(k-1)
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: The growth of the naive search (doubling the mass multiplies time by 32 for six elements) is stated in S3; the count is my own volume estimate for the number of non-negative integer points in a slab and ignores chemical validity rules and the integrality of masses (formulas that are chemically impossible are filtered by the Seven Golden Rules, which S3 says still leave many at higher masses). S3 also reports an estimate by Kind and Fiehn that an instrument with 3 ppm accuracy and 2 percent error on isotope abundances beats a hypothetical 0.1 ppm instrument without isotope information. This quantifies why mass accuracy alone cannot name a large molecule.
- type: counting bound on candidate interpretations
- used: guides instrument requirements; not stated as a theorem in the field
- mark: own
- source: S3

### R: Computing the best-scoring fragmentation tree (a rooted tree on sub-formulas of the precursor that explains the peaks of a tandem mass spectrum with a maximum total score, so that the precursor formula is chosen by its best tree) is computationally hard in general (maximum colorful subtree problem, NP-hard), but is solved exactly in practice by dynamic programming and integer linear programming, and the tree score ranks molecular formula candidates without any database
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: The use of the tree score for formula identification and the existence of exact algorithms are in S3 (Boecker and Rasche; algorithmic aspects in its ref. 217). The hardness statement and the name of the problem are from my memory; I did not see them in the page.
- type: complexity classification of an interpretation problem
- used: SIRIUS software, widely used for unknown metabolites
- mark: in source
- source: S3

### R: The smallest set of isotopologues carrying probability 1 minus epsilon of a molecule's isotope distribution (the optimal p-set) can be generated in order of decreasing probability without enumerating the full multinomial expansion, and the isotope pattern can alternatively be computed by Fourier transform, by the Newton-Girard identities, or by stepwise folding
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: S3 lists the multinomial, stepwise (Emass), Newton-Girard (BRAIN) and two-dimensional Fourier methods and their cost and accuracy trade-offs; the optimal p-set algorithm (IsoSpec) is from my memory. These are exact or controlled-error computations, not heuristics.
- type: algorithm with exactness guarantee
- used: all isotope pattern based formula identification software
- mark: in source
- source: S3

### R: Open: a computational method that determines the structure of a small molecule from its mass spectra alone, with a stated set of assumptions under which the answer is unique up to a declared equivalence; today every method only narrows the search space
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: S3 concludes that no computational de novo method can elucidate the structure of a metabolite from mass spectral data alone, and recalls that the DENDRAL project (from 1965) failed at this aim. Missing: a fragmentation model with enough structure to make identifiability a theorem (which structures share all spectra under that model), and a search algorithm that enumerates exactly the consistent structures.
- type: identifiability and enumeration problem
- used: no
- mark: in source
- source: S3

### R: Open: a procedure with proved false discovery rate control for annotating small molecules from mass spectra, where the target-decoy construction of proteomics has no analogue because chemical structures are heterogeneous, fragmentation is irregular and ground truth is scarce
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: S2 says that confidence in metabolomics rests on heuristic thresholds without formal calibration and that the emerging false discovery rate tools (Scheubert 2017, Alka 2022) are not yet validated; in proteomics even subtle mistakes in decoy use can invalidate conclusions. Missing: a decoy or calibration construction whose exchangeability can be checked, and a proof of control.
- type: statistical guarantee for annotation
- used: heuristic thresholds
- mark: in source
- source: S2

### R: Conformal selection controls the false discovery rate of a selected set: if the calibration items are exchangeable with the test items, then declaring as discoveries the test items whose conformal p-values pass the Benjamini-Hochberg rule gives a false discovery rate at most the target level, for any predictive model, however opaque
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Jin and Candes 2023; related work by Bates, Candes, Lei, Romano, Sesia 2023. Requires labelled calibration data drawn like the test data, which for spectra means true identifications of the same kind as the unknowns. Structured outputs (sequences, molecular graphs) need a score for which the null class is defined.
- type: distribution-free error control
- used: drug screening and machine learning; not yet for mass spectrometry
- mark: own
- source: prior

### R: Fourier limit and super-resolution for transient signals: two spectral lines closer than about one over the recording time T cannot be resolved by the Fourier transform, so resolving power of Fourier-transform instruments grows in proportion to T; but if the lines are a sum of a small number of point spikes separated by at least 2 over the cutoff frequency, convex total-variation minimisation recovers them exactly from the low-frequency data without noise
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Candes and Fernandez-Granda 2014 (exact recovery under minimum separation; stable versions with noise are weaker and the needed separation grows). Mass spectra from ion cyclotron resonance and Orbitrap are sums of decaying sinusoids, so closely spaced isotopic fine-structure peaks are a super-resolution problem. Missing: noise-robust guarantees for damped sinusoids with unknown decay and for the nonlinear peak-shape drift caused by space charge.
- type: resolution limit and its sparse exception
- used: imaging and radar; Fourier transform mass spectrometry uses heuristic phase correction and filter diagonalisation
- mark: own
- source: prior

### R: Coin weighing and detecting matrices: n unknown 0-or-1 quantities can be determined exactly by about 2n / log2(n) weighings, each a chosen subset sum, and this number is optimal up to lower-order terms; explicit constructions exist (Lindstrom; Cantor and Mills)
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Erdos and Renyi 1963 (lower bound by counting); Lindstrom 1964 and Cantor and Mills 1966 (constructions). A mass spectrometer that isolates and fragments a chosen subset of peptides together and reads the summed spectrum is a weighing of this kind; with intensity-valued signals the problem is quantitative group testing. Missing: the version where each unknown is a whole spectrum and the sum is noisy.
- type: optimal measurement design for additive mixtures
- used: not used in acquisition schemes, which use fixed sliding windows
- mark: own
- source: prior

### R: Open: isolation-window schedules for data-independent acquisition (fragmenting groups of co-isolated peptides together) with a proved decodability guarantee: for which overlapping or coded window sets, and how many runs, is the sum of fragment spectra from at most m peptides per window uniquely demixed under a stated noise model
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: My formulation, joining coin weighing above with the problem stated in the value pass (S2 of that note: spectra mix fragments from several precursors). The nearest proven tools are detecting matrices and compressed sensing guarantees; missing: the spectra are not generic (shared fragments, correlated intensities) and mass windows must be contiguous intervals in mass, which restricts the admissible subsets.
- type: code design under a physical constraint
- used: no; windows are fixed sliding intervals
- mark: own
- source: prior

### R: Multiplexing by Hadamard codes: a time-of-flight analyser whose ion gate follows a pseudo-random sequence of length N (an S-matrix, open about half the time) raises the signal-to-noise ratio by about sqrt(N) / 2 when detector noise dominates, and gives no gain (a penalty) when the noise is the counting noise of the signal itself
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Harwit and Sloane's theory of Hadamard transform optics; applied to time-of-flight mass spectrometry in the late 1990s. The gain statement is for Gaussian detector noise independent of the signal. Missing: a design in which the code is matched to ion-counting statistics and to the measured distribution of ions.
- type: multiplex advantage and its limit
- used: niche Hadamard time-of-flight instruments
- mark: own
- source: prior

### R: Mass and landing position of one particle on a vibrating beam are determined by the frequency shifts of two vibration modes (the shift of each mode is proportional to the particle mass times the square of that mode's shape at the landing point), so the ratio of shifts gives the position, up to the mirror symmetry of the mode shapes, and then either shift gives the mass; a time-multiplexed array of 20 such resonators raised the capture area by more than an order of magnitude without losing mass resolution
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Stated in S4 (two modes resolve the two unknowns; frequency shift scales with the inverse of the square root of total mass); the shift formula and the symmetry statement are my own gloss of the standard theory and were not checked against S4's references. Measured: mass resolution about 600 kilodaltons per particle, equal for 26 and 105 megadalton capsids, so the absolute resolution did not depend on mass.
- type: identifiability of two unknowns from two measurements
- used: nanomechanical mass spectrometry; weighed a 105 megadalton phage capsid
- mark: in source
- source: S4

### R: Open: the best estimator and design for single-particle nanomechanical mass sensing: a lower bound on mass error from frequency noise as a function of the number of modes, their shapes and the landing distribution, and the array layout that reaches a stated resolution at maximum capture rate, including particles whose stiffness shifts the frequency
- topic: CHEM.analytical.mass-spectrometry
- status: open
- detail: S4 reports a detection efficiency of one particle per 2 times 10^7 in solution for polystyrene and one per 6 times 10^8 for filled capsids, a resolution of 16 (mass over full width) and an absolute mass error of 1 to 2 percent set by the knowledge of effective mass of each resonator; S4 treats the stiffness effect as negligible in its case. Missing: a Cramer-Rao style bound and an optimality theorem for arrays; mostly an estimation-theory question.
- type: estimation bound and array design
- used: no
- mark: own
- source: S4

### R: Identifiability gap of one-dimensional tandem mass spectrometry: lists of fragment masses cannot separate co-fragmented, combinatorially modified isomeric peptides even with complete sequence coverage and unlimited mass accuracy, while the correlations between fragment intensities over many shots (partial covariance of fragment pairs from the same fragmentation pathway) carry the missing sequence and modification information
- topic: CHEM.analytical.mass-spectrometry
- status: partial
- detail: S5 states the first part as the motivation and shows the second by experiment on histone peptide isomers. It is shown by example, not as a theorem: missing is a statement of how many isomer classes are separable from second-order statistics and how many shots are needed.
- type: identifiability limit and a higher-order measurement that lifts it
- used: laboratory demonstration only
- mark: in source
- source: S5

### R: Stability of ion motion in a quadrupole trap: ion motion in an ideal quadrupole field obeys the Mathieu equation, and an ion is confined exactly for the parameter pairs (a, q) in the stability regions of Floquet theory (the first region has its tip near q = 0.908), whereas with many ions the Coulomb repulsion makes the motion a many-body problem for which no stability theorem of this type exists
- topic: CHEM.analytical.mass-spectrometry
- status: partial
- detail: The single-ion statement is classical (Floquet theory of the Mathieu equation). Open: a certified bound on resolution loss for designed electrode shapes under space charge and manufacturing tolerance; this is the mathematical content of the value pass question about computed analyser geometry.
- type: stability region and its many-body gap
- used: all quadrupole and ion trap instruments
- mark: own
- source: prior

### R: Spectral alignment for modified peptides: finding the database peptide that best explains a tandem spectrum when up to k unknown modifications (mass shifts) are allowed can be done by dynamic programming in time proportional to k times the product of spectrum length and peptide length, without listing the modified variants
- topic: CHEM.analytical.mass-spectrometry
- status: proven
- detail: Pevzner, Dancik and Tang 2000 (spectral convolution and alignment); recalled from memory, not seen in these pages. Not covered: false discovery control for the alignment score, and unknown modifications that are not single mass shifts.
- type: algorithm over an exponentially large candidate set
- used: open-search proteomics tools
- mark: own
- source: prior

## Link hints
- Substring composition reconstruction with V-036: error-correcting codes for molecular data storage matched to what a mass readout gives
- Prefix-suffix composition codes with V-924: data stored in the histogram of short molecules is read as a mass multiset
- Substring composition reconstruction with V-565: information-bearing polymers copied in bulk whose sequence is read by fragment masses
- Substring composition reconstruction with V-576: sequencing single proteins when only masses of pieces are available
- Turnpike open problem with V-571: the phase problem in diffraction and the turnpike problem share their origin and structure
- Super-resolution of line spectra with V-212: automatic identification of phases in a diffraction pattern with closely spaced peaks
- Conformal selection and the metabolite false discovery open problem with V-568: a trustworthy confidence for structures identified from tandem spectra
- Fragmentation tree computation with V-568: identifying unknown small molecules from their tandem mass spectrum
- Formula counting law with V-195: mapping all intermediates of a new reaction network from mass data
- Coin weighing with V-569: designing what to fragment and measure so that spectra of many compounds can be separated afterwards
- Inertial imaging identifiability with V-803: reproducible characterisation of the mass of nanoparticle products
- Partial covariance identifiability gap with V-576: reading modified residues that one-dimensional masses cannot separate

## Impressions
The most transferable clean results are the string reconstruction theorems: they state exactly which sequences a mass-based readout fixes, and they are written for data storage in polymers as much as for proteins. Their open cases (errors, missing pieces, typical-case behaviour) are precise and checkable, and they connect to factorisation of 0-1 polynomials, a hard number-theoretic question. The second transferable group is measurement design for additive mixtures: coin weighing and Hadamard codes already exist in other fields and have not been applied to the choice of isolation windows. The complexity and counting statements about formulas and fragmentation trees explain why accurate mass alone cannot name large molecules. S3 (2013) is dated; S2 (2025) says confidence estimation for small molecules is still without a decoy construction, which confirms that the gap persists. A page (S5) states that even infinite mass accuracy cannot separate some isomers, which contradicted my belief that accuracy improvements would eventually close the identification gap.

## Not covered
Peptide de novo sequencing as longest antisymmetric path in the spectrum graph (I could not recall the exact complexity result); ion mobility separation theory; deconvolution of charge states (zero-charge spectra); quantification without standards; accelerator mass spectrometry; the clock-limited and space-charge physics of the Orbitrap; imaging mass spectrometry reconstruction. The proofs sections of S1 were not read.
