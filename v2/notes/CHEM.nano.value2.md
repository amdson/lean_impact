# CHEM.nano: Nanoscience and self-assembly (value pass)

## Before reading
This subfield builds things from the bottom up: DNA structures, particles that assemble, molecules wired as electronic parts, nanotubes and nanowires, and printing of patterns below what light can print. Its money lies in (1) chips, a market of hundreds of billions of dollars a year, where any successor to silicon transistors, memory or patterning is worth a great deal; (2) drug delivery and sensing; (3) optics and energy materials. The first round covered tile patterns, reaction-network compilers, DNA storage codes, block-copolymer patterning, mechanosynthesis and similar. It missed the large stalled programs of nanoelectronics from 1998 to 2010. Stalled or abandoned capabilities I can think of, by topic. DNA nanotechnology: DNA-templated wires and circuits (metallized origami gives granular wires, resistivity 100 to 1000 times bulk); algorithmic assembly of large defect-free patterns; origami as a bulk material. Colloids: designed assembly of large crystals; reconfigurable matter. Nanoparticle synthesis: wafer-scale ordered particle arrays. Molecular machines: molecular assembly lines. Molecular programming: chemical controllers inside cells. Nanofabrication: nanoimprint lithography (the cheap-copy printer for chips, never adopted for logic because of defects and alignment); directed assembly; nanowire and nanotube circuits; crossbar architectures with a molecular switch at each crossing (Hewlett-Packard "Teramac" line); self-assembled memory; programmable matter (claytronics). Two-dimensional materials: circuits from sheet transistors. Atomically precise manufacturing: build sequences. Above all, one theme: the dream of making huge numbers of imperfect, randomly placed nanoparts and still obtaining a working computer by design (defect-tolerant architecture, compiled per chip).

## Sources
- S1 | https://arxiv.org/pdf/1612.03481 (Vilan, Aswal, Cahen, large-area molecular electronics review) | read in full: yes (text extracted from PDF; read introduction, contacts, hierarchy and design sections in full, skimmed the transport-modeling sections) | stopping it: wiring molecules to the outside world (fragile molecules, diffusion through the layer, electrode roughness), no strategy to combine different molecular units in a pre-planned way ("the challenge of hierarchy"); authors call the wiring problem "fundamental", at the heart of bottom-up nanotechnology; a mix of experiment and absence of integration design | new leaves: 2
- S2 | https://arxiv.org/pdf/2509.00947 (2025 review of carbon nanotube transistors) | read in full: yes (text extracted; read sections on purity, placement, yield economics and conclusion in full) | stopping it: at chip scale metallic tubes must be below about one in a million, six nines, but best sorting gives four nines; the field instead relies on defect-tolerant layout (DREAM); yield model does not yet capture correlated placement defects; safety rules for powders | new leaves: 2
- S3 | https://www.eet.bme.hu/~mizsei/Nanoelektronika,%20nanotechnol%c3%b3gia/Nanoelektronika/nanowirelog.pdf (Snider, Kuekes, Hogg, Williams, "Nanoelectronic architectures", 2005) | read in full: yes (text extracted; read introduction, crossbar, defect-tolerance and compilation sections) | stopping it: defects so numerous that discarding chips is uneconomic, so every chip has to be mapped around its own defect table; authors name compiler search difficulty, rewrites of the same logic function mapping differently onto defects, and the tradeoff between allowed defect rate and manufacturing cost; design questions | new leaves: 2
- S4 | https://arxiv.org/pdf/2105.00807 (Kuzyk, Jungmann, Acuna, Liu, DNA origami for nanophotonics) | read in full: yes (text extracted; read the outlook section and challenge passages, skimmed the rest) | stopping it: cost of large-scale fabrication; metal particles arranged on origami; labeling and in-cell use are named as roadblocks | new leaves: 1
- S5 | https://arxiv.org/pdf/1611.04465 (Bayat, Strukov et al., memristor crossbar networks with imperfect components) | read in full: no (opened, read abstract and defect sections) | stopping it: imperfect devices, tuned per chip; the memristor crossbar survived by moving to neural networks that tolerate errors | new leaves: 0
- S6 | search results only: pubs.rsc.org Quo vadis unimolecular electronics (page blocked, 403); pmc articles on DNA origami metallization (blocked); engineering.com and CACM on claytronics (blocked or snippet) | read in full: no | stopping it: silicon scaling outran molecular electronics and funding; origami metallization stability, selectivity, anchoring; catoms need power, bonding and heat handling at small scale; sources mostly 2005 to 2012 | new leaves: 3
- S7 | search results: nanoimprint reviews (SPIE, De Gruyter 2017) and self-assembly pathway papers (arXiv 1502.01351, 1712.01315, 1407.2505) | read in full: no | stopping it: defectivity, overlay under 4 nm, throughput, mask life; for pathway design "limited understanding of kinetically trapped multicomponent structures" | new leaves: 2

