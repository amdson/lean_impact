# PHYS.optics.optical-computing: Optical computing (result pass)

## Before reading
Optical computing produces few theorems of its own; most of what is stated precisely is either an exactness statement (a lens performs a Fourier transform, a mesh realises any unitary), a counting bound (how many adjustable elements a given linear map needs), a noise-and-energy scaling argument, or a convergence statement borrowed from numerical analysis or learning theory. The parent note already holds universal meshes, mesh error scaling, the standard quantum limit for optical neural networks, the open whole-system energy bound, Caves' amplifier bound and boson sampling, so I do not repeat them. I wrote leaves first from memory around five themes: architecture counting (how few modulators), energy accounting (conversion, shot noise), optical Ising machines, reservoir and random-feature computing, and training in situ. Things the pages changed: I believed coherent Ising machines had no clear account of how they solve problems; the 2025 paper S4 argues they integrate an overdamped Langevin-type stochastic differential equation, show no fundamental advantage over a digital simulation of it, and that the hybrid optical-digital version uses more energy than a purely digital implementation on an FPGA (a programmable chip). I also had assumed all-optical logic was mainly limited by device physics; S3 adds that gates need milliwatt optical power and show low contrast between logic states.

## Sources
- S1 | https://arxiv.org/pdf/2301.11760 | read in full: no (abstract, introduction, the coherent Ising machine section, the noise and precision section, boson sampling and graph isomorphism section, comparison sections and the future perspectives section read; the long mathematical sections on optimiser formulations not read) | review of analog photonic computing for optimisation and neural networks, with open questions on fair benchmarking | new leaves: 2
- S2 | https://arxiv.org/pdf/2401.18050 | read in full: no (abstract, introduction, system performance items F1 to F5, discussion and the optical power budget method read; supplementary derivations not read) | time-multiplexed tensor optical processor with O(N+M) modulators for an N-by-M channel array, 18 femtojoules per operation measured, energy and precision budget | new leaves: 3
- S3 | https://arxiv.org/pdf/2403.14806 | read in full: no (abstract, introduction with its three challenge bullets, the all-optical logic part of section II and the whole outlook section VI read) | review of photonic-electronic circuits for computing and AI | new leaves: 2
- S4 | https://arxiv.org/html/2507.14489v1 | read in full: no (abstract, introduction and conclusion read; the middle benchmark sections not read) | coherent Ising machine as an integrator of stochastic differential equations; conversion bottleneck | new leaves: 2

## Result leaves
### R: Outer-product time-wavelength encoding: a matrix-matrix product of an M-by-K matrix with a K-by-N matrix can be computed in one optical pass with only about M plus N modulators (one set per wavelength channel for inputs, one per spatial channel for weights), by encoding one matrix in time and wavelength and the other in time and space, so that throughput 2 M N R (R the symbol rate) is reached with O(M+N) devices rather than the O(M N) devices needed when each matrix element has its own modulator.
- topic: PHYS.optics.optical-computing
- status: proven
- detail: Demonstrated experimentally with 7 wavelengths and 7 modulators at 10 giga-symbols per second (about 1 tera-operation per second) and classification accuracy 93.1 percent on letters (S2). Scaling to 1000 by 1000 channels is projected, not shown.
- type: architecture counting
- used: one experimental processor; not yet in products
- mark: in source
- source: S2

### R: Amortised conversion energy: if each optical output is read after accumulating K multiply-accumulate terms (by integrating over K time steps), the analog-to-digital conversion energy per operation is the conversion energy divided by 2K, so with about 1 picojoule per readout and K of about 1000 it falls to about 1 femtojoule per operation; the measured full-system estimate is 18 femtojoules per operation optical plus a projected 25 femtojoules per operation total with drivers.
- topic: PHYS.optics.optical-computing
- status: partial
- detail: The arithmetic is exact; the system numbers are estimates from component data (S2, Table S2 not read). Missing: a proof that no architecture needing fewer than K terms per readout can reach the same, and a bound that includes memory access to load the weights.
- type: energy accounting
- used: not used outside the field
- mark: in source
- source: S2

