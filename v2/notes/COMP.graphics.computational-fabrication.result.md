# COMP.graphics.computational-fabrication: Computational fabrication (result pass)

## Before reading
Computational fabrication turns a digital shape into a made object: choosing a build direction, slicing, planning a nozzle or cutter path, deciding what can be cast, machined or assembled, and checking that machine and part never collide. The mathematics sits in computational geometry. It yields five kinds of result. (1) Exact algorithms with tight time bounds for yes-or-no manufacturability questions (can a part be pulled out of its mould). (2) Hardness results showing which planning questions have no efficient algorithm (milling, assembly partitioning, held already). (3) Constructions that make a property hold by design (a shape representation that cannot contain an undercut). (4) Representations of geometry with a guarantee (inside-outside tests for broken meshes, distance fields). (5) Open questions where today's pipelines give pictures and fabricated demos but no proof: collision freedom for a growing part, the match between the printed and the intended property, support-free layer decompositions. The held notes already contain: printing path with fewest non-printing moves (RP-440), self-supporting shapes by thrust network analysis (RP-441), castability with a two-part mould (RP-617), Stefan problem and pocket-free solidification (RP-618), origamizer, hinged dissection, thick-panel folding, build order of stable frameworks (T-P10), assembly partitioning, milling path hardness. The existing value note for this topic (COMP.graphics.computational-fabrication.value2.md) already records the engineering problems (multi-axis printing of models in the wild, design-intent compilation). I do not repeat them. From memory before reading: the single-part mould algorithm of Bose, Geft, Halperin and Shamai, the generalised winding number, the configuration-space obstacle as a correlation computed by fast Fourier transforms, constant-spacing curve families, directional blocking graphs for assembly.

## Sources
- S1 | https://arxiv.org/pdf/1708.04203v2 (Bose, Geft, Halperin and Shamai, "Optimal algorithms for separating a polyhedron from its single-part mold", 2017, revised 2021) | read in full: no | read the abstract, introduction, statement of contributions, the section heading and statement of the lower bound (Theorem 10), and the conclusion with further work; skipped the proofs of the algorithms | new leaves: 3
- S2 | https://arxiv.org/pdf/2609.02413 (Qu, Shen, Xu, Sun, Dai, Guo, Wang, Yam and Fang, "WildFab: multi-axis 3D printing from models in the wild", ACM Transactions on Graphics, December 2026) | read in full: no | read the abstract, introduction, section 5.5.3 and 5.5.4 (comparison, limitations, collision checking cost) and the conclusion; skipped the method sections and appendices | new leaves: 3
- S3 | https://arxiv.org/pdf/2607.22741 (Wade, Beck and MacCurdy, "Design-intent compilation for heterogeneous fabrication", July 2026) | read in full: no | read the abstract, the introduction, the benchmark discussion (section around Table 2 and Figure 12) and the conclusion; skipped the architecture and the related work table | new leaves: 1
- S4 | https://arxiv.org/pdf/2409.02115 (Harabin, Mirzendehdel and Behandish, "Deep neural implicit representation of accessibility for multi-axis manufacturing", 2024) | read in full: no | read the abstract, the introduction and related work opening, and located the conclusion and limitation paragraph; skipped methods and experiments | new leaves: 2
- S5 | https://arxiv.org/abs/2610.26309 (Kim, Kwon and Kang, "CAST: cast-admissible generative design and shape optimization with paired depth images", October 2026) | read in full: yes (abstract page only) | shape generation that excludes undercuts by construction | new leaves: 1
- S6 | https://arxiv.org/abs/2606.29766, https://arxiv.org/abs/2303.03616, https://arxiv.org/abs/2607.11923 and https://arxiv.org/abs/1708.06577 | read in full: yes (abstract pages only) | collision-aware multi-axis trajectory optimisation (2026); coverage path planning for depowdering (2023); counting assembly sequences of a jigsaw puzzle (2026); support-free hollowing by Voronoi diagram of ellipses (2017) | new leaves: 2
- S7 | search summaries only (NIST pages on support-volume minimisation by Majhi, Janardan and coauthors; the Height Field Decomposition paper, Karasik et al. support-free partitioning; none opened) | read in full: no (search summary) | convex-polyhedron decomposition with O(n log n) algorithms; height-field blocks for three-axis machining | new leaves: 2