## Value leaves
### V: A computer built from billions of randomly flawed nanowire or molecular switches, made working by compiling the circuit around each chip's own defect map
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chip makers; anyone who could use nanoscale density without nanoscale lithography
- state: abandoned (Hewlett-Packard crossbar and molecular-switch program 2000 to 2010; 15 percent defective junctions in the 8 by 8 prototype; the memristor survived only as memory and neural-network hardware)
- worth: speculative: a density gain of 10 to 100 times on any layer, at a fraction of lithography cost; a share of a market of hundreds of billions of dollars
- model: designed (circuit as logic function mapped to a grid with a defect table)
- obstacles: no mapping with guaranteed success below a stated defect rate; compiler search is a hard combinatorial problem and results depend on how the same function is rewritten (design questions, S3); testing every junction to build the defect table at scale (design plus experiment)
- practice: per-chip testing and simulated compilation of a 3-bit adder and a 4-bit microprocessor; spare 50 percent wires and codes for address decoders
- math: threshold theorems for mapping circuits onto random defective grids (a sharp defect rate below which mapping succeeds with high probability, found by a fast algorithm), plus test-light decoders
- mark: in source
- source: S3

### V: Nanotube transistor logic that works from nanotubes only four nines pure, with a proved yield at a billion transistors
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chip makers seeking a successor to silicon scaling; flexible and radio electronics makers
- state: works at toy scale (a 16-bit microprocessor 2019; wafer-scale demonstration; no volume product)
- worth: speculative: if yield holds, a post-silicon logic class; chip market hundreds of billions of dollars a year
- model: designed
- obstacles: six-nines purity needed versus four-nines available (S2: strict hardware purity "economically unfeasible"); layout trick (DREAM) covers only shorts, and the yield formula does not capture correlated placement defects (design question); placement by dielectrophoresis; bias-instability reliability data (experiment)
- practice: sort the tubes, test dies, tune layouts by hand
- math: a layout library and yield theory that tolerate metallic tubes, misaligned and missing tubes together, with a closed-form yield and no per-wafer tuning
- mark: in source
- source: S2

### V: Molecular electronic circuits: combining different molecular parts in a planned order and wiring them reliably
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: makers of low-power sensors and memory; builders of bottom-up circuits
- state: stalled (half a century of work; authors say molecular electronics "has not (yet) developed into technologies")
- worth: speculative: ultimate density and low power; unpriced, but the stalled program once drew public investment in the hundreds of millions of dollars
- model: fitted (generic transport fits such as single-level tunneling with transition-voltage analysis)
- obstacles: wiring fragile molecules to outside electrodes, diffusion through the layer, roughness (S1 calls this fundamental, partly experiment); "challenge of hierarchy": no way to combine different units in a predetermined manner, so working integrated circuits of even a few junctions are "extremely scarce" (design question, S1); silicon scaling outran it (S6, economics)
- practice: single junction testing; scanning-probe placement by hand
- math: none seen for the contacts; an assembly design (which parts can be addressed, in what order, by chemistry) with a proof of unique wiring could help the hierarchy obstacle
- mark: in source
- source: S1

### V: Electronic circuits grown on DNA templates: continuous metal wires and designed wiring on a folded DNA board
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: nanoelectronics researchers; makers of sub-10-nanometre interconnect or sensors
- state: stalled (granular wires, 100 to 1000 times bulk resistivity; stability of origami during plating)
- worth: speculative: sub-lithographic wiring at low cost; unpriced
- model: designed (the shape) with fitted plating chemistry
- obstacles: origami breaks down in plating baths, selectivity for small shapes, anchoring to surfaces (search snippets, ACS Nano 2011 and later; experiment mostly); no design rule for which shapes survive metallization and stay continuous (design)
- practice: seed particles then electroless plating by trial and error; best average height 32 nanometres
- math: none seen for plating; a design problem is a shape-and-seed layout giving a connected wire with proved growth, plus integration by wafer placement of origami
- mark: in source
- source: S6

### V: Large crystals and devices built from many different self-assembling parts with high yield, by designing the assembly pathway rather than the bonds
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: makers of photonic materials, metamaterials, and origami-based plasmonic devices
- state: works at toy scale
- worth: speculative: any programmed nanostructure becomes cheap to make if yield is predicted; unpriced
- model: designed
- obstacles: strong designed bonds cause kinetic traps; hierarchical schemes are sensitive to undesigned bonds; the field has "limited understanding" of trapped multicomponent assemblies (S7, design question)
- practice: slow cooling and trial and error; yield measured per structure
- math: nucleation-pathway design rules with a proved yield for many species; related to held leaves but about large heterogeneous targets
- mark: in source
- source: S7

