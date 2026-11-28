# ENG.mechanical.mechanism-and-machine-design: Mechanism and machine design (value pass)

## Before reading
This topic designs the moving parts of machines: linkages (bars joined by pins that turn one motion into another), gear trains, cams, robot arms and hands, folding and deployable structures (satellite panels, origami-like shells), and compliant parts that bend instead of hinging. Its money lies in every machine that moves: packaging and manufacturing lines, vehicles, prosthetics, robots (the hand alone is one of the costliest parts of a humanoid robot, per the survey I read), and deployable space structures. The tree already holds: mechanisms with motion range proved free of singular positions and collisions (V-157), one-piece flexing machines with proved life (V-431), control and computation with no electronics (V-560), and in the value2 note near-zero-friction surfaces and robots that handle flexible parts. Stalled or laboratory-only capabilities I could think of before reading: (1) automatic design of a linkage from a wanted motion, which the field still does largely by trial and expert skill; (2) mobility analysis that can be trusted for overconstrained or exotic linkages; (3) overconstrained mechanisms that still move after manufacturing error; (4) deployable structures made of thick panels that fold exactly like the paper model; (5) hands with human-like dexterity that last; (6) mechanisms synthesised for load and wear, not only for a path; (7) robotic walking mechanisms with one motor; (8) self-reconfiguring mechanisms.

## Sources
- S1 | https://arxiv.org/html/2601.04054v1 (LinkD, "AutoRegressive Diffusion Model for Mechanical Linkage Synthesis", arXiv January 2026, Carnegie Mellon) | read in full: no (abstract, introduction, and the section on generation success rates; methods, diversity and embedding sections not read) | Authors say: synthesis of a linkage for a target path "remains a fundamental challenge" because of interplay between continuous joint positions, discrete topology and nonlinear kinematic constraints; there are about 1.5 million valid six-bar topologies and over 4 million with up to six loops; small changes in joint positions "can drastically alter trajectories"; synthesised mechanisms often have circuit and branch defects; analytical methods (Burmester, Freudenstein, homotopy) handle only up to 9 precision points for four-bar and 11 for six-bar; optimisation (mixed-integer, genetic) needs hours per solution, falls into local minima and needs the topology fixed in advance. Their learned generator makes valid mechanisms 29.4% of the time in one shot and 99.6% with node-by-node retry, for up to 20 joints, but validity is checked by sampling 200 motor angles, not proved, and the work is planar and kinematic only. Design/maths. | new leaves: 3
- S2 | https://arxiv.org/pdf/2405.20592 (LInK, "Learning Joint Representations of Design and Performance Spaces through Contrastive Learning for Mechanism Synthesis", arXiv 2024; pdftotext) | read in full: no (introduction, the speed and scalability results section, conclusion, and appendix A on the three families of methods) | Authors say: kinematic synthesis "often requires trial and error, specialized expertise, or heuristic approaches"; "the majority of randomly sampled mechanisms tend to be invalid"; feasible regions for a single joint are several disconnected patches; "kinematic synthesis is sometimes regarded more as an art than a science"; mixed-integer methods take 5 to 10 hours per problem; existing learned methods are restricted to four-bar and six-bar types or need retraining per target. Their method retrieves from a 10-million-mechanism dataset and refines, up to 20 joints. Planar, kinematic only. | new leaves: 1 (shared with S1)
- S3 | https://arxiv.org/pdf/1709.03210 (Hull and Tachi, "Double-Line Rigid Origami", arXiv 2017; pdftotext) | read in full: no (abstract and introduction with the double-line construction; the proofs and appendix not read) | Says: with thick material "the mechanism does not completely go flat", so an idea to overcome thickness is needed; their double-line method splits each crease into two parallel creases and gives "an additional guarantee of rigid-foldability" but only for degree-4 flat-foldable vertices and symmetric degree-2n vertices; in generic origami "even a single vertex model often requires numerical analysis". A design question. | new leaves: 1
- S4 | https://arxiv.org/pdf/1812.01160 (Akitaya, Demaine, Horiyama, Hull, Ku, Tachi, "Rigid Foldability is NP-Hard", arXiv 2018; pdftotext) | read in full: no (abstract and introduction with definitions, and the conclusion; the reductions not read) | Says: "we do not have many general results about rigid foldability"; deciding rigid foldability of a crease pattern using all creases is weakly NP-hard, with optional creases strongly NP-hard; the hardness comes from the combinatorics of vertex modes, not self-intersection; it is harder to fold from flat than to unfold, "frequently encountered ... in self-folding matter and reconfigurable robots"; open: whether the problem is in NP, and whether the two models differ. Mathematical. | new leaves: 1 (shared with S3)
- S5 | https://arxiv.org/html/2507.20371v2 (Hypo-paradoxical linkages, "Linkages That Should Move, But Don't", arXiv 2025) | read in full: no (abstract, introduction, section 2, Bennett section and conclusion; the immobility margin sections skimmed) | Says: the classical mobility formula (Chebyshev-Grubler-Kutzbach) predicts motion for some linkages that are actually rigid ("hypo-paradoxical", not recognised before), just as it fails the other way for Bennett and Bricard linkages; Laman's rigidity test also fails for non-generic linkages; mobility of a closed chain depends only on its joint screw axes. A page contradicted my belief that the mobility-counting rule's failures were all of the "moves although the count says it should not" kind. A search summary adds that overconstrained linkages can stick in practice and that clearance synthesis is studied (not read). Mathematical. | new leaves: 2
- S6 | https://arxiv.org/pdf/2611.06724 (Dexterous robotic hands survey, arXiv November 2026; pdftotext) | read in full: no (abstract, introduction opening, section 3.7 on durability and cost, open problem P1 and P5 to P6, and the conclusion; the data, learning and tactile sections skipped) | Says: durability is "the first deployment bottleneck": some popular hands fail after about 50 grasps of a 5 kg object, warehouse use needs 8,000 to 10,000 grasps a day, leading products are rated 300,000 to 500,000 cycles and industry needs million-cycle lifetimes; the forearm is the commonest failure point (Figure's BMW pilot); an "impossible triangle" among dexterity, payload and cost; about 20 degrees of freedom is the expert view for human-level dexterity; durability "not DoF, is now the binding constraint". The survey is of a fast moving field and says its own sources are partly press reports. Engineering and materials. | new leaves: 1
- Search summaries only (read in full: no (search summary)): a Stony Brook review on data-driven kinematic synthesis (branch and circuit defects, dataset coverage); thick-panel rigid origami (offset panels, non-manifold junctions); a CAD-based Bayesian optimisation of a ventilator linkage.

