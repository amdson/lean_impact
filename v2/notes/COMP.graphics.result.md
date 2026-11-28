# COMP.graphics: Computer graphics (result pass)

## Before reading
Computer graphics produces three kinds of mathematical result. First, estimators and algorithms for integrals and differential equations on geometry: Monte Carlo light transport, unbiased gradients through occlusion boundaries, random-walk solvers for partial differential equations on shapes. Second, guarantees for geometry data: when a surface is rebuilt correctly from samples, when a mesh map is one-to-one, when a mesh can be refined without bad elements, whether a hexahedral (brick-like) mesh exists for a given boundary. Third, constructions that turn a computed design into a physical object: folding a sheet into a target solid, cutting a shape into hinged pieces, laying out printing paths, deciding if a shape stands by itself. In animation the main results are guarantees for time stepping with contact (no interpenetration, existence of a solution). In image, video and audio the results are old sampling, coding and recovery theorems, plus a few open questions about phase and perception. Human-computer interaction supplies a few results about collaborative editing and layout. Most graphics theory is stated for ideal models (exact arithmetic, perfect geometry), so the open problems are usually about making a guarantee survive floating-point numbers and messy input. Links to capabilities are strongest for fabrication, mesh generation and differentiable simulation.

## Sources
- S1 | https://arxiv.org/html/2504.01402v1 | read in full: no (abstract, introduction and conclusion read; body skimmed) | survey of physics-based differentiable rendering (Zeng, Cai, Zhao 2025); it has no open-problems section, only a closing list of directions | new leaves: 1
- S2 | https://arxiv.org/html/2511.02064v4 | read in full: no (abstract, conclusion and future work read) | hexahedral mesh generation with guaranteed positive Jacobian (MCHex, Tong and Zhang, v4 Jan 2026); AlgoHex report known only from a search summary | new leaves: 1
- S3 | https://www.csd.cs.cmu.edu/sites/default/files/phd-thesis/CMU-CS-21-132.pdf | read in full: no | Sharp thesis on intrinsic triangulations and robust mesh processing, search summary only | new leaves: 1
- S4 | https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume08/issue10/18431/DagRep.8.10.104/DagRep.8.10.104.pdf | read in full: no | Dagstuhl report on computational aspects of fabrication; fetch blocked, only the title and aim were seen | new leaves: 0
- S5 | https://ar5iv.arxiv.org/html/0712.2094 | read in full: no (abstract and introduction read) | "Hinged dissections exist" (Abbott et al. 2008) | new leaves: 1
- S6 | https://arxiv.org/pdf/2503.00308 | read in full: no | verified rendering and Lean semantics of a 2D graphics library, seen through a search summary | new leaves: 1
- Network note: the first pass could not reach arxiv.org (blocked), so this note was first written from search summaries and memory. After the coordinator opened a host list, S1, S2 and S5 were fetched by curl and their key passages read (not full proofs), and the matching leaves were revised. WebFetch still failed on arxiv.org, so curl was used. Leaves marked "own" come from memory and were not re-checked. The Dagstuhl report (S4) and the Sharp thesis (S3) were not re-read.

## Result leaves
### R: The rendering equation (outgoing light equals emitted light plus reflected incoming light) has a unique solution, given by a convergent series over paths of increasing length, whenever the surfaces never reflect all the light they receive; truncating the series gives a computable error bound.
- topic: COMP.graphics.rendering-and-light-transport
- status: proven
- detail: Kajiya 1986 stated the equation; existence and uniqueness follow from the operator having norm below one (Neumann series), as in the integral-equation literature.
- type: fixed-point theorem for an integral operator
- used: the basis of all physically based renderers
- mark: own
- source: prior

### R: Multiple importance sampling: for combining several sampling strategies in one Monte Carlo estimate, the balance-heuristic weights give variance at most that of any other weighting plus a small additive term that shrinks as the sample count grows.
- topic: COMP.graphics.rendering-and-light-transport
- status: proven
- detail: Veach and Guibas 1995. The bound is within a fixed factor of the best weighting that could be chosen with knowledge of the integrand; the optimal weights themselves are not computable in advance.
- type: variance bound for combined estimators
- used: every production path tracer; not much used outside graphics for general integration
- mark: own
- source: prior

