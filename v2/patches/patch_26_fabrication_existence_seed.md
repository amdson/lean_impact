# Patch 26 (seeded wide patch): open existence questions of computational fabrication, against printing, fibre layup and knitting

Written 28 November 2026 by patch worker F (Opus), in the form of patch 5.

**Seed:** three leaves of the new single-topic result note on computational fabrication. They share one shape: a decomposition or path that every machine program silently assumes exists, for which nobody has an existence theorem or a complete algorithm. RP-1508 (open): does a solid admit curved layers that can each be deposited on the last without support and without collision, and can an algorithm decide it? RP-1505 (open): for a redundant robot depositing along a fixed toolpath, does a collision-free joint trajectory exist as the part grows, with a completeness guarantee or a certificate that none does? RP-1507 (proved, from classical geometry): paths that follow a prescribed direction field at constant spacing exist only when the orthogonal curves are geodesics; otherwise gaps or overlaps are forced, controlled by geodesic curvature. The model case for the owner's taste here is guaranteed hexahedral meshing (graded strong): an existence-and-construction theorem for a decomposition that industry builds by hand.

**What was read, in full:** all 16 result leaves of `COMP.graphics.computational-fabrication.result.md`; all 7 value sections of `COMP.graphics.computational-fabrication.value2.md`; V-025 (fibre paths with certified optimality) from the composites note by its csv row only.

**Method:** three web searches and one arXiv query. Summaries only. Nothing is verified. Worth statements are guesses. **This is the weakest of my five patches;** I say why at the end.

## Candidates, in my order

### I1. A theorem saying which solids can be printed with no support on a multi-axis machine, and an algorithm that builds the curved layers or proves that none exist

- **Where it came from:** RP-1508 against V-644 (support-free multi-axis printing of any real model, with guaranteed collision-free motion). All current curved-layer slicers (geodesic fields, neural slicers, stress-guided fields) are optimisations with no guarantee. Their papers claim support is eliminated "in theory", and in practice they report shapes with high overhang or high genus that they cannot handle.
- **Capability:** robot-arm and five-axis printers that take any part and print it without support material, or tell the designer exactly which feature makes this impossible and how to change it. Supports cost material, post-processing labour and surface quality, especially in metal printing (from memory, not sourced).
- **Model:** designed: the solid, a maximum overhang angle, a nozzle and head geometry, layers as level sets of a scalar field.
- **Failure inside the model:** the three conditions fight. Overhang limits want layers that follow the surface, collision limits want the head to approach from outside, and layers must stay thick enough to deposit. A cavity whose ceiling is far from every wall, or a part whose upper features overhang its lower ones, may have no valid field. Today's slicers give no way to tell "my optimiser failed" from "impossible".
- **Target:** first in two dimensions: a necessary and sufficient condition, checkable in polynomial time, for a polygon with a given overhang limit and a given nozzle cone to admit a support-free, collision-free layering, and a construction when it does. Then in three dimensions: the same, or a proof that deciding it is hard, with a complete algorithm for a useful class (for example star-shaped or height-field-decomposable solids). An obstruction certificate (a witness that no layering exists) is as valuable as the construction.
- **Search result:** the literature is method papers (Dai and others 2018, "minimal" support rather than zero; the geodesic distance field method 2020; the neural slicer 2024; a 2022 paper that lists geometric and topological features as limits). No existence theorem or characterisation of the printable class turned up.
- **Worth:** a guess, moderate: it would turn multi-axis printing from research cells into a dependable process. Weak point: heuristics may already print most real parts with little support, and the main remaining limits named in V-644 are messy input geometry and the robot's motion, not the existence of layers.
- **Kin:** L-050 (hexahedral meshing), L-081 (build order where every stage stands), V-644, RP-1505.

### I2. Steered-fibre composite layups with a proved least amount of gap and overlap for a given stress field, and a path layout that attains it

