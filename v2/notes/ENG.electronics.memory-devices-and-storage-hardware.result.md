# ENG.electronics.memory-devices-and-storage-hardware: Memory devices and storage hardware (result pass)

## Before reading
Theory about memory and storage hardware is mostly coding theory and queueing-style analysis wrapped around a device that is imperfect in one specific way. The imperfections that produce theorems are: cells that can only be changed in one direction or only in blocks (write-once memory, flash); cells stuck at fixed values; positions that shift or are skipped (racetrack memory); currents that sneak through neighbouring cells (resistive crossbars); charges that drift (rank modulation, threshold-free reading); and blocks that must be erased in bulk, which makes a garbage collector copy live data (write amplification). The results are capacity theorems, explicit codes that reach them, redundancy bounds, and closed-form or mean-field formulas for write amplification. Held already and not repeated: rewriting codes for write-once memory; rank modulation; the open problem of codes for the true error pattern of dense multi-level memory; analog error-correcting codes for in-memory computing; defect-free parts of a defective crossbar; single and two-deletion codes (Varshamov-Tenengolts and two-deletion constructions); DNA storage codes. From memory before reading: Kuznetsov-Tsybakov stuck-at memory capacity; Knuth balanced codes; the hard-square constraint capacity; flash write amplification under garbage collection; racetrack memory deletion codes; material-implication logic in memristors.

## Sources
- S1 | https://arxiv.org/pdf/2611.04234 (Zhao et al., "The Unreported Variable: Collector Selectivity in Data Placement Evaluation", November 2026) | read in full: no (abstract, introduction, section II related work in full; the model and measurements of sections III to VI not read, only skimmed) | write amplification of flash garbage collection, victim selection and the value of lifetime labels | new leaves: 4
- S2 | https://arxiv.org/pdf/1701.06874 (Chee, Kiah, Vardy, Vu, Yaakobi, "Coding for Racetrack Memories") | read in full: no (abstract, introduction, section II model start; construction and proofs not read) | codes against shift errors in racetrack memory using several read heads | new leaves: 1
- S3 | https://arxiv.org/pdf/2207.08372 (Sima and Bruck, "Correcting k Deletions and Insertions in Racetrack Memory") | read in full: no (abstract, whole introduction, conclusions; code constructions not read) | optimal redundancy for deletion codes with a fixed number of heads, and the state of general deletion codes | new leaves: 3
- S4 | https://arxiv.org/pdf/2403.19061 (Con, Gabrys, Yaakobi, "One Code Fits All: Strong stuck-at codes for versatile memory encoding", 2024) | read in full: no (abstract, introduction and the start of the problem set-up; constructions not read) | explicit capacity-achieving codes for memories with stuck cells | new leaves: 2
- S5 | https://arxiv.org/pdf/2607.15929 (Kirgec, Biyikoglu, Hareedy, "Current Should Not Sneak: Constrained Codes for Reliable Memristor Crossbar Arrays", July 2026) | read in full: no (abstract, introduction in full, theorem statements, conclusion; the derivations and the experimental sections not read) | codes that remove sneak paths in memristor crossbar memories | new leaves: 2
- (own recollection, no page read: leaves marked prior)

## Result leaves
### R: Write amplification of flash garbage collection under uniform random page updates: for greedy victim selection (always clean the block with the fewest valid pages), a Markov-chain and large-system analysis shows the valid count of a cleaned block concentrates on two consecutive values and gives the write amplification as a function of spare capacity; for first-in-first-out cleaning closed forms follow through the Lambert W function; for the "d choices" family (sample d blocks, clean the best) a mean-field analysis applies, and about ten samples already approach greedy.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: Stated as established analysis in the related-work section of S1 (it cites Desnoyers, and Van Houdt for the mean-field work); I did not read the original papers. Every model in this family carries only first moments (rates per class, counts per block). Missing: bounds that hold for an adversarial or non-stationary write sequence rather than a stationary random one.
- type: closed-form performance analysis
- used: used in sizing spare capacity of solid-state drives
- mark: in source
- source: S1