### R: Unbiased gradients of a rendered image with respect to scene parameters (shape, position) exist even though visibility makes the integrand jump: boundary terms can be sampled along silhouette edges, or removed by a change of variables that warps the integration domain (reparameterisation), and both give unbiased estimates.
- topic: COMP.graphics.rendering-and-light-transport
- status: partial
- detail: Li, Aittala, Durand, Lehtinen 2018 (edge sampling); Bangaru, Li, Durand 2020 (warped-area sampling); Zhang, Miller, Yan, Gkioulekas, Zhao 2020 (path-space differentiable rendering); Xu, Bangaru, Li, Zhao 2023 (warped-area reparameterisation of the differential path integral, with implicit surfaces handled by later work). The 2025 survey says theory now splits into two routes (sample the discontinuities, or avoid them by a change of variables) and lists as directions: more general scenes, better variance reduction, faster systems. Not proved: low variance bounds in volumes, with many silhouettes, or for second derivatives.
- type: unbiased estimator through discontinuities
- used: inverse rendering research; not used in design tools for optics or lighting at scale
- mark: in source
- source: S1

### R: Efficient estimators for light paths with specular reflection between a point and a light (caustics through glass or water) with proved bounded variance and no tuning: the problem is open in general.
- topic: COMP.graphics.rendering-and-light-transport
- status: open
- detail: Known methods (photon mapping, manifold exploration, specular manifold sampling) are consistent or unbiased but have no general variance bound; their cost depends on the scene geometry. A precise statement would need a class of scenes and a variance bound over it.
- type: variance-bounded estimator
- used: practical heuristics only
- mark: own
- source: prior

### R: Walk on spheres: the solution of the Poisson and Laplace equations at a point inside a domain with Dirichlet data can be estimated without a mesh by random walks that jump to a random point on the largest sphere that fits in the domain; the estimate is unbiased and the expected number of steps is logarithmic in the stopping distance to the boundary.
- topic: COMP.graphics.rendering-and-light-transport
- status: partial
- detail: Muller 1956 for the method; Sawhney and Crane 2020 brought it to geometry processing; extensions to Neumann and Robin boundaries and variable coefficients have bias or variance results only for restricted cases.
- type: mesh-free unbiased PDE solver
- used: graphics research; barely used in engineering simulation
- mark: own
- source: prior

### R: Plenoptic sampling: the number of images needed to reconstruct a scene's light field without aliasing is set by the range of depths in the scene and the camera spacing, and a depth-dependent filter lowers it.
- topic: COMP.graphics.rendering-and-light-transport
- status: proven
- detail: Chai, Tong, Chan, Shum 2000, under a Lambertian (matte) scene model.
- type: sampling bound for a signal on a four-dimensional space
- used: light-field cameras and view synthesis
- mark: own
- source: prior

### R: Incremental potential contact: for elastic bodies stepped implicitly in time, a smooth barrier energy on gaps between surfaces plus a line search that uses certified continuous collision detection yields a time step that is guaranteed free of interpenetration and whose Newton iteration converges to a local minimum of the step energy.
- topic: COMP.graphics.physics-based-animation
- status: partial
- detail: Li, Ferguson, Schneider, Langlois, Zorin, Panozzo, Jiang, Kaufman 2020. Guarantee holds under exact or conservative collision detection; making it hold in floating point needs rational or error-bounded detection (Wang, Ferguson, Panozzo, Zorin and others 2021). Missing: a proved rate as the barrier width goes to zero, and a proof for friction.
- type: guarantee of a safety property under time stepping
- used: simulation research code and some animation tools; not in engineering contact codes
- mark: own
- source: prior

### R: Rigid bodies with Coulomb friction have no solution of the exact contact equations in some configurations (Painleve paradox), but a convex relaxation of the friction cone always has a solution at every time step, and as the step shrinks the relaxation error tends to zero for the relaxed model.
- topic: COMP.graphics.physics-based-animation
- status: partial
- detail: Anitescu and Potra 1997 (existence for the relaxed step); Stewart 1998 (convergence of time stepping for measure differential inclusions under restrictions). Missing: convergence to an exact-friction solution in general.
- type: existence for a time-stepping scheme
- used: rigid-body engines in games and robotics
- mark: own
- source: prior

### R: Structure-preserving fluid simulation: a discretisation built from discrete exterior calculus (differential forms on a mesh) conserves circulation exactly at every step, so the discrete version of Kelvin's circulation theorem holds, and variational integrators conserve a discrete momentum map.
- topic: COMP.graphics.physics-based-animation
- status: proven
- detail: Elcott, Tong, Kanso, Schroder, Desbrun 2007; Pavlov et al. 2011. Energy is not preserved exactly; long-time bounds are not proved.
- type: exact conservation law in a discretisation
- used: graphics fluid solvers; rare in engineering codes
- mark: own
- source: prior

