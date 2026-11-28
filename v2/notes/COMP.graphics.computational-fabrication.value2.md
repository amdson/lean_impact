# COMP.graphics.computational-fabrication: Computational fabrication (value pass)

## Before reading
Computational fabrication is the software between a design on a screen and a physical object: converting shapes into printer instructions (slicing, toolpaths, G-code), choosing material at each point inside the part, planning the motion of printer heads and robot arms, designing structures that print well, and compiling a shape into knitting or cutting instructions. The money is in additive manufacturing (3D printing) of parts, custom products (shoes, insoles, dental, implants), garments, and tools; a smaller but real share is research on printable materials. Already held in the tree (so not repeated): printed structures whose measured stiffness matches the prediction (V-227), one design file giving the same part on any printer (V-228), automatically designed materials with printability built in (V-230), printed colour and gloss (V-231), clay printing (V-232), flat pieces that fold (V-233), lattices (V-356), self-folding strands (V-357), designed sacrificial regions (V-358), a catalogue of printable materials (V-359), plus in the engineering notes printed parts qualified by computation, topology optimisation that is printable, and metal printers that correct themselves. Stalled or laboratory-only capabilities I could think of before reading: (1) multi-axis printing that needs no supports; (2) printing from any real-world geometry without repairing it first; (3) designs specified by what they should do (hardness, colour) and not by printer settings; (4) fabrication instruction languages that carry meaning (G-code is from 1963); (5) whole-garment machine knitting that is designed automatically; (6) bioprinted organs with designed blood-vessel networks; (7) design optimisers that never return an unprintable design.

IMPORTANT, about how this note was made: the web search tool ran out of budget at the start of this unit (a limit shared with other agents), so I ran no searches for it. The sources were found by listing the arXiv Graphics category by month (arxiv.org/list/cs.GR/2026-10 and neighbouring months) and by Wikipedia, both on the allowed hosts. The Wikipedia sources are weaker than reviews by practitioners; several leaves are marked `own`.