### R: Greedy victim selection minimises write amplification under uniform random page updates (believed, not proved in the sources I saw), but once hot and cold data are written through two separate write frontiers greedy is no longer optimal: an intermediate number d of sampled candidate blocks is better, because a block holding mostly hot data gains from being left to self-invalidate.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: S1 section II ("believed optimal under uniform random writes [10]" and the two-frontier result [7]). Missing: a proof that greedy is optimal for uniform updates (it reads as an open claim in the source), and the optimal cleaning policy for a known hot-cold mix.
- type: optimal policy question
- used: not applicable
- mark: in source
- source: S1

### R: Optimal division of spare capacity among K lifetime classes (data written with different expected lifetimes, kept in separate blocks) has a closed form, and the best possible reduction in write amplification from perfect separation is bounded by a Bhattacharyya coefficient between the class distributions, validated to within 0.3 percent in simulation under random victim selection.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: S1 related work, citing a companion analysis; the bound itself is stated but not derived there and I did not read the cited paper. Missing: the same under realistic victim selection and with noisy labels; S1's own simulations show a lifetime label's value peaks near about 24 sampled candidates, falls under greedy, vanishes under uniform choice and turns negative under first-in-first-out, and turns into a net loss at 20 percent label error (simulation evidence, not a theorem).
- type: closed-form bound with simulation check
- used: motivates data placement interfaces such as multi-stream and flexible data placement drives
- mark: in source
- source: S1

### R: Joint design of data placement and victim selection with a guaranteed bound on write amplification for non-stationary or adversarial write sequences: no result of this kind was found.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: open
- detail: Existing analyses assume stationary random workloads, as S1 notes (it states that evaluations rarely report the cleaning policy). What would be needed: an online algorithm with a competitive or additive bound on copies per host write against the best offline placement, with a lower bound showing the form of the bound.
- type: missing guarantee
- used: not applicable
- mark: own
- source: S1

### R: Racetrack memory (bits stored as magnetic domains shifted past fixed read heads): shift errors are deletions and "sticky" insertions, and with d plus 1 well-separated heads, binary codes correcting d deletions exist with at most one bit of redundancy (head spacing at least d times ceiling of log n plus d(d+1)/2 plus 1); for a single deletion two heads suffice with about 0.36 bits of redundancy and spacing at least ceiling of log n plus 1; with fewer heads than errors, m heads still correct m minus 1 deletions and the code handles the rest.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: Chee, Kiah, Vardy, Vu, Yaakobi 2018. Reading the same bits by several heads is a case of Levenshtein's sequence reconstruction problem with correlated errors. Single-head codes for a fixed number of deletions need about log n bits of redundancy per deletion, so the multi-head construction beats them. Missing: codes with proofs when the heads are close or runs are long (the construction needs spacing and limited run length to avoid identical reads).
- type: explicit code construction
- used: not used outside the field (racetrack memory is not yet a product)
- mark: in source
- source: S2

### R: Codes for racetrack memory with a fixed number d of heads that correct k deletions for any k beyond d: redundancy 4k log log n plus lower-order terms for k at most 2d minus 1, and 2 times the floor of k over d times log n plus lower-order terms for k at least 2d, with encoding and decoding in time n times (log n) to the power 2k; any such code needs at least the floor of k over d times log n plus lower-order terms bits of redundancy, so the construction is within a factor of 4 of optimal at k at least 2d (for small head distance); the same holds for combinations of deletions and insertions.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: Sima and Bruck 2022. Missing (stated in the paper's conclusion): a lower bound on redundancy for d at most k at most 2d minus 1, and tightening the gap between upper and lower bounds when k is at least 2d.
- type: explicit code with matching-order lower bound
- used: not used outside the field
- mark: in source
- source: S3

### R: Optimal redundancy of binary codes correcting k deleted bits for a constant k at least 2, with a single read head, is open: the lower and upper bounds known from Levenshtein (1966) are k log n and 2k log n plus lower-order terms, the best explicit constructions have redundancy (4k minus 1) log n plus lower-order terms (Sima, Gabrys, Bruck) after a first rate-approaching-1 code with a far larger constant (Brakensiek, Guruswami, Zbarsky), and order-optimal O(k log n) codes were shown independently by two groups.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: open
- detail: S3 introduction. Held leaves already cover the single-deletion (Varshamov-Tenengolts) and two-deletion cases; this one is the general k. Missing: closing the constant between 1 and 4 (or 2) in front of k log n, in either direction, with efficient encoding.
- type: coding-theoretic gap
- used: not applicable
- mark: in source
- source: S3

