# PHYS.quantum: Quantum physics (result pass)

## Before reading
This subfield produces results of five kinds. (1) Threshold and overhead theorems for error correction: below some physical error rate, a quantum computation of any length can be made reliable, at a stated cost in extra qubits and time. (2) Optimal algorithms with matching lower bounds, especially for simulating quantum dynamics (qubitization, quantum signal processing) and for search, and proofs that some speedups cannot exist. (3) Capacity and rate limits for sending quantum information and entanglement, with the matching protocols. (4) Precision limits for sensing (the Heisenberg limit) and the codes that reach them. (5) Hardness and certification results: which quantum devices can be checked classically. Most are about designed systems (codes, circuits, protocols), which the project prefers. Leaves already in the tree (RP-194, RP-195, RP-073, RP-163, RP-237, RP-236, RP-238, RP-319, RP-320, T-M08, T-M09, COD-033, COD-038, COD-043) are not repeated; leaves below extend or complement them.

## Sources
- S1 | search summary (arXiv 2502.01743, 2509.05212, 2512.13908) plus abstract pages https://arxiv.org/abs/2409.17595 (Gidney, Shutty, Jones) and https://arxiv.org/abs/2502.01743 (Vaknin, Jacoby, Grimsmo, Retzker) | read in full: abstract pages yes, full papers no | cultivation fits in a surface-code patch at about the gate count of a lattice-surgery CNOT; logical error 2e-9 at 1e-3 circuit noise and 4e-11 at 5e-4 (simulated); direct-on-surface-code variant improves rate over 20 times for cold-atom and trapped-ion noise; December 2025 experiment on a superconducting chip reported 40 times error reduction (summary only) | new leaves: 1
- S2 | search result summary for decoded quantum interferometry (arXiv 2408.08292, 2411.12553, 2509.14443 and later papers) | read in full: no | superpolynomial speedup for optimal polynomial intersection; proofs of advantage on constructed instances; negative result for local decoders | new leaves: 1
- S3 | search summary plus abstract page https://arxiv.org/abs/2110.10168 (Laurenza, Walk, Eisert, Pirandola) | read in full: abstract yes, paper no | repeaterless bound minus log2(1 minus transmissivity); repeater chain capacity; lossy repeater stations cap the rate | new leaves: 2
- S4 | search summary plus abstract page https://arxiv.org/abs/1706.02445 (Zhou, Zhang, Preskill, Jiang) | read in full: abstract yes, paper no | Zhou et al. condition for Heisenberg scaling under noise by error correction; practical limits; fault-tolerant version | new leaves: 2
- S5 | search result summary for open problems in quantum codes (arXiv 2206.13228, 2411.03632, STOC 2025 Nguyen and Pattison, Yamasaki and Koashi 2024) | read in full: no | no low-energy trivial states proven from good codes; space-time tradeoff of constant-overhead schemes; spacetime lower bound open | new leaves: 2
- S6 | search result summary for qubitization and quantum signal processing (arXiv 1610.06546, 1606.02685) | read in full: no | optimal query complexity for Hamiltonian simulation | new leaves: 1
- S7 | search summary plus abstract page https://arxiv.org/abs/2102.05545 (Hanggli and Koenig) | read in full: abstract yes, paper no | squeezing thresholds of GKP codes about 10 dB; oscillator-to-oscillator codes with constant squeezing and maximum likelihood decoding have no threshold | new leaves: 2
- S8 | search result summary for quantum switch scheduling (arXiv 2206.03205, 2309.02098, 2501.05380, 2603.27812) | read in full: no | capacity region of an entanglement switch; Max-Weight stabilises it; polynomial-time scheduler for a constant fraction | new leaves: 2
- Note: during the first draft arXiv was blocked, so the note was written from search summaries. In the revision, five arXiv abstract pages were read via curl (the four above, all abstract only, not full papers). Full texts were not read. Statements marked "own" come from memory and were not checked.