## Value leaves
### V: A machine that designs, from a stated motion, a linkage of any number of joints that provably has no circuit or branch defects, no jamming and no collisions across the whole motion
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: machine builders, robotics and packaging makers, prosthetic and toy designers
- state: works at toy scale
- worth: speculative: linkages are in every machine with one motor and a wanted path; no cost figure in sources; the sources say the process is trial, expertise and "more an art than a science"
- model: designed
- obstacles: S1, S2: design space mixes discrete topologies (1.5 million for six-bar) with continuous positions where feasible regions are disconnected patches; exact methods handle only 9 to 11 precision points or take 5 to 10 hours; learned methods (LInK, LinkD) reach 20 joints and 99.6% validity but validity is only sampled, not proved, and they are planar and kinematic only. Authors blame the design problem's structure, not physics. Overlaps V-157 (proving a given mechanism free of singular positions); this leaf is the synthesis step.
- practice: expert hand design, then trial; learned generators with sampled validity checks
- math: certified branch-free and collision-free motion for a generated linkage (algebraic or interval certificates), and a synthesis method with completeness for a stated class of topologies
- mark: in source
- source: S1, S2

### V: Linkages synthesised for load, torque, wear and clearance, not only for the path they trace
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: machine builders who need low energy use, low peak torque and long life
- state: works at toy scale
- worth: speculative: a search summary quotes mechatronic systems at about 70 percent of industrial energy use; a CAD-based search cut RMS (root mean square) motor torque 71 percent in one ventilator case; not read
- model: fitted
- obstacles: S1 and S2 synthesis only the kinematic path (planar, rigid, frictionless). Forces, joint clearance, friction and wear enter only in case studies by black-box optimisation on CAD simulation (search summary). Design question; model fitted (CAD dynamics).
- practice: hand design plus CAD motion simulation and Bayesian optimisation over three parameters
- math: a synthesis with a proved bound on peak torque or energy over the motion, for rigid linkages
- mark: own
- source: S1, S2

### V: A mobility test that can be trusted: given the geometry of any spatial linkage, say exactly whether it moves and with how many degrees of freedom
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: designers of robots, deployable structures and spatial mechanisms
- state: works at toy scale
- worth: speculative: avoids building linkages that cannot move, or that move unexpectedly
- model: designed
- obstacles: S5: the standard counting formula errs both ways (it also predicts motion in "hypo-paradoxical" linkages that are rigid); Laman's test fails for non-generic linkages; the exceptions (Bennett, Bricard, Myard, Goldberg, Wohlhart) were found one by one over 120 years; a general computable criterion is not offered. Mathematical, geometric.
- practice: build a model and see, or compute the configuration space numerically case by case
- math: a decision procedure for finite mobility of closed chains of revolute joints in terms of the screw axes (S5 notes mobility depends only on them), plus a margin measure of how far from degenerate
- mark: in source
- source: S5