## Sources
- S1 | https://arxiv.org/html/2609.02413 (WildFab, "Multi-Axis 3D Printing from Models in the Wild", arXiv September 2026) | read in full: no (abstract, introduction, section 5.5.3 on comparison and limitations, 5.5.4, and conclusion; the method sections 3 and 4 not read) | Authors say: multi-axis printing "enables support-free fabrication" but processing real geometries "remains challenging" because models contain shell-solid mixtures and non-manifold structures; existing pipelines need a watertight solid and repair "may alter the intended geometry"; existing representations each miss a requirement (their Table 1); the neural distance field "cannot guarantee zero geometric loss" for sharp or small features; exact winding-number collision checking alone ran out of GPU memory, the hybrid made it 73 times faster. Design/computation question. | new leaves: 2
- S2 | https://arxiv.org/html/2607.22741 (Design-Intent Compilation for Heterogeneous Fabrication, arXiv July 2026) | read in full: no (abstract, introduction, benchmark discussion and conclusion; related work and method sections skimmed) | Authors say: most workflows "force" design intentions into printer-specific quantities (material fractions, voxel labels, slicer settings), which makes heterogeneous designs "difficult to reuse across fabrication systems"; one commercial pipeline (Stratasys Digital Materials) takes Shore hardness but "only within a proprietary PolyJet preparation pipeline and only for spatially uniform values"; their translation models are "calibrated, empirical, analytical, or user-defined mappings" (so fitted); they demonstrate one hardness field realised by inkjet material fractions and by foaming temperature on an extrusion printer, one colour field on two processes, and exports of up to 3.66e10 samples. | new leaves: 2
- S3 | https://arxiv.org/html/2609.33598 (Lattice Structure Optimization for Additive Manufacturing: Manufacturability-Driven Design and Pareto Front Construction, arXiv September 2026, translation of a Chinese journal article) | read in full: no (abstract and introduction only) | Authors say: manufacturing limits (overhangs, enclosed cavities, narrow powder-removal channels in metal powder-bed fusion) "reduce the feasible design space"; after-the-fact checks or corrections "often alter the original topology, volume fraction, and effective physical properties"; most methods optimise one property or a weighted sum, so global trade-offs are not shown; with 1000 optimisation runs, 92.6% succeeded with their network start versus 78.3% random. | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/3D_printing | read in full: no (the sections General principles: Modeling, Printing and Finishing; the bioprinting and materials sections not read) | Says: most CAD programs produce STL files with errors (holes, face normals, self-intersections, noise shells, manifold errors, overhang issues) that need a "repair" step; STL "is not tailored for additive manufacturing" and creates large files for lattice and optimised parts, but remains the de facto format although a newer format (AMF, 2011) exists; the slicer converts the model into layers and G-code tailored to one machine; the stair-step effect depends on layer height. A secondary source. | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/G-code | read in full: yes (body through the end of the page, not the reference list) | Says: G-code dates from the 1950s MIT work and the 1963 standard; it "began as a limited language that lacked constructs such as loops, conditional operators, and programmer-declared variables", "just a way to connect the dots" where the programmer worked out the positions; many variants; "controller differences and incompatibility were mitigated" in the 2010s by post-processors in CAM programs; conversational programming bypasses G-code on some machines. | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Knitting_machine | read in full: yes (body, not references) | Says: in the 2010s industrial flatbed machines (Shima Seiki, Stoll) began knitting fully finished garments in one piece, Fast Retailing signed a deal in 2016 for a whole-garment factory, and "in 2026, multiple companies are using this technology to ... produce clothing made on-demand". Says nothing about how the programs are made. Contradicts my belief that whole-garment knitting was stalled. | new leaves: 1
- S7 | https://en.wikipedia.org/wiki/3D_bioprinting | read in full: no (the sections on process, post-printing and applications; not the whole page) | Says: "there has been little success in bioprinting of fully functional organs"; a bioprinted heart "must not only meet structural requirements, but also vascularization, mechanical load, and electrical signal propagation requirements"; limitations are "physiologically irrelevant morphology and unsuccessful histological evaluation methods". | new leaves: 1
- Title only (read in full: no (title only)): arXiv 2610.15301 "Design for Machinability: Topology Optimization for Subtractive Machining Using Trimmed Neural Fields", 2607.25326 "Functionally Grading the Slicing Process by Compiling Design Intent into Slicer Projects", 2610.20651 "Towards automatic digital garment assembly", 2610.34903 on inverse origami for curved surfaces.
- 4D printing page (https://en.wikipedia.org/wiki/4D_printing) read in part (first half: material families and the Gladman curvature model); no leaf drawn from it beyond what V-233 holds. FFF page and the arXiv list pages not read beyond titles.

## Value leaves
### V: Support-free multi-axis printing that takes any real-world model (open surfaces, shell-solid mixtures, non-manifold geometry) with a guarantee of collision-free motion and no change to the intended geometry
- topic: COMP.graphics.computational-fabrication
- wants: printer makers, makers of robot-arm printing cells, designers who model in artistic or reverse-engineering software
- state: works at toy scale
- worth: speculative: S1 says multi-axis printing reduces supports, improves surface quality and strength; no cost figure in the page
- model: designed
- obstacles: S1: existing pipelines need watertight solid input and repair "may alter the intended geometry"; no single geometric representation gives surface location, distance and solid-void information together; their hybrid neural field "cannot guarantee zero geometric loss" for sharp or small features, and the collision check is by sampled waypoints. Authors blame the geometry representation: design/computation.
- practice: manual repair of the model, then planar slicing with supports; research pipelines for multi-axis
- math: a representation with certified surface location and distance bounds for non-manifold input, and an exact collision test for a growing part
- mark: in source
- source: S1

### V: Printing without the per-model repair step: a pipeline that accepts any file a designer can export and produces a verified result
- topic: COMP.graphics.computational-fabrication
- wants: everyone who prints from CAD, scans or art models
- state: works at cost
- worth: speculative: removes hours per part; not quantified
- model: designed
- obstacles: S4: most CAD programs produce STL files with holes, flipped normals, self-intersections and non-manifold edges, so a "repair" step is needed; STL is a poor format for lattices (file size) yet remains de facto after a replacement (AMF) was proposed in 2011 (an adoption problem, not a design one); S1: repair can change the geometry. Mostly engineering and standards; the mathematical core is robust geometry processing on bad input.
- practice: automatic repair tools plus visual inspection
- math: robust slicing and inside-outside classification with proved behaviour on non-manifold input
- mark: in source
- source: S4, S1

### V: Specify an object by what it should be (a hardness field, a colour field, a stiffness target) and have it realised on any printer, with a stated error
- topic: COMP.graphics.computational-fabrication
- wants: makers of custom shoes, insoles, prosthetics, medical models, appearance-matched parts
- state: works at toy scale
- worth: speculative: S2 demonstrates CT-derived feet, brain and insole objects at tens of billions of samples; no market figure. Overlaps V-228 (one file on any printer) and V-227 (predicted stiffness matches measured), but S2 adds that the leading commercial route handles "only spatially uniform values" within one proprietary pipeline.
- model: fitted
- obstacles: S2: designs are coupled to printer-specific fractions and settings; translation from intent to settings is by "calibrated, empirical" mappings, so the error is not bounded in advance; each process realises the same attribute differently (material fractions versus foaming temperature). Authors name the coupling as the problem (design). The fitted mappings limit what an exact result can say.
- practice: per-printer calibration by test prints
- math: bounds on the realised property field given the calibration error and the process resolution
- mark: in source
- source: S2

### V: A fabrication instruction language whose programs have checkable meaning (tolerance, collision, material, timing), replacing G-code from 1963
- topic: COMP.graphics.computational-fabrication
- wants: manufacturers, machine builders, printer software makers
- state: works at cost
- worth: speculative: every CNC machine and 3D printer takes G-code; S5 calls it a way to "connect the dots"; no savings figure
- model: designed
- obstacles: S5: many variants and no loops or variables at the start; compatibility is patched by per-machine post-processors, not a common meaning; some machines bypass it with proprietary conversational modes. This is largely an industry-coordination obstacle, with a mathematical part (a language whose semantics a checker can verify). Overlaps V-228.
- practice: post-processors per machine; simulation of toolpaths in CAM software
- math: a verifiable semantics for toolpath programs so that collision-freedom and tolerance are properties a checker can prove before running
- mark: in source
- source: S5

### V: Whole-garment machine knitting where any 3D garment shape is converted automatically into a program the machine is guaranteed to run
- topic: COMP.graphics.computational-fabrication
- wants: garment makers, on-demand clothing brands
- state: works at cost
- worth: speculative: S6 says whole-garment knitting is in on-demand production in 2026 and Uniqlo's parent signed a factory deal in 2016
- model: designed
- obstacles: the page does not say how programs are made. From my memory of the literature (not read here): knitting programs for new shapes have been written largely by hand and compiling arbitrary surfaces into stitch and transfer sequences was shown on restricted classes only. If true the obstacle is design (a compiler with a guarantee), not hardware. I could not confirm this in the pages read.
- practice: expert programmers and vendor design software
- math: an existence-and-construction result: every surface in a stated class has a knit program using the machine's operations, with bounded transfers
- mark: own
- source: S6, prior

### V: Printed organs with a designed blood-vessel network that supplies every cell, printable at available resolution
- topic: COMP.graphics.computational-fabrication
- wants: transplant medicine and drug testing
- state: stalled
- worth: speculative: organ shortage is large; no figure from S7 (S7 states "little success in bioprinting of fully functional organs")
- model: designed
- obstacles: S7: organs "must not only meet structural requirements, but also vascularization, mechanical load, and electrical signal propagation requirements"; limits are "physiologically irrelevant morphology". These are mainly biology and cell survival. The design part, my idea: a vessel tree for a whole organ with guaranteed supply (every cell within diffusion distance), flow and pressure, and a minimum vessel diameter the printer can make. The page does not say design is the blocker; the attribution to design is mine.
- practice: simple tissues (ear, bladder) printed; vascularisation handled by cell self-organisation after printing
- math: space-filling vessel network generation with proved perfusion and printable radius bounds
- mark: own
- source: S7, prior

### V: Design optimisation that always returns a manufacturable lattice or structure, with the full trade-off (stiffness, heat, weight) mapped, not a single weighted answer
- topic: COMP.graphics.computational-fabrication
- wants: aerospace, medical-implant and heat-exchanger designers using printed lattices
- state: works at toy scale
- worth: speculative: S3 notes lattices give high specific stiffness and strength; no money figure
- model: designed
- obstacles: S3: after-the-fact checks alter the design; even the improved method fails 7.4% of optimisation runs and the old one 21.7%; most methods return one weighted answer. Overlaps V-144 and V-230; the new content is the stated failure rates. Design/computation.
- practice: weighted-sum optimisation then manual fixes; random restarts
- math: a guarantee that a manufacturability-constrained optimiser converges to a feasible design; coverage bound for the Pareto front
- mark: in source
- source: S3

## Impressions
The strongest computational-fabrication gap I read is in S1 and S2: both name representation as the problem (geometry that real models do not satisfy; intent that is tied to printer settings). A mathematical result about robust geometry and about bounds on realised properties would matter. The weakest leaves are the standards ones (S4, S5), where the obstacle is adoption. S6 contradicted my belief: whole-garment knitting is in production, so the open question is only whether programming it is automatic, which my sources do not answer. Because the search tool was unavailable I could not target stalled programmes with "why has X not worked" searches, and this unit is thinner than the others; a rerun with search would probably find more.

## Not covered
Support and scaffold design, closed-loop process control (held), printing of electronics and optics, concrete and building-scale printing, cutting and carving toolpaths in depth (title only), and any cost data.