## Result leaves
### R: The surface code on a square grid of qubits with minimum-weight perfect matching decoding keeps a logical qubit alive for arbitrarily long if each gate and measurement fails with probability below a constant threshold, and the logical error rate falls exponentially in the code distance.
- topic: PHYS.quantum.quantum-error-correction-and-fault-toler
- status: proven
- detail: Dennis, Kitaev, Landahl and Preskill 2002 (threshold via a random-bond model); rigorous threshold for the topological memory with a specified decoder follows from later work (for example Bravyi and Haah; Fowler). Experimental below-threshold memories reported by Google in 2024.
- type: threshold theorem for a specific code and decoder
- used: all current superconducting and neutral-atom roadmaps
- mark: own
- source: prior

### R: Magic state cultivation: a T gate resource state (the non-free ingredient of a universal quantum computer) can be prepared inside one surface-code patch, using about as many physical gates as one lattice-surgery CNOT, to a simulated logical error of about two in a billion at hardware error rate one in a thousand.
- topic: PHYS.quantum.quantum-error-correction-and-fault-toler
- status: partial
- detail: Gidney, Shutty and Jones 2024 (arXiv 2409.17595): simulated logical error 2e-9 at 1e-3 depolarizing circuit noise, 4e-11 at 5e-4, an order of magnitude fewer qubit-rounds than prior work, and they suggest further distillation may never be needed. Vaknin et al. 2025 run it directly on the surface code (rate more than 20 times higher for cold-atom and trapped-ion noise; below 1e-6 infidelity with nine erasure qubits). Fold-transversal variant (Sahay et al. 2025). First hardware demonstration reported December 2025 (summary only). Error rates are simulated, not proven.
- type: construction with simulated guarantee
- used: resource estimates for fault-tolerant algorithms
- mark: in source
- source: S1

### R: Transversal gates cannot give a universal set on any single quantum code (Eastin-Knill theorem), so every fault-tolerant scheme needs an extra mechanism such as magic state distillation, code switching or gauge fixing; and for approximate codes the loss of gate accuracy is bounded below by an inverse power of the code size.
- topic: PHYS.quantum.quantum-error-correction-and-fault-toler
- status: proven
- detail: Eastin and Knill 2009; approximate versions by Faist, Nezami, Albert, Salton, Hayden, Preskill and Beigi 2020 link it to the covariance of the code.
- type: impossibility theorem with matching workarounds
- used: shapes every fault-tolerance architecture
- mark: own
- source: prior

### R: Whether a fault-tolerant quantum computation of V logical operations needs at least V times log V physical operations in total (space times time) is open; known schemes reach constant space overhead with polylogarithmic time, or constant time with polylogarithmic space, but not both constant.
- topic: PHYS.quantum.quantum-error-correction-and-fault-toler
- status: open
- detail: Constant space overhead with logarithmic time overhead: Nguyen and Pattison (STOC 2025) with free classical computing; Yamasaki and Koashi 2024. Lower bound on spacetime overhead listed as open in lecture material.
- type: tight tradeoff question
- used: not used outside the field
- mark: in source
- source: S5

### R: Quantum low-density parity-check (LDPC) decoders: for good quantum codes (constant rate, linear distance) there is a decoder running in linear time that corrects errors of linear weight; whether the same holds under realistic noise on the syndrome measurements and for a practical code of finite size is open.
- topic: PHYS.quantum.quantum-error-correction-and-fault-toler
- status: partial
- detail: Dinur, Hsieh, Lin and Vidick (STOC 2023) give linear-time decoding for adversarial errors on their lifted-product family; single-shot decoding with measurement noise is proved for some expander-based codes.
- type: decoder with proved guarantee
- used: not used outside the field
- mark: in source
- source: S5

### R: No low-energy trivial states (NLTS): there are local Hamiltonians, derived from good quantum LDPC codes, all of whose low-energy states have non-trivial entanglement; this is a necessary consequence of the quantum PCP conjecture (a constant fraction promise gap keeps the local Hamiltonian problem hard for quantum verifiers). The quantum PCP conjecture itself is open.
- topic: PHYS.quantum.quantum-error-correction-and-fault-toler
- status: partial
- detail: NLTS proved by Anshu, Breuckmann and Nirkhe 2022; quantum PCP open for nearly twenty years.
- type: structural theorem and open problem
- used: not used outside the field
- mark: in source
- source: S5

