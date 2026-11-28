# Leads: ACM-computer-graphics (ACM 10010147.10010371), run1

Retrieved 2026-11-25. All sources were downloaded and read as text (pdftotext) unless marked. Dates of sources are given; any source over three years old (before 2023-11) has its problem statuses flagged "status needs checking".

## 1. Leads

Source shorthands (all in my download folder, retrieved this run):
- KRIV = Krivanek, "Open Problems and Research Directions", SIGGRAPH 2018 course notes, https://cgg.mff.cuni.cz/~jaroslav/papers/2018-archvizcourse/slides/07-krivanek-research-notes.pdf (2018)
- ZHU = Zhu, "Survey: Machine Learning in Production Rendering", https://arxiv.org/pdf/2005.12518 (2020)
- GDR = Hua et al., "A Survey on Gradient-Domain Rendering", Eurographics STAR 2019, https://cs.uwaterloo.ca/~thachisu/gdr_survey.pdf, section 8
- CHER = Cherchi, Pellacini, Attene, Livesu, "Interactive and Robust Mesh Booleans", https://arxiv.org/pdf/2205.14151 (2022)
- LEVY = Levy, "Exact predicates, exact constructions and combinatorics for mesh CSG", https://arxiv.org/pdf/2405.12949 (v2 June 2025)
- NDC = "An Introduction to Neural Data Compression", https://arxiv.org/pdf/2202.06533 (2022)
- HARM = Harmon et al., "Asynchronous Contact Mechanics", CACM research highlight, https://www.cs.columbia.edu/cg/pdfs/p102-harmon.pdf (2012; only the first page text was extractable)
- KHR = Khronos, "Vulkan Introduces Roadmap 2026 and New Descriptor Heap Extension", https://www.khronos.org/news/permalink/vulkan-introduces-roadmap-2026-and-new-descriptor-heap-extension (Jan 2026; only the opening paragraph was extractable from the downloaded HTML)

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-CG-001 | Rendering | named problem | near-formal: "the ultimate light transport algorithm challenge": render a Cornell Box at least as fast as a unidirectional path tracer, yet render complex scenes (caustics, volumes, hair, many lights) with no artifacts, no user parameters, interactively and progressively. Class = scenes, measure = time to given error vs path tracing. Status needs checking (2018). | KRIV slide 2 | 2026-11-25 | |
| L-CG-002 | Rendering | term | "lightweight robustness": robust handling of complex light transport (caustics) without overhead in common cases, selective automatic use of advanced sampling techniques | KRIV slide 16 (cites Grittmann et al. 2018 "lightweight photon mapping") | 2026-11-25 | |
| L-CG-003 | Rendering | term | "brute-force robustness" (bidirectional path tracing, VCM: many sampling techniques combined "just in case", overhead in simple scenes) | KRIV slides 12, 15 | 2026-11-25 | |
| L-CG-004 | Rendering | named problem | near-formal: "robust online adaptivity": adaptive sampling in light transport that does not fail when early samples are few and noisy; author says it needs "theoretical frameworks to underpin adaptive algorithms"; Bayesian-inference view proposed. Status needs checking (2018). | KRIV "Direction: robust online adaptivity" (cites Vevoda et al. 2018) | 2026-11-25 | |
| L-CG-005 | Rendering | named problem | near-formal: Metropolis light transport "uneven convergence", poor global exploration of path space; challenge to find all highlights/paths so MLT could become the ultimate algorithm. Status needs checking (2018). | KRIV MLT slides (cites Jakob and Marschner 2012, Kelemen et al. 2002, Sik et al. 2016 "Metropolised VCM") | 2026-11-25 | |
| L-CG-006 | Rendering | named problem | near-formal: path guiding "does not fail gracefully"; "cold start of online methods" and "generalization capability of offline methods" can "reduce or even erase the gain over vanilla path tracing". Status needs checking (2018, 2020). | KRIV path guiding slides; ZHU section 6 | 2026-11-25 | |
| L-CG-007 | Rendering | named problem | "designing a cheaper, faster, and more generic shift mapping remains an open problem" (gradient-domain rendering; random replay, reconnection, half-vector copy, manifold exploration, none robust and cheap enough). Status needs checking (2019). | GDR section 8.1 | 2026-11-25 | |
| L-CG-008 | Rendering | named problem | near-formal: unbiased transmittance (delta tracking) in gradient-domain volumetric rendering; offset-path probabilities cannot be evaluated in closed form, so MIS needs density approximations. Status needs checking (2019). | GDR section 8.1 (cites Novak et al. 2018 [NGHJ18] for delta tracking) | 2026-11-25 | |
| L-CG-009 | Rendering | named problem | BSDF classification for shift mapping (roughness threshold breaks for spatially varying roughness, multi-component and programmable-shader BSDFs); "unclear whether shift mapping can be performed with ... programmable shaders". Status needs checking (2019). | GDR section 8.2 | 2026-11-25 | |
| L-CG-010 | Rendering | named problem | near-formal: need for a light transport benchmark with objective evaluation, because "the publication process itself cannot ensure objective evaluation"; modelled on CVPR-style benchmarks. | KRIV benchmark slides (2018) | 2026-11-25 | |
| L-CG-011 | Rendering | named problem | Neural denoisers "can fail in some particular cases such as regions of hair, fur, or small bumped shiny surfaces"; generalizability unresolved; ML-generated "rare artifacts which are even harder to remove" matter for film. Status needs checking (2020). | ZHU section 6 | 2026-11-25 | |
| L-CG-012 | Rendering | scale | Production use: guiding enabled only for some difficult indirect cases in Frozen 2 and Alita: Battle Angel; "gain over vanilla path tracing is marginal for easy lighting conditions". Place to look for render-cost figures. | ZHU section 4 | 2026-11-25 | |
| L-CG-013 | Rendering | adopter | Film studios (Disney, Pixar and others) adopt denoising and path guiding in production renderers; "adopted by multiple studios" | ZHU section 6 | 2026-11-25 | |
| L-CG-014 | Rendering | adopter | Chaos Group (V-Ray; Krivanek's affiliation): Bayesian adaptive direct-illumination sampling "will become the default direct illumination solver" per the slide; check which renderer. Production renderers are "packed with" special-purpose sampling tricks (J. Hanika, Weta: "collection of special purpose sampling algorithms"). | KRIV slides 4, adaptivity slide | 2026-11-25 | |
| L-CG-015 | Rendering | people | Krivanek (Charles University / Render Legion / Chaos), Hachisuka, Jakob, Mueller, Vorba, Sik, Hanika (Weta), Grittmann: authors of the light-transport open problems | KRIV, GDR, ZHU reference lists | 2026-11-25 | |
| L-CG-016 | Rendering | citation | Veach and Guibas 1995 (multiple importance sampling); Kajiya 1986; Pharr 2018 ACM TOG editorial on production rendering: baseline of today's renderers ("fundamental blocks all pre-2000") | KRIV slide 3 | 2026-11-25 | |
| L-CG-017 | Rendering | citation | Vorba et al. 2014 (path guiding via ML) and Mueller et al. 2017 (practical path guiding) | KRIV, ZHU, GDR reference lists | 2026-11-25 | |
| L-CG-018 | Rendering | citation | Georgiev et al. 2012 and Hachisuka et al. 2012 (vertex connection and merging) and Sik et al. 2016 (Metropolised VCM) | KRIV slides 14-15 and MLT slides | 2026-11-25 | |
| L-CG-019 | Rendering | citation | Novak et al. 2018, Monte Carlo methods for volumetric light transport simulation (Eurographics STAR; its own open-problems section was not read: download refused) | cited as [NGHJ18] in GDR section 8.1; URL https://cs.dartmouth.edu/wjarosz/publications/novak18monte.pdf (refused) | 2026-11-25 | |
| L-CG-020 | Rendering | source | Pixar "Path-Traced Movies" Foundations and Trends survey (ongoing challenges section): not read, download returned HTML not PDF | https://graphics.pixar.com/library/PathTracedMovies/paper.pdf [snippet, search result only] | 2026-11-25 | |
| L-CG-021 | Rendering | source | "Are We Done with Raytracing" SIGGRAPH 2019 course (open problems in real-time ray tracing for games), not read | https://www.realtimerendering.com/raytracing/siggraph2019/Are_We_Done_with_Raytracing.pdf [snippet] | 2026-11-25 | |
| L-CG-022 | Shape modeling | named problem | near-formal: mesh Booleans/CSG that are both exact (robust) and as fast as floating point: exact methods "40 to 100 times slower" than double precision; CHER claims first interactive exact-robust method. Class = triangle soups, measure = time. Status partly closed 2022. | LEVY section 1, CHER abstract and section 2 | 2026-11-25 | |
| L-CG-023 | Shape modeling | named problem | near-formal: "Is it possible to derive an algorithm with the same performance and more guarantees?" than the floating-point OpenSCAD "manifold" kernel, which "does not always output a correct result, it does very often, at a spectacular speed" (rarely over 1s per CSG). Source dated June 2025. | LEVY section 4 (conclusions, future work) | 2026-11-25 | |
| L-CG-024 | Shape modeling | named problem | near-formal: missing "snap rounding" algorithm that converts exact intersection coordinates to floating point preserving topology (no new intersections); "the main missing component". June 2025. | LEVY section 4 (cites refs [9, 51]) | 2026-11-25 | |
| L-CG-025 | Shape modeling | named problem | near-formal: robust cascaded Booleans: after each Boolean exact coordinates are snapped to floats, "no guarantees on the result can be given" for chained operations; also scalability above 200K triangles interactive. 2022. | CHER section 7.1 | 2026-11-25 | |
| L-CG-026 | Shape modeling | term | "Weiler model" / "3D arrangement"; "co-refinement"; "indirect predicates"; "arithmetic filters"; "symbolic perturbation"; "mesh arrangements"; "integer-only coordinates" methods (50x-100x faster, restricted input) | LEVY abstract and section 4; CHER section 2 | 2026-11-25 | |
| L-CG-027 | Shape modeling | citation | Attene 2020 "Indirect Predicates for Geometric Constructions" (CAD 126); Hu et al. 2018 and 2020 (TetWild/fast tetrahedral arrangement, floating point "with no formal guarantees"); Cherchi et al. 2020 "Fast and Robust Mesh Arrangements using Floating-point Arithmetic" (TOG 39(6)); Diazzi and Attene 2021 "Convex polyhedral meshing for robust solid modeling" | LEVY refs; CHER refs and section 2 | 2026-11-25 | |
| L-CG-028 | Shape modeling | citation | Shewchuk adaptive-precision arithmetic expansions; Devillers and Preparata 1998 (probabilistic analysis of arithmetic filters); Levy 2016 "Predicate Construction Kit (PCK)" | LEVY section 1 and refs; CHER refs | 2026-11-25 | |
| L-CG-029 | Shape modeling | adopter | Blender (Boolean modifier), libigl, CGAL exact kernel, Cork, OpenSCAD manifold kernel: tools that would swap Boolean kernels if one were exact and fast; Cork failures shown in CHER Fig. 3 | CHER sections 1-2, Fig. 3; LEVY section 4 | 2026-11-25 | |
| L-CG-030 | Shape modeling | source | Thingi10K and ThingiCSG datasets as the test sets for mesh intersection/CSG; benchmark target for any verified algorithm | LEVY abstract and section 4 | 2026-11-25 | |
| L-CG-031 | Animation | named problem | near-formal: contact and collision simulation (cloth, deformables) with provable "safety" (no interpenetration), "correctness" (causality, conservation), and "progress" (finishes in finite time) "even in the discrete setting of a computer". Status needs checking (2012). | HARM section 1 (first page) | 2026-11-25 | |
| L-CG-032 | Animation | term | "asynchronous contact mechanics" / "asynchronous variational integrators" (AVI): collisions treated when they occur, penetration-free at arbitrary speeds | HARM Figure 1 and section 1 | 2026-11-25 | |
| L-CG-033 | Animation | citation | Harmon, Vouga, Smith, Tamstorf, Grinspun, Asynchronous contact mechanics (SIGGRAPH 2009, CACM 2012). Walt Disney Animation Studios co-author (Tamstorf): adopter lead for simulation guarantees in film. | HARM title block | 2026-11-25 | |
| L-CG-034 | Animation | source | SIGGRAPH course "Contact and friction simulation for computer graphics" (contact as complementarity problem); Bender et al. 2014 position-based dynamics survey; Bournemouth 2022 PBD state-of-the-art | https://history.siggraph.org/?p=126442 ; https://animation.rwth-aachen.de/media/papers/2014-CGF-Position_Based_Survey.pdf ; https://eprints.bournemouth.ac.uk/38303/1/State-of-the-art%20Improvements%20and%20Applications%20of%20Position%20Based%20Dynamics_v11_05_12_2022.pdf [snippet only, not read] | 2026-11-25 | |
| L-CG-035 | Image compression | named problem | near-formal: neural codecs: "computational complexity, which stands in the way of the wider adoption"; need to meet mobile latency/power/hardware limits "at a much lower computation budget" while still beating traditional codecs. Class = image test sets, measure = BD-rate at stated MACs/latency. 2022. | NDC section 4 (Discussion and Open Problems) | 2026-11-25 | |
| L-CG-036 | Image compression | named problem | Sender and receiver "must agree on the exact same probabilities for entropy coding"; floating-point round-off and non-deterministic GPU operations break decoding; integer-arithmetic solution cited (Balle et al.). Candidate: determinism of learned entropy models across hardware. 2022. | NDC section 3.3 (near line 1796 of text) | 2026-11-25 | |
| L-CG-037 | Image compression | named problem | "no loss has yet emerged which can be trusted to reliably judge the perceptual quality of reconstructions"; objective functions, realism vs distortion. Likely fails checker test part 3 (missing specification, not guarantee). 2022. | NDC section 4 | 2026-11-25 | |
| L-CG-038 | Image compression | named problem | Compression without quantization: reverse channel coding; "open questions include the design of efficient coding schemes and the impact ... compared to ... quantization"; also optimality gap of neural coders versus "theoretical performance limits". 2022. | NDC section 4 (cites refs [186], [211], [199]) | 2026-11-25 | |
| L-CG-039 | Image compression | named problem | "risk of miscommunication": realistic low-bit-rate reconstructions may misrepresent semantic content. Needs a definition, probably not near-formal. 2022. | NDC section 4 | 2026-11-25 | |
| L-CG-040 | Image compression | citation | Balle et al., integer-arithmetic entropy models for cross-platform determinism (ref [13] of NDC); Challenge on Learned Image Compression (compression.cc), 2021 | NDC section 3.3, section 4 | 2026-11-25 | |
| L-CG-041 | Image compression | source | JPEG AI / MPEG VCM standardization (Huang and Wu 2024 survey, Entropy 26(5) 357); Jamil et al. learning-driven lossy compression survey (arXiv 2201.09240) | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11120525/ ; https://ar5iv.labs.arxiv.org/html/2201.09240 [snippet only, not read] | 2026-11-25 | |
| L-CG-042 | Image compression | adopter | ISO/IEC JPEG and ITU-T (JPEG AI standard), MPEG (Video Coding for Machines): bodies that would adopt a learned codec with specified decoder determinism | search-result snippet of Huang and Wu 2024 | 2026-11-25 | |
| L-CG-043 | Graphics systems and interfaces | scale | Vulkan Roadmap 2026 Milestone: capabilities made mandatory for drivers on desktops, consoles, mid-to-high-end phones; new VK_EXT_descriptor_heap meant to replace descriptor sets. A place for hardware/API-spec facts; no formal-spec problem seen. | KHR (Jan 2026, opening paragraph read); extra detail [snippet] from search results (Phoronix) | 2026-11-25 | |
| L-CG-044 | Graphics systems and interfaces | adopter | Khronos Vulkan Working Group and GPU driver vendors; LunarG SDK (Roadmap 2026 profile in SDK 1.4.341) | KHR; LunarG item [snippet] | 2026-11-25 | |
| L-CG-045 | Graphics systems and interfaces | source | Khronos 2026 shader survey: shader debugging and profiling the #1 pain point (53% of respondents); glTF 2.1 and KHR_gaussian_splatting extension (release candidate) | https://www.khronos.org/news/archives/2026/07 and Phoronix glTF 2.1 page (blocked by a challenge page) [snippet only] | 2026-11-25 | |
| L-CG-046 | Image manipulation | named problem | Denoising: failures on hair, fur, small bumped shiny surfaces; "bias-variance trade-offs"; production adoption as a preview/final-frame filter. Linked to L-CG-011. | ZHU sections 3 and 6 | 2026-11-25 | |
| L-CG-047 | Image manipulation | named problem | Poisson (screened) reconstruction in gradient-domain rendering: "usually sensitive" to gradient noise; "Better Reconstruction" listed as open problem. Status needs checking (2019). | GDR section 8.1 | 2026-11-25 | |
| L-CG-048 | Image manipulation | citation | Rousselle et al. 2011-2013 (denoising for Monte Carlo rendering), Bitterli et al. 2016, Kalantari and Sen 2013: denoising line | KRIV slide 4; ZHU reference list | 2026-11-25 | |

## 2. Coverage by child area

Row counts (verified against the table above): Rendering 21 (L-CG-001 to 021), Shape modeling 9 (022 to 030), Animation 4 (031 to 034), Image compression 8 (035 to 042), Graphics systems and interfaces 3 (043 to 045), Image manipulation 3 (046 to 048). Total 48.

| Child area | Documents read bearing on it | Leads | Status |
|---|---|---|---|
| Rendering | KRIV, ZHU, GDR | 21 | covered |
| Shape modeling | CHER, LEVY | 9 | covered |
| Animation | HARM (first page only) | 4 | touched |
| Image compression | NDC | 8 | covered |
| Graphics systems and interfaces | KHR (opening paragraph only) | 3 | touched |
| Image manipulation | ZHU, GDR (denoising, reconstruction) | 3 | touched |

Counts by kind (table counted): named problem 21 (incl. near-formal), citation 9, adopter 5, source 6, term 4, scale 2, people 1. Total 48.

## 3. Documents read

Own text (downloaded, pdftotext or HTML stripped):
1. KRIV, 2018, whole deck and notes, grep and read of all research-direction slides.
2. ZHU, 2020, sections 4 and 6 and abstract.
3. GDR, 2019, section 8 (open problems, implementation issues) and sections touching shift mapping.
4. CHER, 2022, abstract, introduction, state of the art, section 7.1.
5. LEVY, 2025 (v2), abstract, section 1.1, section 4 conclusions and future work.
6. NDC, 2022, sections 3.3 and the whole "Discussion and Open Problems" chapter.
7. HARM, 2012, first page only (the PDF text extracted to 41 lines; the remaining pages were not extractable).
8. KHR, Jan 2026, only the one-paragraph announcement text was retrievable from the HTML.

Documents found but not read: Novak et al. 2018 volumetric STAR (download refused, returned HTML); Pixar path-traced movies survey (returned HTML, not a PDF); Phoronix glTF 2.1 and Vulkan roadmap pages (bot challenge page, not worked around); Khronos shader survey page; Huang and Wu 2024 learned image compression survey; Jamil et al. arXiv 2201.09240; SIGGRAPH contact and friction course; Bender 2014 PBD survey; "Are We Done with Raytracing" 2019; Kokyuroku 1641 robustness review (2009).

## 4. Not reached

With more budget: (a) Animation: read a recent survey of intersection-free (barrier-based, IPC-style) simulation and character-animation/skinning, and the rest of HARM; (b) Image manipulation: image editing, inpainting, texture synthesis, color management; no document read; (c) Graphics systems: read Vulkan/SPIR-V/glTF/OpenUSD specs, shader compiler conformance (CTS) material, GPU driver test-suite reports, and the Khronos shader survey; (d) Shape modeling: subdivision, mesh generation, implicit surface and SDF conversion, boundary representation CAD kernels, and geometry-processing surveys; (e) Rendering: Novak 2018 and Pixar survey for volumetric and production sections; real-time ray tracing, BVH build, texture compression (ASTC/BC) and level-of-detail. Image compression: standard-codec material (JPEG XL, AVIF) and the JPEG AI standard text.

## 5. Yield signal

Moderate. The clearest checker-test candidates are in shape modeling (exact-and-fast mesh Boolean/CSG kernels with a guarantee, snap rounding with topological guarantees, guaranteed cascaded Booleans, all with stated test sets and a named adopter population in CAD and DCC tools) and in learned image compression (bit-exact deterministic entropy decoding across hardware; a complexity-bounded codec with a rate target), plus contact simulation with provable safety/progress. The rendering problems (robust light transport, shift mappings, adaptive sampling) are mostly algorithm-design questions stated informally, with the sources naming practicality (overhead, graceful failure, benchmarks) rather than a missing proof, so many fail checker part 3 or need a measure invented. Distinct candidate (object, property) categories seen: about 8 (mesh Boolean kernels exact+fast; snap rounding topology preservation; cascaded Booleans; contact simulation safety/progress; learned-codec entropy-decoder determinism; neural codec complexity bound; light-transport estimator robustness; gradient-domain transmittance unbiasedness). Strongest: mesh Boolean/snap rounding, and codec determinism. Confidence moderate for rendering, shape modeling and compression (two to three own-text sources each); low for animation, graphics systems and image manipulation (barely read).

## 6. Run stats

- Start time 15:56:49.
- End time: 15:59:32.
- Web searches: 6.
- Downloads: 11 curl requests (7 in the first batch plus one HTML page, then 3).
- Summarising fetches: 0.
- Failed or refused: 3 (Novak 2018 returned HTML, Pixar returned HTML, Phoronix returned a bot challenge); none circumvented.
- Documents read in their own text: 8 (two of them only partially).