### V: Cheap copying of nanostructure patterns by stamping (nanoimprint) with defect rates low enough for logic chips
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chip makers (memory first, logic never), patterned-media and optics makers
- state: stalled (adopted in flash memory only; logic needs lower defects than memory because memory has redundancy)
- worth: $ hundreds of millions to billions a year in tool and mask costs; a stamp process is claimed several times cheaper per layer than extreme-ultraviolet light (claim of vendors, not checked)
- model: designed (resist fluid filling, mask life, overlay error budget)
- obstacles: defectivity from particles, overlay under 4 nm at 3 sigma needing correction of higher-order distortion, throughput of 80 wafers per hour, mask life (S7; defects are experiment, overlay correction is control design)
- practice: tool cleanliness, per-wafer distortion correction
- math: control and error-budget theory for template-to-wafer correction of distortion; proved defect propagation from mask copying
- mark: in source
- source: S7

### V: Matter that changes shape on command, made of millions of tiny identical units with a reconfiguration plan that provably works
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: speculative: tooling, medical and display makers; later, shape-changing products
- state: stalled (the claytronics project at Carnegie Mellon 2002 to about 2012 and DARPA study 2005 to 2006; prototypes not fully functional)
- worth: speculative: a new class of manufacturing; unpriced
- model: designed (unit rules and reconfiguration algorithms)
- obstacles: units must shrink while keeping power, communication and bonding, and "the physics changes" as units shrink (S6, physics); software for self-reconfiguration is reviewed as still unsettled (design)
- practice: robots of inches across move in small groups
- math: distributed reconfiguration algorithms with proved completion time and no deadlock, for units with local sensing and a stated failure rate
- mark: in source
- source: S6

### V: Memory and logic made by self-assembly that is tested, addressed and repaired without external reading of every part
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: chip makers and storage makers
- state: abandoned (molecular memory and self-assembled address decoders of the early 2000s)
- worth: speculative: memory density at no lithography cost; storage market tens of billions of dollars
- model: designed
- obstacles: random wiring of address lines, every junction needs testing (design, S3); few teams remain
- practice: error-correcting codes on address lines; HP 2005 added 50 percent more wires as insurance
- math: random coding of nanowire addresses with a proved minimum address length and success probability
- mark: own
- source: S3

### V: DNA-origami and molecular components placed on a chip at scale with positions checked by design, enabling optical and sensing chips
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: nanophotonics, single-molecule sensing and chip makers
- state: works at toy scale
- worth: speculative: sensors and emitters at fixed spacing; unpriced
- model: designed
- obstacles: cost of large-scale fabrication and low material efficiency per component (S4); wafer-scale placement still emerging (experiment); in-cell use limited by labeling stoichiometry
- practice: bulk production of strands by biotech methods lowers cost; origami treated as a prototyping tool
- math: none seen; a placement-yield theory could set required binding strengths
- mark: in source
- source: S4

### V: Compile a nanoscale part layout into a fabrication sequence tested only in simulation before any mask or particle is made
- topic: CHEM.nano.two-dimensional-materials
- wants: makers of layered-sheet circuits and moire devices
- state: works at toy scale
- worth: speculative: shorter development of beyond-silicon devices; unpriced
- model: fitted
- obstacles: contamination and angle control (experiment); no compiler (design)
- practice: hand stacking
- math: none seen
- mark: own
- source: prior

## Impressions
The strongest new region is the stalled nanoelectronics era. Its failures were blamed by its own authors on defects and integration, which are design questions: how to get a correct computation from a random, flawed fabric (S3), and how to combine different molecular parts in a planned order (S1). The nanotube case (S2) shows what survives: a defect-tolerant layout plus good-enough sorting made a working microprocessor, but a six-nines gap remains and the yield formula lacks correlated defects. A threshold-style theorem (defect rate below which mapping provably succeeds) is the clearest place where mathematics looks decisive. Where physics dominates (contact chemistry, shrinking of catoms, plating stability, mask particles) a result would not help. The crossbar program ended less because of mathematics than because silicon scaling won; value now depends on whether a lithography-free path becomes needed. Surprise: the HP papers already posed the compile-around-defects problem as combinatorial search and left the success threshold open.

## Not covered
Nanoparticle synthesis, molecular machines and 2D materials were not searched this round beyond the first round. Self-assembled memory has only a thin own leaf; one source (Quo vadis unimolecular electronics) was blocked. The memristor product history was not found. Dollar figures for most leaves are speculative. DSA and nanoimprint were not read in full.