### R: Optimal Hamiltonian simulation: the dynamics e to the minus i H t of a sparse or block-encoded Hamiltonian can be simulated to error epsilon with a number of queries proportional to t plus log of 1 over epsilon, which is optimal in every parameter.
- topic: PHYS.quantum.quantum-algorithms
- status: proven
- detail: Low and Chuang 2017 (quantum signal processing) and 2019 (qubitization); the matching lower bound is due to Berry, Childs and Kothari and earlier work.
- type: algorithm with matching lower bound
- used: resource estimates for chemistry and materials simulation
- mark: in source
- source: S6

### R: Product formulas (Trotter and Suzuki splitting) simulate a local Hamiltonian on n sites for time t to error epsilon with a number of gates n times t to the 1 plus o(1) times a power of 1 over epsilon, and the commutator-scaling analysis gives provably tighter error than the worst-case bound for a given Hamiltonian family.
- topic: PHYS.quantum.quantum-algorithms
- status: proven
- detail: Childs, Su, Tran, Wiebe and Zhu 2021 (commutator bounds); Haah, Hastings, Kothari and Low 2018 (nearly linear in n t for local lattice Hamiltonians via Lieb-Robinson locality). The exact constants for specific chemistry Hamiltonians remain loose (see COD-038).
- type: algorithm with proved error bound
- used: early quantum simulation experiments
- mark: own
- source: prior

### R: Quantum advantage with a proof for an approximate optimisation problem: decoded quantum interferometry (DQI) turns decoding of a classical error-correcting code into approximate optimisation, and gives a satisfied fraction for optimal polynomial intersection that no known polynomial-time classical algorithm matches; follow-up work proves advantage on constructed (folded) instances and also proves that with local decoders no exponential advantage is possible.
- topic: PHYS.quantum.quantum-algorithms
- status: partial
- detail: Jordan et al. 2024; Marwaha, Fefferman, Gheorghiu and Havlicek 2025 on its complexity; later preprints on provable advantage and on limits. Advantage for a natural industrial instance is not shown.
- type: speedup with caveats
- used: not used outside the field
- mark: in source
- source: S2

### R: Dequantization: for several quantum machine-learning algorithms (recommendation systems, low-rank linear regression, principal component analysis on low-rank data) a classical algorithm with sampling access to the data matches the quantum algorithm up to a polynomial factor, so the claimed exponential speedup does not exist for them.
- topic: PHYS.quantum.quantum-algorithms
- status: proven
- detail: Tang 2018 and following (Chia, Gilyen, Li, Lin, Tang, Wang). Matrix-inversion-type speedups with high-rank data and quantum access are not dequantized.
- type: classical simulation theorem (negative)
- used: guides which quantum data-analysis claims to trust
- mark: own
- source: prior

### R: Loading N classical numbers into a quantum memory (QRAM) with query depth logarithmic in N and only polylogarithmic error growth needs either N physical components or an error-correction scheme whose noise resilience is open; a lower bound shows that bucket-brigade QRAM has polylogarithmic infidelity per query under generic noise.
- topic: PHYS.quantum.quantum-algorithms
- status: partial
- detail: Giovannetti, Lloyd and Maccone 2008 (bucket brigade); Hann, Lee, Girvin and Jiang 2021 (resilience to noise); Jaques and Rattew 2023 (QRAM gives less advantage than assumed in several settings).
- type: architecture with a noise guarantee, partial
- used: not used outside the field
- mark: own
- source: prior

### R: The cost of fault-tolerant quantum chemistry: ground-state energy estimation by phase estimation on block-encoded electronic Hamiltonians uses a number of T gates bounded in terms of the number of orbitals and the one-norm of the Hamiltonian, with tensor-hypercontraction giving the best published bound to date; whether the one-norm can be reduced for transition-metal systems is open.
- topic: PHYS.quantum.quantum-algorithms
- status: partial
- detail: Lee, Berry, Gidney et al. 2021; later FeMoco resource counts (Reiher et al. 2017 and updates). The bound is a count of gates, not a proof of chemical accuracy.
- type: resource bound
- used: planning of chemistry on quantum computers
- mark: own
- source: prior

