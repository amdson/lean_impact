# ENG.electronics.packaging-three-dimensional-integration: Packaging, three-dimensional integration and thermal design (value pass)

## Before reading
This topic is how separate chips are put together into one system: multi-chip packages with a silicon interposer (the "2.5D" design used in many data-centre processors), chiplets (small dies from possibly different makers assembled like parts), hybrid bonding (copper pads pressed directly onto copper pads at a few micrometres pitch), stacked memory (high-bandwidth memory), and the heat and warpage that come with it. The money is very large: the whole artificial-intelligence accelerator business depends on advanced packaging and stacked memory, and packaging has become the capacity bottleneck. Already held in the tree: V-132 (thermal and stress design rules guaranteed for stacked chips), V-284 (wafer-scale processors that tolerate any defect pattern) and V-286 (monolithic 3D logic with automatic placement). I do not repeat those. From memory, the stalled or lab-only capabilities are: an open marketplace of chiplets from many vendors that snap together (promised since around 2018, still mostly within one company's own parts); automatic design tools for chiplet systems (single-die tools are used and patched); testing of stacked parts before a bad die is locked in; fast and trustworthy thermal prediction for 3D stacks; embedded liquid cooling inside the chip (shown in the laboratory, not in products); and logic-on-logic stacking at fine pitch. I expected most of the barrier to be manufacturing process physics. The pages I read split it: the bonding process is process control, but the design side (tools, interfaces, test, thermal co-design) is where the authors repeatedly say "no tool exists".

## Sources
- S1 | https://arxiv.org/html/2411.04410v1 (Zhuang, Yu et al., "The Survey of Chiplet-based Integrated Architecture: An EDA perspective", ASP-DAC 2025) | read in full: no (abstract, introduction, the "future research" paragraphs at the end of the sections on design space exploration, partitioning, interconnect and routing, section 5 on challenges, and the conclusion read; the long method surveys skimmed) | the authors say commercial design tools built for single dies "do not adequately support chiplet-based architectures"; there is "no comprehensive platform that considers all relevant factors" (electrical, magnetic, thermal, mechanical); many single-point tools give no holistic view; the design rules for 2.5D differ from single-die rules and tools are not equipped for them; verification methods overlook chiplet communication. Design and tools | new leaves: 2
- S2 | https://arxiv.org/html/2311.16417 (Yang et al., "Challenges and Opportunities to Enable Large-Scale Computing via Heterogeneous Chiplets", ASP-DAC 2024) | read in full: yes (the whole article, security section skimmed and left out of the leaves because security is excluded) | different vendors use different die-to-die protocols and a unified one for all applications is hard to make; a hub chiplet that talks to two off-the-shelf chiplets pays the interface design cost twice; most listed interfaces have no fault-tolerance mechanism (table II); multi-chiplet systems deadlock even when each chiplet was verified alone; a bonded die cannot be detached without damage, so tests must precede assembly and the test-standards problem is "an open area for academia and industry"; the package analysis is hard in a marketplace; programming chiplet systems has several conflicting runtimes and it is "still an open question" which infrastructure fits. Design, standards and tools | new leaves: 5
- S3 | https://arxiv.org/pdf/2611.18713 (Woychik et al., "Technical Challenges for Ultra Fine Pitch Hybrid Bonding", IMAPS 2026) | read in full: no (abstract, introduction, the wafer-to-wafer versus die-to-wafer discussion, die thickness and overlay, and the metrology section and conclusion read; foundry-model section skimmed) | the authors name alignment tolerances (placement accuracy under 50 nanometres), surface flatness at the nanometre scale, copper dishing, void and edge delamination, and metrology; the answer they give is closed-loop inspection with machine learning. Process and equipment, mostly experiment and manufacturing | new leaves: 1
- S4 | https://arxiv.org/pdf/2608.26811 (Zhou, Zhou, Yue, "A review of simulation, measurement techniques, and development in chip thermal design", Acta Physica Sinica 2026, English translation) | read in full: no (abstract, introduction, sections 4 on bottlenecks, 5.3 and the conclusion read; the sections on phonon calculation and measurement techniques skimmed) | full-chip transient simulation of a 3D stack needs hundreds of millions of grid cells and takes hours to weeks; local prediction errors are 10 to 20 percent under dynamic loads; power-map and interface parameters are uncertain and inversion is noise-sensitive; microchannel liquid cooling reached about 3000 watts per square centimetre in the laboratory but is "not yet widely adopted" because of packaging, reliability, maintenance and cost; thermal design "still treated as a subsequent correction step". Mixed: computation and design process, with some physics (non-Fourier heat at the phonon scale) | new leaves: 3
- S5 | https://arxiv.org/abs/2606.22149 (Kottur et al., "Failure Analysis in Transition: An Industry Survey ...", 2026) | read in full: no (abstract only; the full text was not available as a page) | about 100 respondents; hybrid bonding rated the hardest new architecture to analyze (54 percent); 83 percent support data-standardization frameworks | new leaves: 0

## Value leaves
### V: A chiplet marketplace in which dies from different makers connect through interface adapters that are generated and proved correct, so a hub chip does not pay for each interface design again
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: system builders who want to buy dies instead of designing monolithic chips; smaller companies priced out of custom chips
- state: stalled
- worth: speculative: S2's table puts the design cycle at months and 1,000 to 1,000,000 dollars for chiplet integration against over one year and over 1,000,000 dollars for a monolithic chip, so cheap access is the claim; no market size given
- model: designed
- obstacles: S2 says vendors use different die-to-die protocols and a unified one for all applications is hard; a hub chiplet pays the interface cost twice for two protocols (design and coordination question, because several standards exist and no one wins). Bridge generation is a design question
- practice: hand-built bridges per pair of protocols; interface standard bodies (the table in S2 lists seven)
- math: a protocol bridge synthesised from the two interface specifications with a proof of deadlock freedom, ordering and error handling
- mark: in source
- source: S2

### V: Multi-chiplet networks that cannot deadlock when put together, from rules each vendor checks on its own chiplet
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: chiplet integrators; vendors of interposer networks
- state: works at toy scale
- worth: speculative: a deadlock found after packaging is a failed multi-million-dollar assembly
- model: designed
- obstacles: S2 states that multi-chiplet systems "are prone to have deadlock issues, even if each chiplet has been verified for functionality separately", from circular data dependencies across chiplets (design question). I believe composable deadlock-free routing rules exist in the literature (from memory; not checked), so the open part may be getting them adopted with the interface standards
- practice: restrict topologies and routing turns; fix by simulation of the whole system
- math: a local condition on each chiplet's boundary behaviour that implies deadlock freedom for every composition
- mark: in source
- source: S2

### V: Test of stacked and chiplet systems planned from a yield model: which dies to test before bonding, with how few test pins, so that bad dies are never locked into the stack
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: packaging houses and AI accelerator makers
- state: works at cost
- worth: speculative: packaging cost "can be comparable with designing a chip" because of low yield of complex packaging (S2, citing a report)
- model: fitted
- obstacles: a bonded die cannot be detached without damage, so repair after packaging is not possible; standards to cut the test pins and standardise the test interface are still wanted (S2: "an open area"); a reworkable die-to-wafer hybrid bonding process is cited in S3 as new work. Test economics is a design and planning question; the bonding rework is a process question
- practice: pre-bond test of each die, burn-in, selection by experience
- math: optimal test and stacking schedule under a stated per-die and per-bond yield model, with expected cost minimised exactly
- mark: in source
- source: S2, S3

### V: Compact, shareable models of a chiplet (electrical, thermal, test behaviour) that let a packaging team verify the assembled system without the full circuit data
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: package designers and chiplet buyers
- state: stalled
- worth: speculative: S2 notes that package and chiplet co-design analysis is hard to do in a marketplace because circuit data is withheld
- model: designed
- obstacles: S2 says vendors and customers need standard models that describe chiplet properties for fast simulation without detailed circuits. The secrecy motive is excluded here; the compact model also gives speed on its own. No agreed model format exists (coordination and design question)
- practice: full-netlist analysis inside one company; vendor datasheets otherwise
- math: model-order reduction with a proved error bound between the compact model and the full chiplet, composable under interconnection
- mark: in source
- source: S2

### V: Fast prediction of the full-chip transient temperature field of a 3D stack within hours, with a stated error bound, including heat transport at the nanometre scale
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: designers of stacked memory and logic; thermal teams at accelerator makers
- state: works at toy scale
- worth: speculative: S4 says local hotspot heat flux already exceeds 1000 watts per square centimetre and thermal management is a primary bottleneck of performance; faster iteration shortens each design cycle
- model: fitted
- obstacles: S4 blames the grid size (hundreds of millions of cells, hours to weeks), the gap between the scales where heat conduction obeys Fourier's law and where it does not (phonon scale), and uncertain material and interface parameters (computation and a physics model gap; partly physics). Local prediction errors 10 to 20 percent under dynamic loads (S4). This overlaps held V-132; the capability here is the prediction tool, not the design rule
- practice: finite element and thermal-circuit models, with lab validation by thermoreflectance
- math: reduced-order or multiscale thermal models with proved error bounds across the Fourier and non-Fourier regimes
- mark: in source
- source: S4

### V: Early-stage chiplet floorplanning that treats heat, wire length, power delivery and warpage in one search with a certificate of optimality
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: designers of 2.5D packages
- state: works at toy scale
- worth: speculative: S2 cites a thermal-aware placement reaching 20 percent lower peak temperature at no performance cost, so the headroom is real
- model: designed
- obstacles: S1 says there is "no comprehensive platform" and the design rules for chiplets differ from single-die rules; existing placers treat one or two goals each (design question). Learning-based placers appeared in the arXiv list (titles seen only: reinforcement learning, differentiable and surrogate placers) and give no certificate
- practice: simulated annealing, learning-based placers, hand floorplans
- math: exact or bounded-gap multi-objective placement for rectangles with heat coupling and wire cost
- mark: in source
- source: S1, S2

### V: Chiplet and stack interfaces with built-in lane repair, so that a few failed copper-pad connections do not kill the stack, allowing finer pitch than raw bonding yield permits
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: hybrid bonding users (memory stacks, logic on logic)
- state: works at toy scale
- worth: speculative: S3 says voids, edge delamination, alignment and defects limit yield at single-digit micrometre pitch; repair by design converts an unforgiving yield cliff into a margin
- model: designed
- obstacles: S2's table lists "N/A" for fault tolerance on most chiplet interfaces; only HBM (error-correcting code) and UCIe (retransmission) have any; spare-lane repair of bond opens is an old idea in stacked memory, but the optimal amount of spare for a given defect clustering is not given in the sources (design question; the pad process is physics and process, S3)
- practice: redundant through-silicon vias and spare lanes in memory stacks (from memory, not in the pages)
- math: lane-repair codes with a bound on stack yield for a stated defect clustering model, minimising spare pads
- mark: own
- source: S2, S3

### V: One program compiled to any mix of chiplets, with a stated, checkable meaning of the program and of the communication between chiplets
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: software teams on chiplet-based accelerators
- state: stalled
- worth: speculative: without a portable model each chiplet needs separate code (S2)
- model: designed
- obstacles: S2 says several runtimes may conflict, each accelerator has its own development environment and "it is still an open question" which unified infrastructure fits chiplet systems; SYCL, MLIR and mapping algorithms exist for parts. Design and software question; same pattern as held V-283 for neuromorphic chips
- practice: vendor runtimes, hand mapping of kernels
- math: a mapping and scheduling formalism with proved data-movement lower bounds across heterogeneous chiplets
- mark: in source
- source: S2

### V: Thermally safe run-time scheduling across chiplets with a proof that temperature limits hold without throttling throughput more than needed
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: operators of AI accelerators in packages
- state: works at cost
- worth: speculative: S2 says dynamic voltage and frequency scaling and run-time scheduling "sacrifice performance"
- model: fitted
- obstacles: needs a trusted thermal model (see the prediction leaf); control with guarantees is a design question
- practice: scheduling hot jobs on non-adjacent chiplets, throttling (S2)
- math: a scheduler for coupled thermal dynamics with a proved safe set and a bound on lost throughput
- mark: in source
- source: S2

### V: Liquid cooling channels built into the chip or interposer, laid out with the floorplan so that heat removal follows the hotspots and does not clog or starve a region
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: accelerator and stacked memory makers facing kilowatt-per-square-centimetre heat flux
- state: works at toy scale
- worth: speculative: S4 reports about 3000 watts per square centimetre removed at about 0.9 watts per square centimetre of pumping power in the laboratory
- model: designed
- obstacles: S4 lists pressure drop, clogging, integration with package fabrication, reliability, maintenance and cost; unstable liquid-gas interfaces in boiling designs (mostly process, reliability and cost). The channel network layout itself (geometry that equalises flow and temperature) is a design question the review asks to be co-optimised with chip and package
- practice: straight parallel channels; manual layouts
- math: a channel network layout with proved flow uniformity and maximum temperature bound given a power map
- mark: in source
- source: S4

### V: Recovery of the power map of a running chip from a few temperature sensors, with a proved error bound, so thermal models can be calibrated in the field
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: thermal teams calibrating stacked-die models
- state: works at toy scale
- worth: speculative: S4 shows inversion errors grow under thermal noise and that interface materials degrade with age; calibrated models are what the prediction leaf needs
- model: fitted
- obstacles: S4 says infrared, thermoreflectance and Raman each fail to give fine space and time resolution together (experimental) and inversion is noise-sensitive (an ill-posed inverse problem, a mathematical question)
- practice: Gaussian filtering of the inverted map (S4), embedded sensors
- math: stability bound for the steady-state and transient thermal inverse problem and optimal sensor placement
- mark: in source
- source: S4

## Impressions
The design-side statements in S1 and S2 are blunt: single-die tools do not handle chiplets, there is no tool that sees electrical, thermal and mechanical effects together, composition of verified parts still deadlocks, and the test and model standards are missing. These are the openings where a theorem (composable deadlock freedom, compact models with error bounds, optimal test scheduling, lane-repair yield bounds) would remove an obstacle the field names. The hybrid bonding paper (S3) is the opposite: it is about process control and flatness at nanometres, and its answer is data and machine learning, so that part is not a target. The thermal review (S4) mixes physics (phonon-scale heat) with computation; I believe the most promising mathematical angle there is certified reduced-order modelling. A surprise: the field seems to have less trouble with chiplet design than with chiplet verification and test, because a bad die cannot be removed. The chiplet marketplace has been talked of for years; I could not tell from these pages whether it stalled because of coordination or because of missing tools, so the first two leaves are partly coordination questions.

## Not covered
Not opened: the IEEE Heterogeneous Integration Roadmap thermal chapter (publisher site not allowed), the Siemens vendor posts, the benchmark and thermal papers whose titles I saw in the arXiv list. Not covered: through-silicon via stress, glass and organic substrates, silicon photonics co-packaging, power delivery for stacks, security of chiplets (excluded), and the foundry-capacity story. The full survey of failure analysis (S5) was not available.