What a page contradicted or added: I assumed the known castability results were all about two-part moulds. S1 gives a different and tighter picture for the single-part case: castability is decidable in linear time and there are never more than six valid top facets, which is a structural fact I did not know. Also I assumed the neural-field pipelines (S2, S4) came with some bound on geometric error; both state only that errors are measured (S4) or that small features remain a problem and zero loss is not guaranteed (S2).

## Result leaves
### R: Single-part mould castability in linear time. For a polyhedron with n facets and a box-shaped mould whose cavity has the polyhedron's shape with one facet at the top, whether the part can be removed by a straight translation without breaking the mould is decidable in O(n) time over all choices of top facet, with a valid orientation and removal direction returned when one exists; all valid removal directions for every valid top facet can be computed in the optimal time Theta(n log n), and O(n) for convex polyhedra; a polyhedron has at most six valid top facets.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Bose, Geft, Halperin and Shamai 2017 (conference version) and 2021 (journal version, with the lower bound) (S1). Improves the earlier O(n squared) and O(n squared log n) bounds by a linear factor; the lower bound is in the algebraic computation tree model by reduction from sorting. This is the single-part case; the held castability leaf is for two-part moulds. Missing: removal by general motion (see next leaf) and multi-part moulds.
- type: optimal decision algorithm with tight lower bound
- used: candidate for implementation in mould-design software; the authors say it is a good candidate for implementation, not that it is used
- mark: in source
- source: S1

### R: Mould removal by arbitrary motion and many-part moulds. Open: an algorithm faster than near-quartic time for deciding whether a planar polygon can be removed from its planar cast by an arbitrary continuous motion (not a single translation), and efficient algorithms for moulds of two or more parts.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: Stated as the two directions for further work in S1: generic motion planning among obstacles gives near-quartic time, so the target is to exploit the special structure (the mould is the complement of the object). Missing: any bound below near-quartic for the polygon case, and for multi-part moulds the optimal number of parts.
- type: algorithmic gap
- used: not used
- mark: in source
- source: S1

### R: Undercut-free by construction. A three-dimensional shape represented as the region between two height functions (a top depth image and a bottom depth image over a plane perpendicular to the chosen mould-opening direction) has at most one solid interval along each line in that direction, so it contains no undercut in that direction and is release-able from a two-part mould opening that way; generative models and shape optimisers acting on the two images can only produce such shapes.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: S5 (Kim, Kwon and Kang 2026, abstract page only): a construction that makes a manufacturing constraint hold by design. It trades expressiveness: the abstract reports that reconstruction of existing brackets shows a mass-stiffness trade-off when occluded regions must be filled (so designs needing side-pulls are lost). Missing: a characterisation of exactly which shapes release from a planar-parting two-part mould (compare the held castability test, which is a decision procedure, not a representation).
- type: correct-by-construction representation
- used: research on bracket design
- mark: in source
- source: S5

### R: Configuration-space accessibility as a correlation. The collision measure between a tool and a part for all relative translations at a fixed relative rotation is the cross-correlation of their indicator functions, computable by fast Fourier transform on an n by n by n grid in time O(n cubed log n) per orientation (O(m n cubed log n) for m orientations) and O(m n cubed) space.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Stated as the baseline in S4 (Harabin, Mirzendehdel and Behandish 2024), following Lozano-Perez's configuration space obstacle for polyhedra. A neural network replaces the stored arrays with evaluation O(n cubed), and is continuous and differentiable for design optimisation. Missing: see the next leaf.
- type: exact computation by convolution, with cost bound
- used: accessibility fields in design optimisation research
- mark: in source
- source: S4