### R: Shot-noise energy floor per operation: to deliver an output with b effective bits (signal-to-noise ratio about 2^b) from photon counting, at least about 2^(2b) detected photons per output are needed; if each output sums K products, the optical energy per multiply is at least about 2^(2b) photon energies divided by K, so each added bit of precision costs four times the optical energy.
- topic: PHYS.optics.optical-computing
- status: partial
- detail: Standard counting argument for photon shot noise (my derivation, not copied from a page); S2 states a consistent figure of under 1 attojoule per operation for 7 to 8 bits in a thermal-noise-dominated region and under one photon per operation measured elsewhere. Missing: the exact constant for each detection scheme (direct, homodyne) and a combined bound with laser and modulator overhead.
- type: noise-energy trade-off
- used: used informally in photonic accelerator design
- mark: own
- source: S2

### R: Open: a lower bound on total energy per operation of any analog optical matrix processor that counts light source efficiency (wall-plug efficiency 1 to 10 percent for commercial lasers), electro-optic conversion, readout, and the energy to load weights, as a function of precision b and the number of terms K per readout, together with an architecture that meets it up to a constant.
- topic: PHYS.optics.optical-computing
- status: open
- detail: Parts exist (shot noise floor above, conversion amortisation above); the combination and a matching construction are not stated in any page read. This is a refinement of the parent note's open whole-system leaf: here the variables to be bounded are named.
- type: system energy bound
- used: not used outside the field
- mark: own
- source: S2

### R: Open: the iterative analog-digital conversions in a hybrid coherent Ising machine make it use more energy than a digital implementation of the same dynamics; whether any hybrid architecture can beat the all-digital implementation of overdamped Langevin dynamics in time-times-energy on the same optimisation problems is unresolved, while fully optical versions are reported about two orders of magnitude faster on continuous non-convex problems in simulation.
- topic: PHYS.optics.optical-computing
- status: open
- detail: S4 shows the machine is equivalent to approximate integration of overdamped Langevin dynamics and finds no fundamental computational advantage; the optical advantage claimed is speed in a fully optical version that needs efficient nonlinear interactions with no electronics. Missing: a nonlinear optical element that performs the needed all-optical feedback and a proved comparison.
- type: advantage question for analog optics
- used: coherent Ising machines with hundreds of thousands of variables exist (hybrid)
- mark: in source
- source: S4

### R: Open: a coherent Ising machine style dynamics, with a coupling schedule, that provably reaches the ground state of every instance in a stated class (for example bounded-degree graphs with a planted solution or instances with a spectral gap condition) within a stated number of round trips, with a precise failure probability.
- topic: PHYS.optics.optical-computing
- status: open
- detail: S4 states the machine's drift is not the gradient of the objective, which together with non-convexity prevents guaranteed success; S1 reports trapping in local minima in simulations and a time-to-solution comparison of 600 microseconds for the machine versus 1000 seconds for a quantum annealer on 60-node dense Max-Cut. Missing: any proof for a class of instances.
- type: guarantee for an analog solver
- used: not used outside the field
- mark: in source
- source: S4

### R: Fair-benchmark problem: a standard that fixes problem families, accuracy metric (Hamming distance, energy ratio, final accuracy), and what overheads (embedding, tuning, pre- and post-processing, energy) to count, so that optical, quantum and digital optimisers are compared by a rule stated in advance; none exists, and reported comparisons are called biased toward demonstrative cases.
- topic: PHYS.optics.optical-computing
- status: open
- detail: S1's closing section lists these questions explicitly; it is a specification problem rather than a theorem, but the "no free lunch" theorem for optimisation (average over all instances every optimiser is equal) is cited there as the reason benchmarks must be tied to instance classes.
- type: evaluation standard
- used: not used outside the field
- mark: in source
- source: S1

### R: Counting bound for diffractive networks: a stack of K phase-only layers each with n adjustable pixels can implement an arbitrary linear map between N_in inputs and N_out outputs only if the total number of adjustable values K times n is at least about N_in times N_out, and numerical experiments reach near-exact transformations just above that number (Kulce, Mengu, Rivenson, Ozcan 2021).
- topic: PHYS.optics.optical-computing
- status: partial
- detail: Necessity is a parameter count; sufficiency was shown by numerical design, not proved. Missing: a proof that K n of order N_in N_out layers suffice for a given propagation geometry, and error bounds under pixel mismatch. Recalled from memory.
- type: counting bound
- used: used in diffractive neural network design
- mark: own
- source: prior

