# ENG.aerospace.deployable-and-lightweight-structures: Deployable and lightweight structures (result pass)

## Before reading
Deployable structures are objects that pack small and open out (satellite panels, antennas, masts, stents, shelters); lightweight structures carry load with little material. The theory behind them yields five kinds of result. (1) Kinematic theorems about folded and cut sheets: when a crease or slit pattern can move with one degree of freedom, how many states it has, and which patterns are impossible. (2) Rigidity theorems for frameworks of bars, cables and struts (tensegrities): certificates that a structure is rigid, and characterisations of when such a certificate exists. (3) Existence and non-existence statements that remove whole families of designs (a pattern that cannot compress without stretching). (4) Counting and classification results (how many mountain-valley assignments a pattern admits). (5) Open design questions where an explicit theorem would let a designer guarantee a property (no jamming, stability in both open and closed state). The held notes already cover the following, so I do not repeat them: Laman and generic rigidity (RP-167, RP-305, RP-306), bellows theorem and flexible polyhedra (RP-308), tensegrity stress certificates by semidefinite programming (RP-309), NP-hardness of flat and rigid foldability (RP-310, RP-169), degree-four vertex branching and non-jamming (RP-311, RP-170, RP-231), the Michell truss, shell buckling imperfection, thrust networks, rigid-foldable quadrilateral meshes and their inverse design. From memory before reading: the Oba-Tanigawa genericity result, Connelly-Terrell tensegrity prisms, Maxwell-Cremona, and kirigami compatibility. This pass extracts the next layer down.

## Sources
- S1 | https://arxiv.org/pdf/2008.06026 (Liu, Plucinsky, Feng and James, "Origami and materials science", 2020) | read in full: no | read the abstract, the table of contents, section 3.1.1 to 3.1.2 (quad meshes that fold flat, Theorem 3.1 on degenerate tiles, the marching algorithm remark) and the opening of section 4.1 (nondiscrete groups); skipped the helical, virus and quasicrystal sections | new leaves: 3
- S2 | https://arxiv.org/pdf/1507.08472 (Bos, Wardetzky, Vouga and Gottesman, "On the incompressibility of cylindrical origami patterns", 2016) | read in full: no | read the abstract, introduction, section II (setting and Theorem 1), the section IV statement and proof outline, the summary; skipped the lemmas on strip embeddings and the appendix | new leaves: 2
- S3 | https://arxiv.org/pdf/2107.13744 (Dang, Feng, Duan and Wang, "Theorem on the compatibility of spherical kirigami tessellations", 2021) | read in full: no | read the abstract, introduction and the conclusion; skipped the derivation and the supplement | new leaves: 1
- S4 | https://arxiv.org/abs/2106.15891 (Dang, Feng, Duan and Wang, "Theorem for the design of deployable kirigami tessellations with different topologies", 2021) | read in full: yes (abstract page only) | parametrised deployable quadrilateral kirigami | new leaves: 1
- S5 | https://arxiv.org/abs/2004.14718 (Oba and Tanigawa, "Characterizing the universal rigidity of generic tensegrities", 2020) | read in full: yes (abstract page only) | generic universal rigidity equals super stability | new leaves: 1
- S6 | https://arxiv.org/abs/1902.07212 (Panina, "A universality theorem for stressable graphs in the plane", 2019) and https://arxiv.org/abs/2606.02397 (Millar, Schulze and Theran, "On weavings, grillages, tensegrities, and frameworks", June 2026) | read in full: yes (abstract pages only) | complexity of stress sign patterns; weaving stability through tensegrity polarity | new leaves: 2
- S7 | https://arxiv.org/abs/2505.09919, https://arxiv.org/abs/2603.16913 and https://arxiv.org/abs/2005.06846 (Hyper Yoshimura 2025; multistable origami blocks 2026; origami cubes with one degree of freedom 2020) | read in full: yes (abstract pages only; the first two cut off partway) | metastability by breaking a design rule; the deployability versus shape stability trade-off; four cube patterns | new leaves: 3
- S8 | search summary only (Frontiers origami review and an origami engineering review; the search engine summary) | read in full: no (search summary) | a necessary condition for rigid foldability at one vertex (product of rotations about creases is the identity); curved creases need bending of facets | new leaves: 1

What a page contradicted: I expected apparently compressible origami cylinders (the soda-can pattern, Miura-type rolled cylinders) to be genuinely rigid-foldable more often. S2 proves they are not unless the pattern has vertical fold lines; the observed compressibility must be hidden stretching, localised or spread out. Also I expected the rigid-to-floppy change between curved and flat kirigami to be gradual; S3 says it happens exactly at zero Gaussian curvature with parallelogram voids.

