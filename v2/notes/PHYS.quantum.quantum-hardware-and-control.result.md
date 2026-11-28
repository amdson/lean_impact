# PHYS.quantum.quantum-hardware-and-control: Quantum hardware and control (result pass)

## Before reading
This topic produces four kinds of result. (1) Layout constraints: which error-correcting codes can be wired up on a chip with only short or planar couplers, and what extra long wires cost. (2) Noise-model theorems: what noise a fault-tolerance scheme can tolerate (correlated, coherent, leaky, non-Markovian) and what noise does to machines that have no error correction. (3) Control constructions: pulse shapes and sequences with proved error order or proved optimal duration. (4) Calibration and learning: how fast a device's own Hamiltonian can be learned. I read the existing quantum subfield note first; it already holds the surface code threshold, magic state cultivation, Eastin-Knill, Hamiltonian simulation, dynamical decoupling, optimal control landscapes, biased-noise codes, repeaters and randomised benchmarking, so I do not repeat those. The leaves below are the hardware-facing remainder, written first from memory and then checked or sharpened against five pages. One thing the reading changed: I believed protected superconducting circuits (0-pi qubit and relatives) already show protection that grows exponentially with circuit size in built devices. The 2021 Perspective's table says that in realised devices the 0-pi qubit is exponentially protected against relaxation and charge noise but only first-order protected against flux noise, so the full promise is still unbuilt.

## Sources
- S1 | https://arxiv.org/html/2610.06264 | read in full: no (title, abstract, introduction, appendix B on the counterdiabatic mixer, outlook region and reference list read; the numerical benchmark sections skimmed only) | frequency crowding on superconducting processors turned into a Max-k-Cut problem; cluster stitching for large lattices | new leaves: 1
- S2 | https://arxiv.org/html/2210.11505 | read in full: no (abstract, introduction, informal problem statements, the results section including Theorem 1 read; supplemental proofs not read) | limits of quantum error mitigation under depolarising and non-unital noise | new leaves: 2
- S3 | https://arxiv.org/html/2308.07915 | read in full: no (introduction, code selection criteria including thickness and pseudo-threshold definitions, and the conclusion on hardware challenges read; code construction and decoder sections not read) | bivariate bicycle codes: 144 data qubits with 12 logical qubits at distance 12, connectivity of thickness two | new leaves: 2
- S4 | https://arxiv.org/pdf/2106.10296 (pdftotext) | read in full: no (abstract, introduction, section III opening, principles of protection, Table I and the outlook read; sections on individual circuits skimmed) | review of noise-protected superconducting qubits | new leaves: 2
- S5 | https://arxiv.org/abs/2109.10982 | read in full: no (abstract page only, which states the full main theorems) | cost of long-range interactions for quantum LDPC codes in 2D | new leaves: 1
- S6 | https://arxiv.org/abs/2210.03030 | read in full: no (abstract page only) | Heisenberg-limited Hamiltonian learning | new leaves: 1
- S7 | https://arxiv.org/abs/2202.00903 | read in full: no (abstract page only) | time-optimal Rydberg-atom gates | new leaves: 1

## Result leaves
### R: A quantum LDPC code (every check touches few qubits, every qubit sits in few checks) laid out in two dimensions with local couplers only has dimension k and distance d bounded by k d^2 at most a constant times n (Bravyi-Poulin-Terhal), and a single logical qubit needs d at most of order sqrt(n); so any code with better parameters needs long-range couplers.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Bravyi and Terhal 2009 (distance), Bravyi, Poulin and Terhal 2010 (the k d^2 trade-off). Quoted as background in S5 and S3, not re-proved there.
- type: layout limit on codes
- used: motivates the long-range couplers and multi-layer wiring in current code proposals
- mark: own
- source: S5

### R: Cost of leaving the plane (Baspin and Krishna 2021): a 2D quantum LDPC code with distance n^(1/2+epsilon) needs at least of order n^(1/2+epsilon) interactions each of length at least about n^epsilon; a code with k proportional to n and distance n^alpha needs about n interactions of length about n^(alpha/2).
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Derived from graph separator bounds on the code's connectivity graph. The matching constructions with few long wires (the "stacked architecture") are analysed in the same paper; tight upper bounds for all parameters are not known.
- type: lower bound on wiring
- used: not used outside the field; guides chip layout proposals
- mark: in source
- source: S5