### R: Structured linear maps need far fewer elements: any linear map with a fast algorithm (of arithmetic cost s) is a product of O(log s) butterfly-structured sparse matrices with O(s log s) nonzeros in total (Dao et al. 2020), and a butterfly network of (N/2) log2 N two-by-two couplers computes the discrete Fourier transform exactly; a general unitary needs N(N-1)/2 couplers.
- topic: PHYS.optics.optical-computing
- status: proven
- detail: Recalled from memory. For photonic meshes the butterfly layout uses far fewer interferometers than a universal mesh; what is not settled is which useful machine-learning layers are expressible by a few butterfly factors, and error accumulation in cascades of butterflies.
- type: sparse factorisation
- used: used in efficient neural network layers; occasionally proposed for photonic chips
- mark: own
- source: prior

### R: Lens and four-focal-length systems: in the paraxial scalar approximation a thin lens produces the exact two-dimensional Fourier transform of a field between its front and back focal planes, so any shift-invariant linear filter (convolution, correlation) is one pass through a 4f system with a mask; the number of independent complex weights equals the space-bandwidth product of the system, so general (non-shift-invariant) matrices need more layers.
- topic: PHYS.optics.optical-computing
- status: proven
- detail: Classical Fourier optics. Limits come from aberration and aperture; a clean accuracy bound for large apertures in terms of numerical aperture has not been stated in the pages read.
- type: exactness statement
- used: used in optical correlators, microscopy, some AI accelerators
- mark: own
- source: prior

### R: Mixed-precision iterative refinement: if an inner solver (analog, low precision) returns solutions with relative error epsilon, then repeating (compute the residual in high precision, solve the correction with the analog solver, update) converges to full working precision in about log(1/delta) divided by log(1/(kappa epsilon)) steps, provided the condition number kappa of the matrix satisfies kappa times epsilon below one.
- topic: PHYS.optics.optical-computing
- status: proven
- detail: Classical numerical analysis (Wilkinson, Higham, Carson); proved for floating-point inner solvers, applicable to analog accelerators whose error is a bounded perturbation. Not presented in the pages read as a design principle for photonic processors. Missing: the same guarantee when the analog error is not a fixed relative error but depends on the input (noise, dynamic range) and drifts between iterations.
- type: precision recovery
- used: used in GPU linear algebra; rarely in photonic hardware
- mark: own
- source: prior

### R: Feedback linear solver: an analog loop implementing x_next = x + w (b minus A x) converges if and only if every eigenvalue of I minus w A lies inside the unit circle; with independent noise of variance sigma squared added each step the steady-state error variance is bounded by sigma squared over (1 minus rho squared) (rho the spectral radius), so noise sets an accuracy floor unless refinement is used.
- topic: PHYS.optics.optical-computing
- status: proven
- detail: Standard linear systems theory; proof by a geometric series. Missing: treatment of the specific nonidealities of a photonic mesh (gain saturation, loss tied to phase, non-normal matrices).
- type: convergence under noise
- used: used in analog computing generally
- mark: own
- source: prior

### R: In-situ gradients for photonic networks: for a linear reciprocal photonic circuit, the gradient of a loss with respect to each phase shifter equals a product of the forward field and the adjoint field at that element, and the adjoint field is obtained by sending the error signal backward through the same device and measuring intensity there, so training needs no digital model of the chip (Hughes et al. 2018); the method extends to circuits with saturable-absorber nonlinearities in experiments (Pai et al. 2023).
- topic: PHYS.optics.optical-computing
- status: proven
- detail: Exact for linear reciprocal circuits; for nonlinear elements it holds under an approximation or needs the nonlinearity derivative to be measurable. Recalled from memory. Missing: accuracy bound with detector noise and a scheme avoiding per-element monitoring (S3 says current on-chip training stays small-scale with notable overhead).
- type: gradient measurement
- used: demonstrated in small chips
- mark: own
- source: prior

### R: Reservoir computing limits: a linear reservoir of N nodes has memory capacity (total ability to reproduce delayed inputs) at most N (Jaeger 2002), and reservoir systems with the echo-state property are universal approximators of fading-memory input-output maps (Grigoryeva and Ortega 2018), so a physical system with fixed random couplings (for example a delay-loop optical system or a speckle medium) plus a trained linear readout can in principle approximate any such map; the number of nodes needed for a given error is not bounded in general.
- topic: PHYS.optics.optical-computing
- status: partial
- detail: Recalled from memory. Missing: node-count versus error bounds for a given class of tasks, and robustness proofs for the reservoir's own noise.
- type: universality with open sizing
- used: used in optical reservoir computers (delay-based and scattering)
- mark: own
- source: prior