### R: Intrinsic Delaunay triangulation: any triangulated surface can be changed by edge flips alone (the vertices stay, the edge lengths are those measured along the surface) into a triangulation whose Laplacian has no negative weights; the flipping stops, and the resulting operator satisfies a discrete maximum principle.
- topic: COMP.graphics.physics-based-animation
- status: proven
- detail: Bobenko and Springborn 2007; Fisher et al. 2006; Sharp, Soliman, Crane 2019 gave a fast robust implementation and Gillespie et al. 2021 integer coordinates. The number of flips needed has no tight general bound.
- type: guarantee on discretisation quality
- used: robust geometry-processing libraries; little in finite element codes
- mark: in source
- source: S3

### R: A planar or surface point sample of density set by the distance to the medial axis (an epsilon-sample relative to local feature size) lets a Delaunay-based algorithm (crust, cocone) return a surface with the same topology and within a stated distance of the original.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Amenta and Bern 1998; Amenta, Choi, Dey, Leekha 2000. Missing: guarantees with noise, outliers and missing regions of the sort real scanners give.
- type: sampling condition implies correct reconstruction
- used: reconstruction software; the condition itself is not checked in practice
- mark: own
- source: prior

### R: Guaranteed one-to-one mapping of a volume: a map from a tetrahedral mesh to a convex region with every tetrahedron positively oriented and the boundary mapped one-to-one is a bijection; but no analogue of Tutte's planar construction (a linear solve that always yields a one-to-one map) is known in three dimensions.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: The planar Tutte-Floater theorem (a convex-combination embedding is one-to-one) fails in 3D (known counterexamples). Needed: a construction that returns a valid map for any ball-shaped tetrahedral mesh.
- type: local rule that guarantees a global property (planar case proven, 3D open)
- used: planar case widely; 3D by trial and optimisation
- mark: own
- source: prior

### R: All-hexahedral meshing: a solid whose boundary is an all-quadrilateral surface mesh (with the needed even-face condition) has a hexahedral mesh matching that boundary, but no algorithm is known that produces one with bounded element distortion for every solid, and no proof that the frame-field-guided methods always succeed.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: Existence by Thurston and Mitchell 1993 (see existing leaf RP-172). MCHex (Tong and Zhang 2025-26): cut each grid cell with marching cubes; the cut cells form 3-regular graphs which, after midpoint subdivision, give all-hexahedral elements with positive Jacobian proved for every element, in time linear in the product of surface-mesh size and grid size, for arbitrary geometries. This settles positive Jacobian for a grid-based method but not element count, element quality beyond Jacobian sign, or alignment to features; the authors list reducing the vertex count with 2-refinement templates as future work. A parallel extraction algorithm and a theory of local meshability of frame fields come from the AlgoHex project report (self-reported, not read).
- type: construction with quality guarantee
- used: grid-based pipelines in industry; no general method
- mark: in source
- source: S2

### R: Delaunay and convex-hull predicates in exact arithmetic: the sign of the orientation and in-circle determinants can be computed exactly using adaptive precision that is as cheap as floating point when the points are not nearly degenerate.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Shewchuk 1997. Every geometry algorithm that is correct only under exact predicates is made correct by this; constructive geometry on curved solids (intersection of surfaces, offsets) has no equivalent kernel.
- type: robust primitive
- used: mesh generators and geometry libraries; not in most solid-modelling kernels of CAD systems
- mark: own
- source: prior

### R: Hinged dissection: any two polygons of equal area have a common hinged dissection (pieces joined by hinges at corners that can swing from one shape into the other without detaching).
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Abbott, Abel, Charlton, Demaine, Demaine, Kominers 2008 (abstract read). Constructive; for a constant number of polygons the number of pieces and running time are pseudopolynomial, which they note is best possible even without hinges. The paper also proves an edge-hinged version for solid polyhedra that have a common unhinged dissection (equal volume and equal Dehn invariant, by Dehn 1900 and Sydler 1965). Open as stated there: small piece counts and motions that can actually be built.
- type: construction of a reconfigurable object
- used: puzzles and art; not in fabrication systems
- mark: in source
- source: S5

### R: Origamizer: a sheet can be folded to cover any given polyhedral surface, with the crease pattern computed by an algorithm and the foldability proved for the algorithm's output; the number of creases is large and the pattern is not rigidly foldable.
- topic: COMP.graphics.computational-fabrication
- status: partial
- detail: Demaine and Tachi 2017 (the guarantee is as I remember it; I did not check the exact statement). Missing: patterns that fold from flat in one motion with bounded crease count.
- type: universal construction
- used: Tachi's software; folded packaging and structures only as prototypes
- mark: own
- source: prior