### R: Thickness-two realisability: the bivariate bicycle code family gives, for example, 144 data qubits plus 144 check qubits holding 12 logical qubits at distance 12, with each qubit coupled to six others, a connectivity graph that splits into two planar degree-three layers, a syndrome measurement circuit of depth 8, and a numerically estimated threshold near 0.8 percent; this uses about 10 to 15 times fewer physical qubits than a surface code of equal distance.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Bravyi, Cross, Gambetta, Maslov, Rall, Yoder 2023/2024. The numbers are from simulation, not a proof; the code distance is computed by search. What is missing: an infinite family of thickness-two codes with growing k and growing distance, and a proved threshold.
- type: construction under a layout constraint
- used: IBM's published roadmap for fault-tolerant processors
- mark: in source
- source: S3

### R: Open: an infinite family of quantum error-correcting codes whose connectivity graph has thickness at most two (or a small constant), with constant rate and distance growing faster than the square root of the number of qubits, and with a syndrome circuit of constant depth.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: open
- detail: Good codes (constant rate, linear distance) exist, but their connectivity graphs are expanders, which have unbounded thickness; the 2D bound above kills thickness one. Where the trade-off lies between thickness and distance (a Baspin-Krishna-type bound for bounded thickness) is only partly known (Baspin, Fawzi, Shayeghi 2023 give bounds; recalled, not read here).
- type: layout-constrained code existence
- used: not used outside the field
- mark: own
- source: S3

### R: Frequency allocation as graph colouring: assigning operating frequencies to the qubits of a fixed-frequency or tunable superconducting lattice so that no two- or three-qubit collision condition is violated is a Max-k-Cut problem (partition the qubits into k frequency classes to minimise penalty edges); heuristics (simulated annealing, cluster stitching, quantum optimisation) are compared on instances, but no guarantee is known that an allocation exists whose collision penalty stays below a threshold when each qubit's frequency is scattered by a stated fabrication spread.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: open
- detail: S1 reports simulated annealing beating the quantum-inspired solvers on the tested instances. Missing: a bound on collision probability as a function of lattice degree, frequency spread and number of qubits, for the cross-resonance gate on heavy-hex lattices (S3 states that for large devices with many couplers the probability of some collision tends to one fast).
- type: yield bound for a layout
- used: collision-aware design in industry, heuristic only
- mark: in source
- source: S1

### R: Error mitigation cannot scale (Quek, Stilck Franca, Khatri, Meyer, Eisert): for noisy circuits on n qubits with local depolarising noise of strength p and depth at least of order log^2 of n, any algorithm that estimates noiseless expectation values from the noisy output needs at least about p to the power minus (n times depth) copies in the worst case; with depth only polylog log n it needs superpolynomially many; non-unital noise (relaxation) and geometrically local circuits are also covered (exponential cost from depth about n^(1/d)).
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Proved by reducing noisy state discrimination to error mitigation and bounding relative entropy to the maximally mixed state; worst-case circuits (two-designs). What is missing: sample-efficient mitigation for structured circuits that escape the worst case, and average-case bounds.
- type: lower bound on a hardware workaround
- used: used by the quantum algorithm community to argue noisy machines need error correction beyond log depth
- mark: in source
- source: S2

### R: Noise-induced loss of advantage: without error correction, a circuit under constant-rate local noise has output within small distance of the maximally mixed state after depth of order log n, and for local noise of fixed strength classical algorithms can approximate output distributions or expectation values of random circuits in polynomial time beyond that depth (Aharonov, Gao, Landau, Liu, Vazirani 2022; Stilck Franca and Garcia-Patron 2021).
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Stated as background in S2; the polynomial classical simulation is the cited result (not read). Missing: the sharp depth at which advantage is lost for realistic non-random circuits.
- type: noise limits advantage
- used: informs which near-term experiments can show advantage
- mark: own
- source: S2

### R: Exponential protection in a circuit is a statement about two small quantities: energy dispersion with respect to a drifting parameter of size about e^(-eta), and matrix elements of local operators between nearly disjoint wavefunctions of size about e^(-zeta); the 0-pi qubit has both exponentially small for ideal parameters, the bifluxon protects against relaxation and flux noise but only linearly against charge noise, and single-mode circuits (transmon, fluxonium) cannot protect against both bit and phase flips.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Table I of the Perspective S4. The "cannot have both with a single degree of freedom" claim is argued there from circuit structure; a clean theorem with explicit hypotheses was not found in the pages read.
- type: protection classification
- used: design guide for superconducting circuits
- mark: in source
- source: S4