### R: Quantum control can reach any target unitary in the fully controllable regime, and optimal-control landscapes for such systems have no local traps (all local optima of the gate-fidelity objective are global) under assumptions of unconstrained control; with constrained control the landscape can have traps.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: partial
- detail: Rabitz, Hsieh and Rosenthal 2004 (landscape); Russell and Rabitz 2017. Assumptions rarely hold on hardware.
- type: landscape theorem
- used: gradient pulse optimisation (GRAPE) in labs
- mark: own
- source: prior

### R: Dynamical decoupling: a sequence of pulses of length N (for example concatenated or Uhrig sequences) suppresses an arbitrary coupling to a bath whose spectrum is bounded to order N in the pulse count, with an explicit error bound that depends on the bath's energy scale and the pulse interval.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Viola, Knill and Lloyd 1999; Uhrig 2007 (optimal spacing); Khodjasteh and Lidar 2005 (concatenated). Rigorous bounds for a non-Markovian bath with bounded norm.
- type: control sequence with proved suppression
- used: spin qubits and sensing in diamond
- mark: own
- source: prior

### R: Oscillator-to-oscillator codes (Gaussian encoding unitary with constant squeezing, plus one Gottesman-Kitaev-Preskill auxiliary state per extra mode, decoded by maximum likelihood) have no fault-tolerance threshold: the logical error probability has a lower bound that depends only on the amount of squeezing and not on the number of modes, so displacement noise cannot be converted to arbitrarily small logical noise; a threshold needs encoding of discrete qubits into oscillators (GKP or cat codes) plus an outer qubit code.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Hanggli and Koenig (arXiv 2102.05545, abstract read; proof not read). The result is limited to physically implementable families with maximum likelihood decoding, not all conceivable codes. Simulated squeezing thresholds for GKP codes with a surface code are about 10 decibels (Vuillot et al. 2019, 9.9 dB), rising to 18.6 dB with noisy circuit elements.
- type: impossibility with matching workaround
- used: bosonic hardware roadmaps (photonic and superconducting cavities)
- mark: in source
- source: S7

### R: Biased-noise codes: for a noise channel in which one kind of error (bit flip or phase flip) is exponentially suppressed in a hardware parameter, as in cat qubits, a repetition code plus a small outer code achieves a logical error rate with qubit overhead far below the surface code; a threshold theorem for the tailored (XZZX) surface code under infinite bias is about 50 percent.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Bonilla Ataides, Tuckett, Bartlett, Flammia and Brown 2021 (XZZX code, near-hashing-bound threshold under pure bias); Guillaud and Mirrahimi 2019 for cat-qubit repetition codes. Real devices have finite bias.
- type: tailored code with threshold
- used: cat-qubit proposals
- mark: own
- source: prior

### R: The repeaterless limit: the highest rate at which a pair of distant users can share entanglement or secret quantum states through a pure-loss fibre of transmissivity eta is minus log base two of one minus eta (about 1.44 eta per use for small eta); no scheme without intermediate quantum nodes beats it.
- topic: PHYS.quantum.quantum-communication-and-networks
- status: proven
- detail: Pirandola, Laurenza, Ottaviani and Banchi 2017 (PLOB bound); achieved by a protocol using unlimited ideal energy in the continuous-variable setting.
- type: capacity theorem with matching protocol
- used: benchmark for repeater experiments
- mark: in source
- source: S3

### R: For a chain of repeater stations with lossy links the end-to-end rate cannot exceed a value set by the loss of a single link no matter how many stations are added, unless the stations hold quantum memory; with memory the rate may rise above that bound; the exact rate for a chain with imperfect memories and swapping as soon as possible has been computed.
- topic: PHYS.quantum.quantum-communication-and-networks
- status: partial
- detail: Laurenza, Walk, Eisert and Pirandola 2022 (abstract read: the rate cannot exceed a quantity set by the loss of one station; the effective channel depends on the repeater strategy, for example one-way versus two-way classical communication); Kamin, Chen, Towsley et al. on exact rates (2203.10318); global purification policy comparison (2510.06737). The best schedule for a general chain is not known (see T-M09).
- type: rate limit
- used: design of repeater chains
- mark: in source
- source: S3

