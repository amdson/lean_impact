# Patch 27 (seeded wide patch): how small a passive wave device can be and still compute a given transformation, against optical computing, metaoptics and radio surfaces

Written 28 November 2026 by patch worker F (Opus), in the form of patch 5.

**Seed:** three leaves from the two new optics single-topic result notes. Together they bound the size of a passive device that computes a function, from below and from above. RP-1694 (proved, computational): local conservation laws give a smallest diameter below which *no* pattern of material can realise a target scattering matrix (for example a small discrete Fourier transform) to a stated fidelity, and the bound grows with the number of channels. The same leaf says what is missing: the scaling law and "a matching design that reaches it for large channel number". RP-1714 (partial): a stack of K phase-only layers of n pixels can realise an arbitrary linear map between N inputs and N outputs only if K times n is at least about N², and numerical designs reach it, but sufficiency is not proved. RP-1715 (proved): maps with a fast algorithm factor into a logarithmic number of sparse butterfly layers.

**What was read, in full:** the result leaves of `PHYS.optics.metamaterials-and-inverse-design.result.md` (all 17) and `PHYS.optics.optical-computing.result.md` (all 17); value sections V-999 (optical matrix engine of layer size), V-1009 (three-dimensional photonic circuits), V-998 (multi-layer metaoptics), V-993 (inverse design with a certificate), V-693 (wideband passive reflecting surface for radio), and the two open leaves RP-1697 (control per unit thickness) and RP-1695 (metalens frontier).

**Method:** two web searches and three arXiv queries. Summaries only. Nothing is verified. Worth statements are guesses. Two candidates only: the rest of what the seed suggested was done or limited by material loss (listed below).

## Candidates, in my order

### K1. An explicit construction of any N-mode optical transformation from about N phase masks with free propagation between them, with a proved error under pixel and alignment error

- **Where it came from:** RP-1714 against V-999. V-999's source says the energy advantage of optical computing disappears unless one optical engine is as large as a neural-network layer (thousands by thousands), because conversion cost grows with the number of tiles; two-dimensional waveguide meshes need area growing as N². Free-space stacks of phase masks ("multi-plane light conversion", a commercial technique for combining modes in optical fibre) scale with mask count rather than area, so they are the natural route. The search shows the gap is stated in the field: there is an existence proof with many planes, an analytical construction with 6N planes (all but N fixed), and "at present, there is no analytical design for an N-plane" general transformation; a 2026 preprint finds numerically that planes scale linearly with modes.
- **Capability:** a reconfigurable free-space optical processor that applies an arbitrary thousand-mode transformation in one pass, for matrix computation, mode multiplexing in fibre, and high-dimensional photonic quantum gates.
- **Model:** designed: mask pixels, spacing, propagation (paraxial diffraction is an exact linear operator), with a stated pixel phase error and misalignment.
- **Failure inside the model:** numerical design (wavefront matching) finds good masks for given targets, but with no guarantee of convergence or of the plane count. Errors in early planes are scattered by later ones, so there is no known bound on how pixel error grows with depth. For each new matrix the design must be re-run, which is slow for N in the thousands.
- **Target:** (a) a theorem that about N (or c·N with small c) phase masks with fixed propagation suffice for every unitary on N modes, with an explicit, fast algorithm that computes the masks; (b) a bound on output error as a function of pixel phase error and misalignment, ideally growing no faster than the square root of the number of planes; (c) the same for non-unitary maps (embedding with extra modes). Algebraically this resembles factoring matrices into products of diagonal and fixed (Fourier-like) matrices, where results exist for generic matrices (from memory: products of circulant and diagonal matrices, Huhtanen and Perämäki 2015), so part (a) may be within reach.
- **Search result:** as above: the analytical N-plane design is stated as missing in a 2024 paper; a practical tutorial says most transforms need many masks; scaling is known only numerically.
- **Worth:** a guess, moderate to large. It would give the optics side of V-999 a construction instead of an optimiser. Weak point: numerical design already works for the sizes built today (tens to a few hundred modes), so the theorem's value lies in large N, robustness and speed of reprogramming. Loss per plane and the conversion energy at input and output are outside the model.
- **Kin:** L-015 (graded no: error growth in meshes), L-044, L-076; RP-1715.

