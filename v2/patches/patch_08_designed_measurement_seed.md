# Patch 8: measurement patterns built from combinatorial designs, as a seed for cheap scanners with no moving parts

Written 28 November 2026 by patch worker A, in the seeded wide form of patch 5.

**Seed:** one result type, "a measurement pattern chosen from an algebraic design makes the unknown exactly recoverable". Leaves read in full: coded apertures with flat correlation (uniformly redundant arrays built from difference sets, PHYS.optics: a mask whose holes form a difference set casts a shadow that can be decoded with no artefacts in the ideal model); sparse arrays and difference coarrays with the open sparse-ruler problem (ENG.comms: N sensors at well-chosen positions give about N squared distinct pairwise separations); and ptychography uniqueness (PHYS.optics: overlapping illuminations determine the object, but no algorithm is proved to find it cheaply).

**Values read in full (six sections, three subfields):** low-field MRI in a normal room (V-479), low-dose CT with no invented structures (V-480), 3D breast ultrasound (V-481), accelerated MRI that cannot invent structures (V-487) from MED.imaging; compact proton therapy with no gantry from MED.radiotherapy; the regulatory-network experiment design leaf from LIFE.molecular (title only).

**Method:** three searches, summaries only; no page opened. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

**The common shape.** Each candidate below is a scanner where the expensive, heavy or moving part (gradient coils, a rotating gantry, thousands of electronic channels) is replaced by a fixed arrangement of cheap parts, and the question is whether the arrangement can be chosen, like a difference set, so that the image is provably determined and stably recoverable. In each case the search found the hardware exists and the arrangement is chosen by simulation and optimisation, with no guarantee and no algebraic construction.

## Candidates, in my order

### C1. An MRI magnet whose own uneven field does the imaging, designed so that the image is stably recoverable everywhere