### R: Stuck-at memories: if a fraction p of the cells are frozen at fixed values known to the writer but not to the reader, the capacity is 1 minus p bits per cell (Kuznetsov and Tsybakov 1974); explicit codes approaching it with deterministic encoding exist even when the decoder knows neither which cells nor how many cells are frozen ("strong stuck-at" codes, Con, Gabrys, Yaakobi 2024), the first fully explicit capacity-approaching stuck-at construction (the earlier explicit scheme of Gabizon and Shaltiel needed randomised encoding with a known bound on the number of frozen cells).
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: S4 abstract and introduction. Second-round writing in a two-write write-once memory is an instance of the stuck-at problem, and capacity-achieving two-write codes are known (Shpilka 2013; Chee et al. 2019 with spreads in projective geometry), which links this to the held rewriting-codes leaf. Missing: stuck cells with additional random errors (Tsybakov 1975 setting) with explicit capacity-achieving codes of efficient decoding, and generalisations to more than two levels.
- type: capacity theorem with explicit code
- used: relevant to flash and phase-change memories with worn cells
- mark: in source
- source: S4

### R: Sneak paths in a memristor crossbar (a rectangle of four cells with three low-resistance and one high-resistance corner, which makes a stored high resistance read as low): for the reading scheme where b rows are read together and the others grounded, constrained codes remove all sneak paths of every circumference inside each group of two rows (resistive LOCO codes over a field of 4 elements, b equals 2) or all of the shortest circumference 4 inside each group of three rows (field of 8 elements, b equals 3), are capacity-achieving for that constraint, and have recursive formulas for the number of codewords and a bijective index-to-codeword rule that a reconfigurable adder implements; the expected number of sneak paths of a given circumference is computed in closed form for random arrays.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: Kirgec, Biyikoglu, Hareedy 2026 (Theorems 1 to 4 for cardinality and encoding rules). Experiments show fewer sneak paths; the rates for realistic lengths need bridging bits. Missing (stated in the paper): tests with real device models and wire resistance, and error-correcting codes combined with the constraint.
- type: constrained code removing a physical failure pattern
- used: not used outside research
- mark: in source
- source: S5

### R: Lexicographically ordered constrained codes (LOCO) achieve capacity for any finite set of forbidden patterns with low complexity: the codeword and its lexicographic index correspond through a simple additive rule, so encoding and decoding need only a reconfigurable adder (Hareedy and Calderbank 2019; general method later), after Shannon's 1948 description of constrained systems by a finite-state diagram whose capacity is the logarithm of the largest eigenvalue.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: S5 introduction (statement of the literature). Missing: the same simplicity for two-dimensional constraints, where no closed-form capacity is known (next leaf).
- type: capacity-achieving low-complexity code family
- used: used in flash memory read-channel proposals and DNA storage
- mark: in source
- source: S5

### R: Capacities of two-dimensional constraints on storage media: for the "hard hexagon" constraint (no two adjacent ones on a triangular lattice) the entropy is known exactly (Baxter 1980); for the "hard square" constraint (no two adjacent ones on a square grid, the model of two-dimensional run-length limits in bit-patterned and page-oriented storage) there is no closed form, the entropy is known numerically to many digits (about 0.5879) and by upper and lower bounds.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: Own recollection; no page read. Missing: a closed form for hard squares and, more usefully for storage, a constructive coding scheme of rate within a stated small gap of the 2D capacity for general constraints with bounded encoder complexity.
- type: capacity of a 2D constraint
- used: not used; practical 2D codes are far from capacity
- mark: own
- source: prior