### R: Certified accessibility from a learned field. Open: a bound on the error of a neural implicit representation of the accessibility (collision measure) field, over the six-dimensional space of tool poses, tight enough to certify "this tool pose never collides" for multi-axis machining or printing.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: S4 reports mean-squared and maximum pointwise errors on test data and says the error out of sample is larger than in sample; it gives no guarantee. Missing: a theorem (for example a Lipschitz bound plus a sampling certificate) or a hybrid scheme where the network filters and an exact check confirms, as in the coarse-to-fine collision checking of S2 (the neural filter rejects 99.5 percent of waypoints and an exact winding-number test refines the rest, with a 73 times speedup).
- type: error bound for a learned geometric query
- used: not used
- mark: in source
- source: S4

### R: A representation of geometry for non-watertight, non-manifold input with certified surface location. Open: a representation (for input that mixes shells and solids, open surfaces and near-coincident layers) that gives, with proved bounds, the surface location, the distance to the surface and the solid-void indicator, so that toolpaths can be generated without model repair and without loss of the original geometry.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: S2 combines a neural unsigned distance field with a regularised generalised winding number field and reports that models with extremely sharp or small features remain challenging because the neural field smooths locally and "cannot guarantee zero geometric loss relative to the original input". Missing: a bound on the distance between the recovered and the true surface, and a proof that the solid-void indicator is correct away from thin features.
- type: certified geometric representation
- used: WildFab research pipeline
- mark: in source
- source: S2

### R: Generalised winding number. For a closed oriented triangle mesh the generalised winding number (the sum of solid angles of the triangles seen from a point, divided by four pi) equals the integer winding number (one inside, zero outside); for open or non-manifold meshes it is a smooth harmonic function of the point away from the mesh, varying continuously across holes, and a threshold at one half gives a robust inside-outside guess.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Jacobson, Kavan and Sorkine-Hornung 2013 (from memory); S2 uses a regularised version of it as the solid-void indicator. Missing: an error bound for the threshold guess as a function of the size of the hole and the mesh quality, and its use as a certificate of correct slicing.
- type: robust inside-outside function with a closed-case exactness theorem
- used: geometry processing; WildFab (S2) and slicing software
- mark: own
- source: S2

### R: Collision-free trajectories for a growing part. Open: for a redundant robot (more joints than the six needed for the pose) depositing material along a prescribed spatial toolpath, a procedure that decides whether a joint trajectory exists that hits every deposition position exactly and avoids collision with the part as it has grown so far, and outputs one, with a stated completeness guarantee.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: S6 (Shen et al. 2026, abstract only) and S2 give heuristic frameworks: constrained gradient projection on the self-motion manifold with a differentiable collision model, which handles waypoints as hard equality constraints but converges locally. Neither gives completeness or an infeasibility certificate. Missing: complexity of the decision problem (the static version is the motion planning problem of the parent topic; the growing geometry adds time-varying obstacles) and a certificate of infeasibility so the toolpath can be redesigned.
- type: decision problem with time-varying obstacles
- used: research multi-axis printing cells
- mark: own
- source: S2

### R: Heterogeneous fabrication design-intent compilation has no bound between the intended and the realised property. Open: a compiler from typed spatial property fields (hardness, colour, stiffness) to printer instructions with a proved bound between the realised property field and the specified one, for a stated printer model.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: S3 shows one hardness field realised on two printers (inkjet material fractions and foamed filament) and one colour field realised on two processes, with measured colour error and texture residuals, and states plainly that portability does not erase process-specific behaviour. The mappings from intent to realisation attributes are calibrated, empirical or user-defined. Missing: a worst-case error theorem under a model of the process (for example Lipschitz in the dither pattern) and a statement of which intents are unreachable on a given process.
- type: error bound for a compilation
- used: open-source package
- mark: in source
- source: S3