### R: Entanglement switch scheduling: a switch that serves several user pairs with probabilistic entanglement generation has a capacity region (the set of demand rates it can serve) that is characterised in terms of link and swap success probabilities and a fidelity threshold; the Max-Weight policy stabilises the switch for every demand rate inside the region; polynomial-time schedulers reach a constant fraction of the region.
- topic: PHYS.quantum.quantum-communication-and-networks
- status: proven
- detail: Vasantam and Towsley 2021 (Max-Weight); control architecture paper 2023; exact optimal policy needs a Markov decision process that grows exponentially with buffer count; 2026 preprint gives a polynomial-time constant-fraction scheduler.
- type: capacity region with stability proof
- used: quantum network control design
- mark: in source
- source: S8

### R: Entanglement distillation: from many noisy pairs of qubits one can distil fewer pairs of higher fidelity by local operations and classical communication, and for two-way communication the distillable entanglement of some states is strictly below their entanglement cost (bound entanglement). Computing the optimal rate for a general state is open.
- topic: PHYS.quantum.quantum-communication-and-networks
- status: partial
- detail: Bennett, Brassard, Popescu, Schumacher, Smolin and Wootters 1996; Horodecki 1998 (bound entanglement); hashing bound and its improvements.
- type: rate with gap between bounds
- used: repeater purification protocols
- mark: own
- source: prior

### R: The Heisenberg limit with error correction: for a probe under Markovian noise with a signal Hamiltonian, error-correcting codes recover precision that improves as one over time (rather than the square-root) if and only if the signal Hamiltonian is not in the span of the noise operators and their products (the Hamiltonian-not-in-Lindblad-span condition); the optimal code is found by a semidefinite program.
- topic: PHYS.quantum.quantum-sensing-and-metrology
- status: proven
- detail: Zhou, Zhang, Preskill and Jiang 2018 (Nature Communications; arXiv 1706.02445, abstract read); also Demkowicz-Dobrzanski, Czajkowski and Sekatski 2017 and Dur et al. 2014. Assumes fast, noiseless error-correction operations and noiseless ancillas.
- type: if and only if condition with a construction
- used: designs for quantum sensors
- mark: in source
- source: S4

### R: Fault-tolerant Heisenberg-limited sensing: when the error-correction operations are themselves noisy, a repetition code prepared by repeated syndrome measurement and a fault-tolerant readout recovers Heisenberg scaling for a bit-flip noise model below a threshold error rate; the repetition rate needed for general noise is beyond existing hardware according to a practical-limits analysis.
- topic: PHYS.quantum.quantum-sensing-and-metrology
- status: partial
- detail: Sahu, Xu and Zhou, preprint of January 2026; Shettell et al. 2021. Only a restricted noise model is covered.
- type: threshold theorem for sensing
- used: not used outside the field
- mark: in source
- source: S4

### R: With uncorrelated noise acting on each probe, the precision of entangled probes cannot beat the standard quantum limit by more than a constant factor (the achievable improvement is bounded by a quantity depending on the noise strength and not the probe number), for dephasing and loss.
- topic: PHYS.quantum.quantum-sensing-and-metrology
- status: proven
- detail: Escher, de Matos Filho and Davidovich 2011; Demkowicz-Dobrzanski, Kolodynski and Guta 2012 (channel extension bound).
- type: no-go bound
- used: tells sensor designers when entanglement helps
- mark: own
- source: prior

### R: Quantum Fisher information gives the best precision of any measurement, and a measurement saturating the single-parameter bound always exists (the symmetric logarithmic derivative measurement); for several parameters the bound can be unattainable because of non-commuting measurements, with a tighter Holevo bound known.
- topic: PHYS.quantum.quantum-sensing-and-metrology
- status: proven
- detail: Helstrom 1967; Holevo 1973; Albarelli, Barbieri, Genoni and Gianani 2020 review. Whether the Holevo bound can be reached with collective measurements and finite data is proven asymptotically (Guta and Kahn).
- type: precision limit with matching measurement
- used: sensor design and calibration
- mark: own
- source: prior

