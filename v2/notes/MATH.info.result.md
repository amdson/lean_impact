# MATH.info: Information and coding theory (result pass)

## Before reading
This subfield produces designed objects with proved guarantees: codes (families of redundant encodings with a decoder), compression schemes, sampling and measurement schemes, and protocols for sending data over networks. Result types: (1) capacity theorems (the best achievable rate, with a matching converse); (2) explicit constructions that reach a bound that was only known to exist; (3) redundancy bounds for unusual error models (deletions, drift, asymmetric errors, device defects); (4) thresholds (the fraction of defects, noise or erasures a scheme tolerates); (5) decoding algorithms with proved running time and error exponent. Gaps between a lower and an upper bound on redundancy are the typical open problems, and they are precise enough to check by machine. Many results (storage erasure codes, group testing thresholds, codes for deletions) travelled little outside the field. Searching was cut short: the shared web search budget ran out after two searches, so only the first two topics' worth of external material was seen. Most leaves are from own knowledge.

## Sources
- S1 | https://arxiv.org/abs/2007.10592 | read in full: yes (abstract page) | explicit two-deletion binary codes matching the existence bound (Guruswami and Hastad) | new leaves: 2
- S2 | search summary on deletion-code redundancy (Levenshtein lower bound, Brakensiek-Guruswami-Zbarsky 2015) | read in full: no (pdf unreadable) | multiple-deletion codes, gap between k log n and 2k log n | new leaves: 1
- S3 | search summary on DNA storage coding surveys (Sabary, Kiah, Siegel, Yaakobi; arXiv 2310.04694) | read in full: no (pdf unreadable) | open items: address plus error-robust codes, nanopore burst errors, coded trace reconstruction | new leaves: 2

## Result leaves
### R: For any fixed number k of deletions, there is an explicit binary code of length n correcting any k deletions with redundancy c_k log n (c_k a constant). Open: the best constant. Known: between k log2 n and 2k log2 n; closing it for k at least 3.
- topic: MATH.info.codes-for-storage-and-memories
- status: partial
- detail: Brakensiek, Guruswami, Zbarsky 2015 gave c_k log n; Sima, Bruck and others improved to about 4k log n and below; the best known is near 2k log n; lower bound about k log n.
- type: gap between achievable and impossible redundancy
- used: not used outside the field
- mark: in source
- source: S2

### R: Explicit binary codes correcting two deletions with size 2^n / n^(4+o(1)), matching the existential greedy bound up to lower-order terms.
- topic: MATH.info.codes-for-storage-and-memories
- status: proven
- detail: Guruswami and Hastad 2020, by adding check equations to the Varshamov-Tenengolts single-deletion code.
- type: explicit construction reaching an existence bound
- used: not used outside the field
- mark: in source
- source: S1

### R: The Varshamov-Tenengolts code (one equation modulo n+1 on the positions of ones) corrects one deletion or insertion with redundancy log2(n+1), nearly optimal; extensions to non-binary alphabets with the best redundancy.
- topic: MATH.info.codes-for-storage-and-memories
- status: proven
- detail: Varshamov and Tenengolts 1965; Levenshtein 1966 decoder; q-ary optimal constructions by Tenengolts 1984 and later Sima, Gabrys, Bruck for redundancy.
- type: classic code with a linear-time decoder
- used: in some storage research prototypes; not in products
- mark: own
- source: prior

### R: A binary code correcting a constant fraction of deletions (rate positive for deletion fraction below some threshold); the exact threshold for the best rate is unknown. For the binary deletion channel the capacity is unknown, with bounds near 0.1 to 0.2 for deletion probability one half.
- topic: MATH.info.error-correcting-codes
- status: open
- detail: Mitzenmacher survey; Diggavi and Grossglauser lower bounds; Drinea and Mitzenmacher; Kanoria and Montanari asymptotics for small deletion probability; Rahmati and Duman upper bounds.
- type: capacity of a channel with synchronisation errors
- used: not used outside the field
- mark: own
- source: prior

