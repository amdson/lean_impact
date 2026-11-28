# CHEM.soft.block-copolymers-and-directed-self-assem: Block copolymers and directed self-assembly (value pass)

## Before reading
A block copolymer is a chain made of two or more stretches ("blocks") of different chemistry joined end to end. Because the blocks dislike each other but cannot separate, the melt arranges itself into regular patterns a few to a few tens of nanometres across: stacked sheets (lamellae), cylinders, spheres, interlocking networks (gyroid) and complex sphere packings (Frank-Kasper phases). The designed things are the chain (block lengths, composition, architecture, blends of several chains), the pattern that guides the assembly on a surface (a "template" or "guide") and the anneal (heating, solvent vapour, zone heating) that lets the pattern order. The model is polymer self-consistent field theory (a mean-field calculation of the equilibrium pattern from the chain model), so exact statements about the model carry over to the made object when equilibrium is reached. Value: using the patterns as a printing mask in chip making ("directed self-assembly", DSA), and as membranes, electrolytes and photonic structures. Held already: V-048 (guide pattern with provably defect-free lines and holes), V-049 (architecture and blend design for target nanostructures, including rare phases, from the chain model), V-032 (the chip-patterning version). Before reading I expected these gaps: (1) turning an arbitrary chip layout into a guide plus one blend recipe; (2) making defects go away kinetically, not just making them energetically unfavourable; (3) complex phases predicted by theory but never made; (4) high-interaction-strength chains that orient upright with a quick anneal; (5) designing a chain for a macroscopic property as well as a pattern; (6) quantifying a defect rate so low (about one per 100 square centimetres, a figure from S5) that it cannot be measured directly. Worth is not weighed by market size, as asked.

## Sources
- S1 | https://arxiv.org/pdf/2510.02715 (Zhou, Shen, Song, Dong, Li, Li, "Fully automated inverse co-optimization of templates and block copolymer blending recipes for DSA lithography", Fudan, Oct 2025) | read in full: partly (abstract, introduction, conclusions; method and result sections not read) | the authors say designing a template for several holes is hard because of the huge parameter space and costly experiments, that "whether the resulting pattern meets the required precision specifications cannot be fully guaranteed" (a neat diblock cannot make patterns far from its bulk behaviour), that optimisation sometimes sacrifices the template's manufacturability, that a single blend recipe is wanted for the whole layout because the wafer is coated once, and that a blend of two diblocks has wide tunable windows. A design question, tested only in simulation, up to five holes. | new leaves: 2
- S2 | https://arxiv.org/pdf/2504.07834 (Liao and Jayaraman, "Inverse design of block polymer materials with desired nanoscale structure and macroscale properties", Delaware, Apr 2025) | read in full: partly (abstract, introduction, the tensile-strength case study end, conclusions; the first case study and methods were skimmed only) | the authors say polymer design is a long-standing challenge because the number of design variables explodes, that inverse problems are "ill-posed (or weakly conditioned) and may not have unique solutions", that macroscale properties depend on chain design and morphology "coupled in ways not known a priori", and that only single-objective optimisation is done so far. Done by molecular dynamics with chains placed in a chosen pattern; fitted, not exact. | new leaves: 1
- S3 | https://arxiv.org/pdf/2112.09615 (Bochkov and Gibou, "A non-parametric shape optimization approach for solving inverse problems in directed self-assembly of block copolymers", Dec 2021) | read in full: yes except the numerical-methods and example sections | the authors give exact sensitivities (adjoint method) of the misfit between wanted and actual pattern to the guide's shape in self-consistent field theory, and state that the algorithm "does not guarantee whether such morphologies are energetically preferred in these geometries", competing morphologies being left to future work. A design and mathematics question, the certificate is missing. | new leaves: 1
- S4 | https://arxiv.org/pdf/2108.13878 (Xie, Li, Shi, "Binary blends of diblock copolymers: an efficient route to complex spherical packing phases", McMaster, Aug 2021) | read in full: partly (abstract, introduction, conclusion; phase-diagram sections not read) | the authors say the Frank-Kasper A15 and sigma and the Laves C14 and C15 phases can be stabilised by adding a longer, A-rich diblock to an asymmetric host, but that Laves phases "have not been found to be stable in diblock copolymer melts" because they need large volume exchange between domains. Theory only (self-consistent field calculations); status in 2021, may have moved since. | new leaves: 1
- S5 | https://www.osti.gov/pages/servlets/purl/1487452 (Hur, Thapar, Ramirez-Hernandez, Nealey, de Pablo, "Defect annihilation pathways in directed assembly of lamellar block copolymer thin films") | read in full: partly (abstract, introduction, conclusions; methods and figures not read) | the authors say defects "represent an important roadblock towards adoption", that commercial use needs "on the order of one defect per 100 cm2", that the common defect is an edge dislocation dipole, and that dipoles separated by several lamellae need net barriers of tens of kBT (a few kBT for a tight pair), a dipole may be kinetically trapped depending on where it sits relative to the guide stripes, and that pathways depend on the exact location of the defects. Physics of a kinetic process with a guide-design handle. | new leaves: 2
- S6 | search summaries only (read in full: no (search summary)): patents on high-chi block copolymers (US 9982097, 9768059, 10734239, 11078337 and others) for perpendicular orientation, top coats and slow kinetics; the simulation study of zone annealing and templating (PMC5507907); the patent on calibration of DSA models with programmed defects (US 10586013). | new leaves: 2 (flagged below)
- Not opened: the semiengineering.com and Springer sources behind V-032 and V-048, so the history of industry adoption of DSA is not re-checked here.