### R: Threshold-free reading with balanced codes: every binary word of length n can be made balanced (half ones) by inverting a prefix chosen by a rule of Knuth (1986), at a cost of about log n extra bits; balanced codewords can be read by comparing the number of ones to the half, with no fixed threshold, so a common drift of all cell values leaves them readable.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: proven
- detail: Own recollection. Missing: efficient balanced codes for non-binary cells with drift that is not common to all cells (cell-dependent, time-dependent drift), with a proof of the redundancy needed.
- type: explicit code removing a threshold dependence
- used: used in some optical and DNA storage schemes and early flash proposals
- mark: own
- source: prior

### R: Memristive material implication logic: the pair of operations "implication" (q becomes p implies q, applied in place on two memristors with a fixed load) and "set to false" is functionally complete, so any Boolean function can be computed inside a crossbar by a sequence of such steps (Borghetti et al. 2010); finding the shortest step sequence, or the smallest number of working cells, for a given function (a full adder, a multiplier) is a search problem for which no exact optimum is known beyond small sizes.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: Own recollection. Missing: complexity of the optimal sequencing problem (my guess is hardness, not checked), and results for step sequences under device variability, where each step succeeds with some probability.
- type: functional completeness and synthesis problem
- used: used in research demonstrations of in-memory computing
- mark: own
- source: prior

### R: Sequence reconstruction (Levenshtein): if a word from a code is read several times through independent copies of a channel that deletes or substitutes symbols, the number of distinct noisy copies needed to determine the word exactly is a function of the code's minimum distance and the error count, and it is much smaller than the number needed for a code-free word; in racetrack memory the copies come from heads at fixed distances, so their errors are shifted copies of one another and Levenshtein's general counts do not apply directly.
- topic: ENG.electronics.memory-devices-and-storage-hardware
- status: partial
- detail: The framework is named in S2 and S3 as the model behind multi-head reading; the exact counts are my recollection of Levenshtein 1997 and 2001 and were not checked. Missing: exact reconstruction counts for the correlated shifted-copy channel, and for codes with redundancy below the single-head optimum.
- type: reconstruction count from several noisy reads
- used: motivates multi-head reading in racetrack memory and multi-pass reading in DNA storage
- mark: own
- source: S2

## Link hints
- Stuck-at capacity codes with V-136: dense memory tolerant of drift needs codes for frozen or drifted cells.
- Balanced codes for threshold-free reading with V-136: drift handled without recalibration.
- Racetrack deletion codes with V-329: racetrack memory that moves data reliably at high density.
- Sneak-path constrained codes with V-135: analog in-memory computing with an accuracy guarantee under noise.
- Sneak-path constrained codes with V-288: molecular and crossbar memory built from unreliable switches.
- Two-write stuck-at link with V-036: error-correcting codes for molecular storage matched to synthesis errors (the same capacity bound).
- Write amplification analysis with V-073: storage designed for emerging hardware with crash consistency proved.
- Placement bound open question with V-073: guaranteed bounds on copies per write for persistent storage.
- General k-deletion redundancy gap with V-036: codes for molecular data storage with deletions.
- Material implication logic with V-220: analog in-memory chips at a tenth of the energy, as a digital counterpart.
- LOCO codes with V-104: low-energy decoders for terabit links.

## Impressions
This is the corner where a precise physical failure pattern has become a coding problem with an exact answer: stuck cells, sneak paths, shift errors, and the cost of erase-before-write. The most transferable item is the shape of the racetrack and stuck-at results: add redundancy not to the data but to the read process (several heads) or to the writer's knowledge (the writer knows the defect map), and capacity or near-optimal redundancy is reached with explicit codes. The weakest area is the garbage-collection side, where all exact results assume stationary random writes. A page contradicted a belief only in one respect: I expected the optimality of greedy cleaning to be a theorem; S1 calls it "believed".

## Not covered
Codes against cell-to-cell interference in multi-level flash; soft-decision decoding and read-threshold optimisation for NAND; wear levelling competitive analysis; hard disk and tape recording theory (two-dimensional magnetic recording, shingled disks); phase-change memory drift compensation; DRAM refresh and on-die error correction; floating codes for flash (writes versus levels) beyond the held rewriting leaf; skyrmion memory modelling; holographic storage; crossbar read margin versus array size analysis.