### R: Constant-spacing toolpaths exist only along geodesic parallels. A family of curves on a surface that follows a prescribed unit direction field and keeps constant spacing between neighbours exists only if the curves orthogonal to the field are geodesics (so the field is the gradient of a distance function locally); for a general direction field (for example stress directions for fibre-aligned printing or fibre placement) no constant-spacing family exists, and any family has gaps or overlaps of unavoidable size controlled by the geodesic curvature of the orthogonal curves.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Classical differential geometry (Gauss's lemma on geodesic parallel curves); applied here by my own derivation, not found in the sources. The consequence for printing: stress-aligned toolpaths (S2 mentions printing along stress directions improves strength) must trade spacing against alignment. Missing: a quantitative bound on the best achievable gap-overlap measure for a given field and tow width, and an algorithm achieving it, which would give a proved defect bound in the sense needed for composite layups.
- type: obstruction from geometry to uniform coverage
- used: not used as a stated theorem in fabrication software
- mark: own
- source: prior

### R: Existence of support-free curved layers. Open: for an arbitrary solid and a maximum overhang angle, whether there is a decomposition into curved layers (level sets of a scalar field on the solid) such that each layer can be deposited on the previous ones without support (overhang within the limit) and is reachable by the nozzle without collision, and an algorithm that finds one or reports that none exists.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: Not stated in my sources; the multi-axis literature (S2 introduction, and titles seen in the arXiv listing: geodesic distance field-based curved layer decomposition, neural slicer, implicit neural fields for collision-free multi-axis printing) produces curved layers by optimisation with no existence or completeness theorem. Missing: a necessary and sufficient condition for a solid and overhang limit, even in two dimensions.
- type: existence question for a decomposition
- used: research slicers
- mark: own
- source: S2

### R: Support-volume minimisation for convex polyhedra. For a convex polyhedron with n vertices, the build direction that minimises the volume of the supports needed (and related criteria such as support contact area) can be computed in O(n log n) time with a provably correct algorithm.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Reported in the NIST summaries of work by Majhi, Janardan and coauthors around 1999 to 2002 (search summary only, S7; I do not know the precise statement). Missing: non-convex parts (where the problem is believed harder), and many-direction decomposition with provable bounds.
- type: optimal algorithm for a restricted class
- used: build orientation tools
- mark: in source
- source: S7

### R: Height-field decomposition for three-axis machining. A shape can be decomposed into blocks each machinable in a single three-axis pass (a height field in some direction), variants of the optimisation of the number of blocks are NP-hard, and restricting the directions to the global coordinate axes guarantees a valid decomposition.
- topic: COMP.graphics.computational-fabrication
- status: partial
- detail: Panozzo and coauthors 2018, as reported in a search summary (S7; the paper itself was not opened). Missing: the best approximation factor for the number of blocks and a lower bound on the number needed for a given shape class.
- type: decomposition with hardness
- used: CNC workflows in research
- mark: in source
- source: S7

### R: Counting assembly orders. For a puzzle whose pieces form a graph, the number of assembly sequences is the number of vertex orderings of the graph, which can be counted using recent results from graph theory; for connectivity-preserving orders, orders starting from several seeds, and orders that open new disconnected sections, the counts show that even for modest sizes the connectivity-preserving sequences are far outnumbered by those with disconnected intermediate stages.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Agrawal, Erturk and Louis, July 2026 (S6, abstract page only). A counting result relevant to how large the space of assembly sequences is for robotic assembly and construction. Missing: a connection to cost or stability of intermediate stages, which decides which sequences are usable.
- type: enumeration of assembly sequences
- used: not used
- mark: in source
- source: S6