### R: Classically certifying a quantum device: a verifier with only classical computing can check that an untrusted quantum computer ran a given computation, using interactive protocols based on the hardness of a learning problem (Mahadev 2018), or can certify the device from the statistics of Bell-test outcomes (self-testing); whether this is possible for analog simulators with polynomial cost is open (see T-M08).
- topic: PHYS.quantum.quantum-hardware-and-control
- status: partial
- detail: Mahadev 2018; Reichardt, Unger and Vidick 2013 (self-testing). The first relies on a cryptographic assumption, which makes it less relevant for this project, but self-testing and tomography results do not.
- type: certification protocol
- used: benchmarking of quantum processors
- mark: own
- source: prior

### R: Randomised benchmarking and shadow tomography: the average gate fidelity of a set of gates can be estimated from decay of survival probability with sequence length with a number of samples independent of the number of qubits (for gate sets forming a group); and the expectation of any M observables of an n-qubit state can be estimated to precision epsilon from about log M over epsilon squared copies using random Clifford measurements and a stabiliser-norm weight.
- topic: PHYS.quantum.quantum-hardware-and-control
- status: proven
- detail: Magesan, Gambetta and Emerson 2011 (benchmarking; later refinements by Proctor et al. on the interpretation of the decay); Huang, Kueng and Preskill 2020 (shadow tomography with variance bounds).
- type: estimation with sample bound
- used: benchmarking of hardware by all major vendors
- mark: own
- source: prior

## Link hints
- surface-code threshold with cultivation and V-001: cultivation lowers the logical-qubit cost, and the open spacetime lower bound says how far overhead can drop.
- spacetime overhead lower bound with V-001: whether constant space and constant time overhead can coexist is the question behind "far fewer physical bits per reliable bit".
- qubitization optimal simulation with V-350: gate counts for chemistry rest directly on the one-norm and block-encoding bounds.
- chemistry resource bound with V-004: the one-norm for transition-metal chemistry is the cost factor.
- quantum switch capacity region with V-355: a scheduler with a proved capacity region is the core of a protocol stack for repeaters from many makers.
- repeater chain rate limits with V-345: the rate bound and swap schedule results are the target statement.
- lossy repeater limit and entanglement distillation with V-351: a converter with efficiency above one half and low noise is what lets links beat the single-link bound.
- Heisenberg limit with error correction with V-352: the noise-condition theorem says when a chip-scale sensor can avoid the standard quantum limit.
- Heisenberg limit with error correction with V-353: the theorem states which defect noise (commuting versus not) can be corrected, thus what a material specification must bound.
- biased-noise codes with V-001: cat-qubit repetition codes cut the overhead where noise is biased.
- oscillator codes without threshold with V-184: photonic loss budget needs a threshold proof; the no-go says what an outer code must do.
- randomised benchmarking and shadow tomography with V-346 and V-354: sample-efficient estimation is the base of certifying analog simulators and of tuning many-qubit crosstalk.
- classical certification with V-346: certification protocols are the template for the missing analog-simulator certificate.
- optimal control landscape with V-354 and V-331: landscape results say when automatic gate tuning cannot get trapped, relevant to per-device tuning of spin qubits.
- QRAM bounds with V-349: noise-resilience bounds of bucket brigade are the missing statement.
- NLTS and good codes with V-001: good-code constructions bring both the entanglement result and the overhead bound.

## Impressions
Most transferable: (a) capacity-region and Max-Weight stability results for the quantum switch look like ordinary queueing theory and may carry over to classical switching in data centres and back; (b) the Heisenberg-limit condition (signal not in the span of the noise) is a clean criterion that could be reused for any sensor using redundancy; (c) threshold-with-tailored-noise results (XZZX, cat codes) show that matching a code to the actual noise changes overhead by orders of magnitude, a general design rule. The overhead lower bound and QRAM noise statements are the best open targets: precise, machine-checkable, and tied to cost.

## Not covered
Seven searches were run (snippets only). In revision, four arXiv abstract pages were read; no full paper was read, so theorem statements, assumptions and the leaves marked source S2, S5, S6 and S8 remain unchecked against the papers. Not covered: quantum cellular automata and classification of phases, tensor network contraction hardness, Bell-inequality device-independent protocols, Hamiltonian learning, magic-state distillation exponents in detail, decoherence-free subspaces, quantum thermodynamics. Dates and attributions marked "own" are from memory.