## Value leaves
### V: A compiler from an arbitrary chip layout (holes and lines) to a guide pattern plus one blend recipe for the whole wafer, with the guide writable by the lithography tool
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: chip makers; this is the design-tool half of DSA
- state: works at toy scale
- worth: speculative: makes DSA usable for general layouts, not single holes
- model: designed
- obstacles: S1 shows co-optimisation of template and blend for up to five holes by Bayesian optimisation, notes that the single blend must serve all grouped patterns because the wafer is coated once, that high precision can cost manufacturability, and that precision "cannot be fully guaranteed"; S3 gives exact adjoint gradients but no guarantee the target morphology is the energetically preferred one. Design question (the algorithm and its certificate); nothing in S1 or S3 is tested against a real wafer.
- practice: trial templates in simulation, then test wafers (S1: each experiment needs template fabrication, spin coating, annealing, characterisation and pattern transfer)
- math: constrained shape optimisation under a manufacturability limit (curvature bound) with a global recipe, plus a certificate that no competing pattern has lower free energy
- mark: in source
- source: S1, S3

### V: A certificate, computed with a guide design, that the wanted pattern has lower free energy than every competing pattern in that guide
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: anyone using inverse design for block copolymers (guide shapes, blends)
- state: stalled
- worth: speculative: turns "the optimiser found a guide that gives the pattern" into "it is the stable outcome"
- model: designed
- obstacles: S3 says the shape optimiser "does not guarantee whether such morphologies are energetically preferred" and leaves competing morphologies to future research; S1 says the same in words (a neat diblock cannot form patterns far from its bulk behaviour). The free energy has many saddle points (S3 equations), so certifying a global minimum is hard (mathematical question). Overlaps held V-048 and V-049 (their math lines); this leaf states the missing tool.
- practice: scans over initial conditions in the simulation, hoping to find competitors
- math: a lower bound on the self-consistent-field energy over all competing density fields in a confined domain (convex relaxation or validated numerics), compared with the target's energy
- mark: in source
- source: S3, S1

### V: A guide design and anneal plan in which every likely defect can anneal out, with no kinetically trapped states at defect rates near one per 100 square centimetres
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: chip makers and anyone aiming at large-area ordered patterns
- state: stalled
- worth: speculative: S5 states commercial use needs about one defect per 100 square centimetres; today's defect counts sit far above it according to V-032 (not re-checked)
- model: designed
- obstacles: S5 finds the common defect is a dislocation dipole, the annealing barrier grows to tens of kBT when the pair is separated by several lamellae (a few kBT for a tight pair), the pair can go to a kinetically trapped state depending on its position relative to the guide stripes, and "the probability of observing defects depends strongly on their position". Guide commensurability and anneal path are design questions; the barrier heights are physics of polymer films. Held V-048 is about thermodynamic defect stability; this is the kinetic side.
- practice: anneal for longer or hotter and inspect; tune guides by trial
- math: a bound on the maximum free-energy barrier of the annihilation path over all dipole positions and separations (string-method paths with a proved worst case), as a function of guide period and chain parameters
- mark: in source
- source: S5

### V: Predicted defect rates at the parts-per-hundred-square-centimetre level from computed defect free energies, checked with a small number of designed accelerated tests
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: process engineers who cannot measure such a rare event directly
- state: stalled
- worth: speculative: qualification of a process whose failure rate cannot be counted in a sample
- model: fitted
- obstacles: S5 states the target rate; direct inspection of hundreds of square centimetres for nanometre defects is a measurement problem that the sources do not address. The search-summary-only patent title "calibration of directed self-assembly models using programmed defects of varying topology" (read in full: no) suggests deliberately placed defects are used to calibrate models. Mix of measurement and model; my framing is own.
- practice: inspection of test wafers; extrapolation of observed defect counts
- math: a rare-event estimate: defect formation free energy times attempt rate gives density, with bounds, and confidence from programmed-defect calibration
- mark: own
- source: S5, S6

### V: A self-assembled diamond-lattice photonic crystal from the Laves (C15) packing of block copolymer domains
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: makers of photonic and optical-computing chips; connects to held V-037 (self-assembled photonic crystals with a complete band gap)
- state: stalled
- worth: speculative: a complete band gap needs a diamond-like arrangement; a polymer route would be cheap and large-area
- model: designed
- obstacles: S4's self-consistent-field calculations say Laves phases C14 and C15 can be stabilised in blends of an A-rich long diblock with an asymmetric host, but that they have not been found stable in diblock melts (as of 2021) because they need large volume exchange among domains; a design question (blend composition and chain length ratio) plus kinetic access. From my own memory, not from the sources: in the Laves C15 packing one of the two domain species sits on a diamond lattice, and a polymer-domain contrast may be too weak for a complete gap; this is not checked.
- practice: none for Laves phases in melts; Frank-Kasper A15 and sigma phases have been made (S4)
- math: certified phase ordering (above) plus a band-structure calculation of the predicted morphology, giving the index contrast needed
- mark: own (extends S4)
- source: S4