### R: Thick-panel folding. Open: a general construction giving, for any rigidly foldable flat crease pattern, a thick-panel version that folds along the same one-parameter motion with no collision, together with a proof of no branching; known only for offset-crease and volume-trim methods in restricted families.
- topic: COMP.graphics.computational-fabrication
- status: open
- detail: Ku and Demaine 2016 (offset crease), Tachi and others on volume trimming; a January 2026 preprint gives an automated way to compute folding constraints but no theorem (search summary).
- type: certified motion without collision
- used: deployable panels, prototypes
- mark: in source
- source: prior

### R: Printing path with the fewest non-printing moves. Covering all edges of a planar or spatial lattice by one continuous path with the fewest repeated or travel segments is the Chinese postman problem when the edges are connected, solvable in polynomial time; when edges are in separate components with travel between them it is the rural postman problem, which is NP-hard but has a 3/2-approximation.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Edmonds and Johnson 1973 (Chinese postman); Frederickson 1979 (rural postman approximation). Not stated in terms of printer constraints such as no crossing of cooled material or minimum turning radius.
- type: optimal tour on a graph
- used: slicer software uses heuristics and rarely the exact results
- mark: own
- source: prior

### R: Self-supporting shapes by thrust network analysis. If a force network can be found that is in equilibrium with the weight, carries only compression, and lies inside the material, then the shell or masonry structure stands; finding such a network is a convex problem for a fixed plan.
- topic: COMP.graphics.computational-fabrication
- status: proven
- detail: Heyman's safe theorem (1966) and the lower-bound theorem of limit analysis, brought to design by Block and Ochsendorf 2007 and Vouga et al. 2012. Assumes zero tensile strength and no sliding; the ability to search over height fields as well is partly heuristic.
- type: certificate: a feasible equilibrium inside the material implies safety
- used: masonry and shell design, a few built vaults
- mark: own
- source: prior

### R: Rate-distortion-perception tradeoff: for a given source there is a convex region of achievable triples (bits, distortion, perceptual divergence from the original); demanding output that is indistinguishable from real images costs up to a factor of two in distortion at any rate.
- topic: COMP.graphics.image-and-video-processing
- status: proven
- detail: Blau and Michaeli 2019 (the tradeoff curve for the mean squared error case); later results with shared randomness. The curve for real images is unknown because the source distribution is unknown.
- type: converse and achievability bound
- used: guides learned image codecs
- mark: own
- source: prior

### R: Curvelet and shearlet frames give the best possible approximation rate (error of order N to the minus two, up to logarithms, for N coefficients) for images made of smooth regions separated by smooth edges, which wavelets cannot reach.
- topic: COMP.graphics.image-and-video-processing
- status: proven
- detail: Candes and Donoho 2004; Kutyniok and Labate for shearlets. Holds for the cartoon image class only; real images are not in the class.
- type: optimal approximation rate
- used: seismic and medical imaging; not in standard codecs
- mark: own
- source: prior

### R: Total-variation denoising (minimising the sum of a fit term and the length of image edges) has a unique solution, preserves edges up to a bounded loss of contrast, and can be computed by first-order methods with error falling like one over the square of the iteration number.
- topic: COMP.graphics.image-and-video-processing
- status: proven
- detail: Rudin, Osher, Fatemi 1992; Chambolle 2004; Chambolle and Pock 2011 for the rate.
- type: convex variational method with convergence rate
- used: imaging pipelines in medicine and astronomy
- mark: own
- source: prior

### R: Phase retrieval from the magnitude of a short-time Fourier transform (sound or image patches): the signal is determined up to a global sign only under conditions on the window and sampling; for sampling on a lattice of frequency and time shifts, uniqueness fails for every lattice, so reconstruction needs non-lattice sampling or extra information.
- topic: COMP.graphics.audio-and-speech-processing
- status: partial
- detail: Grohs, Liehr and co-authors 2020-2023 (lattice non-uniqueness, uniqueness for some non-lattice sampling). Alternating-projection methods (Griffin and Lim) carry no convergence guarantee to the true signal.
- type: injectivity and stability of a nonlinear map
- used: speech synthesis from spectrograms, with heuristics
- mark: own
- source: prior

### R: Sound field control in a region: the number of independent sound patterns that can be reproduced or cancelled inside a disk of radius r at wavenumber k is about 2kr plus one (the dimension of the band-limited wave space), and loudspeaker spacing sets a cut-off frequency above which reproduction fails, roughly sound speed divided by twice the spacing.
- topic: COMP.graphics.audio-and-speech-processing
- status: proven
- detail: Ward and Abhayapala 2001; Kennedy, Abhayapala, Ward on degrees of freedom; Spors et al. on spatial aliasing in wave field synthesis. The cancellation of noise over a large zone with a small number of speakers is limited by this count.
- type: dimension bound for a wave field
- used: spatial audio and active noise control design
- mark: own
- source: prior

