# CHEM.nano: Nanoscience and self-assembly (value pass)

## Before reading
This subfield designs matter from the bottom up: DNA-built nanostructures, particles that assemble themselves, nanoparticles made in solution, molecular motors, reaction networks that act as programs, patterning below what light-based lithography prints, atom-thin sheets, and (speculatively) machines that place single atoms. Money and welfare sit in four places. (1) Semiconductor patterning, a market of hundreds of billions of dollars a year, where cheaper or finer patterns are worth a great deal. (2) Drug delivery and diagnostics, where a programmed carrier or sensor would be worth billions. (3) Optics and energy materials (photonic crystals, catalysts, batteries) where nanoscale order sets performance. (4) Data storage in molecules. The held leaves (tile patterns, leak-free strand logic, patchy particles with a single product) are excluded. Unaided leaves I can think of: reaction-network compilers that run exactly on a small set of molecules; DNA storage codes matched to synthesis errors; defect-free block-copolymer patterning with a proved defect bound; a cheap way to make the many short strands DNA structures need; nanoparticle synthesis with a guaranteed size distribution; molecular motors that follow a designed cycle without stalling; moire/twisted 2D stacks designed for a target property; mechanosynthesis build sequences with a reliability guarantee; self-assembled photonic crystals with a complete bandgap; nanofabrication by writing with many parallel probes; molecular robots that sort or carry cargo; origami-based drug carriers with designed release.

## Sources
- S1 | https://www.nature.com/articles/laban.1410 and related results (2017 gram-scale DNA origami, 2025 long-staple design) | scale-up cost of DNA structures; staple synthesis is the bottleneck | new leaves: 1
- S2 | patent and arXiv 2409.00955 results on mechanosynthesis | atomically precise manufacturing: narrow reaction set, reliability, no general method | new leaves: 1
- S3 | semiengineering.com "what happened to DSA" and related | directed self-assembly of block copolymers lost to extreme-ultraviolet lithography on defect rate | new leaves: 2
- S4 | Caltech theses (Srinivas 2015, Johnson 2020), DNA31 proceedings | reaction-network compilation to strand displacement, rate variability, strand-count limits | new leaves: 2
- S5 | arxiv.org/abs/2211.05552, biorxiv 770032 | DNA data storage cost and error-correcting codes | new leaves: 1
- S6 | Chem Soc Rev 2021 d0cs00706d and Penn 2017 diamond crystal | colloidal photonic crystals with complete bandgap; defects and cracks | new leaves: 1

## Value leaves
### V: Directed self-assembly of block copolymers with a provable defect rate low enough for chip patterning
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: chip makers, who could print finer lines or repair stochastic defects of extreme-ultraviolet lithography at lower cost
- state: stalled
- worth: speculative: chip patterning cost is tens of billions of dollars a year; even a few percent saving in the finest layers is billions
- model: designed (guide-pattern geometry and polymer parameters determine which defect modes are stable)
- obstacles: defect rate never met node requirements (physics of free-energy barriers mixed with design of the guide pattern); line roughness; competing technology improved
- practice: defect inspection and process tuning per fab; reaches parts per million at best, not the parts per billion needed
- math: a bound on defect free energy as a function of guide geometry, and guide designs that make defects thermodynamically unstable
- mark: in source
- source: S3

### V: Low-cost mass production of DNA-built nanostructures through designs that need few or enzyme-made short strands
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: drug-delivery and diagnostics companies, nanophotonics makers
- state: works at toy scale (gram scale shown; cost about 23 euros per milligram in 2017)
- worth: speculative: at cents per milligram DNA carriers become pharmaceutical-scale materials; cost today blocks use as a bulk material
- model: designed
- obstacles: short staple strands are chemically synthesized (cost design question: fewer, longer, or enzymatically copied strands); folding yield at large scale (design and experiment)
- practice: bulk scaffold production by phage; staples bought by the base
- math: designs of a target shape using the fewest distinct strands, or strands that can be copied by rolling circle amplification, with a proved folding guarantee
- mark: in source
- source: S1

### V: Compiling any specified reaction network into a small set of real molecules that follows it exactly
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: biosensor and smart-therapeutic developers who want chemical programs (concentration-sensing, oscillators, classifiers) inside a test tube or cell
- state: works at toy scale
- worth: speculative: a programmable chemical controller for point-of-care diagnostics; market in the billions
- model: designed (but rate constants are fitted, varying over an order of magnitude per gate)
- obstacles: implementations need many extra fuel molecules; a thesis shows some desirable properties together are impossible for general networks with two-strand complexes (design/theory); rate variation (experiment)
- practice: trial and error tuning of gate concentrations
- math: compilation with provable trajectory closeness and minimal fuel; impossibility and possibility results on what is implementable
- mark: in source
- source: S4

### V: Molecular classifiers that read many marker concentrations and decide, with a stated error bound
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: diagnostic and cell-targeting therapy developers (cancer-cell recognition by marker pattern)
- state: works at toy scale
- worth: speculative: precision-targeted therapies where a cell is killed only if a combination of markers is present
- model: designed
- obstacles: noise in concentrations and leaks (design: error bound on decision); delivery (experiment, outside model)
- practice: empirical tuning against cell lines
- math: sample-complexity and robustness theory for chemical neural networks and thresholds
- mark: own
- source: prior