### R: Random optical features: intensity measurement of a random linear map (the field after a scattering medium, whose transmission matrix is close to a random Gaussian matrix) of m outputs gives random features whose inner products approximate a kernel (a specific one for squared-modulus features) with error of order 1 over the square root of m (Rahimi-Recht style, applied by Saade and others 2016), so m optical measurements replace a digital random projection.
- topic: PHYS.optics.optical-computing
- status: proven
- detail: The approximation rate is a standard Monte Carlo statement; the hardware application was demonstrated with spatial light modulators. Missing: error from the transmission matrix drifting over time and from limited bit depth of the camera.
- type: kernel approximation by physics
- used: used in a commercial optical processing unit for machine learning
- mark: own
- source: prior

### R: Open: all-optical cascadable logic: a set of optical gates, with a proved minimum optical energy per logic level, in which a signal is restored at each stage (outputs are closer to the ideal logic levels than inputs) so that hundreds of stages can be cascaded without electrical conversion.
- topic: PHYS.optics.optical-computing
- status: open
- detail: S3 reports that known all-optical gates (photonic crystal, plasmonic, slot waveguide) show low contrast between states, depend on tolerance-sensitive structure, and need milliwatt-level power for switching; no restoring cascade of that depth exists. Missing: an energy-per-level lower bound from the amplifier noise floor and a gate design meeting it.
- type: restoring logic with energy bound
- used: not used outside the field
- mark: in source
- source: S3

### R: Boson sampling is linked to graph isomorphism: encoding a graph in a Gaussian boson sampler and comparing photon-number statistics gives a complete set of graph invariants (probabilities combine to decide isomorphism only when detection probabilities are equal), and sampler statistics give similarity features for graph classification; whether graph isomorphism or graph classification gets a speedup from such a machine is open.
- topic: PHYS.optics.optical-computing
- status: partial
- detail: S1 describes the link; the quasi-polynomial-time classical algorithm for isomorphism makes an exponential speedup unlikely, and no useful advantage has been shown. Missing: a precise problem for which a lower bound for classical algorithms exists.
- type: link between sampling and a graph problem
- used: not used outside the field
- mark: in source
- source: S1

## Link hints
- Outer-product time-wavelength encoding with V-174: the modulator-count result is a design step toward full-system accounting.
- Amortised conversion energy with V-174: shows the one trick (many terms per readout) that cuts overhead.
- Shot-noise energy floor with V-173: precision cost of four times energy per bit bounds how large a mesh can be with fixed light budget.
- Mixed-precision iterative refinement with V-563: the guarantee that low-precision analog solves give full-accuracy answers if condition number times analog error is below one.
- Mixed-precision iterative refinement with V-173: refinement turns a mesh with bounded error into one with error independent of mesh size, at cost of repeated passes.
- Feedback linear solver with V-563: certified convergence time and accuracy of an analog linear system solver.
- Counting bound for diffractive networks with V-176: parameter counts tell how many layers a large-aperture design needs.
- All-optical cascadable logic leaf with V-335: the same statement as the capability, in lower-bound form.
- In-situ gradients with V-344: training programmable processors with no digital twin helps keep weights correct after drift.
- Butterfly structured meshes with V-173: fewer elements means less error accumulation per output.
- Coherent Ising machine guarantee leaf with V-185: provable behaviour of an analog solver on defective hardware is what a defect-tolerant computer would need.
- Reservoir computing limits with V-189: sizing theorems for self-assembled physical reservoirs.
- Fair-benchmark leaf with V-174: a specification of what counts in the full-system claim.

## Impressions
The most transferable leaves are mathematical tools from numerical analysis (iterative refinement, feedback solver convergence) because they convert a noisy analog primitive into a guaranteed one; they have been used in digital accelerators and rarely appear in optical computing papers I read. The counting results are also under-used: they say how many elements any design must have, which is a checkable form of the claims in V-173 and V-176. Optical Ising machines gave the most honest negative: the 2025 paper S4 shows no fundamental computation advantage, and the open leaves restate what a positive result would need. Two reviews (S1, S3) are broad and contain few precise statements.

## Not covered
Neuromorphic photonic spiking and resonator-based weight banks (no theorem read), non-volatile phase-change weights (materials), the programmable processor roadmap on neuromorphic photonics (arXiv 2501.07917, found by search only, not opened), quantum-optical computing (held under the quantum subfield), and free-space optical interconnect.