## Result leaves
### R: Origami cylinders without vertical folds cannot be compressed. If a rectangle with straight fold lines is rolled into a cylinder (every horizontal line stays a closed planar curve perpendicular to the axis) and folded isometrically, and the fold pattern has no fold line perpendicular to the top and bottom edges, then the cylinder can exist at only finitely many heights; so no continuous isometric compression (no stretching, no moving folds) exists. Where vertical folds exist, those folds in the embedded cylinder are either flat or have dihedral angle plus or minus pi.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Bos, Wardetzky, Vouga and Gottesman 2016 (S2). The proof splits the pattern into horizontal strips, shows each strip's embedding at a given height has finitely many options with turning angles analytic in height, and shows the gap that stops a strip closing into a cylinder is an analytic function of height that is not identically zero when there are no vertical folds. It extends the bellows theorem (which needs end caps whose shape stays fixed). Missing: the same statement for patterns with curved folds, and a quantitative bound on the elastic energy needed to compress such a cylinder.
- type: impossibility result removing a design family
- used: guides the search for rigid-foldable deployable tubes; the one known family (Yasuda and Yang) has vertical folds
- mark: in source
- source: S2

### R: Energy needed to compress an origami cylinder that cannot rigidly collapse. Open: a lower and upper bound on the elastic energy (and its localisation) needed to axially compress a cylinder with a given fold pattern lacking vertical folds, as a function of pattern, thickness and compression; the authors suggest the stretching is localised, as in elastic ridges.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: open
- detail: S2's summary says the principles that localise the stretching "will be the subject of future work", pointing to simulations of elastic ridges by Witten and Lobkovsky. Missing: a theorem that turns the impossibility result into a design quantity (how nearly rigid a given tube is).
- type: quantitative version of an impossibility
- used: not used
- mark: in source
- source: S2

### R: Compatibility of spherical kirigami tessellations. A tessellation made by cutting geodesic slits in a spherical sheet to form a quadrilateral mesh of M columns and N rows has either one or two compatible (strain-free) states along its deployment path, that is at most two isolated stress-free configurations. The change from rigid (isolated states) to floppy (a continuous family of states) between the spherical and planar case happens if and only if the slits form parallelogram voids with vanishing Gaussian curvature.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Dang, Feng, Duan and Wang 2021 (S3); confirmed by an energy analysis and simulation, and used to design a bistable dome. The statement depends only on the size-independent geometry of the slits, so applies at any scale. Missing: the buckling of non-Euclidean kirigami shells, listed in S3 as further work, and non-spherical surfaces.
- type: compatibility theorem linking curvature to number of states
- used: research designs (bistable dome); no product
- mark: in source
- source: S3

### R: Deployability theorem for planar quadrilateral kirigami with different topologies. Quadrilateral kirigami patterns cut in a flat sheet of any of several topologies (strip, ring and others) can be parametrised as the solution of a system of linear equations in the slit geometry, and a single theorem gives the geometric constraints that make the pattern deployable (a continuous strain-free path); it is used to design patterns that reach chosen shapes along the deployment.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Dang, Feng, Duan and Wang 2021 (S4, abstract page only; I do not know the exact constraint). A construction: choose slit geometry by solving a linear system, with a guaranteed deployment path. Missing: the inverse problem for an arbitrary target shape along the whole path, and the effect of finite slit width and thickness.
- type: design construction with proved deployability
- used: research designs
- mark: in source
- source: S4

### R: Most degenerate rigidly and flat foldable patterns around a single tile. Among crease patterns around one quadrilateral tile (opposite sector angles summing to pi) that fold rigidly and flat, the families with the most distinct folded forms admit exactly six distinct mountain-valley assignments of the four creases around the tile for all tile positions; tessellations built from them can be folded in 65534 ways by changing only mountain-valley choices in a 4 by 4 example. A boundary-marching algorithm (sector angles, lengths and mountain-valley assignments on the left and bottom boundary) determines the pattern and its kinematics.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: partial
- detail: Liu, Plucinsky, Feng and James 2020 (S1): the theorem is justified "through a combined analytical and numerical approach", so it is not a complete analytic proof. The marching algorithm is attributed there to another reference. Missing: a fully analytic proof, and a classification of which sets of mountain-valley assignments realise a given tessellation.
- type: classification by degeneracy
- used: materials-inspired design research
- mark: in source
- source: S1

### R: Isometry-group construction of structures. A structure obtained as the orbit of a finite set of points under a nondiscrete group of isometries (helical groups) has accumulation points and so is not a molecular crystal, but properly restricted, selecting group elements so that most elements see the same neighbourhood, gives structures useful for origami and materials design; helical Miura origami is an example.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: partial
- detail: S1 section 4.1 (opening only read). Missing: a theorem classifying which restrictions of nondiscrete groups give structures with a single folding degree of freedom and bounded packing, and a link to rigid-foldability criteria.
- type: group-theoretic construction
- used: not used
- mark: in source
- source: S1