### V: Overconstrained mechanisms (stiff, with few parts, with exact mobility) that still move after real manufacturing error
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: deployable-structure and robot designers who want stiff folding mechanisms
- state: works at toy scale
- worth: speculative: overconstrained mechanisms offer structural stiffness and uniform actuation (S3) but jam under dimensional error
- model: designed
- obstacles: S5: the Bennett linkage moves only through special equalities of link lengths and hinge angles; a search summary says overconstrained linkages "can stick in practice" and clearance synthesis is studied; S5 introduces an "immobility margin" measure. Design question; not stated by a source as unsolved, my inference.
- practice: add clearance and compliance, tune by hand
- math: a design rule giving a guaranteed motion range for a nominal overconstrained linkage under a bounded dimension error, e.g. by adding a minimal number of compliant elements
- mark: own
- source: S5, search summary

### V: Deployable structures of thick, real panels that fold flat and open exactly as the zero-thickness paper model says, for any crease pattern the designer chooses
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: spacecraft (arrays, antennas, telescope mirrors), architecture, packaging, medical stents
- state: works at toy scale
- worth: speculative: lighter, compact deployables; no cost figure read
- model: designed
- obstacles: S3: with thick material the structure does not go flat; the only guaranteed thickness fix covers degree-4 flat-foldable vertices and symmetric degree-2n vertices; generic patterns need numerical analysis. S4: for general crease patterns even deciding rigid foldability is NP-hard (weakly with all creases, strongly with optional creases), so no general algorithm can be expected; whether it lies in NP is open. A search summary: panel-offset methods need cutouts and cause interference at non-manifold junctions. This is a mathematical limit, not a physics or cost one, so the right target is a larger class with a fast guaranteed design method, not the general case. Overlaps V-233 (flat pieces that fold, guaranteed reachable).
- practice: offset-panel and double-line methods for special patterns; hand-built prototypes
- math: a polynomial-time characterisation of rigid foldability and a guaranteed thickness construction for a stated broad class (for example degree-4 and generalisations), plus the tight complexity class (in NP or not)
- mark: in source
- source: S3, S4

### V: Robot hands with about twenty degrees of freedom that survive a million grasps under load, at low cost
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: humanoid-robot and industrial-picking makers
- state: works at cost
- worth: speculative: the hand is among the most expensive parts of a humanoid; hands cost about US$6.5k for 22 degrees of freedom to over US$100k for the best (search summary and S6); market tracker figure of 19,000 hands in 2025 and forecast 70,000 in 2026 (S6, press-sourced)
- model: designed
- obstacles: S6: durability is the first bottleneck: failures after about 50 grasps of 5 kg for some hands, 300,000 to 500,000-cycle ratings versus a million-cycle need, forearm and tendon routing as the commonest failure, wiring flexed through millions of cycles; "impossible triangle" of dexterity, payload and cost. Engineering and materials; a design rule that bounds life is the only mathematical part, and the sources do not point to one. Weak for a mathematics target; recorded for the size of the prize.
- practice: accelerated-life tests (called for, not yet standard), quick-swap fingers
- math: a life bound for tendon-driven finger transmissions as a function of routing geometry and load history
- mark: in source
- source: S6

### V: Choosing the topology of a mechanism automatically, with the number and type of joints not fixed beforehand
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: designers using fixed four-bar or six-bar patterns by habit
- state: works at toy scale
- worth: speculative: S1 notes optimisation methods "require the linkage topology to be specified a priori, forcing designers to manually enumerate"
- model: designed
- obstacles: S1: topology and geometry are coupled; the learned generator works node by node up to 20 nodes and is validated only by sampled motion; non-dyadic (non-sequentially assembled) mechanisms are rejected. Design and mathematical.
- practice: hand enumeration of topologies; graph-based generators up to 20 joints
- math: a search over topologies with a certificate that no better topology exists within a stated family
- mark: in source
- source: S1

## Impressions
The clearest design-shaped gap is the first leaf: linkage synthesis is still described by the field as more art than science, and the best new learned methods give no proof of correct motion; the second clearest is mobility, where a 2025 page shows the century-old counting rule fails in a new way. The origami pair is distinctive: the field has proved that the general problem is hard, so the target is a class of designs with guarantees. Hand durability is large in money but is an engineering problem. A conflict with my prior: I expected rigid foldability to be well understood from hinge counting; S4 says even deciding it is hard in general. I did not find a source showing a mechanism programme abandoned outright; the stalled items are things like thick-panel origami that work only in special families.

## Not covered
Gear and cam design, bearings and lubrication (covered elsewhere), compliant mechanism topology optimisation (V-431), parallel robots and cable robots, legged-locomotion linkages, mechanical metamaterials as mechanisms, and cost data for any of these.