### K2. The size law for passive devices that compute an N-channel transformation, and a family of designs that reaches it within a constant factor

- **Where it came from:** RP-1694 (a size lower bound computed for small transforms, scaling and matching designs missing) and RP-1697 (how much independent control a layer of given thickness can provide, open), against V-998 (multi-layer metaoptics) and V-1009 (dense three-dimensional photonic circuits). A designer of an optical computing block, a spectrometer or a mode sorter wants to know how thick or how wide the block must be, and whether the best inverse-designed device is near that size or far from it.
- **Capability:** compact passive optical blocks (sorters, Fourier transformers, spectral splitters, matrix blocks) of near-minimal size, which matters for chip area and for loss, since loss grows with length.
- **Model:** designed: a region of given size and refractive index contrast; linear Maxwell equations.
- **Failure inside the model:** inverse design finds devices but cannot say how far from optimal they are (the open duality-gap leaves). The computed bounds use semidefinite relaxations that do not scale beyond a few wavelengths, so for large N there is neither a bound nor a design.
- **Target:** a theorem of the form: any passive device of index contrast delta-n realising a generic N-channel unitary to fidelity 1 − epsilon must have size at least f(N, delta-n, epsilon) wavelengths, with f explicit (a power law in N is expected). And an explicit architecture (for example layered, or butterfly-structured for Fourier-type maps, which need far fewer degrees of freedom by RP-1715) of size within a constant factor of f.
- **Search result:** no separate search; the leaf's own source (Kuang and Miller, 2020) lists the scaling law and matching design as missing. From memory, related "nonlocality" thickness bounds for metasurfaces and bandwidth limits for metalenses have been published (Miller; Presutti and Monticone), so the lower-bound half may be partly done; I did not check.
- **Worth:** a guess, moderate. It is closer to a guarantee than to a new object unless the matching architecture is new; the owner ranks such bounds lower.
- **Kin:** K1; L-031 (large high-aperture metalenses); V-993.

## Considered and not written up

- **Loss-bounded three-dimensional waveguide layouts for dense networks (V-1009), using thick-embedding theorems (Kolmogorov and Barzdin: any bounded-degree graph can be laid out with unit-thickness wires in volume about n^(3/2), tight for expanders; generalisations confirmed by the arXiv query):** a fractal 3D-printed waveguide interconnect already exists (Optica 2020), and propagation loss in printed polymer (about 1.3 dB per millimetre in a 2023 preprint) is a material limit outside the model.
- **Wideband passive reflecting surfaces for radio (V-693):** the "beam squint" of phase-only surfaces is treated by true-time-delay modules, subarrays and movable elements (arXiv query), and its limit is the delay a thin passive surface can store, which is the published bandwidth limit of flat lenses (from memory). Not a missing idea.
- **Butterfly-structured photonic engines (RP-1715):** error growth in cascaded meshes is the ground of L-015, graded no.
- **The duality-gap conditions for photonic design bounds (RP-1691) and process-variation-robust inverse design:** guarantees on design tools; the robust half is L-014.
- **All-optical cascadable logic with signal restoration:** limited by optical nonlinearity of materials, outside a designed model.

## What I noticed

- The size-bound seed points to constructions (K1) more than to bounds (K2). The most valuable sentence came from an engineering paper ("no analytical N-plane design"), not from the bounds literature.
- The optics notes are full of "missing: a matching design". That is the pattern the owner likes (a new object), but most such designs are blocked by loss or nonlinearity, which are material limits.

## Sources for the searches

- https://arxiv.org/abs/2407.06981 (reconfigurable unitary transformations of beam arrays; states the missing N-plane design); https://arxiv.org/abs/2603.15836 (linear scaling of planes, numerical, 2026); https://arxiv.org/abs/2304.11323 (multi-plane light conversion tutorial)
- https://arxiv.org/abs/1912.08203 (3D waveguide interconnects for photonic neural networks); https://arxiv.org/abs/2301.00983 (printed waveguide loss); arXiv query results 1103.3423, 2407.05137 (Kolmogorov-Barzdin generalisations)
- arXiv query results 2208.12385, 2505.19048 (beam squint in reflecting surfaces); 2011.10467 (multilayer metalens design)