### R: Origami cubes with one degree of freedom. Four crease patterns exist (from all layouts of diagonal creases on the square faces of a cube) that fold a cube rigidly, flat, and with a single degree of freedom, shown by the equivalence of rigid origami with a spherical linkage loop analysed for each pattern.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Gu and Chen 2020 (S7; abstract page only, so I do not know how completeness of the four cases is argued). A construction for foldable cartons, small satellites and containers. Missing: the same for other closed polyhedra and with panel thickness.
- type: enumerative design construction
- used: research designs
- mark: in source
- source: S7

### R: Universal rigidity of generic tensegrities is exactly super stability. A tensegrity (cables, struts and stiff bars) whose joint positions are generic is universally rigid (rigid in every higher dimension) if and only if it is super stable (has a proper equilibrium stress whose stress matrix is positive semidefinite of the maximum rank with no non-trivial conic flex); this holds also for tensegrities with point-group symmetry when generic modulo the symmetry.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Oba and Tanigawa 2020 (S5), extending Gortler and Thurston (who proved it when every member is a stiff bar) and using block-diagonalisation of symmetric semidefinite programs and the representation theory of finite groups. Complements the held leaf (super stability is sufficient and checkable by semidefinite programming): this gives the converse for generic designs, so a failed semidefinite check proves non-rigidity. Missing: the non-generic case, where designers actually work with symmetric non-generic shapes.
- type: converse theorem for a certificate
- used: not used outside the field; tensegrity design research
- mark: in source
- source: S5

### R: Tensegrities can have stress patterns of arbitrary complexity (a universality theorem). For graphs in the plane, the realisation space of a graph with a prescribed oriented matroid of stresses (the signs of all its possible equilibrium stresses) can be arbitrarily complicated in the sense of Mnev universality.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Panina 2019 (S6, abstract page only). Practical meaning: no simple classification of which cable-strut sign patterns can be realised exists, so design search over sign patterns has no complete shortcut. Missing: a bound on the complexity for the small graphs used in masts and domes.
- type: universality theorem (hardness of classification)
- used: not used
- mark: in source
- source: S6

### R: Weaving stability through tensegrity polarity. For a planar discrete weaving (elastic beams passing over and under each other at crossings), admissible over/under patterns correspond to the first-order and static rigidity of an associated tensegrity related by polarity, with the Airy and Whiteley stress functions linked; this yields an efficient method to find a stable over/under pattern, illustrated on the complete bipartite graph K(4,4).
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Millar, Schulze and Theran, June 2026 (S6, abstract page only). Missing: three-dimensional weavings (gridshells made of bent timber or composite strips) and beams with bending stiffness, which are the realistic case.
- type: duality between two structure types giving an efficient design method
- used: not used
- mark: in source
- source: S6

### R: Maxwell-Cremona correspondence. For a planar framework, the self-stresses (assignments of force to bars that balance at every joint) correspond exactly to piecewise-linear lifts of the drawing to three dimensions, and its reciprocal diagram (a drawing whose edges are perpendicular to the original edges) encodes the stresses as lengths; positive stresses on the bars correspond to convex lifts.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Maxwell 1864 and Cremona 1872 (graphic statics), made rigorous by Whiteley and others (from memory). Underlies the weaving duality above and thrust network design (held leaf). Missing: a version with finite bar stiffness and with out-of-plane loads that gives certified non-slackness conditions (cables must stay taut).
- type: duality between equilibrium and geometry
- used: graphic statics for shells and trusses (design tools)
- mark: own
- source: prior

### R: Symmetric tensegrity prisms. A tensegrity prism with a regular n-gon at top and bottom, cables around both polygons, vertical cables and diagonal struts, and the top polygon twisted relative to the bottom by pi over 2 minus pi over n, has a proper equilibrium stress and is super stable, hence globally rigid; at other twists the equilibrium is lost or unstable.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: Connelly and Terrell 1995, "Globally rigid symmetric tensegrities" (from memory, details of the prism family not checked). A closed-form design rule for a deployable mast section. Missing: the deployment path (the twist changes as the mast extends, losing stability at intermediate states) and combinations of many prisms with proved stability.
- type: closed-form stable shape
- used: tensegrity towers and robots in research; space mast concepts
- mark: own
- source: prior

### R: Metastability from breaking a design rule. A hyper-Yoshimura origami, obtained by relaxing one rule of the classical Yoshimura pattern, has a wide range of kinematically admissible and locally metastable states, including a symmetric self-packing state and an asymmetric pop-out state.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: partial
- detail: Zhou, Phalak, Deshpande, O'Brien, Walker and Li 2025 (S7; abstract page only, cut off partway). A computed and tested family, no theorem. Missing: the set of metastable states as a function of the geometry parameters, with a proof that each is a local energy minimum and that the transitions between them are as claimed.
- type: design family with a missing classification
- used: deployable robots (research)
- mark: in source
- source: S7

