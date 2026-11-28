# ENG.electronics: Electronics, circuits and hardware (result pass)

## Before reading
Theory in electronics is mostly about designed systems: circuits, clocks, memories, number formats and accelerator schedules. The results that come out of it fall into a few kinds. (1) Exact optimisation theorems for a design step, for example retiming to minimise clock period, buffer insertion, zero-skew clock trees, parallel-prefix adder trade-offs. These are used daily inside design tools. (2) Lower bounds for a stated hardware model: chip area times time squared, data movement between slow and fast memory, circuit size. (3) Impossibility and containment theorems about timing: no circuit can decide in bounded time which of two close events came first, yet circuits can be built that hold the damage to one bit. (4) Coding results for devices with their own error patterns: write-once memory, rank modulation, stuck cells, analog error-correcting codes for in-memory arithmetic. (5) Guarantees from convexity: geometric programming for analog sizing, linear programs bounding worst-case voltage drop on a power grid. (6) Open problems where an exact answer would replace margins and heuristics: verifying all multiplier designs, certified power and thermal bounds for any workload, provable yield of defective crossbars. I left out leaves already held in MATH notes (polar codes, spatially coupled codes, Bode-Fano limits, Barker sequences, noisy-circuit results, fast Laplacian solvers).

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/1606.06570 (Friedrichs, Fuegger, Lenzen, Metastability-Containing Circuits) plus search summaries on the sorting follow-ups (Bund, Lenzen, Medina) | read in full: no | read abstract, introduction and model motivation (about the first 9000 of 143000 characters) of the main paper; follow-ups from summaries only | new leaves: 2
- S2 | search result summaries on vectorless power-grid verification (Abdul Ghani and Najm, Toronto group) | read in full: no | summaries of abstracts only | new leaves: 1
- S3 | https://ar5iv.labs.arxiv.org/html/2402.07443 (Saha and Ye 2024, I/O complexity of attention) plus search summaries on the backward-pass paper (Li, Liang, Shi, Song, Zhou 2024) | read in full: no | read abstract and introduction; proofs not read; backward pass from summary | new leaves: 1
- S4 | search result summaries on algebraic verification of integer multipliers (Kaufmann, Biere, Kauers; Ritirc; Sayed-Ahmed et al.) | read in full: no | summaries only | new leaves: 1
- S5 | https://arxiv.org/html/1005.2894 (Kuhn, Lenzen, Locher, Oshman, optimal gradient clock synchronisation in dynamic networks) plus search summaries on Fan and Lynch and Lenzen, Locher, Wattenhofer | read in full: no | read abstract and introduction; analysis not read | new leaves: 1
- S6 | https://arxiv.org/html/2605.08973 (Jiang et al. 2026, single-error detection thresholds for analog error-correcting codes) plus search summaries on Roth, Song and Cai | read in full: no | read abstract, introduction and definitions (about the first 7000 of 65000 characters); proofs not read | new leaves: 1
- S7 | search result summaries on largest defect-free part of a defective crossbar | read in full: no | summaries only | new leaves: 1
- S8 | search result summaries on circuit lower bounds (Li and Yang 2021; a 2026 claim of 3.5n, unverified) | read in full: no | summaries only | new leaves: 1

## Result leaves
### R: Metastability cannot be removed by any deterministic circuit in bounded time (no circuit decides with certainty which of two nearly simultaneous inputs came first), but there are circuits that contain it: if at most one input bit is undecided, the output has at most one undecided bit and is otherwise correct. This holds for sorting of Gray-coded numbers, with size and depth now asymptotically optimal.
- topic: ACM-vlsi-design
- status: proven
- detail: impossibility by Marino 1981 (no circuit can deterministically avoid, resolve or detect metastability). Friedrichs, Fuegger, Lenzen 2016 give a worst-case propagation model, fully classify which functions standard registers can compute, show masking registers gain power with each clock cycle (a strict hierarchy), and give the first fault-tolerant clock synchronisation algorithm that is correct under metastability, so clock domains can be linked without synchronisers. Gray-code inputs stay within two adjacent values ('precision 1'). Optimal-size sorting: Bund, Lenzen, Medina via parallel prefix. Containment for general functions and arithmetic is open.
- type: containment rule for an unavoidable fault
- used: synchronisers still used in practice; containing circuits are research prototypes
- mark: in source
- source: S1