### R: Open: a superconducting circuit whose logical states are protected against both relaxation and dephasing from all noise sources to an order growing exponentially with the number of circuit elements, with the protection robust to a stated spread of element values (so no per-element tuning), together with a gate set that stays inside the protected regime.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: open
- detail: Realised 0-pi devices are exponentially protected only against charge noise and relaxation, first-order against flux noise; current gates leave the protected regime or use non-computational states (S4 outlook). Missing: a theorem that protection survives bounded random mismatch of capacitances and inductances, and protected logical gates.
- type: robust protected circuit
- used: not used outside the field
- mark: in source
- source: S4

### R: Heisenberg-limited Hamiltonian learning (Huang, Tong, Fang, Su 2022): the coefficients of an unknown N-qubit local Hamiltonian can be estimated to error epsilon using total evolution time of order 1/epsilon (not 1/epsilon^2) and only polylog(1/epsilon) experiments, robust to state preparation and measurement error, with a matching lower bound.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Uses simulation ideas to decouple the Hamiltonian into non-interacting patches. Requires the Hamiltonian's interaction structure to be known and needs control to apply fast pulses; extension to unknown structure appeared later (recalled, not checked). Missing: robustness to control errors in the pulses themselves, and to non-Markovian noise.
- type: optimal calibration
- used: not yet used for calibrating real devices
- mark: in source
- source: S6

### R: Time-optimal Rydberg-atom controlled-Z: with global laser pulses in the blockade regime the controlled-Z gate has a shortest duration of about 7.6 divided by the Rabi frequency, found by numerical and semi-analytical optimal control; the three-qubit controlled-controlled-Z gate has a similar optimal pulse; smooth few-parameter pulses reach gate fidelity compatible with error correction under Rydberg decay.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: partial
- detail: Jandura and Pupillo 2022. The optimality is shown by numerical search, not by a proof; the duration number is from my memory of the paper (the abstract read does not state it). Missing: a proof of optimality via the maximum principle, and optimality when blockade strength is finite.
- type: time-optimal control
- used: Rydberg gates in neutral-atom machines
- mark: in source
- source: S7

### R: Time-optimal two-qubit gates (Khaneja, Brockett, Glaser 2001): for two qubits with a fixed coupling and arbitrary fast single-qubit pulses, the minimum time to produce a given two-qubit gate is computed exactly by the Cartan (KAK) decomposition, reduces to a linear problem on three numbers, and for example a CNOT with Ising coupling of strength J takes time pi over (4J).
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Exact for two qubits; for three or more qubits with pairwise couplings no closed form is known. Missing: time-optimal synthesis for n at least 3 with fixed coupling graph.
- type: exact time-optimal control
- used: pulse compilation in NMR and superconducting devices
- mark: own
- source: prior

### R: Composite pulses: sequences of pulses with different phases can cancel amplitude or detuning errors to any chosen order, with length growing polynomially in the number of cancelled orders (Brown, Harrow, Chuang 2004, Solovay-Kitaev style; Genov, Vitanov and others 2014 universal composite pulses); the minimal length needed for a given order is not known in general.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: partial
- detail: Constructions exist; lower bounds on length per order of error cancellation are open. Recalled from memory.
- type: error-order cancellation by sequence
- used: NMR, trapped ions, some superconducting calibration
- mark: own
- source: prior

### R: Dynamical gate compilation optimality: exact synthesis of single-qubit gates from Clifford and T gates has a proved characterisation (a unitary is exactly synthesisable iff its entries lie in the ring generated by 1/sqrt2 and i, Giles-Selinger 2013), and approximation to error epsilon needs T-count about 3 log2(1/epsilon) (Ross-Selinger 2016, optimal up to lower-order terms).
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Quoted from memory. Missing: an equally clean optimal synthesis for two or more qubits and for restricted connectivity.
- type: optimal gate synthesis
- used: standard in quantum compilers
- mark: own
- source: prior

