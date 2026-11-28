# PHYS.optics.optical-computing: Optical computing (value pass)

## Before reading
Optical computing tries to do arithmetic, neural-network inference or optimisation with light, because light moves data with almost no energy loss and can do many operations in parallel. The things built are meshes of interferometers that multiply a vector by a matrix, free-space systems using lenses and spatial light modulators (pixel arrays that set the phase or brightness of a beam), optical reservoir computers, fibre loops that act as coherent Ising machines (optical solvers for hard binary optimisation problems), and optical logic and memory. The money lies in the energy bill of artificial intelligence and in fast optimisation. The field has had several waves since the 1980s that faded; the current one is tied to AI hardware. The parent subfield already holds leaves on error growth in optical neural-network meshes (V-173), full-system accounting (V-174), cascadable all-optical logic (V-335), optical memory (V-336) and non-volatile programmable processors (V-344), so I looked for others. Before searching I listed candidates: matrix engines far smaller than the networks they serve; digital conversion that eats the gain; optical attention layers; training without back-propagation; precision above about four decimal digits; million-spin Ising machines with full connectivity; high-quality resonator networks that cannot be coupled because of fabrication drift; and three-dimensional integration.

## Sources
- S1 | https://arxiv.org/html/2605.18178 (Skalli and Brunner, The thin line for optical neural networks towards broad practical relevance, May 2026) | read in full: yes | authors say the field is blocked by: matrix engines far smaller than network layers so tiling costs grow as (N/L) squared and the interface cost returns; fast data cannot be fed in; component-level nonlinearity does not survive coupling many devices; training cost is ignored; and above precision of 1 part in 10^4 digital beats analog on thermodynamic grounds. Mix of design (architecture, interfaces) and physics (precision limit) | new leaves: 5
- S2 | https://arxiv.org/pdf/2306.06632 (Matuszewski, Prystupiuk, Opala, The role of all-optical neural networks, 2023) | read in full: no (abstract, introduction, and sections on signal degradation and network depth, architectures, constant radiance theorem, conclusions; the energy model sections not read) | authors say signal decay limits the number of layers, attention layers cannot yet be done all-optically (it is "not known how"), quantum noise and the constant radiance theorem limit energy per neuron | new leaves: 3
- S3 | https://arxiv.org/pdf/2507.14489 (Khosravi et al., Coherent Ising Machines: The Good, The Bad, The Ugly, 2025) | read in full: no (abstract, introduction start, the conclusion and the benchmark discussion lines on conversion bottleneck; derivations not read) | authors say the hybrid optical-digital machine is limited by analog-to-digital conversion, shows no advantage over a field-programmable gate array (digital chip), and even used more energy; fully optical versions solve continuous non-convex problems about two orders of magnitude faster in their estimate; no fundamental advantage over classical Langevin dynamics. Design question | new leaves: 2
- S4 | https://arxiv.org/html/2607.13446 (Aadhi et al., Photonic Ising machines toward and beyond a million spins, July 2026 perspective) | read in full: no (abstract, key points, bottleneck passages, the conclusion; the platform-by-platform sections skimmed by search for the limits only) | authors say scalability, connectivity, reconfigurability and time-to-solution block use; free-space machines reached over 10,000 spins with all-to-all connectivity but are limited by the slow refresh of spatial light modulators; real problems need millions of spins; higher-order and hyperspin machines are proposed | new leaves: 2
- S5 | web search summaries (optical neural networks challenges; photonic Ising machines) | read in full: no (search summary) | pointers only | new leaves: 0