### R: Open: a design method that takes any specified clocked function and produces a circuit with a proved bound on how far one undecided input can spread, at cost within a constant factor of the ordinary circuit.
- topic: ACM-vlsi-design
- status: open
- detail: known for sorting, maximum and a few arithmetic blocks; a general compiler or a proof that none exists is not known.
- type: compiler with a guarantee
- used: not used outside the field
- mark: own
- source: S1

### R: Retiming theorem (Leiserson and Saxe 1991): for a synchronous circuit graph with known gate delays, the smallest clock period reachable by moving registers across gates is found in polynomial time, and the minimum register count at a given period is a minimum-cost flow problem.
- topic: ACM-electronic-design-automation
- status: proven
- detail: feasibility reduces to shortest-path constraints; all retimings preserve behaviour. Does not cover variable delays, latches with time borrowing, or clock-skew scheduling jointly with gate sizing.
- type: exact optimisation of a design step
- used: logic synthesis tools; not extended to uncertainty in delays
- mark: own
- source: prior

### R: Deferred-merge embedding gives an exactly zero-skew clock tree of minimum total wire length for a given tree topology under the linear delay model (Chao, Hsu, Ho, Boese, Kahng; Edahiro 1992), and zero skew under the Elmore (resistance-capacitance) delay model by the same merging idea with exact merge-point formulas.
- topic: ACM-electronic-design-automation
- status: proven
- detail: optimality is for a fixed topology and nominal delays; best topology, and skew under process variation, have no matching guarantee.
- type: exact construction
- used: clock tree synthesis tools
- mark: own
- source: prior

### R: For a tree of resistors and capacitors, the Elmore delay (the first moment of the impulse response) is an upper bound on the true 50 percent step-response delay, because the impulse response is positive and has a long right tail so its mean exceeds its median (Gupta, Tutuianu, Pileggi 1997); Rubinstein-Penfield-Horowitz gave two-sided delay bounds from first moments.
- topic: ACM-electronic-design-automation
- status: proven
- detail: holds for RC trees without inductance and without loops; fails for meshes with inductance. A bound with comparable simplicity for coupled and inductive nets is missing.
- type: simple certified bound on a design quantity
- used: timing analysis and wire sizing
- mark: own
- source: prior

### R: Buffer insertion on an RC tree to minimise Elmore delay to the worst sink is solved exactly by dynamic programming in quadratic time (van Ginneken 1990), and wire sizing under the same delay model is a convex problem with polynomial solutions (Cong and Leung).
- topic: ACM-electronic-design-automation
- status: proven
- detail: exact for the stated model; joint optimisation with placement, noise and variation is not exactly solved.
- type: dynamic program with proved optimality
- used: all physical design tools
- mark: own
- source: prior