### R: Qubit routing on limited connectivity: any permutation of qubits on a connected graph can be realised by swapping along disjoint edges in at most 3n rounds (Alon, Chung, Graham 1994), and about of order sqrt(n) rounds suffice on a square grid, which is optimal; finding the minimum number of swaps for a given permutation (token swapping) is NP-hard.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Recalled from memory. Missing: routing results that account for gate commutation and for interleaved computation, giving a provable overhead bound for arbitrary circuits on a given coupling graph.
- type: routing bound
- used: SWAP insertion in transpilers, mostly heuristic
- mark: own
- source: prior

### R: Linear reversible and Clifford circuits on a line: any CNOT circuit on n qubits with nearest-neighbour coupling on a line can be done in depth 5n (Kutin, Moulton, Smithline 2007), and any Clifford circuit in depth of order n with a constant (Maslov and Zindorf 2022 improved constants); the best known all-to-all synthesis uses of order n^2 over log n gates (Patel, Markov, Hayes), which is optimal by counting.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Recalled from memory; constants not checked. Missing: tight depth constants and layouts beyond a line (grid, heavy-hex).
- type: architecture-aware synthesis
- used: compilation of Clifford parts of circuits
- mark: own
- source: prior

### R: Counterdiabatic driving: for any finite-dimensional Hamiltonian path, an exact extra term (the adiabatic gauge potential) makes evolution follow instantaneous eigenstates at any speed, but for many-body systems the term is generally non-local; truncated nested-commutator approximations are local but come with no proved error bound.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: partial
- detail: Exact term from Demirplak-Rice and Berry 2009; nested-commutator ansatz appears in S1's appendix. Missing: a proved local approximation with error bound for gapped many-body paths and a speed-limit theorem for it.
- type: control with partial guarantee
- used: counterdiabatic mixer in variational quantum optimisation (S1)
- mark: in source
- source: S1

### R: Open: calibration with crosstalk bound: an automatic procedure that sets control parameters for all qubits of an n-qubit device using a number of experiments polynomial in n and guarantees residual crosstalk of any gate on any other qubit below a stated value, independent of n.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: open
- detail: Hamiltonian learning gives the measurement side (above); no theorem links learned parameters to a closed-loop correction with an n-independent crosstalk bound. Missing: the control law and its proof.
- type: scalable calibration
- used: not used outside the field
- mark: own
- source: S6

## Link hints
- Layout-constrained codes (thickness two, 2D bounds) with V-001: wiring limits decide how few physical qubits per logical qubit a chip can actually use.
- Open thickness-bounded good codes with V-001: an infinite family would close the gap between IBM-type codes and asymptotic claims.
- Frequency allocation yield bound with V-348: simulators whose errors do not need device-by-device tuning need a spread-robust allocation.
- Frequency allocation yield bound with V-331: spin qubit variability faces the same spread-versus-collision structure.
- Heisenberg-limited Hamiltonian learning with V-354: gives the measurement half of a calibration with a crosstalk bound.
- Open scalable calibration leaf with V-354: states the missing control-law result.
- Protected-circuit classification with V-566: the table shows which protections are still missing.
- Open robust protected circuit with V-566: exactly the exponential-protection-without-tuning target.
- Open robust protected circuit with V-567: passive protection in a circuit as the zero-dimensional version of a passive memory.
- Error mitigation lower bound with V-350: tells chemistry resource estimates that mitigation will not rescue noisy hardware.
- Noise-induced loss of advantage with V-346: limits what certifying an analog simulator can rest on without error correction.
- Qubit routing bound with V-001: routing overhead enters the qubits-per-logical-qubit count on limited connectivity.
- Time-optimal gates and composite pulses with V-355: gate speed and robustness feed the repeater clock budgets (weak link).

## Impressions
The most transferable leaves are the layout theorems: they say what a wiring budget does to a code, and the same separator argument applies to any distributed or on-chip redundancy scheme (self-assembled hardware, V-010, V-185). The calibration leaves are well-posed machine-checkable targets: Heisenberg-limited learning has a theorem; the step from learned parameters to a guaranteed correction is not stated anywhere I read. Two pages (S1, S3) were less theoretical than hoped; S1 in particular is heuristic optimisation with no theorems.

## Not covered
Spin-qubit valley splitting and trapped-ion multi-mode gate design (no theorem read), neutral-atom array rearrangement complexity (not found), leakage and non-Markovian fault-tolerance thresholds (Aliferis-Gottesman-Preskill, Terhal-Burkard: recalled, not written up), Majorana qubits (held under condensed matter).