- **Where it came from:** RP-1507. Laying fibre tows along stress directions (fibre steering, variable-stiffness laminates) makes parts lighter, but tows have fixed width. The geometric fact in the seed says that constant spacing is impossible unless the field is very special, so gaps and overlaps are forced. Aerospace treats them as the main defect of steered layups.
- **Capability:** lighter composite wings and fuselage panels laid by automated fibre placement along load paths, with a defect budget known before layup.
- **Model:** designed: tow width, minimum steering radius, the target orientation field on the surface.
- **Failure inside the model:** courses drift apart or converge; tow cuts and overlaps create thickness build-ups and stress concentrations, and resin-rich gaps.
- **Target:** for a given orientation field and tow width, a sharp lower bound on the area of gaps plus overlaps, in terms of the divergence and curl of the field (the geodesic curvature of the orthogonal curves), plus a placement of courses and cut points that is within a constant factor of it. The extension to singular points (where the stress field has no direction) is the place where methods from field-aligned quad meshing would carry over.
- **Search result:** largely existing work. A 2024 preprint already constrains turning radius and gap and overlap density by bounding the curl and divergence of the orientation field, and a patent controls the gradient of the path field to stay within one head width. The sharp lower bound and an optimal layout were not found, but the remaining gap looks like completion of known work.
- **Worth:** small to moderate, a guess. The owner's test "undone work, not a missing idea" probably applies.
- **Kin:** V-025, L-022.

### I3. A complete planner, with an infeasibility certificate, for robots that deposit material along a fixed path while the part grows

- **Where it came from:** RP-1505. Current planners for redundant robot arms in printing cells move along the self-motion manifold with a differentiable collision model and converge locally; when they fail, the designer cannot tell whether the toolpath must change.
- **Target:** a decision procedure (complete, or resolution-complete with stated resolution) for whether a joint trajectory exists that hits every deposition point and avoids the growing part, with a certificate of infeasibility that names the blocking region.
- **Search result:** not searched separately. From memory, general motion planning is decidable but expensive, and resolution-complete planners exist; the growing obstacle makes it time-varying.
- **Worth:** small. This is a guarantee added to something that works in research cells, which the owner ranks low.
- **Kin:** I1, V-644, V-647.

## Considered and not written up

- **Whole-garment knitting compiled from any 3D shape (V-648):** mostly done. A 2016 compiler for tubes and sheets has a transfer-planning algorithm proved sound and complete; a 2018 paper compiles arbitrary meshes with a theoretical description of what a machine can knit; a whole-garment CAD system builds on primitives that are knittable by construction.
- **A fabrication language with checkable meaning in place of G-code (V-647):** the source names industry coordination as the main obstacle, which the owner marks down.
- **Faster mould-removal algorithms (the open near-quartic bound):** a pure algorithms question with no capability waiting on it.
- **Property-field compilers (RP-1506):** taken up in patch 23, F1, where the noise-shaping seed gives it a construction.

## What I noticed

- The fabrication note is rich in honest "open" lines, but most of them ask for guarantees on processes that already work through heuristics. Existence questions are the exception, which is why I1 leads; its value depends on whether impossibility is common in real parts, which I could not check.
- The best idea for this territory came from crossing it with another seed (patch 23, F1), not from its own leaves. That repeats patch 5's lesson: one result type against many values beats one field read alone.

## Sources for the searches

- https://arxiv.org/abs/2003.05938 (geodesic distance field layers); https://hal.archives-ouvertes.fr/hal-01887571 (support-free volume printing by multi-axis motion, 2018); https://arxiv.org/abs/2404.15061 (neural slicer); https://doaj.org/article/136fd98f12d64e78981c00ff20d7b9ab (curved slicing limits, 2022)
- https://arxiv.org/abs/2404.16650 (fibre path optimisation bounding curl and divergence); https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10670394 (fibre path direction and spacing); https://repository.tudelft.nl/record/uuid:114bd4e8-093e-4cb9-827f-c0641381f2ff (fibre path generation)
- https://www.ri.cmu.edu/publications/a-compiler-for-3d-machine-knitting (knitting compiler, 2016); https://arxiv.org/abs/1904.05681 (whole-garment CAD)
