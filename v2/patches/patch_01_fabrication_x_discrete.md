# Patch 1: graphics and fabrication (value) against discrete mathematics (results)

Written 27 November 2026 by the coordinating model, as a trial of free association on a patch read in full.

**What was read, in full:** `v2/notes/COMP.graphics.value2.md` (11 value leaves with sources and obstacles) and `v2/notes/MATH.discrete.result.md` (32 result leaves with details). About 45,000 characters.

**Method:** read both, write whatever pairings came to mind as whole stories, then one web search each, read from the result summary. Nothing is verified. Worth statements are my guesses. No theorem was required to exist, and no source was required to name the gap.

## Candidates, in my order

### P1. Structures that carry load from unreliable struts, with a proved weight overhead

- **Where it came from:** the fabrication seminar's complaint that printed lattices deviate from the design, read next to two results: the counting rule for when a framework is rigid, and the theorem that locates the density at which a random structure acquires a property. Together they suggested von Neumann's question for structures instead of circuits.
- **Capability:** printed lattices, space trusses and light bridges that are certified by design to keep a stated share of their stiffness and strength when each strut is independently missing or weak with some probability. Today each design is qualified by testing, or made fail-safe by listing failure cases one at a time.
- **Model:** designed. The geometry is specified; a strut is present or not.
- **Failure:** inside the model. Efficient trusses have no redundancy at all, and a single lost strut can either break a lattice or barely matter, depending on the architecture.
- **Target:** for strut failure probability p, the least extra weight a lattice family needs so that stiffness stays above a stated fraction with high probability, with a construction that meets it. A first step is the exact density at which a designed lattice loses rigidity under random strut removal.
- **Search result:** I found simulation studies of octet lattices with random missing bars, fail-safe optimisation that enumerates failure cases, and a redundancy measure, and no bound on weight overhead and no threshold theorem.
- **Worth:** moderate to large. Qualification by test is what keeps printed lattices out of aircraft and implants.
- **Kin:** the same kind of result as computing from unreliable parts (L-002).

### P2. Making a solid by folding a printed strand

- **Where it came from:** the leaf on flat pieces that fold into a target shape, read next to the results that a planar chain can always be unfolded while a chain in space can lock, and that any surface can be folded from a sheet.
- **Capability:** extrude or print a one-dimensional strand of hinged segments that folds itself into any three-dimensional shape. A strand can be made at extrusion speed, far faster than building a solid layer by layer.
- **Model:** designed. Segment lengths and hinge angles are specified.
- **Failure:** inside the model, as far as I can see: finding a folding order in which the strand never collides with itself or locks, and hinge errors adding up along the chain. Hinge actuation at small scale is physical.
- **Target:** for any target shape, a strand and a folding order with a proof that no intermediate state collides or locks, a bound on the number of folding rounds, and a bound on final shape error given a per-hinge error.
- **Search result:** a 2011 paper proves that such strands can form any shape, with strand length proportional to volume, and that a continuous folding motion exists. Motion planning was left to heuristics. I found nothing on error accumulation. A 2024 thesis on self-folding strings lists collisions and addressability among its challenges.
- **Worth:** speculative. Same character as self-assembly: a clean model, a small community, and a large prize only if it works.

### P3. Lattices whose damage goes where the designer put it

- **Where it came from:** the rigidity counting rule, which brought to mind lattices balanced exactly at the edge of rigidity, where a topological index fixes where soft spots and stress concentrate.
- **Capability:** light structures in which overload or a defect always concentrates stress in a designed sacrificial region, so the rest is protected whatever the defect pattern.
- **Target:** a proof that the protection survives realistic joints (stiff, not pinned) and a stated amount of disorder, with a bound on the stress outside the sacrificial region.
- **Search result:** experiments in 2022 report the lattice stays protected against defective hinges and cracks, and note that extra interactions between cells dilute the effect. A 2024 numerical study shows crack arrest and diversion. No guarantee under realistic joints turned up.
- **Worth:** moderate. Model is partly idealised, which is the weak point.

### P4. A catalogue of printable materials that provably covers what is achievable

- **Where it came from:** the seminar's statement that families of structured materials are found by clustering with no proof they cover the achievable range.
- **Capability:** an engineer picks any stiffness behaviour that is physically possible and gets a structure a printer can make.
- **Target:** the set of stiffness behaviours reachable by structures with one length scale and a minimum feature size, with constructions for its boundary.
- **Search result:** it is proved that every behaviour is achievable using structure at many nested scales, which cannot be printed. A 2024 paper says knowledge of what single-scale structures can reach is limited and maps where nested designs are needed. A paper by the original author treats printed materials specifically; the full achievable set is open.
- **Worth:** moderate. Practice (optimisation plus specialists) already gets good designs one at a time.

### P5. How many frames a holographic display needs

- **Where it came from:** the holographic display leaf, read next to the result on pairs of sequences whose imperfections cancel exactly when added.
- **Capability:** speckle-free holographic images from displays that can only set the phase of light, by showing a few patterns in quick succession.
- **Target:** the least number of phase-only frames whose intensities add up exactly to a given image, and a construction.
- **Search result:** current systems choose the frame count by hardware and optimise numerically. A 2009 paper removes speckle with a finite number of shifted frames. I found no bound and no use of cancelling sequences.
- **Worth:** small to moderate. Pixel size is the main obstacle to these displays and it is hardware.

## Considered and not written up

- **Hexahedral meshing:** the patch states the open result more sharply than the tree does (existence is proved topologically; a guaranteed construction with valid cells is open), but it is the same candidate as L-006.
- **Cloth that never tangles:** a guaranteed method exists and is slow; fit prediction depends on fitted fabric models.
- **Fold-out structures:** already L-011.
- **Printed appearance, sound zones, printer calibration:** fitted models or business obstacles.

## What I notice about the method

- Three of the five (P1, P2, P3) are capabilities that are in neither note. They came from reading a result's detail line next to a source's account of a failure.
- None would have come from the one-line summaries: the trigger each time was a specific (trusses with no redundancy; chains that lock in space; the edge of rigidity).
- One search per idea was enough to see whether the idea is already done.

## Sources for the searches

- https://erikdemaine.org/papers/Moteins_TRO/ , https://arxiv.org/abs/1611.03187v2 , https://etheses.whiterose.ac.uk/id/eprint/35336/ (folding strands)
- https://www.osti.gov/servlets/purl/1608528 , https://link.springer.com/article/10.1007/s00158-016-1507-1 , https://ar5iv.arxiv.org/html/1606.04670 , https://arxiv.org/pdf/2502.17685 (unreliable struts)
- https://arxiv.org/pdf/2209.14463 , https://arxiv.org/abs/2410.17100 (damage placement)
- https://arxiv.org/html/2407.19136v2 , https://arxiv.org/pdf/1606.03305 , https://arxiv.org/pdf/1712.02292.pdf (achievable materials)
- https://niel.net.technion.ac.il/files/2013/08/Speckle-elimination-using-shift-averaging-in.pdf , https://arxiv.org/pdf/2205.02367 (holographic frames)