### R: Trace reconstruction: the number of independent noisy copies (each bit deleted with probability q) needed to recover an unknown string of length n. Known: about exp(c n^(1/3)) copies suffice (De, O'Donnell, Servedio; Nazarov, Peres 2017), improved to about exp(c n^(1/5)) (Chase 2021); the best lower bound is only about n^(3/2) up to logs. Closing the gap is open.
- topic: MATH.info.codes-for-storage-and-memories
- status: partial
- detail: Holenstein et al., Batu et al.; Chase 2021 improved the exponent to 1/5 for worst-case strings.
- type: sample complexity gap
- used: consensus calling for DNA and nanopore reads, in heuristic form
- mark: in source
- source: S3

### R: Coded trace reconstruction: a code of rate close to the best possible for which a polynomial number of noisy copies recover any codeword.
- topic: MATH.info.codes-for-storage-and-memories
- status: partial
- detail: Cheraghchi, Gabrys, Milenkovic, Ribeiro 2020 gave codes with small redundancy decoded from few traces under a constant deletion rate; optimal trade-off unknown.
- type: code plus sample-complexity trade-off
- used: not used outside the field
- mark: in source
- source: S3

### R: Codes for DNA data storage that combine address design, homopolymer-run limits, balanced content and joint protection against synthesis (mostly deletions) and sequencing (mostly substitutions) errors, with provably near-optimal rate, including burst-error nanopore models.
- topic: MATH.info.codes-for-storage-and-memories
- status: open
- detail: The survey by Sabary, Kiah, Siegel, Yaakobi lists constrained coding and sequence reconstruction results; no single code with provable near-optimal rate under all these constraints is known.
- type: result type: constrained error-correcting code
- used: lab demonstrations
- mark: in source
- source: S3

### R: Capacity of the DNA storage channel (many short unordered strands, each sampled with noise): Shomorony and Heckel 2019 and Weinberger and Merhav showed capacity depends on strand length versus log of number of strands; exact capacity for deletion plus sampling errors is not known.
- topic: MATH.info.network-information-theory
- status: partial
- detail: Lenz, Siegel, Wachter-Zeh, Yaakobi 2019 for the sampling channel; Weinberger and Merhav 2022 for finite-length rate.
- type: capacity for a new channel
- used: not used outside the field
- mark: own
- source: prior

### R: Polar codes achieve the capacity of any binary-input symmetric channel with encoding and decoding time O(n log n) and block error probability about 2^(-n^beta) for any beta below one half.
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: Arikan 2009; Arikan and Telatar 2009; the speed of polarisation and scaling exponent (about 3.6 for the erasure channel, known upper bound 4.7 for general channels from Mondelli, Urbanke, Hassani and Fazeli, Hassani and Vardy) shows slow convergence at short length.
- type: capacity-achieving explicit code
- used: control channels of 5G
- mark: own
- source: prior

### R: Reed-Muller codes achieve capacity on the binary erasure channel and on binary symmetric channels at high rate; the full statement for all rates on general symmetric channels with linear-time decoding is open.
- topic: MATH.info.error-correcting-codes
- status: partial
- detail: Kudekar, Kumar, Mondelli, Pfister, Sasoglu, Urbanke 2017 (erasure channel); Abbe and Sandon 2023 (symmetric channels, with a decoder of polynomial complexity).
- type: capacity result for a classical code
- used: not used outside the field
- mark: own
- source: prior

### R: Spatially coupled low-density parity-check codes achieve capacity on all binary memoryless symmetric channels under belief-propagation decoding (threshold saturation).
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: Kudekar, Richardson, Urbanke 2011-2013.
- type: threshold saturation
- used: no widespread standard use
- mark: own
- source: prior

### R: Finite-blocklength bounds: the maximum rate at block length n and error probability epsilon is C - sqrt(V/n) Q^(-1)(epsilon) + O(log n / n), with channel dispersion V.
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: Polyanskiy, Poor, Verdu 2010; gap between best practical codes and these bounds at lengths 100 to 1000 is the target for short-packet links.
- type: nonasymptotic converse and achievability
- used: design benchmark for short-packet links
- mark: own
- source: prior

### R: Good quantum low-density parity-check codes: a family with constant rate, linear distance and constant-weight checks.
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: Panteleev and Kalachev 2021; Leverrier and Zemor quantum Tanner codes 2022; linear-time decoders by Gu, Pattison, Tang and by Dinur, Hsieh, Lin, Vidick 2022-2023.
- type: asymptotically good code family
- used: guides current hardware proposals; not yet built at scale
- mark: own
- source: prior