### R: Verified rendering. A library for 2D vector graphics has a formal meaning for its drawing commands written in Lean, and optimised command sequences are checked to give the same picture; rendering of 3D Gaussian splats can be bounded over a set of camera positions and orientations.
- topic: COMP.graphics.rendering-and-light-transport
- status: partial
- detail: Search summary only; the Lean-checked part covers the 2D library; the bound for 3D splats is a numerical bound, not a machine-checked proof. Missing: a verified model of floating-point rounding for the rasteriser.
- type: machine-checked equivalence of an optimiser
- used: research prototypes
- mark: in source
- source: S6

### R: Conflict-free replicated data types: for several data structures (counters, sets, sequences, text) with merge rules that are commutative, associative and idempotent, all copies that have received the same set of updates are identical regardless of arrival order, with no central server.
- topic: COMP.graphics.human-computer-interaction
- status: proven
- detail: Shapiro, Preguica, Baquero, Zawirski 2011; machine-checked proofs exist for several types. Open: merge rules for rich structured documents (trees with move, tables) that also keep the user's intent.
- type: convergence guarantee for distributed edits
- used: collaborative editors and some databases
- mark: own
- source: prior

### R: Keyboard or interface layout as a quadratic assignment problem: placing items on positions to minimise total expected movement time, weighted by pair frequencies, is NP-hard to solve exactly and to approximate well, and exact solutions are known only for small instances through branch-and-bound.
- topic: COMP.graphics.human-computer-interaction
- status: proven
- detail: Sahni and Gonzalez 1976 for hardness of quadratic assignment; Gilmore-Lawler bounds. The movement-time model itself (Fitts' law) is empirical, not a theorem.
- type: hardness result and bounds
- used: layout design by heuristic search
- mark: own
- source: prior

## Link hints
- Unbiased differentiable rendering with V-236: this is the estimator class that V-236 needs, with the missing part being low variance.
- Unbiased differentiable rendering with V-250: second derivatives through a simulator are the same missing item.
- Incremental potential contact with V-250: gradients through contact simulation need the smooth barrier structure.
- Hexahedral meshing leaf with V-229: states the open problem directly.
- Walk on spheres with V-014: a mesh-free solver for simulation on a design model.
- Robust predicates with V-016: exact predicates are the missing kernel for moving models between tools without tolerances.
- Origamizer and thick-panel folding with V-019: no-jam fold-out structures; thick folding is the open part.
- Origamizer with V-233: flat pieces that fold to a specified target shape.
- Thrust network analysis with V-276: shapes that engineers can approve (a checkable equilibrium) and builders can make.
- Thrust network analysis with V-272: printed concrete shells that need only compression.
- Chinese postman and rural postman with V-031: short printing paths for lattices.
- Intrinsic Delaunay triangulation with V-229 and V-014: quality guarantees for the mesh that simulation runs on.
- Sound field control dimension bound with V-338: both are limits on how many independent wave patterns a finite aperture can control (weak fit).
- Rate-distortion-perception with V-219: bound on loss from compressing a model is stated for sources; the model-compression analogue is not proved.
- Conflict-free replicated data types with V-256: notebooks and workflows that rerun the same way need merge and replay rules.

## Impressions
The most transferable leaves are the certificate types. Thrust network analysis (a feasible compression-only force network inside the material implies safety) is a graphics-born rule that also works for civil shells and 3D-printed concrete. Tutte's theorem is a local rule that guarantees a global property in two dimensions, with an open three-dimensional version that matters for meshing. The estimator-through-discontinuity results (differentiable rendering) transfer to any simulator with sharp boundaries. Fabrication results from graphics (origami, hinged dissection) are universality statements with enormous constructions, so the missing idea is a compact construction. Many leaves here are old theorems whose guarantee breaks in floating point; a machine-checked, floating-point-aware version is itself a possible target.

## Not covered
Only three pages were partly read (the differentiable rendering survey, the MCHex paper, the hinged dissection paper), so most leaves rest on memory. Not covered: texture synthesis, procedural modelling, neural radiance fields, hair and cloth models, subdivision surface convergence, speech coding standards, perceptual metrics, and compression theory beyond the two leaves above (the MATH information-theory note covers the rest). I did not check whether the Dagstuhl report lists theory problems. The origamizer statement needs checking against the paper. Five of the eight searches for this subfield were spent on rendering, fabrication, hexahedral meshing, intrinsic triangulation and verified graphics, so animation, audio and interaction rest almost entirely on memory.