## Value leaves
### V: An optical matrix-vector multiplier whose dimension is comparable to a real neural-network layer (thousands by thousands), so that no tiling is needed
- topic: PHYS.optics.optical-computing
- wants: makers of AI inference hardware
- state: works at toy scale
- worth: speculative: S1 argues the whole energy advantage of optics disappears if the engine is much smaller than the layer, since interface cost then grows as (N/L) squared
- model: designed
- obstacles: current integrated engines are far below layer size; two-dimensional chips need area growing as N squared (S1: design and fabrication; S1 mentions a holographic waveguide scheme with N to the 1.5 area growth in a limited range)
- practice: tile a large matrix into small optical blocks and accept the conversion cost
- math: a mesh or hologram layout for an N by N transform with area growing slower than N squared and a proved error bound
- mark: in source
- source: S1

### V: Optical neural-network accelerators with fast, high-dimensional data input (feeding the optics at the speed the optics can compute)
- topic: PHYS.optics.optical-computing
- wants: makers of AI inference hardware
- state: stalled
- worth: speculative: S1 says terahertz-bandwidth claims are unusable unless data arrive at that rate, and for almost all accelerator uses data arrive electronically
- model: designed
- obstacles: S1 says there is no integration strategy for very large numbers of fast modulators, nor electronic buses able to drive them. Who says: Skalli and Brunner. Design and architecture
- practice: slow modulators; data rate sets the inference rate
- math: none seen
- mark: in source
- source: S1

### V: A fully optical coherent Ising machine with no analog-digital conversion in its loop
- topic: PHYS.optics.optical-computing
- wants: users of fast samplers and optimisers (logistics, chip design, finance)
- state: works at toy scale
- worth: speculative: S3 estimates about two orders of magnitude faster than digital for continuous non-convex problems
- model: designed
- obstacles: the measurement-feedback version uses a digital chip in the loop; S3 found it no better than a digital chip alone and more energy hungry. Authors blame the conversion step and call for "major advances" in photonic integrated circuits (design and fabrication)
- practice: hybrid optical-digital machines
- math: a proved account of which stochastic differential equations a delay-line machine integrates and with what error
- mark: in source
- source: S3

### V: A photonic Ising machine with a million spins and all-to-all connectivity that is reprogrammable
- topic: PHYS.optics.optical-computing
- wants: users of combinatorial optimisation
- state: works at toy scale
- worth: speculative: S4 says many real problems need millions of variables
- model: designed
- obstacles: free-space machines reached more than 10,000 spins with full connectivity but spatial light modulators refresh slowly and respond nonlinearly; integrated chips are limited by fabrication and low bit precision; Amdahl-type electronics bottlenecks push latency from nanoseconds to microseconds (S4: design/architecture, partly fabrication)
- practice: embedding problems into smaller machines; classical heuristics are strong
- math: an encoding of sparse problems on a lower-connectivity optical machine with proved overhead
- mark: in source
- source: S4

### V: Optical machines for higher-order (three-body and beyond) and multi-dimensional spin problems
- topic: PHYS.optics.optical-computing
- wants: users of optimisation with natural higher-order terms
- state: works at toy scale
- worth: speculative: S4 says these could use fewer resources than pairwise machines
- model: designed
- obstacles: computational precision, read-out, encoding imperfections and unequal scaling of different interaction orders; one hardware-friendly fix, rescaling amplitudes, is proposed (S4). Design questions
- practice: pairwise machines with auxiliary variables
- math: convergence guarantees for higher-order spin dynamics with amplitude control
- mark: in source
- source: S4

### V: All-optical attention (the layer type behind modern language models), where both operands are optical
- topic: PHYS.optics.optical-computing
- wants: makers of AI hardware
- state: stalled
- worth: speculative: attention is a major cost of language models
- model: designed
- obstacles: S2 says matrix-vector products are easy only when the matrix is in the material; with both vector and matrix in light, and for softmax, "it is not known how" to do them all-optically; authors suggest finding substitutes. Design question
- practice: optical matrix products with digital attention
- math: a replacement for softmax attention that is computable by linear optics plus one cheap optical nonlinearity, with a proved approximation of the original
- mark: in source
- source: S2