### R: Fault-tolerant quantum computation with constant space overhead and polylogarithmic time overhead using good quantum LDPC codes, below a constant noise threshold.
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: Gottesman 2013 (constant overhead, with assumptions); Fawzi, Grospellier, Leverrier 2018; Tamiya, Koashi, Yamasaki 2024 reduced time overhead. Concrete overhead at practical sizes unresolved.
- type: threshold theorem with overhead
- used: not yet
- mark: own
- source: prior

### R: Reliable computation with noisy gates: any circuit of size s can be simulated by a circuit of size O(s log s) from gates failing independently with a fixed probability below a threshold, and this logarithmic overhead is necessary for some functions.
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: von Neumann 1956; Dobrushin and Ortyukov 1977 upper bound; Pippenger, Stamoulis, Tsitsiklis 1991 and Gács and Gál 1994 lower bound for parity-like functions; exact thresholds for noisy gates: Evans and Schulman.
- type: threshold and overhead
- used: not used outside the field
- mark: own
- source: prior

### R: Fault-tolerant cellular automata: a one-dimensional cellular automaton with a local rule, where each cell fails with a small probability, can store one bit indefinitely and simulate any computation.
- topic: MATH.info.error-correcting-codes
- status: proven
- detail: Gács 1986 and 2001, hierarchical construction; simplified versions by Gray and by Cook, Dwork, Reischuk.
- type: local rule that guarantees global reliability
- used: not used outside the field
- mark: own
- source: prior

### R: Noisy computation with defective parts: a circuit that computes any function correctly when a constant fraction of its wires or gates are permanently stuck, built with only constant or logarithmic overhead, and the minimum overhead as a function of defect rate.
- topic: MATH.info.error-correcting-codes
- status: partial
- detail: Kleitman, Leighton, Ma 1994 on grids with faulty nodes; Spielman 1996 gave constant-overhead fault-tolerant circuits for the memory-free case; best overhead for permanent defects is not matched by a lower bound.
- type: defect-tolerance threshold
- used: partial in memory repair (spare rows)
- mark: own
- source: prior

### R: Group testing: for n items with k = n^theta defectives, the minimum number of nonadaptive tests has a known explicit formula in theta (the sharp threshold); sharp thresholds for nonadaptive Bernoulli designs and for near-constant column weight designs are known, with a decoder (DD and SSS) that attains them.
- topic: MATH.info.sampling-and-compressed-sensing
- status: proven
- detail: Coja-Oghlan, Gebhard, Hahn-Klimroth, Loick 2020 (optimal design up to the threshold); Aldridge, Johnson, Scarlett monograph 2019; the adaptive case is settled by the information bound.
- type: sharp threshold for the number of tests
- used: pooled screening in practice (heuristic)
- mark: own
- source: prior

### R: Group testing with noise, with unknown or dependent defective patterns, and with graph-structured pools (only tests along paths or physical pool-size limits): minimum number of tests with efficient decoding.
- topic: MATH.info.sampling-and-compressed-sensing
- status: open
- detail: Partially solved for noisy symmetric models (Scarlett, Cevher); practical constraints (pool size bounded by dilution, at most d pools per item) have only some bounds.
- type: constrained design with threshold
- used: pooled PCR screening during 2020 to 2022
- mark: own
- source: prior

### R: Compressed sensing: a random (or explicit) measurement matrix with m = O(k log(n/k)) rows recovers every k-sparse vector in n dimensions exactly by convex programming, with stability to noise. Explicit deterministic matrices beating the square-root barrier (about k^2 measurements) are known only barely.
- topic: MATH.info.sampling-and-compressed-sensing
- status: partial
- detail: Candes, Romberg, Tao and Donoho 2006; Bourgain, Dilworth, Ford, Konyagin, Kutzarova 2011 broke the square-root barrier for explicit matrices by a tiny exponent; no explicit construction near O(k polylog n).
- type: explicit versus random gap
- used: MRI acceleration (heuristic)
- mark: own
- source: prior

### R: Network coding: for a single source multicast the capacity equals the minimum cut, and linear codes over a large enough field achieve it; for general multi-source networks, linear codes are not sufficient and the capacity region is not known to be computable.
- topic: MATH.info.network-information-theory
- status: partial
- detail: Ahlswede, Cai, Li, Yeung 2000; Li, Yeung, Cai 2003 linear sufficiency for multicast; Dougherty, Freiling, Zeger 2005 non-Shannon counterexamples; computability of the capacity region open.
- type: capacity theorem with a counterexample
- used: peer-to-peer and wireless forwarding, limited
- mark: own
- source: prior

