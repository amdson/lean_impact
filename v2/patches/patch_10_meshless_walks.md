# Patch 10 (seeded wide patch): walk on spheres, the solver that needs no mesh, against printed parts, lattices and messy models

Written 28 November 2026 by patch worker B.

**Seed:** walk on spheres (RP-427). The value at one point of the solution of the Laplace or Poisson equation can be estimated without any mesh, by random walks that jump to a random point on the largest sphere that fits inside the shape. The estimate is unbiased, the cost per walk grows only with the logarithm of the stopping tolerance, and all the method asks of the geometry is "how far is the nearest boundary?". The note marks it partial: extensions to other boundary conditions and variable coefficients have bias or variance results only in restricted cases, and it is "barely used in engineering simulation". Neighbour: the generalised winding number (in both the graphics and civil notes), which gives a well-defined inside and outside even for models with holes, gaps and overlaps.

Why this seed: meshing is the step that fails. The owner graded guaranteed hexahedral meshing strong because engineering analysis stops at the mesh. A solver that needs only a distance query sidesteps the mesh instead of guaranteeing it.

**Read in full:** the walk-on-spheres and winding-number result sections; titles of every leaf in the six seed notes. Value sections read in full: printed parts qualified by computation (V-143), printed structures matching prediction (V-227), lattices guaranteed for any defect up to a stated size (V-020), heat exchangers with proved performance (V-153), brachytherapy dose in the time of the old formula, buildings checked end to end (V-269, title only). Titles of all value leaves in my eight value notes.

**Method:** four searches, summaries only. Nothing is verified; worth statements are guesses; "from memory" marks my own unchecked recollection.

## Candidates, in my order

### P10-A. A mesh-free, unbiased estimator of stress in an elastic solid, with traction boundaries and bounded variance

- **Where it came from:** the note's own limit ("restricted cases") read against V-020 and V-143, whose practice line says "computed tomography scans of each part". Walk on spheres works because harmonic functions have the mean-value property: the value at the centre of a ball equals the average over its surface. The equations of linear elasticity (the Navier-Cauchy, or Lamé, equations) are a coupled vector system with no such simple averaging rule. So the method stops exactly where structural engineering starts.
- **Capability:** the stress at any chosen point of a part computed straight from its scan or from the implicit description of a lattice with millions of struts, with no mesh and no geometry clean-up, with a confidence interval, and in parallel over points. That is per-part computational qualification of printed lattices and implants: scan the part, query the stress at its hundred likeliest failure sites, accept or reject.
- **Model:** designed in the sense that matters: linear elasticity is the specified model the certificate is about; the geometry is the measured as-built shape. Material properties are fitted, which is the usual weak point of V-143.
- **Failure:** inside the model. Today's route is voxel or finite-cell meshes built from the scan. The search confirms it works and is used (Sandia voxel meshes of scanned lattices; a CT-to-finite-element industrial workflow), and confirms the limit: a study of scaffolds says scan resolution and mesh quality and element size are open concerns. Mesh size grows with the cube of resolution, while a walk-based estimate at a point costs only distance queries.
- **Target:** a random-walk estimator for the displacement and stress at a point of a linear elastic body, with mixed fixed and loaded (traction) boundaries, that is unbiased or has a stated bias, has proved finite variance on non-convex shapes such as lattices, and an expected cost per walk bounded in terms of a geometric quantity of the shape (for example the ratio of strut length to strut thickness). Stress needs derivatives, so the gradient estimator's variance near the boundary is part of the target.
- **Search result:** walk on stars (2023) handles Neumann boundaries for scalar equations, "Walkin' Robin" (2024) handles Robin boundaries, variable coefficients (2022) and time-dependent diffusion (2026) are done. The search found no estimator for the vector equations of elasticity. From memory, Sabelfeld and Simonov's "random walk on boundary" methods from the 1990s treat the Lamé equations for some domains; I have not checked their variance results or whether they apply to lattices. This is the main uncertainty.
- **Worth:** speculative but large if it works: certification is the gate for printed lattice parts (V-020 note: tens of percent of structural mass in aircraft; guess from note). It also gives a second route to what the strong-graded hexahedral meshing link (L-050, L-006 family) is for.
- **Weak point:** practitioners may say voxel meshes plus big computers already suffice (heuristics get most of the benefit); fatigue and plasticity, not linear stress, decide most printed-part failures.
- **Kin:** L-050, L-006 (meshing), L-068 (lattice with missing struts), V-020, V-143, V-227.