### V: Deep all-optical networks that tolerate signal loss and distortion, or equivalent shallow networks designed for the optics
- topic: PHYS.optics.optical-computing
- wants: makers of AI inference hardware
- state: works at toy scale
- worth: speculative: S2 says layer count is bounded by signal degradation; S1 mentions a 100-layer error-tolerant optical network as an encouraging result
- model: designed
- obstacles: loss and distortion per layer; regeneration is possible but full cascadability at scale is hard (S2: design). S2 argues shallow networks may be enough
- practice: convert to electronics between layers
- math: network designs with a proved accuracy under per-layer noise and a trade-off curve between depth and width
- mark: in source
- source: S2, S1

### V: A training method for physical optical networks that costs no more than conventional training and whose energy cost is known
- topic: PHYS.optics.optical-computing
- wants: makers of optical processors
- state: works at toy scale
- worth: speculative: S1 says training cost is "almost always overlooked" and may equal inference cost
- model: fitted
- obstacles: many optical systems cannot be trained with back-propagation; in situ learning methods exist but their energy scaling is unexplored (S1). Design and theory
- practice: model-free and in situ learning
- math: gradient estimators for a physical network with proved sample cost and noise robustness
- mark: in source
- source: S1

### V: Optical networks of strongly nonlinear resonators that can be coupled despite fabrication drift
- topic: PHYS.optics.optical-computing
- wants: makers of low-power optical nonlinear units
- state: abandoned
- worth: speculative: S1 notes resonators approaching single-photon switching energy exist
- model: designed
- obstacles: the very high quality factor that gives low energy makes the resonator so spectrally narrow that coupling many of them fails because of fabrication errors, temperature gradients and drift; stabilisation overhead cancels the gain. S1 states this; 'abandoned' is my reading of the practice, S1 does not say work stopped
- practice: single devices only
- math: a network design whose function is insensitive to resonance spread (robust design)
- mark: in source
- source: S1

### V: Optical matrix computation that reaches high precision (beyond one part in 10,000) by combining low-precision analog optics with digital correction
- topic: PHYS.optics.optical-computing
- wants: scientific computing and AI users
- state: works at toy scale
- worth: speculative: S1 claims that above that precision digital wins on thermodynamic grounds, which this would test
- model: designed
- obstacles: S1 says physics limits plain analog precision; iterative refinement schemes exist in numerical analysis but whether the conversion cost allows a net gain is unknown (my idea, not in S1)
- practice: 4 to 8 bit analog optics
- math: an iterative refinement scheme with a proved energy cost per correct digit
- mark: own
- source: S1

### V: Three-dimensional photonic circuits for dense networks, reconfigurable after fabrication
- topic: PHYS.optics.optical-computing
- wants: makers of optical processors
- state: works at toy scale
- worth: speculative: S1 says 3D integration is the only strategy known to scale dense networks and optical 3D avoids the heat runaway of electronic 3D
- model: designed
- obstacles: S1 says 3D photonic integration is "in its infancy": not tested at scale, excessive losses, no post-fabrication reconfiguration. Mostly fabrication, partly layout design
- practice: two-dimensional chips
- math: loss-bounded layouts of dense connections in three dimensions
- mark: in source
- source: S1

## Impressions
S1 was the most useful: it argues that the whole advantage of optics (linear scaling of the multiply) is erased when the engine is smaller than the layer and when conversion at each tile is counted. S3 independently says the same for Ising machines: conversion is the bottleneck and the hybrid machine showed no advantage over a digital chip. Both blame system architecture, which is where a design guarantee could matter. S2 gave a surprise: attention layers cannot yet be built optically, and the authors call this unknown, not hard. Mathematical results look useful for conversion-free architectures and attention substitutes; they would not help with the precision limit, which S1 states is thermodynamic.

## Not covered
Optical reservoir computing, diffractive neural networks, optical logic and memory (held already), analog optical solvers for partial differential equations, and quantum optical computing. No search summary was used as evidence for any leaf.