### R: Computing the exact distribution of the longest path delay in a circuit with reconvergent fanout and random independent gate delays is hard (counting-hard, Hagstrom 1988; Valiant-type reductions), so statistical timing analysis can only give bounds or approximations.
- topic: ACM-electronic-design-automation
- status: proven
- detail: practical methods use bounds (Clark's maximum of Gaussians, path-based bounds). A tractable bound with a guaranteed approximation ratio to the true yield is not established.
- type: hardness result that sets the shape of tools
- used: explains why tools use pessimism
- mark: own
- source: prior

### R: Open: a polynomial-time method that returns, for any combinational circuit with delay uncertainty in a stated set, a timing-yield bound within a stated factor of the true yield, replacing stacked margins.
- topic: ACM-electronic-design-automation
- status: open
- detail: only special cases (tree-like, bounded treewidth) have guarantees; general approximation unknown.
- type: approximation with guarantee
- used: not used
- mark: own
- source: prior

### R: Parallel-prefix adder trade-off: for n-bit addition by prefix circuits, depth, size and fan-out cannot all be minimal together; families (Sklansky, Kogge-Stone, Brent-Kung, Ladner-Fischer, Han-Carlson) span the trade-off, and Snir (1986) and Fich (1983) give lower bounds on size for given depth that some families meet.
- topic: INF-13
- status: partial
- detail: size-depth bounds are tight in the unbounded fan-out model; with bounded fan-out and wire length in a layout, the exact optimum is not known and optimal prefix graphs found by search beat classical ones by small margins.
- type: trade-off with matching constructions in one model
- used: all fast adders; the layout-aware optimum is still searched by heuristics
- mark: own
- source: prior

### R: Area-time lower bounds in the VLSI (chip) model: any chip that multiplies two n-bit numbers, sorts n keys of fixed length, or computes an n-point Fourier transform needs area A and time T with A T squared at least of order n squared (multiplication, Brent-Kung 1981) or similar, and constructions matching these exist (Thompson 1979-80).
- topic: ACM-vlsi-design
- status: proven
- detail: assumes wires of fixed width and bounded signal speed in a planar layout; three-dimensional stacking and optical interconnect change the exponents and have fewer matching constructions.
- type: lower bound for a chip model with matched designs
- used: textbook; not used for design of stacked chips
- mark: own
- source: prior

### R: Open: tight area-volume-time bounds for three-dimensional integrated circuits with limited vertical wires and heat removal through one face, with matching layouts.
- topic: ENG.electronics.packaging-three-dimensional-integration
- status: open
- detail: partial results for volume and wire length (Leighton-Rosenberg style three-dimensional layout) ignore heat; a bound combining wiring and thermal limits is not known.
- type: lower bound with matched design
- used: not used
- mark: own
- source: prior

### R: Data-movement lower bounds: in the red-blue pebble game model of a two-level memory with fast memory of size M, matrix multiplication of n by n matrices needs about n cubed divided by square root of M slow-memory transfers (Hong and Kung 1981), matched by tiling; attention (softmax of queries times keys, times values) needs transfers of order N squared d squared over M for sequence length N, head size d, fast memory M at least d squared, matched by FlashAttention within constant factors (Saha and Ye 2024); for M below d squared a better algorithm exists and is also optimal, and the bounds hold even if fast matrix multiplication is used (proved by linking to communication complexity, with binary BCH codes giving the binary case up to logarithmic factors); a matching backward-pass bound holds for large M (Li, Liang, Shi, Song, Zhou 2024).
- topic: ENG.electronics.accelerators-for-machine-learning
- status: proven
- detail: for the standard two-level memory; multi-level memories, caches shared between many cores and in-memory compute are not covered; bounds for other model layers (mixture of experts, state-space layers) are partial.
- type: lower bound with matched algorithm
- used: guides kernel design for accelerators
- mark: in source
- source: S3

### R: Open: communication lower bounds with matching schedules for a whole neural network layer stack on a mesh of accelerators with limited link bandwidth (data, tensor and pipeline parallel placements together).
- topic: ENG.electronics.accelerators-for-machine-learning
- status: open
- detail: single-operation bounds exist; whole-model bounds with network topology are known only for special cases such as matrix chains.
- type: lower bound with schedule
- used: not used
- mark: own
- source: S3

### R: Systolic arrays and uniform recurrence equations (Karp, Miller, Winograd 1967; Kung and Leiserson 1978): any computation written as a uniform recurrence is schedulable if and only if a linear timing function exists, and then an array mapping with local communication follows from an affine space-time transformation; the polyhedral model of Feautrier extends this to affine loop nests with exact scheduling.
- topic: ENG.electronics.accelerators-for-machine-learning
- status: proven
- detail: optimal schedule for arbitrary memory-size and energy objectives, as opposed to latency, is not given by these methods.
- type: constructive mapping theorem
- used: tensor accelerator compilers, partly
- mark: own
- source: prior

### R: Winograd minimal filtering: computing m outputs of a filter of r taps needs exactly m + r - 1 multiplications (Winograd 1980), achieved by Toom-Cook style transforms; numerical error of these transforms grows quickly with tile size, and the best choice of evaluation points for a given precision is not settled.
- topic: ENG.electronics.accelerators-for-machine-learning
- status: partial
- detail: exact count is a theorem; error-optimal points for low precision formats are only known for small tiles (Barabasz et al. 2020 give some bounds).
- type: minimum count with unresolved stability
- used: convolution libraries on GPUs
- mark: own
- source: prior

### R: Open: for a fixed number of bits per value, the number format (integer, floating, block floating, logarithmic) and block size that minimise worst-case error of a matrix product, with a matching proved accuracy rule for accumulation of many terms.
- topic: ENG.electronics.accelerators-for-machine-learning
- status: open
- detail: stochastic rounding gives error growing like the square root of the length with high probability (Connolly, Higham, Mary 2021) but there is no optimal-format theorem for deep networks.
- type: optimal design under error criterion
- used: formats chosen empirically
- mark: own
- source: prior

### R: Analog error-correcting codes: for approximate vector-matrix multiplication done in analog memory arrays, codes over the real numbers with a few extra rows detect or correct one wrong output by a threshold test; for single-error detection the smallest ratio of the large-error threshold to the tolerable-noise bound is twice (one plus the largest ratio between the biggest and second-biggest entries of a nonzero codeword, called the height); Roth's question whether every (n-2)-dimensional real code must contain a codeword with that height at least n/2 minus 1 was answered yes in 2026 (Jiang et al.), and the general lower bound ceiling of k over (n-k) was shown tight when n-k divides k, with other cases of the questions reported settled in a companion lower-bound paper (summary only); codes for multiple errors from sparse disjunct matrices exist (Wei and Roth), and single-error codes with redundancy three exist for every length (Song and Cai).
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: results are for isolated errors of large size, and the general question for all k and n is not fully closed; noise that touches every cell slightly (drift, thermal noise) is not covered and no capacity-style statement exists.
- type: code for an analog device
- used: not used outside research
- mark: in source
- source: S6

### R: Rewriting codes for write-once memory: two bits can be written twice into three cells that can only go from 0 to 1 (Rivest and Shamir 1982); the capacity region for t writes has sum rate log2(t+1) (Heegard 1986; Fu and Han Vinck), and polar codes achieve it with efficient encoding (Burshtein and Strugatski 2013).
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: capacity known for ideal cells; extensions to flash with block erase and neighbour interference have only partial results.
- type: code matched to a device constraint
- used: tried in flash research; not adopted
- mark: own
- source: prior

### R: Rank modulation and codes in the Kendall tau metric: storing data in the relative order of cell charges removes the need for absolute thresholds (Jiang, Mateescu, Schwartz, Bruck 2009); the size of the best code correcting t adjacent swaps among n cells is known up to constant factors for small t but the exact optimum is open.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: capacity of the permutation channel with adjacent-transposition errors is not fully determined; explicit optimal codes are known for single errors (Barg and Mazumdar).
- type: code for an analog-level device
- used: not used in products
- mark: own
- source: prior

### R: Open: a code that matches the actual error pattern of dense multi-level memory (errors that depend on stored neighbours and drift in time) with rate within a stated gap of the capacity of that channel, and an efficient decoder.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: open
- detail: capacity known for memoryless simplifications and for constrained cases; the channel with neighbour-dependent errors and drift has no capacity formula.
- type: capacity-achieving code for a real device channel
- used: not used
- mark: own
- source: prior

### R: Reversible logic synthesis: every permutation of the 2 to the n binary states of n wires can be built from NOT, controlled-NOT and Toffoli gates with no extra wire if it is an even permutation, and with one extra wire if it is odd (Toffoli 1980; Shende, Prasad, Markov, Hayes 2003); the worst-case gate count is of order n times 2 to the n, matching a counting lower bound.
- topic: ACM-emerging-technologies
- status: proven
- detail: counts apply to arbitrary functions; the optimal gate count and ancilla (spare wire) count for structured functions such as arithmetic is not settled.
- type: universality and counting bounds
- used: quantum circuit compilers; not in classical low-power logic
- mark: own
- source: prior

### R: Adiabatic charging: charging a capacitor C through resistance R with a ramp of duration T dissipates energy about (RC over T) times C V squared, rather than C V squared / 2 (Younis and Knight 1993); combined with Landauer (kT ln 2 per erased bit), reversible and adiabatic logic can in principle go below conventional switching energy, at a cost in time and extra circuitry.
- topic: ENG.electronics.device-physics-and-transistor-design
- status: proven
- detail: formula is exact for a linear RC; no design with proved total energy including the clock generator (resonant supply) that wins over conventional logic at scale is known.
- type: energy bound with a design family
- used: niche low-power designs
- mark: own
- source: prior

### R: Analog circuit sizing as convex optimisation: if device and circuit performances are fitted by posynomial (positive sum of power) functions, the sizing of amplifiers, filters and converters becomes a geometric program, solved globally and quickly (Hershenson, Boyd, Lee 2001).
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: global optimum is of the fitted model only; model error, layout parasitics and process variation are not covered. A guarantee on the real circuit would need error bounds on the fits.
- type: convexity gives certified optimum
- used: research tools; some commercial sizing tools
- mark: own
- source: prior

### R: Logical effort optimum: for a chain of N logic stages driving a load, delay is minimised when every stage has the same effort, equal to the Nth root of the path effort (Sutherland and Sproull), with optimal N about natural log of path effort.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: exact in the linear delay model; for branching paths and wire loads the optimum is a convex program with known solution.
- type: closed-form design rule
- used: standard in digital design
- mark: own
- source: prior

### R: Noise-shaping limit for delta-sigma converters: the logarithmic integral of the noise transfer function over frequency is at least zero (Gerzon-Craven; a form of Bode's sensitivity integral), so noise suppressed in a band must rise elsewhere. Stability of delta-sigma modulators with one-bit quantisers of order above two is not proved in general.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: partial
- detail: the integral theorem is exact; for stability, results exist for special classes (first and second order, some multi-bit) and rules of thumb (Lee's criterion) are used for higher order.
- type: fundamental trade-off plus open stability question
- used: the integral is textbook; stability is checked by simulation
- mark: own
- source: prior

### R: Oscillator phase noise theory: for any stable nonlinear oscillator driven by small white noise, the phase drifts as a diffusion with a variance growing linearly in time, with a constant computable from the oscillator's periodic orbit (Demir, Mehrotra, Roychowdhury 2000, using Floquet theory); this replaces the Leeson formula, which is empirical.
- topic: ENG.electronics.photonic-and-radio-frequency-integrated
- status: proven
- detail: gives analysis for a given design; a design procedure that minimises the diffusion constant for a given power and bandwidth is not known in closed form.
- type: analysis with proof
- used: circuit simulators (periodic noise analysis)
- mark: own
- source: prior

### R: Gradient clock synchronisation: in a network of nodes with drifting clocks and uncertain message delays, the difference between neighbouring nodes cannot be kept below order log D over log log D, where D is the network diameter (Fan and Lynch 2004), and an algorithm achieving order log D exists (Lenzen, Locher, Wattenhofer 2010).
- topic: ACM-vlsi-design
- status: partial
- detail: gap between the two bounds for neighbours is a factor of log log D; Kuhn, Lenzen, Locher, Oshman extend the upper bound to networks whose links appear and disappear: nodes staying at distance d keep skew O(d log(D/d)), stabilising within O(D) time, which they prove optimal in stabilisation time; effect of node faults on these bounds is open (results on grids with Byzantine faults exist but were not checked).
- type: tight-up-to-small-factor bound for a distributed design
- used: studied for on-chip clock grids; not in production designs
- mark: in source
- source: S5

### R: Passivity-preserving model order reduction (PRIMA, Odabasioglu, Celik, Pileggi 1998): projecting an RLC network of large size onto a block Krylov subspace gives a small model that matches moments and is guaranteed passive, so connecting it to other passive parts cannot create instability.
- topic: ENG.electronics.photonic-and-radio-frequency-integrated
- status: proven
- detail: no a priori error bound in frequency range as tight as balanced truncation; for systems with nonlinear and distributed parts guarantees are weaker.
- type: structure-preserving reduction
- used: interconnect extraction tools
- mark: own
- source: prior

### R: Vectorless power grid verification: given a resistance-capacitance-inductance model of the on-chip power grid and only limits on the current each block can draw (local limits and limits on sums over regions), the worst-case voltage drop at each node is the optimum of a linear program; tight upper bounds come from a few linear programs and one linear solve, scaled to a million nodes in under two hours (Abdul Ghani and Najm and later work).
- topic: ACM-integrated-circuits-power
- status: proven
- detail: bounds are conservative and for supply constraints given; the guarantee depends on limits supplied by the designer, and the guarantee under timing-dependent current patterns is only approximate.
- type: certified worst case over all workloads in a class
- used: power grid sign-off research and some tools
- mark: in source
- source: S2

### R: Algebraic verification of integer multipliers: a circuit written as a polynomial system over the integers or pseudo-Boolean polynomials can be checked against the word-level specification a times b by reduction to a Groebner basis; this works for many architectures up to 128 bits (Sayed-Ahmed et al.; Kaufmann, Biere, Kauers) but blows up on parallel prefix adders and recoded (Booth) multipliers without extra tricks. Binary decision diagrams need exponential size for multiplication (Bryant 1991).
- topic: ACM-electronic-design-automation
- status: partial
- detail: no method handles all industrially optimised multipliers automatically; whether a general polynomial-time algebraic verifier exists is open.
- type: algebraic proof method with limits
- used: research tools, some in industry for fixed architectures
- mark: in source
- source: S4

### R: Delay-insensitive and speed-independent circuits: the class of functions computable by circuits correct for any gate and wire delays is characterised (Muller 1959; Martin 1990 showed that with only single-output gates and no timing assumption the class is very limited, while adding one assumption, isochronic forks, gives quasi-delay-insensitive circuits that can implement any specification).
- topic: ACM-vlsi-design
- status: proven
- detail: characterisation is for the gate model; synthesis of a quasi-delay-insensitive circuit from a high-level program with area close to a synchronous design and a proof of correctness is not available as a general tool.
- type: characterisation theorem
- used: clockless processors (research and niche)
- mark: own
- source: prior

### R: Explicit Boolean functions with large circuits: the best proved lower bound on circuit size over the full two-input gate set is 3.1 n minus lower-order terms for a function computable in polynomial time (Li and Yang 2021, improving Find, Golovnev, Hirsch, Kulikov 2016); a 2026 preprint is reported to reach 3.5 n (not confirmed). Whether the exact minimum circuit size for a given truth table is hard to compute is open.
- topic: ACM-electronic-design-automation
- status: open
- detail: no explicit function in the class NP is known to need circuits of size 10 n. Best circuits for small functions are found by exhaustive or SAT-based search only for up to about five inputs.
- type: lower bound and hardness question
- used: not used; gives limit on what logic optimisation can promise
- mark: in source
- source: S8

### R: Largest defect-free part of a defective crossbar: in an n by n crossbar where a random fraction of crosspoints are bad, a working k by k sub-crossbar corresponds to a complete bipartite subgraph; finding the largest one is hard (NP-hard when crosspoint and wire defects both occur, polynomial when only broken wires), and sizes of crossbar needed to guarantee a working block of given size at given yield have been estimated.
- topic: ACM-emerging-technologies
- status: partial
- detail: exact random-graph thresholds for the expected size at given defect rate are not stated in what I found; efficient algorithms with proved fraction of the optimum for random defects are not established.
- type: defect-tolerance threshold
- used: research on nanowire and memristor arrays
- mark: in source
- source: S7

### R: Stoney and laminate-plate theory: a multilayer plate has zero curvature under temperature change if its layers are arranged symmetrically about the mid-plane with matched thermal expansion; with patterned metal layers (varying density across the die), a design rule that guarantees warpage below a limit for every layout in a class is not available.
- topic: ENG.electronics.packaging-three-dimensional-integration
- status: partial
- detail: closed-form curvature for uniform layers (Timoshenko 1925); patterned case is handled by finite-element simulation per design.
- type: closed-form for a simple case; open for general
- used: warpage rules of thumb in packaging
- mark: own
- source: prior

### R: Dissipation dilution in strained mechanical resonators: stretching a nanomechanical beam or membrane raises its quality factor above that of the unstrained material by a factor that depends on geometry; soft clamping with phononic-crystal shields reached quality factors above 10 to the 9 (Tsaturyan 2017; Ghadimi 2018), with theory by Unterreithmeier, Fedorov and others, and the best shape for a given material is searched by optimisation.
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- status: partial
- detail: formulas known for simple shapes; global optimum of resonator shape for given stress and material loss, and a proof that no shape does better, is open.
- type: design formula with open optimality
- used: research sensors
- mark: own
- source: prior

## Link hints
- Metastability containment with V-007: chips without stacked timing margins need safe handling of events landing inside the setup window.
- Metastability containment with V-280: clockless processors depend on arbiters whose impossibility theorem is exactly this one.
- Vectorless power grid bound with V-141: gives the guaranteed bound on voltage droop under every workload in a class.
- Statistical timing hardness with V-007: explains why margins are stacked and what an approximation guarantee would replace.
- Algebraic multiplier verification with V-137: proof of the circuit is the missing piece for provably optimal arithmetic units.
- Algebraic multiplier verification with V-006: same tool family for proving chip subsystems.
- Parallel-prefix trade-offs with V-137: optimal adder under layout constraints is an open version of the same trade-off.
- Data-movement lower bounds with V-070: communication-optimal schedules for training on networks of accelerators.
- Data-movement lower bounds with V-220: energy of analog in-memory chips is dominated by the same movement costs.
- Analog error-correcting codes with V-135: accuracy guarantee for analog in-memory neural networks under noise.
- Analog error-correcting codes with V-220: same, for large-model inference.
- Rank modulation and rewriting codes with V-136: codes matched to the device error pattern.
- Geometric programming with V-130: certified optimum of analog circuits from a specification.
- Defective crossbar bound with V-192: self-assembled memory and logic that is tested and routed around defects.
- Defective crossbar bound with V-186: yield of nanotube logic from impure material.
- Defective crossbar bound with V-010: computing correctly from defective parts.
- Reversible logic synthesis with V-282: universality and counting bounds for the compiler.
- Gradient clock synchronisation with V-141: bound on skew between neighbouring regions of a clock network.
- Warpage and conduction-path results with V-132: guaranteed no hotspot or warpage for stacked chips.
- Dissipation dilution with V-134: sensors with package-induced drift bounded.

## Impressions
The most transferable pieces are the certified worst-case methods over a class of workloads (the power grid linear programs) and the lower-bound-with-matching-schedule results (data movement). Both could be pushed from single blocks to whole systems, which is where open value sits. The containment idea for metastability is a rare case of a hard impossibility turned into a design rule with a proof; it might apply to any system where a rare unavoidable fault is allowed to touch one bit only. The coding results for devices (analog codes, rank modulation, rewriting) are small and proven for ideal channels; real channel capacity is open.

## Not covered
Page reads were blocked while this note was first written; afterwards three pages were opened but only their abstracts and introductions were read (S1, S3, S6), so no source was read in full. Other facts come from search summaries and prior knowledge, and details such as constants and years should be checked. Only eight searches were run for this subfield. Not covered: lithography and process control, flash-specific physics, device-level quantum results, EDA placement and routing approximation theorems (Steiner trees, global routing rounding), thermal network theorems beyond the listed leaves.
