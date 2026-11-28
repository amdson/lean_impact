# CHEM.nano.nanofabrication-beyond-lithography: Nanofabrication beyond lithography (value pass)

## Before reading
This topic is about making shapes and patterns at the scale of nanometres by means other than light shone through a mask: writing with a beam of electrons or ions, writing with a sharp tip (scanning probe lithography), growing material only where wanted (area-selective deposition), printing a three-dimensional object by beam-induced deposition from a gas, and stamping. The money is in two places. In chips, patterns below about 10 nanometres are made today by repeated exposure and etching steps whose errors add up, and by extreme ultraviolet machines costing hundreds of millions of dollars each. In specialised devices (sensors, quantum devices, photonics, magnetic and superconducting structures), a direct-write tool that makes any shape at the nanoscale would be valuable even if slow. Already held for this topic: block-copolymer directed self-assembly (V-032), many-probe parallel writing with a scheduling guarantee (V-043), a computer built from flawed nanowires (V-185), nanotube logic (V-186) and nanoimprint (V-190), with V-194 about compiling a layout into a fabrication sequence in a neighbouring topic. So I looked for what these leave out. Before reading, I could think of these stalled or laboratory-only capabilities: (a) maskless multi-beam electron lithography at wafer speed (the Dutch firm Mapper Lithography attempted this and went bankrupt in 2018, as I recall); (b) probe-array data storage (IBM's Millipede, abandoned); (c) area-selective deposition that gives the bottom-up patterning chipmakers want; (d) printing a designed three-dimensional nano-object where the writing path is computed from a model; (e) direct-write tools that run without an expert (tip wear, drift); (f) a full-chip mask-design method that returns masks which can really be written; (g) pure metal and good superconductors from beam-induced deposition; (h) per-probe individually different patterns on a thousand-probe array. The test is whether a designed model governs the system and practitioners blame design.

## Sources
- S1 | https://arxiv.org/pdf/2510.17356 (A computational study for screening high-selectivity inhibitors in area-selective atomic layer deposition on amorphous surfaces, Seoul National University and Samsung, Oct 2025) | read in full: no (read abstract, the whole introduction and the conclusion; skipped methods and results) | authors say: beyond the 10 nm node, multipatterning raises cost and "alignment precision requirements", raising edge-placement error and yield loss; area-selective deposition would deposit only where wanted; but "inhibitor development continues to depend heavily on labor-intensive trial-and-error methods", prediction by acid-base rules "rarely provide[s] universally predictive" guidance, and DFT on perfect crystals gave barriers of about 1 electron volt for reactions that happen at 150 degrees Celsius on real amorphous films. Selectivity between oxide and nitride is "challenging" because the head groups react almost the same way. Design (chemical) and modelling questions | new leaves: 1
- S2 | https://arxiv.org/pdf/1505.01260 (Advanced scanning probe lithography, review, 2014 to 2015) | read in full: no (read abstract, the whole of "Challenges in nanoscale lithography", the large-area patterning section and the whole Outlook; skipped the sections on individual methods) | authors say: throughput of maskless tools falls with resolution by a power law; electron-beam writing at single-digit nanometres runs at about 1 square micrometre per hour; thermal scanning probe writing reaches 10 nm resolution at 10^4 to 10^5 square micrometres per hour; a 64 by 64 cantilever array "would lead to a throughput increase by a factor of more than 4000"; the open problems are "parallelization and tip lifetime", with "engineering tasks" for the cantilever arrays and "a solution of the wiring problem" (at least three terminals per cantilever); only a five-tip parallel array had been run in a commercial instrument; "closed-loop lithography" may give tools "which operate autonomously". Engineering and design | new leaves: 2
- S3 | https://arxiv.org/pdf/1709.05835 (Focused electron beam induced deposition meets materials science, review, 2017) | read in full: no (read abstract, introduction, section 8 on three-dimensional structures in full including the simulation part, and the concluding remarks; skimmed section headings for the rest) | authors say: fabricating "even moderately complex 3D shapes is not straightforward"; full simulation "is still a far way to go" because the process spans femtoseconds to seconds and fractions of a nanometre to micrometres; molecular dynamics reaches only microseconds; the working approach combines a Monte Carlo electron model with a reaction-diffusion model of the gas on the growing surface (first simulation-guided 3D printing by Fowlkes and Plank, 2016); open items are shape control, larger arrays and combining materials, and "a FEBID process still has to be developed that yields a homogeneous superconducting material" well on the superconducting side; long-term stability of sensors is unknown | new leaves: 2
- S4 | https://arxiv.org/pdf/2610.05443 (New dimensions in magnetism and superconductivity via 3D nanoprinting with focused electron and ion beams, review, 2026) | read in full: no (read abstract, introduction start, the whole challenges section and the whole future perspectives; skipped the physics sections) | authors say: feature enlargement as the structure builds up needs "new procedures compensating for these cumulative interactions, at the cost of more complex algorithms and computational running times"; the challenge is feasible solutions that "do not compromise the current workflow's efficiency"; techniques are "inherently slow" and so far used for lithography-mask repair and microscope tips; interconnected 3D devices face "parasitic deposition and inhomogeneous growth with height"; reproducibility between instruments is a problem; remaining carbon content changes the elastic constants "by several orders of magnitude" | new leaves: 1 (confirms and updates S3)
- S5 | https://arxiv.org/pdf/2411.07311 (GPU-accelerated inverse lithography towards high quality curvy mask generation, NVIDIA, 2024) | read in full: no (read abstract, introduction, notation and conclusion; skipped the algorithm and experiments) | authors say: free-form (curved) masks improve the printed image but "mask shops struggle to produce these complex free-form masks"; "a major challenge ... is mask rule checking, an area currently under development by foundries and EDA vendors"; common workaround is to approximate the mask with rectangles, "sacrific[ing] some of the optimality". Design and computation | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Maskless_lithography and https://en.wikipedia.org/wiki/Millipede_memory | read in full: yes for the text parts of both (not the navigation boxes) | Maskless page: "throughput targets exceeding 10 wafers per hour still need to be met" and Tb-scale data handling "needs to be developed"; Mapper Lithography (created at Delft in 2000) went bankrupt in 2018 and was acquired by ASML; DARPA and NIST reduced support. Millipede page: probe storage with 1,024 then 4,096 probes, demonstrated 2003 and 2005 at 200 to 800 Gbit per square inch; "no commercial product" because hard drives and flash improved faster. Wikipedia, not a primary source | new leaves: 2
- S7 | search summary only (computable.nl and SPIE abstracts on Mapper: planned 13,260 beams for 10 wafers per hour per unit; earlier reported half a wafer per hour with overhead) | read in full: no (search summary) | the summary says the search did not confirm the cause of the failure | new leaves: 0

Something a page contradicted: I believed Millipede failed for engineering reasons. S6 says its failure was competition, because hard drives and flash density rose faster. The probe-array engineering problems (wiring, tip wear) are listed as unsolved only in S2's lithography use, not as the reason for Millipede's end.

## Value leaves
### V: Area-selective deposition: a layer that grows only on chosen surfaces, with the selectivity worked out from the inhibitor molecule's design and not found by trial
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chipmakers (3D flash memory, gate-all-around transistors), who today pay for several repeated expose-and-etch cycles
- state: works at toy scale (a few chemistries with limited selectivity; oxide versus nitride especially hard)
- worth: speculative but concrete: fewer patterning steps and lower edge-placement error at sub-10 nm; S1 gives the reason, not a figure; unpriced
- model: designed (the surface chemistry model); fitted in part because the amorphous surface is modelled statistically
- obstacles: amorphous surfaces have disordered reactive sites, so crystal models mispredict (S1, a modelling question); "minimal differences in reaction mechanisms" between the two target surfaces (S1, chemistry); selectivity at low temperature costs long process times (S1, chemistry and cost)
- practice: inhibitors screened by experiment and adapted from older deposition chemicals; density-functional calculations now being used to rank them
- math: a model of the distribution of reactive sites on an amorphous surface from which one can bound the fraction of unprotected sites, hence a bound on mis-nucleation per area; none exists that I saw
- mark: in source
- source: S1

### V: Writing probes whose pattern stays correct as the tip wears, with a tool that runs without an expert
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: users of scanning probe lithography for prototyping (2D materials, polymers, proteins); mask and imprint-master makers
- state: works at toy scale (closed-loop writing demonstrated; tip lifetime improved but not yet adequate for square-centimetre patterns, S2)
- worth: speculative: opens the one flexible direct-write tool that reads as it writes to everyday prototyping; unpriced
- model: designed for the target; the tip state is estimated (fitted)
- obstacles: "tip lifetime" and "reproducibility" (S2, partly physics of wear and partly a control-design question of compensating it); parallel operation of only five tips in a commercial instrument (S2)
- practice: skilled operators; replace the tip; closed-loop lithography frameworks in the lab
- math: a control law and estimator that keeps the printed feature within a stated tolerance given a bound on tip-shape change, using the instrument's own readout
- mark: in source
- source: S2

### V: Thousands of probes in one array, each writing a different pattern, with the wiring and control problem solved
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: the same users, and companies needing masks or imprint masters at 10^8 square micrometres per hour (S2's figure for 64 by 64 thermal probes)
- state: stalled (Millipede ran 4,096 probes for storage in 2005 and was dropped for market reasons, S6; only passive arrays replicate one pattern, 55,000 levers, S2)
- worth: speculative: throughput factor over 4000 for the same resolution (S2); unpriced
- model: designed
- obstacles: at least three electrical terminals per lever to read and write independently, so wiring does not scale (S2, design, "can be solved ... as demonstrated in Millipede"); tip lifetime across the array (S2); the market that funded Millipede vanished (S6, adoption). Note overlap with V-043, which asks for a scheduling guarantee; this leaf is the missing hardware design underneath it
- practice: linear arrays of about 30 thermal cantilevers expected in a commercial instrument (S2)
- math: a wiring and addressing scheme for N probes needing O(log N) or constant lines per probe with proved independent control; time-multiplexing with a bound on crosstalk
- mark: in source
- source: S2, S6

### V: A multi-beam electron writer that exposes a chip wafer in minutes without a mask, at the resolution used for advanced chips
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chipmakers for low-volume and prototype chips; mask-cost savings from multipatterning (S6)
- state: abandoned (Mapper Lithography, planned about 13,000 beams for 10 wafers per hour per unit, reported half a wafer per hour with overhead in an earlier paper; bankrupt in 2018; S6, S7). Others still work on multi-beam mask writers
- worth: speculative: a mask-free route for low-volume chips; the market is chip production, tens of billions of dollars of masks per year (unsourced)
- model: designed (beam, resist and data-path models), partly fitted
- obstacles: resolution versus throughput set by "sustainable beam current and resist sensitivity" (S2, mostly physics); the data path must handle Tb-scale pattern data (S6, a design question); beam-to-beam stability of thousands of beams (own, guess); commercial failure may be about money, not design (S7 summary says the cause was not confirmed)
- practice: single-beam and variable-shaped-beam writers for masks; multi-beam mask writers exist
- math: dose correction and data-path scheduling with a proved error bound for thousands of coupled beams; pattern compression with bounded error. I judge these secondary: the main obstacle is physics
- mark: in source
- source: S2, S6, S7

### V: A printing path for a designed three-dimensional nano-object, computed from a model so the object comes out the size and shape intended
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: researchers and device makers in nanomagnetism, superconducting circuits and optics wanting 3D shapes
- state: works at toy scale (simulation-guided printing of chosen shapes since 2016; "even moderately complex 3D shapes" not straightforward, S3)
- worth: speculative: 3D nanodevices that cannot be made by flat lithography; unpriced
- model: designed (a Monte Carlo electron model plus a reaction-diffusion equation for the gas on the growing surface; simplified under stationary assumptions)
- obstacles: as the structure grows the interaction volume changes and features swell, and fixing this needs "more complex algorithms and computational running times" (S4, a computational design question); the full multi-scale process "is still a far way to go" (S3); parasitic deposition on interconnected shapes (S4, physics and process); purity (chemistry)
- practice: pattern files made by software tools and corrected by hand; hybrid: print a scaffold then coat it with a clean film by atomic layer deposition (S3, S4)
- math: a fast inverse solver from target shape to dwell-time map with a proved shape error bound under the simplified growth model; exactness of the model is the limit
- mark: in source
- source: S3, S4

### V: Beam-written metal and superconducting structures of the purity and composition the design assumes
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: sensor and quantum-device makers
- state: works at toy scale (carbon-rich granular metal; "a homogeneous superconducting material" far from the insulating side is still to be developed, S3)
- worth: speculative; unpriced
- model: fitted
- obstacles: carbon from the precursor; the elastic constants vary by orders of magnitude with the carbon ratio (S4); reproducibility between instruments and groups (S4); long-term ageing of granular deposits "not much has been worked on" (S3). I record this plainly: it is chemistry and experiment, not a design question
- practice: purification by post-growth treatment, heating or laser assistance
- math: none seen
- mark: in source
- source: S3, S4

### V: Full-chip curved-mask design that returns masks a mask shop can actually write, checked against mask rules before writing
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chip makers and software vendors for computational lithography; this is a way to push existing light-based patterning further, so it borders the topic's "beyond lithography" framing
- state: works at toy scale (open benchmark clips; scaling to full chips is future work, S5)
- worth: speculative: better printed images and wider process windows without new tools; unpriced
- model: designed (an optical imaging model; approximate)
- obstacles: "mask rule checking" for curved shapes is "under development" (S5, design); mask-writing time and cost for free-form shapes; a rectangle approximation loses optimality (S5)
- practice: pixel-based optimisation then post-hoc approximation by rectangles
- math: optimisation with provable satisfaction of curvature, width and area rules; differentiable morphological operators are the approach in S5 but with no guarantee
- mark: in source
- source: S5

### V: A multi-step plan (patterning, selective growth, etching) for a chosen layout whose accumulated edge-placement error is bounded by design
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chip makers; this is the requirement S1 states as the reason for bottom-up methods
- state: not demonstrated; today each step is tuned by trial
- worth: speculative: yield of sub-10 nm chips; unpriced
- model: designed
- obstacles: the cumulative error from repeated alignment and etch steps (S1); self-aligned processes help but each is custom (own)
- practice: process engineers tune each step with monitoring and feedback
- math: an error-accumulation theorem for self-aligned process flows, giving the worst-case edge placement error from the per-step bounds; overlaps with V-194, which compiles layouts to fabrication sequences
- mark: own
- source: S1

## Impressions
- The best candidates are the 3D printing path (S3 and S4 both ask for a computational method that is fast and accurate), the wiring design for probe arrays (a named unsolved design problem under an exactly modelled system), and area-selective deposition (a clear industrial need where design is now by trial).
- Several leaves are weaker because the stopping problem is physics or economics: multi-beam electron writing (beam current, resist), material purity (chemistry), and the end of Millipede (the market).
- The multi-beam writer is an example of an abandoned programme where I could not find an authoritative statement of why it failed. Only a trade-journal summary was available, and it did not confirm the cause. I would not build on it without reading the SPIE papers.
- V-043 in the tree asks for a scheduling guarantee on many-probe writing. S2 says the unsolved part is the wiring and the tip life, so the hardware design is more binding than the schedule.
- The 2026 review (S4) confirms that the 2017 review's open items (shape fidelity, speed, purity) are still open nine years later.

## Not covered
Nanoimprint and block-copolymer self-assembly (held), dip-pen and polymer-pen arrays in detail, helium and neon ion beams, two-photon lithography, EUV stochastic defects (I found only unrelated titles), atomic-scale writing, laser direct write, nanotransfer printing.