### R: Index coding: minimum broadcast length for a receiver set with side information; lower bounds beyond linear codes, and nonlinear codes beating linear ones.
- topic: MATH.info.network-information-theory
- status: open
- detail: Bar-Yossef, Birk, Jayram, Kol 2006 (minrank); Lubetzky and Stav 2009 nonlinear gap; Blasiak, Kleinberg, Lubetzky 2011 clique-cover gap.
- type: gap between linear and general
- used: satellite and cache-aided delivery designs
- mark: own
- source: prior

### R: Coded caching: with N files, K users and cache size M each, the delivery rate (1-M/N)/(1+KM/N) is achievable and within a constant factor of optimal; the constant and exact optimum for small files count are open.
- topic: MATH.info.network-information-theory
- status: partial
- detail: Maddah-Ali and Niesen 2014; Yu, Maddah-Ali, Avestimehr exact optimum under uncoded placement 2018; subpacketisation (file split into exponentially many pieces) needs fixes: Shanmugam et al., Yan et al. placement delivery arrays.
- type: gain from coding versus caching
- used: content delivery research, limited
- mark: own
- source: prior

### R: Storage codes with the cheapest repair: minimum-storage regenerating codes meet the bound on repair bandwidth with small subpacketisation; the best known sub-packetisation for optimal-repair codes is exponentially large in the number of nodes, and the lower bound on it is only about linear to polynomial.
- topic: MATH.info.codes-for-storage-and-memories
- status: partial
- detail: Dimakis et al. 2010 bound; Ye and Barg 2017 and Tamo, Wang, Bruck on subpacketisation; Balaji, Kumar on lower bounds.
- type: gap between achievable and impossible subpacketisation
- used: Clay codes in distributed storage
- mark: own
- source: prior

### R: Locally repairable codes: the Singleton-type bound k/n <= r/(r+1) for locality r is attained by explicit codes when the field size is at least about n; constructions over small fields and of wide stripes are partial.
- topic: MATH.info.codes-for-storage-and-memories
- status: partial
- detail: Gopalan, Huang, Simitci, Yekhanin 2012; Tamo and Barg 2014 over fields of size n; maximally recoverable local codes (Gopalan et al.) need fields much larger than n in the best known cases.
- type: bound plus field-size gap
- used: widely deployed local-reconstruction codes in cloud storage
- mark: own
- source: prior

### R: Codes for memories with asymmetric or charge-drift errors (flash, phase change, resistive devices): codes correcting errors of bounded magnitude, rank-modulation codes, and rewriting codes, with optimal rate for given magnitude and write count.
- topic: MATH.info.codes-for-storage-and-memories
- status: partial
- detail: Jiang, Mateescu, Schwartz, Bruck 2009 rank modulation; Cassuto, Schwartz, Bohossian, Bruck 2010 bounded-magnitude codes; Kovacevic and Tan asymmetric-error bounds; codes for unknown drift and for racetrack memory (shift errors) lack matched bounds.
- type: code for a specific device error pattern
- used: error correction in flash controllers (partly)
- mark: own
- source: prior

### R: Codes for memory with stuck cells: a memory with a fraction p of cells stuck at known or unknown values can store about 1-p bits per cell with the encoder knowing the positions, and for unknown positions with a few extra bits.
- topic: MATH.info.codes-for-storage-and-memories
- status: proven
- detail: Kuznetsov and Tsybakov 1974; Heegard and El Gamal 1983 capacity; explicit efficient codes: Wolf, Wyner, Ziv, Korner; Gabrys, Yaakobi 2017.
- type: defect capacity
- used: partial in flash and resistive memory
- mark: own
- source: prior

### R: Source coding: Lempel-Ziv and arithmetic coding achieve entropy for stationary ergodic sources; universal redundancy about (k/2) log n bits for k-parameter families (minimax, Rissanen).
- topic: MATH.info.source-coding-and-compression-theory
- status: proven
- detail: Ziv and Lempel 1977-78; Rissanen 1984; Merhav and Feder survey 1998.
- type: universal compression
- used: ubiquitous
- mark: own
- source: prior