- **Where it came from:** V-479 wants MRI in a normal room with a light magnet. A conventional scanner needs a uniform magnet plus gradient coils, which are heavy, power-hungry and loud. A group at Massachusetts General Hospital (Cooley, Wald and others, about 2015) built a portable scanner with no gradient coils: a ring of permanent magnets (a Halbach cylinder) whose field is deliberately uneven, rotated around the head, so that the uneven field itself labels positions. This is the seed's situation exactly: the magnet arrangement is a measurement pattern, and the image is recovered by solving a large linear system.
- **Capability:** a light, cheap head scanner with no gradient coils and low power, usable at the bedside or in a clinic with no MRI suite.
- **Model:** designed. The physics of magnets and spins is exact; the field of a permanent-magnet arrangement is computed from its geometry.
- **Failure:** inside the model. The thesis reports that resolution varies across the field of view, with notable blurring at the centre where the encoding field is weakest. The magnet was designed for strong average field, enough variation and little magnet material; how well conditioned the resulting linear system is was not a design criterion, and it is fixed afterwards by measurement and iterative reconstruction.
- **Target:** a design method for permanent-magnet arrangements (with a rotation or translation schedule) whose encoding is provably well conditioned over the whole field of view: a lower bound on the smallest singular value of the encoding operator, or a uniform resolution guarantee, as a function of magnet mass, field strength and scan time. An algebraic analogue of the difference-set mask would be ideal: a family of arrangements whose field patterns at different angles are close to mutually orthogonal. A lower bound on magnet mass for a given uniform resolution would be the matching impossibility result.
- **Search result:** the rotating-magnet scanner, its patents, and a variant with rotating receive coils (Saskatchewan and Western groups) exist. The design criteria listed are field strength, field variation and magnet volume; reconstruction uses measured field maps and the algebraic reconstruction technique. The thesis says the central blurring "will be improved with modifications to the magnet design". I found no conditioning-based magnet design and no guarantee.
- **Worth:** speculative but large if it works: V-479 says most of the world lives far from a high-field scanner, and gradient coils are a large part of the cost, power and noise of any scanner (from memory). Weak signal at low field is physics and remains.
- **Weak point:** the low-field signal-to-noise problem (V-479's first obstacle) is unaffected; a perfectly conditioned encoding still needs enough signal. Commercial portable low-field scanners with conventional gradients already exist (from memory), so the gain is cost and power, not a new capability.
- **Kin:** V-479, V-487; L-028 (phased arrays from cheap coarse parts, another fixed array of cheap parts with a guarantee).

### C2. A CT scanner with no rotating gantry, whose fixed X-ray sources are placed by a design that guarantees complete data

- **Where it came from:** V-480 wants CT at low dose without invented structures, and names the under-determination of sparse or limited-angle data as the cause of artefacts. Fixed arrays of many small X-ray sources (carbon-nanotube emitters, switched electronically) can replace the rotating tube and gantry, which are the heavy and expensive part of a CT scanner. With a finite set of fixed sources, the question of which source positions give tomographically complete data is a design question of the seed's type: choose a small set of positions whose rays cover all the needed directions, as a sparse ruler covers all distances.
- **Capability:** a cheap, light, silent CT scanner with no moving parts, for stroke diagnosis in ambulances and small hospitals, for breast imaging, and for airport and industrial inspection.
- **Model:** designed (source and detector positions, firing order; X-ray transport is a known linear model).
- **Failure:** inside the model: fixed sources leave gaps in the set of measured directions, the gaps produce artefacts, and adding sources costs money and space.
- **Target:** for a stated scanner envelope (for example, three flat source panels around the head), the fewest sources and their positions such that every point of the region is sampled completely (every direction needed for exact reconstruction is measured, in the sense of the classical data-sufficiency conditions), and a stability bound for the reconstruction; or, where completeness is impossible, a provable map of what is not determined, which V-480 asks for directly.
- **Search result:** simulation studies exist: three linear nanotube source arrays give "near complete" coverage for a head scanner; a sampling-completeness measure and three-dimensional incompleteness maps for finite source sets have been computed (a 2023 paper on the HAL archive); hexagonal versus square layouts were compared by simulation. Stationary breast tomosynthesis with a nanotube source array is built. No paper proves completeness for a placement or gives a placement with a guarantee.
- **Worth:** speculative: a CT scanner with no gantry would cut cost, weight and maintenance. Cost of nanotube sources and their tube current (flux) is an obstacle outside the model (from memory, unchecked).
- **Weak point:** source flux and heat may be the real limits rather than geometry; and the completeness question for finitely many point sources may be answerable from classical conditions with little new mathematics.
- **Kin:** V-480; L-049 and the second track "certified" family; the incompleteness map links to V-487's "bound on what the data leave undetermined".

### C3. A wearable 3D ultrasound patch with a few hundred channels, placed by a coarray design with a proved beam quality

- **Where it came from:** V-481 wants 3D breast ultrasound cheaply. A full 3D ultrasound probe needs thousands of elements, each with its own electronics; wearable patches cannot carry that. The coarray result says that what matters for imaging is the set of sums of transmit and receive positions, which can be filled with about the square root of the elements.
- **Capability:** a soft patch or cheap probe giving real-time 3D ultrasound with a few hundred channels.
- **Model:** designed (element positions, transmit and receive sets, beamforming).
- **Target:** for a given number of channels, the arrangement with the best guaranteed side-lobe level and resolution, with a proof of optimality or a construction within a stated factor of a lower bound (the two-dimensional version of the open sparse-ruler problem, with a beam-quality constraint).
- **Search result:** much of this exists. Coarray designs for ultrasound date from Karaman and others; Cohen and Eldar (2020) give a sparse two-dimensional design that cuts receive sensors by about the square root while keeping the beam pattern; optimisation designs reach a stated side-lobe level under a 256-channel limit (2025); a 2026 wearable paper frames the problem as fewest channels for good resolution. No optimality guarantee, but the heuristics and constructions look good enough.
- **Worth:** small as a mathematical target: heuristics and existing constructions already get most of the benefit, which the owner marks down.
- **Kin:** V-481; L-028.

## Considered and not written up

- **Gantryless proton therapy (fixed beam, rotating patient):** the source gives the obstacles as magnet rigidity and beam efficiency (physics); the plan-design question fits L-012's robust planning family, not this seed.
- **Coded-aperture prompt-gamma cameras to check where a proton beam stops:** such cameras are built (from memory); a guarantee added to working hardware.
- **Ptychography with a proved fast algorithm, for cheap lensless microscopes in pathology:** the gap (an algorithm proved to converge from any start) is real but the benefit over heuristics, which work in practice, is unclear.
- **Experiments chosen by a design so that a regulatory network is pinned down:** pooled designs for combined gene perturbations already exist (compressed Perturb-seq, 2023, from memory); the limits are biological.
- **Accelerated MRI that cannot invent structures (V-487):** a guarantee on an existing reconstruction; C1 is the new-object version of the same wish.

## What I noticed

- A useful prompt: "which scanner keeps an expensive moving or heavy part only because nobody knows a fixed arrangement of cheap parts that provably does the same job?" It gave C1 and C2 at once, and both searches found working prototypes whose designers name the gap without a method (central blurring in C1, "near complete" coverage in C2).
- The seed's algebraic constructions (difference sets) will rarely carry over exactly, because real fields and ray geometries are not group-invariant. The realistic target is a design method with a provable conditioning bound, which is less elegant but still a new object.
- Cost: about 14,000 characters read, three searches.

## Sources for the searches

- https://pmc.ncbi.nlm.nih.gov/articles/PMC4257909 , https://www.nmr.mgh.harvard.edu/lfi/pdf/CZCooley_Thesis.pdf , https://cds.ismrm.org/protected/16MProceedings/PDFfiles/0093.html , https://cds.ismrm.org/protected/16MProceedings/PDFfiles/6995.html (gradient-free MRI with rotating magnets)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8526838 , https://hal.archives-ouvertes.fr/hal-04281917v1 , https://researchnow.flinders.edu.au/en/publications/stationary-x-ray-tomography-for-hemorrhagic-stroke-imaging-sampli/ (stationary CT)
- https://arxiv.org/pdf/2004.11297 , https://research.ece.ncsu.edu/wp-content/uploads/sites/17/2016/09/01_Karaman_09.pdf , https://conformabledecoders.media.mit.edu/files/JournalPapers/57_Real-Time%203D%20Ultrasound%20Imaging%20with%20an%20Ultra%20Sparse,%20Low%20Power%20Architecture.pdf (sparse ultrasound arrays)