### P10-B. A certified upper bound on the peak stress in a region from finitely many random walks

- **Where it came from:** a pointwise estimator answers "what is the stress here?", but qualification asks "is the stress below the limit everywhere?". For harmonic functions, Harnack's inequality bounds how fast the solution can change at a given distance from the boundary, so finitely many point estimates plus the distance field bound the maximum over a whole region.
- **Capability:** an acceptance test for a scanned part that is a proof with stated confidence, not a sampled spot-check: "with probability at least 1 minus delta, no point in this part exceeds stress s".
- **Target:** a sampling scheme and a theorem: for a body whose distance-to-boundary is known, the number of walk-based point estimates needed to bound the maximum over a region to accuracy epsilon with confidence 1 minus delta, using interior gradient bounds; and the extension to near-boundary notches, where stress peaks. For Laplace problems this is mostly assembling known pieces; for elasticity it depends on P10-A.
- **Search result:** not searched separately (budget); the walk-on-stars and differential walk-on-spheres results found give derivative estimators, which is one ingredient.
- **Worth:** moderate; it turns A into a usable certificate. Weak point: peaks sit at boundary notches, where interior bounds are weakest, so the useful part is exactly the hard part.
- **Kin:** P10-A, L-049 (enclosures that stay tight).

### P10-C. Simulation directly on broken models: a solver whose answer is defined for any model with holes and overlaps

- **Where it came from:** the generalised winding number gives a smooth, well-defined inside for broken models; walk on spheres needs only a distance query. Together they define a physical answer (heat loss, stiffness, airflow) for a model that no mesher would accept.
- **Capability:** energy and structural checks on whole building information models and assembled product models as drawn, with gaps and overlaps, without weeks of repair. V-269 (buildings checked end to end by software) is where it would land.
- **Target:** a definition of the solution of a boundary-value problem on a "soft" domain given by a winding-number field, with a theorem that it converges to the true solution as the defects shrink, and a walk estimator for it with bounded error in terms of the total defect size.
- **Search result:** not searched separately (budget). From memory, robust Boolean operations using the winding number are established (Zhou and co-authors 2016) and graphics papers apply walk on spheres to messy geometry, but I know of no convergence theorem in terms of defect size.
- **Worth:** low to moderate. Weak point: in building models the real obstacles are missing data and standards, not broken geometry (owner's adoption test).
- **Kin:** L-008 (design geometry stays valid), L-052, V-269.

## Considered and not written up

- **Heat exchangers designed by differentiating the walk (V-153):** done. Differential walk on spheres (2024) names thermal design as an application and handles meshes, splines and implicit surfaces.
- **Brachytherapy dose:** transport of radiation is not a Laplace-type problem, and Monte Carlo transport is already the standard; the obstacle there is calculation time and clinical data.
- **Acoustic design of thin barriers (Helmholtz equation):** walks lose their positive weights at high frequency; the physics limit (causal bound) decides thin barriers, not the solver.
- **Stellarator coil fields:** the vacuum field is a Laplace problem, but existing solvers are adequate; the bottleneck is coil design, not field evaluation.

## What I noticed

- The seed is software, so its model is exact, which suits the owner's taste; the weakness is on the value side, where the decisive obstacles (fatigue, microstructure, certification rules) partly sit outside the linear-elastic model.
- The single most useful line was in a value note's practice field: "computed tomography scans of each part". The scan exists; what is missing is analysis that can consume it at full resolution.
- A and B are one candidate in two steps; the coordinator may prefer one link.

## Sources for the searches

- https://www.arxiv.org/abs/2302.11815 , https://arxiv.org/pdf/2201.13240 , https://en.wikipedia.org/wiki/Walk-on-spheres_method (walk on spheres extensions; no elasticity estimator found)
- https://link.springer.com/content/pdf/10.1007/s11665-021-05737-w.pdf , https://www.sandia.gov/ccr/publications/details/non-destructive-simulation-of-node-defects-in-additively-manufactured-latti-2020-12-01/ , https://eprints.whiterose.ac.uk/id/document/3406738 , https://ore.exeter.ac.uk/repository/bitstream/10871/35402/3/CP21_Y_Agarwal_Inspection_Fullpaper.pdf (scan-based simulation of printed lattices)
- https://research.nvidia.com/labs/prl/publication/miller2024wost , https://arxiv.org/pdf/2606.16578 (Neumann and Robin boundaries)
- https://arxiv.org/abs/2405.12964 (differential walk on spheres, thermal design)