### V: Error-correcting codes for molecular data storage matched to synthesis and sequencing errors
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: archives, cloud storage firms; data kept for centuries with near zero energy
- state: works at toy scale
- worth: archive storage is a market of tens of billions of dollars; today around 500 to 12,000 dollars per megabyte versus about 15 dollars per terabyte for tape
- model: designed (channel model of insertion, deletion, substitution errors) but fitted noise statistics
- obstacles: write cost is mostly chemistry (physics); redundancy overhead from codes is a design question; systematic synthesis errors that more reads cannot fix
- practice: redundancy of many copies, sequencing depth
- math: codes for insertion/deletion channels with near-optimal rate; capacity of the shuffled-strand channel
- mark: in source
- source: S5

### V: Self-assembled photonic crystals with a complete bandgap, large and crack free
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: optical computing and light-trapping makers (solar cells, lasers, filters)
- state: works at toy scale (small diamond crystals made 2017)
- worth: speculative: a light-controlling material class (optical chips, efficient LEDs); market in the billions
- model: designed
- obstacles: defects and cracks during growth (kinetics, design of assembly pathway); drying (experiment)
- practice: sedimentation and annealing; defect engineering
- math: assembly pathway designs with a nucleation guarantee for a chosen crystal; relates to but differs from the held single-product leaf (here the target is a large crystal, not a finite cluster)
- mark: in source
- source: S6

### V: Atomically precise manufacturing with a reliable build sequence for a chosen structure
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: electronics and materials makers (quantum devices, perfect catalysts, nanoscale parts)
- state: stalled
- worth: speculative: if it worked, it is a new manufacturing class; today demonstrations cover a few elements and surface reactions
- model: designed (tool tip chemistry and build sequences) but fitted energetics
- obstacles: reliability over many reactions, feedstock and surface not separated (design); heat dissipation and feasibility doubts (physics)
- practice: single-atom manipulation by scanning probes, slow and by hand
- math: build-sequence search with per-step error budget and recoverability guarantees; checked against a physical reaction model
- mark: in source
- source: S2

### V: Nanoparticle synthesis recipes with a guaranteed narrow size and shape distribution
- topic: CHEM.nano.nanoparticle-synthesis
- wants: catalyst, display (quantum dot), and medical imaging makers; batch-to-batch variation is a main cost
- state: works at cost for a few materials; stalled for most
- worth: speculative: quantum-dot and catalyst yields; billions in display and chemical industry
- model: fitted (nucleation and growth rates)
- obstacles: nucleation is stochastic and sensitive to mixing (physics); control law for reactors is a design question
- practice: recipe trial and error, flow reactors with feedback
- math: control of population-balance equations to a target distribution
- mark: own
- source: prior

### V: Molecular motors and walkers that follow a designed cycle without stalling, so they can carry cargo over a long track
- topic: CHEM.nano.molecular-machines-and-motors
- wants: molecular sorting, drug delivery, nanoscale assembly lines
- state: works at toy scale
- worth: speculative: programmable molecular factories; unmeasured
- model: designed
- obstacles: walker detachment and stalling after few steps (design: track and fuel scheme); thermal noise (physics)
- practice: ad hoc chemical redesign
- math: a track-and-fuel design with proved processivity (expected steps before failure) under a stochastic model
- mark: own
- source: prior

### V: Molecular robots that sort or assemble cargo by a stated rule, with proved correctness
- topic: CHEM.nano.molecular-machines-and-motors
- wants: researchers building DNA-based sorting and assembly lines
- state: works at toy scale
- worth: speculative: small
- model: designed
- obstacles: error rates per step (design); slow speed (experiment)
- practice: demonstrations of a few steps
- math: collective-robot protocols with error bound
- mark: own
- source: prior

### V: Twisted stacks of atom-thin sheets designed to a target electronic property
- topic: CHEM.nano.two-dimensional-materials
- wants: electronics and quantum device makers
- state: works at toy scale
- worth: speculative: new materials such as superconductors on demand; unpriced
- model: fitted (tight-binding fits to first-principles)
- obstacles: angle control and cleanliness (experiment); design search for the stack (design)
- practice: trial stacking by hand
- math: guarantee from a continuum model about flat bands as a function of angle and layers
- mark: own
- source: prior

### V: Many-probe parallel writing of nanostructures with a scheduling guarantee on throughput and error
- topic: CHEM.nano.nanofabrication-beyond-lithography
- wants: makers of masks and small-batch chips
- state: stalled (probe lithography never reached production throughput)
- worth: speculative: mask writing is a billion-dollar market
- model: designed
- obstacles: wear and drift of probes (physics); path planning and error compensation (design)
- practice: calibration per tool
- math: scheduling and control with proved error propagation
- mark: own
- source: prior

### V: Folding shapes of programmed DNA or RNA with a proved single stable target (design rule for folding without competing structures)
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: makers of RNA devices and DNA carriers
- state: works at toy scale
- worth: speculative: more reliable yield lowers cost of every origami carrier
- model: designed (energy model fitted)
- obstacles: misfolded competing structures (design; energy model accuracy is fit)
- practice: thermal annealing and trial and error
- math: sequence design problems with guaranteed unique minimum-energy fold; computational hardness
- mark: own
- source: prior

## Impressions
The strongest leaves have a model that really governs the object: reaction networks, codes for molecular storage, build sequences, and defect bounds for polymer patterning. Many nanoscale failures are blamed on defects that come from competing structures, which is a design question, and that suits proofs. Where physics dominates (heat, thermodynamics of atomic placement, nucleation noise) a mathematical result would help little. Several leaves are close to held ones, which is expected in this field; I kept only those with a different product or customer. The field is thin on large dollar numbers: only semiconductor patterning and data storage have clear markets. Block-copolymer patterning is the largest.

## Not covered
Biomedical use of nanoparticles (delivery effects in the body), metrology, nanotoxicology, and energy storage nanomaterials. Pricing for the molecular carrier and 2D materials leaves is not sourced.