### R: Deployability versus shape stability. Open: a single large origami (or kirigami) structure that is deployable by a simple motion and, once open, keeps its shape under external load without extra supports, with the stable states and load capacity proved from the crease pattern. Rigid and curved-crease origami lack shape stability; multistable origami has energy stability in several states but faces practical difficulties at large scale.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: open
- detail: Stated as a "fundamental trade-off" in the abstract of S7 (Lee 2026, multistable origami blocks, which I read only partly). Missing: a theorem relating the number and depth of energy wells to the crease geometry, as the spherical kirigami theorem does for one class.
- type: unproved trade-off
- used: not used
- mark: in source
- source: S7

### R: Curved-crease origami is not rigidly foldable. Facets joined along a curved crease must bend to stay compatible during folding, so rigid foldability (panels stay undeformed, only creases rotate) does not exist for a genuinely curved crease; at a single straight-crease vertex a necessary but not sufficient condition for rigid foldability is that the product of the rotation matrices about the creases is the identity.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: proven
- detail: As reported in search-engine summaries of review articles (S8); I did not read the pages. The theorem about curved creases is classical (developable surface geometry). Missing: a bound on how much bending a given curved-crease design needs, and whether the product-of-rotations condition has a complete sufficient form for degree-four vertices (the latter is known for quadrilateral vertices, per the held leaves).
- type: impossibility of rigid motion with curved creases
- used: guidance for curved-fold deployables
- mark: in source
- source: S8

### R: Design a fold-out structure that cannot jam: a certificate. Open: a checkable condition on a whole crease pattern (not only a single vertex) that guarantees the flat state has a unique folding branch for every mountain-valley assignment of a stated class, so that the structure always deploys along the intended path.
- topic: ENG.aerospace.deployable-and-lightweight-structures
- status: open
- detail: Held leaves (RP-311, RP-170, RP-231) say the classification of branches is known for degree-four vertices and non-jamming for a Miura-class family; the missing whole-pattern criterion is the target for V-019. From S2 and S1: the new impossibility and counting results (finite heights for cylinders, six assignments around a tile) show how fast the set of states depends on the pattern.
- type: global certificate from local conditions
- used: not used
- mark: own
- source: prior

## Link hints
- Whole-pattern non-jamming certificate (open) with V-019: fold-out structures that cannot jam; the new counting results bound how many branches exist.
- Origami cylinder incompressibility with V-019: rules out tube patterns without vertical folds when a guarantee is wanted.
- Spherical kirigami compatibility theorem with V-233: flat or simply printed pieces that fold or spring into a target shape with a guaranteed reachable target.
- Kirigami deployability theorem with V-233: slit patterns with a proved deployment path.
- Generic universal rigidity equals super stability with V-087: lightweight lattice and shell structures with a proof of stability and no empirical knockdown.
- Generic universal rigidity with V-356: printed trusses certified by design; a failed semidefinite check proves failure.
- Tensegrity prism twist rule with V-087: light deployable masts with closed-form stable shape.
- Weaving-tensegrity polarity with V-356: woven or gridshell structures with a stability certificate per pattern.
- Maxwell-Cremona correspondence with V-087: thrust and stress design with checkable positivity.
- Deployability versus shape stability (open) with V-087 and V-233: multistable structures with proved wells.
- Stress sign universality with V-020: certified lattices; no shortcut classification of sign patterns, so certification must be by optimisation.
- Isometry-group construction with V-357: a strand of hinged segments that folds into a prescribed shape; helical orbits give families with few parameters.

## Impressions
The most transferable pieces are converse theorems for certificates (generic universal rigidity equals super stability) and impossibility results that prune design families (cylinders, curved creases, universality). The best open targets are the whole-pattern non-jamming certificate and a theorem tying energy wells to crease geometry; both are stated in sources only as trade-offs or missing classifications, so the exact formal statement is for us to supply. The kirigami line (Dang, Feng, Duan, Wang) is the most "theorem-shaped": counts of compatible states as a function of curvature, a linear parametrisation of deployable patterns. The held notes already cover most of the rigidity and origami classics; this pass found few lightweight-structure results beyond them.

## Not covered
Lightweight structures in the sense of optimal material layout (Michell, topology optimisation, lattice optimality: held in the aerospace and mechanical notes), inflatable and membrane structures, tape springs and coilable booms, thick-panel origami (held as open in the graphics note), gossamer and sail structures, and failure of deployment mechanisms through friction and locking. I read abstract pages only for S4 to S7 and the search summary of S8; claims drawn from them beyond the abstract are marked from memory.