### R: Disassembly by axis-aligned translations. For an assembly of rigid parts, the directional blocking graphs (one for each axis direction, with an arc when one part blocks another's motion along that direction) decide whether the assembly can be taken apart by translations along coordinate axes: it can exactly when there is an order that removes parts with no blocking cycle among those remaining, so a sequence is found by repeated removal of a source or a cycle-free subset; general motions require non-directional blocking graphs.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Wilson and Latombe 1994 and Guibas, Halperin, Hirukawa, Latombe and Wilson 1995 (from memory; the exact statement of completeness not checked). The held leaf (RP on assembly partitioning) shows the general problem is NP-complete; this is the tractable family. Missing: a bound on the number of parts that must move together in the worst case for general polyhedra with infinite translations.
- type: graph criterion for assembly feasibility
- used: assembly planning research
- mark: own
- source: prior

### R: Coverage paths on surfaces by constrained centroidal Voronoi clusters. A mesh surface can be segmented into a given number of equal-area clusters by constrained centroidal Voronoi tessellation with a bound on the variation of triangle normals, and a short tour of the cluster centres under geodesic distance gives a nearly complete low-overlap coverage path used for powder removal by a robot.
- topic: COMP.graphics.computational-fabrication
- status: partial
- detail: Do and Pham 2023 (S6, abstract page only): an engineering method with benchmarks, no completeness or optimality bound. It uses the Lloyd-type descent of the held note on coverage control, which converges only to a critical point. Missing: a bound on uncovered area and path length against the optimum (coverage path planning is NP-hard in general).
- type: heuristic with no guarantee
- used: robotic depowdering experiments
- mark: in source
- source: S6

## Link hints
- Single-part mould castability with V-147: casting and die moulds; a tight algorithm for a necessary condition (release) of a good mould.
- Undercut-free by construction with V-144: topology-optimised shapes guaranteed printable or castable; the construction makes release hold by design.
- Certified accessibility (open) with V-146: five-axis toolpaths with proved collision freedom; the learned field needs a bound.
- Collision-free trajectory for a growing part (open) with V-146: toolpaths with proved surface error and collision freedom.
- Geometric representation with certified surface (open) with V-014: engineering simulation directly on the design model with no mesh; the same missing certified inside-outside representation.
- Geometric representation with certified surface with V-016: design models that do not break between tools; certified surface location for non-manifold input.
- Constant-spacing obstruction with V-023: composite layups with a proved bound under gaps and overlaps; the unavoidable gap size is what a defect bound must start from.
- Design-intent compilation error bound (open) with V-227: printed structures whose measured stiffness matches prediction.
- Design-intent compilation with V-228: one design file giving the same part on any printer of the class.
- Support-free curved layers (open) with V-144: shapes guaranteed support-free.
- Counting assembly orders and directional blocking graphs with V-122: modular assembly lines and reconfiguration without re-engineering.
- Disassembly by translations with V-357: a strand folding into any shape needs a collision-free order of motions.

## Impressions
The geometry here is rich in exact algorithms for single yes-or-no questions (mould release, assembly order) and thin in guarantees for the continuous pipelines now used (neural fields, gradient-based trajectory optimisation, calibrated compilation). The transferable results are the constructions that make a manufacturing property hold by design (depth-image pairs, directional blocking graphs) and the tight-complexity theorems. The most promising targets are the open leaves that ask for a certificate on top of a learned or heuristic component: a certified accessibility field, a certified surface representation, a completeness statement for collision-free growing-part trajectories, and an error bound on compiled material properties. All four have the form: a working pipeline plus a missing bound.

## Not covered
Slicing and path theory for fused deposition (the held leaf covers the printing path), residual stress and warping prediction, lattice and metamaterial design for printing (held in other notes), bioprinting, knitting and weaving machines (I did not obtain any theorem from the pages I opened), laser cutting and nesting, and tolerance analysis. The sources S6 and S7 are abstract pages or search summaries only; the claims drawn from them beyond what they state are marked from memory.