### R: Lossy compression with a proved rate-distortion trade-off: practical schemes (polar codes, sparse regression codes) achieve the rate-distortion function with exponentially decaying excess; no known compression scheme for neural-network weights with a proved worst-case output error at 4 bits.
- topic: MATH.info.source-coding-and-compression-theory
- status: partial
- detail: Korada and Urbanke 2010 for polar lossy coding; Venkataramanan, Joseph, Tatikonda 2014 sparse regression; the neural case lacks a model of output error as a function of per-weight distortion.
- type: rate-distortion achievability
- used: not used outside the field
- mark: own
- source: prior

### R: Sparse recovery from low-weight codes, including the MDS conjecture: every maximum-distance-separable code over a field of size q has length at most q+1 (for dimension at least 2 and at most q), proved for prime q.
- topic: MATH.info.error-correcting-codes
- status: partial
- detail: Segre for prime fields via Ball's 2012 theorem; open for prime powers beyond some cases; relevance: caps the stripe width of storage erasure codes.
- type: bound on code length versus field size
- used: sets limits for storage code design
- mark: own
- source: prior

### R: Interference channel and multi-user capacity: capacity region of the two-user interference channel is known only to within one bit (Etkin-Tse-Wang 2008) and exactly in some regimes; the degrees of freedom of K-user interference channels grow as K/2 with interference alignment (Cadambe and Jafar 2008).
- topic: MATH.info.network-information-theory
- status: partial
- detail: exact capacity of the general two-user interference channel remains open.
- type: capacity within a constant gap
- used: informs cell-free and massive-MIMO designs
- mark: own
- source: prior

## Link hints
- Trace reconstruction with V-036: sample complexity and coded trace reconstruction bound the number of reads needed in molecular storage.
- Multiple-deletion codes with V-036: DNA synthesis errors are mostly deletions, so low-redundancy deletion codes set the write-cost floor.
- Locally repairable codes with V-067: repair-traffic and field-size results are exactly the capability's obstacle.
- Subpacketisation bounds of regenerating codes with V-067: small sub-packetisation is the practical blocker for deployment.
- Defect capacity and stuck-cell codes with V-136: memories whose error pattern is asymmetric or drifting need matched codes.
- Bounded-magnitude and rank-modulation codes with V-135: analog in-memory computing under drift could use these error models.
- Finite-blocklength dispersion bound with V-104: the benchmark against which short-length terabit codes can be certified.
- Polar-code scaling exponent with V-104: slow polarisation at short length explains the need for new codes.
- Good quantum LDPC codes with V-001: constant-rate codes with linear distance cut the physical-per-logical overhead.
- Fault-tolerance with constant overhead with V-001: threshold theorems fix the overhead of logical operations.
- Von Neumann noisy circuits with V-010: logarithmic overhead of reliable computation from unreliable gates.
- Gács fault-tolerant cellular automaton with V-192: self-assembled memory that is self-repairing with local rules.
- Defect-tolerant circuits (Spielman, Kleitman-Leighton-Ma) with V-010: computing on defective parts.
- Group testing thresholds with V-011: pooled readout of molecular circuits could reduce the number of tests.
- Coded caching with V-062: caches with coding reduce delivery load; though the capability is latency, not load.
- Network coding multicast capacity with V-102: coded forwarding in cell-free networks.
- Compression rate-distortion with V-219: bound on distortion of compressed weights.
- MDS conjecture with V-067: caps the width of maximum-distance-separable storage stripes.

## Impressions
Most transferable: (a) deletion and trace-reconstruction results to molecular storage and also to any system with synchronisation loss (tape, racetrack memory, genome assembly); (b) locally repairable and regenerating code bounds to cloud storage economics; (c) defect and stuck-cell capacity to self-assembled and emerging memories; (d) group testing thresholds to any screening or fault-location task with additive pooling; (e) von Neumann and Gács reliability constructions to self-assembled hardware and low-voltage chips. The strongest open problems with a record are gaps in redundancy (k-deletion codes, subpacketisation, trace reconstruction).

## Not covered
Cryptographic coding (excluded); list decoding and pseudo-randomness codes (complexity side); sparse Fourier transform; distributed source coding; secret-key capacity; learned codes; DNA computing circuits; channel capacity of molecular communication; recent 2024 to 2026 breakthroughs, because the shared web search budget ran out after two searches (only one page read in full).