### V: High-interaction-strength block copolymers that stand upright and order with a one-minute thermal anneal and no top coat, at feature sizes below 10 nanometres
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: chip makers wanting smaller features than the standard PS-b-PMMA (about 24 nanometre period from S1)
- state: works at toy scale
- worth: speculative: smaller feature size is set by chain length and interaction strength
- model: fitted
- obstacles: From search summaries of patents only (read in full: no): high-chi blocks usually need a top coat or solvent anneal to orient upright, which adds cost; diffusion slows during thermal anneal. The design question is a molecule whose two blocks have large chi yet equal surface energy, which tend to conflict (own reasoning). S1 confirms the standard material's period (24 nanometres) and that high-chi materials extend resolution.
- practice: top coats and solvent vapour annealing
- math: none seen
- mark: own (patent summaries seen)
- source: S6, S1

### V: Inverse design of a block copolymer blend for a pattern and a macroscopic property (heat conduction, strength) together, with the set of equally good designs found
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: makers of thermal-interface and structural polymers, battery electrolytes
- state: works at toy scale
- worth: speculative: lets a nanostructure be chosen for its function and the chain computed
- model: fitted
- obstacles: S2 says properties depend on chain and morphology coupled "in ways that are not known a priori", the inverse problem is ill-posed with possibly non-unique solutions, and so far only a single objective is optimised; the evidence is molecular dynamics of chain blends (fitted force fields). Design and model question; synthesis of the chosen blends is easy for diblocks.
- practice: forward trial and test; S2 finds stiffer blocks raise thermal transport and that the morphology order for strength is cylinders over gyroid over lamellae, consistent with experiment
- math: well-posedness of the inverse problem; the set of designs equivalent for the objective (non-uniqueness) described explicitly
- mark: in source
- source: S2

### V: A blend recipe that stays on specification when the guide template is off by a stated tolerance
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: chip makers, where guide geometry always has error
- state: works at toy scale
- worth: speculative: robust design instead of nominal design
- model: designed
- obstacles: S1 reports each key blend parameter has a "relatively wide tunable window under the requirement of rather high precision", but only for the nominal template, and notes the blend cannot accommodate all templates, so template and blend must be co-designed. Whether the window survives template error and polymer dispersity is not stated. Design question.
- practice: tolerance found by test wafers
- math: robust optimisation: worst-case pattern misfit over a bounded set of template perturbations and chain dispersity
- mark: own (extends S1)
- source: S1

### V: A process-window map (anneal speed, template density) that gives defect-free large-area ordering at manufacturing speed
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- wants: makers of large-area ordered block copolymer films (patterning, membranes)
- state: works at toy scale
- worth: speculative: throughput is limited by anneal speed
- model: fitted
- obstacles: From a search summary only (read in full: no): a simulation of zone annealing found defect-free patterns below a gradient speed of about 5 micrometres per second, and a templating pattern allowed faster speeds. The thermodynamic model stops at the question of which kinetic path wins, as S5 shows. Mostly physics and simulation.
- practice: zone annealing and solvent vapour annealing, found by trial
- math: none seen; a bound on defect density versus sweep speed from a defect-motion model is the object
- mark: own (search summary seen)
- source: S6, S5

## Impressions
The mathematics here is more developed than elsewhere in this sweep: self-consistent field theory exists, adjoint gradients exist (S3), and blend phase diagrams exist (S4). What is missing is the second step, a certificate. S1 and S3 both say, in different words, that the optimiser finds a guide that gives the pattern but not that the pattern is the preferred outcome. S5 adds that even a correct equilibrium answer is not reachable if defects sit in a kinetic trap. So the strongest items for the owner are the stability certificate and the trap-free guide design: both are statements about a designed model and not experiments. The Laves-phase photonic leaf is a speculative bridge to held V-037 and I have not verified that polymer contrast would give a complete gap. Weaker items: high-chi materials (chemistry), process window (physics and simulation), and the defect-rate prediction (measurement). I could not read any source on why the semiconductor industry stopped pursuing DSA; that history rests on V-032 and V-048 and is not re-checked. Contrary to my expectation, the accessible 2025 paper (S1) does not discuss defect rate at all.

## Not covered
Block copolymer membranes (isoporous filtration), solid polymer electrolytes, thermoplastic elastomers and bottlebrush photonic crystals; solution self-assembly into micelles and vesicles; sequence-defined and bottlebrush architectures; the semiconductor industry's history with DSA. Only 2 of 4 searches used. The numerical sections of all sources were not read, and only the introduction and conclusions of each. I wrote 8 to 9 leaves, fewer than the 10 to 15 aimed at, because the sources I could open supported only these.
