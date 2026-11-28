# COMP.graphics: Graphics, geometry, design software and media (value pass)

## Before reading
This subfield builds the software that turns shapes, light and sound into things people see, hear and make: renderers, animation and physics engines for film and games, image and video tools, geometry kernels and mesh tools inside design software, and (increasingly) the programs that decide what a 3D printer or laser cutter produces. Its money lies in three places: entertainment and apparel (film, games, virtual clothing), design and manufacturing (every engineered part passes through geometry software, so mesh failures and printer surprises are paid for in engineer hours and scrap), and displays and audio (headsets, car cabins, offices). Already held: simulation directly on the design model with no mesh, and design models that survive transfer between tools. Capabilities I could think of that stalled, were abandoned or live only in the lab, topic by topic. Rendering: gradients through a renderer at scale so that surfaces and optics can be designed backwards from a target look; real-time holographic and light-field displays. Physics-based animation: cloth and hair that never tangle at interactive speed, so garments can be designed and sold virtually; all-hexahedral volume meshes for solids (adjacent to the held mesh-free item, kept separate here because the failure is in the mesh recipe). Image and video: little that is stalled for design reasons. Computational fabrication: printed parts whose strength and stiffness match prediction; the same file giving the same part on any printer; automatically designed structures with extreme properties; printed surfaces with a specified colour and gloss; clay printing without collapse; flat prints that fold or swell into a specified shape. Audio: quiet and private sound zones in open rooms, which has worked only in the lab. Human-computer interaction: design tools that give feedback during design rather than after; nothing mathematical stood out.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/2111.10295 (Hex Me If You Can) | read in full: yes | automatic hexahedral meshing "remains an unsolved challenge"; frontal and polycube methods "not guaranteed to be robust, neither to build high quality hexahedra"; octree methods robust but poor boundary quality; industry needs "tedious and lengthy user interventions". All algorithmic (design question). | new leaves: 1
- S2 | https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume08/issue10/18431/DagRep.8.10.104/DagRep.8.10.104.pdf (Dagstuhl report, Computational Aspects of Fabrication, 2018) | read in full: yes (executive summary, all talk abstracts from 3.1 to 3.38, working group, open problems) | simulation and design predictions "fail to scale well with object complexity" at printer resolution; printers deviate from intended geometry and even same-model printers differ between sites; no consensus on geometry representation and conversions lose information; manufacturers keep calibration interfaces closed. Mix: simulation and design (design question), printer variation and lock-in (experiment and business). | new leaves: 5
- S3 | https://ar5iv.labs.arxiv.org/html/2012.04457 and arxiv.org/html/2012.04457 (Codimensional Incremental Potential Contact) | read in full: no (first 100,000 of 182,000 characters) | thin shells: any step allowing slight intersection "can and will produce tangles"; floating-point collision-time root finding gives false results and halted runs; per-scene tuned parameters; worst-case iteration count unbounded. Design question (algorithm and numerics). | new leaves: 1
- S4 | https://www.cs.ubc.ca/~rbridson/courses/533d/oct6_cloth_collisions.pdf (Bridson course slides on cloth collisions) | read in full: yes | cloth is thin so one penetration is visible and often unrecoverable; many layers collide at once; pairwise fixes do not scale, so "impact zones" freeze groups rigidly, which looks bad. Design question. | new leaves: 0 (supports leaf on cloth)
- S5 | https://arxiv.org/pdf/2412.08563 (physics-based differentiable rendering, text extracted locally) | read in full: yes | memory and compute for large scenes; noisy gradients from Monte Carlo sampling hurt convergence. Design question. | new leaves: 1
- S6 | search results only (not opened): holographic displays (CACM news, Light: Advanced Manufacturing review), personal sound zones (Princeton and Aalborg papers, NTT), topological naming (FreeCAD wiki) | read in full: no | holograms: pixel size and speed are hardware; computing diffraction in real time is the computational bottleneck; sound zones: room reverberation, moving heads, leakage between zones, ten adoption barriers in a four-week household study. | new leaves: 2

## Value leaves
### V: Thin cloth and shell simulation that never tangles, runs at interactive speed, and needs no per-scene tuning, so garments can be designed, fitted and sold virtually
- topic: COMP.graphics.physics-based-animation
- wants: apparel makers and retailers (virtual sampling, online fitting), film and game studios, soft-product designers (airbags, tents, sails)
- state: works at toy scale (intersection-free methods exist but are slow and need hand-set parameters)
- worth: speculative: online clothing returns are commonly quoted as a fifth or more of sales, and a trustworthy virtual fit would remove part of that; I have no source for the figure
- model: designed
- obstacles: collision-time computation in floating point gives false results and stalls runs (Li et al., S3, design question: numerics); thin layers cannot recover from one missed penetration (Bridson, S4, design question); stiff cloth locks unless the mesh is very fine (S3, design question); parameters chosen per scene (S3)
- practice: studios use repulsion forces plus impact zones plus artist retakes; games use predictive contact approximations that sometimes fail; digital garment tools are used for appearance, not fit prediction
- math: collision-time tests with certified rounding, or a contact model with a proved no-intersection and bounded-iteration guarantee for thin sheets
- mark: in source
- source: S3, S4

### V: Printed structures whose measured stiffness and strength match the computer prediction at printer resolution, for complicated lattices and multi-material parts
- topic: COMP.graphics.computational-fabrication
- wants: aerospace, medical-implant and sports-equipment makers; anyone using printing for functional parts
- state: works at toy scale
- worth: speculative: lets printed lightweight parts replace machined ones without a test campaign for each design; no figure
- model: fitted (the simulation is fitted to material and process behaviour)
- obstacles: seminar organisers state prediction methods "fail to scale well with possible object complexity" (S2, design question); printers "induce significant deviations from intended geometry" (Seepersad, S2, experiment plus statistical modelling)
- practice: print, test, correct by iteration; statistical models of variability (Seepersad)
- math: homogenisation with proved error bounds for printed microstructure; robust design under bounded geometric deviation
- mark: in source
- source: S2

### V: One design file giving the same part on any printer of the same class, with the machine recalibrated automatically from standard test prints
- topic: COMP.graphics.computational-fabrication
- wants: parts suppliers with several machines, distributed manufacturing, repair parts printed on demand
- state: stalled
- worth: speculative: removes per-machine trial runs; no figure
- model: fitted
- obstacles: participants report that even printers of one model behave differently at different sites (S2, experiment); manufacturers keep calibration interfaces closed for service-contract business reasons (S2, business, not design); no feedback loop like 2D printing colour management (S2, design question)
- practice: calibration test prints measured by hand; NIST benchmark in preparation (low-level material properties first)
- math: identifiability: which test shapes suffice to determine all printer parameters that matter for a given class of designs
- mark: in source
- source: S2

### V: An all-hexahedral volume mesh generated automatically and reliably for any solid
- topic: INF-09
- wants: mechanical simulation users (stress, crash, fluid) who prefer hexahedral elements for accuracy and cost
- state: stalled
- worth: speculative: the method has been called a "holy grail" since 2000 (survey cited in search results); engineer time currently spent on manual meshing is large but I have no figure
- model: designed
- obstacles: frontal and polycube methods not robust or high quality; octree methods have poor boundaries (S1, design question); constraints on where singular edges and vertices may sit are topological (S1, design question)
- practice: expert users spend days on manual block decomposition; most codes fall back to tetrahedra
- math: existence and construction theory for hex meshes with given boundary and quality (a counterpart to what Delaunay theory did for tetrahedra)
- mark: in source
- source: S1
- note: adjacent to the held mesh-free item; if mesh-free simulation arrives this leaf shrinks.

### V: Automatically designed materials and structures with extreme or targeted properties, with printability built in
- topic: COMP.graphics.computational-fabrication
- wants: makers of energy-absorbing, lightweight and tunable parts (helmets, shoes, implants, vibration isolation)
- state: works at toy scale
- worth: speculative: such designs are "usually done by hand" (Skouras, S2); a catalogue of provably printable families would let ordinary engineers use them
- model: designed
- obstacles: families found by clustering and fitted afterwards, no proof they cover the achievable range (S2, design question); connectivity and overhang limits (S2)
- practice: hand design by specialists, topology optimisation with filters
- math: characterisation of the full set of achievable elasticity tensors for voxel assemblies under printing constraints
- mark: in source
- source: S2

### V: Printed surfaces with a specified colour, gloss and texture, predicted correctly before printing, for fine-art reproduction and mass production
- topic: COMP.graphics.computational-fabrication
- wants: museums and archives, luxury goods and automotive trim, packaging
- state: works at toy scale
- worth: speculative: reproductions have "not been satisfactory" so far (Babaei, S2); production adoption is blocked by prediction and artefacts (Weyrich, S2)
- model: fitted
- obstacles: accurate volumetric prediction of appearance (design question); multiple working principles that must be combined; visual artefacts of the process; no agreed specification of value (Weyrich, S2); hardware that cannot be tuned (experiment)
- practice: iterate print and measure, expert colour calibration
- math: light transport in layered scattering materials with error bounds, inverted to give layer recipes
- mark: in source
- source: S2

### V: Clay and ceramic printing without collapse, tangled paths or cracked drying
- topic: COMP.graphics.computational-fabrication
- wants: potters, tile and sanitaryware makers, architecture (earth building)
- state: works at toy scale
- worth: speculative: cheap local ceramics and earth construction; no figure
- model: designed (print path and sequence are designed; material response is fitted)
- obstacles: soft material slumps; path discontinuities create artefacts that amplify and fail; uneven drying fractures parts (Thomaszewski, S2, mixed: path planning is design, drying is physics)
- practice: slow printing, hand tuning of paths and supports
- math: continuous support-free toolpaths on arbitrary shapes (path covers with no jumps) and ordering rules that keep the unfinished part stable
- mark: in source
- source: S2

### V: Flat or simply printed pieces that fold, swell or spring into a specified target shape on a trigger, with the target guaranteed reachable
- topic: COMP.graphics.computational-fabrication
- wants: deployable shelters and gridshells, medical devices, flat-pack products, soft robots
- state: works at toy scale
- worth: speculative: cuts shipping volume and on-site labour for temporary structures; no figure
- model: designed
- obstacles: target shape often reached only approximately, and stability of intermediate states is not guaranteed (design question, own judgement; Shea and Panetta talks in S2 show prototypes)
- practice: trial prototypes, parameter sweeps
- math: forward and inverse existence results for programmed bending and growth fields on a surface
- mark: in source
- source: S2

### V: Holographic displays that show true 3D images in real time on a headset or screen
- topic: COMP.graphics.rendering-and-light-transport
- wants: headset makers (no eye strain from focus conflict), medical imaging, design review
- state: works at toy scale
- worth: speculative: removes the vergence-focus conflict of current headsets; no figure
- model: designed (diffraction is exactly modelled)
- obstacles: pixels must be much smaller and faster (physics and hardware); computing the hologram is "numerically simulating diffraction" and real-time photorealistic output at low power is "unsolved" (reviews in S6, design question); light-field displays trade spatial for angular resolution (S6, physics-linked)
- practice: neural networks approximate holograms near real time; quality limited
- math: fast diffraction transforms with controlled error, and phase patterns with guaranteed image quality under limited modulator bandwidth
- mark: in source
- source: S6

### V: Quiet and private sound zones in open rooms, cars and offices, without headphones
- topic: COMP.graphics.audio-and-speech-processing
- wants: car makers, open-plan offices, homes sharing one living room, museums
- state: stalled
- worth: speculative: no figure; household study found ten adoption barriers (S6)
- model: fitted (room response is measured)
- obstacles: reverberation and leakage between zones; zones must follow moving heads; control sound loops back to reference microphones (NTT, S6; design question); large energy cost compared with worn speakers (S6, physics)
- practice: headphones; road-noise cancellation in cars (a small closed space); ceiling masking speakers in offices
- math: filter design that keeps a guaranteed contrast over a range of room responses and head positions
- mark: in source
- source: S6

### V: Gradients through a full physically based renderer, cheap and low-variance, so surfaces, lighting and optics can be designed backwards from a target look
- topic: COMP.graphics.rendering-and-light-transport
- wants: designers of lenses, light guides, display films and printed appearance; digital-twin builders
- state: works at toy scale
- worth: speculative: turns appearance design from search by hand into automatic design; no figure
- model: designed
- obstacles: memory and compute for large scenes; noisy gradients that stop convergence (S5, design question); visibility makes the rendering integral non-smooth (search results, design question)
- practice: variance reduction and adaptive sampling; restricted scene sizes
- math: unbiased low-variance estimators for derivatives of discontinuous integrals, with bounds
- mark: in source
- source: S5

## Impressions
The strongest signal is in computational fabrication. The 2018 seminar of the field's leaders says in its own words that prediction at printer resolution does not scale, that printers disagree with each other, and that the pipeline chains representations whose conversions lose information. The three leaves that follow (predictable printed parts, portable printing, extreme-property structures) reinforce each other: a result on how to compute the properties of a printed microstructure with error bounds would feed all three. The hex-meshing and thin-cloth leaves are the cleanest pure design failures: the authors name the algorithm, not physics, and decades of effort have produced methods that work most of the time. In both, a guarantee (mesh existence with quality; collision handling that cannot fail) is exactly what separates "works with an expert" from "works". Where mathematics clearly would not help: holographic pixel size and printer lock-in, which are hardware and business. The conversion-loss point in S2 overlaps the held transfer-between-tools item, so I did not repeat it. Clothing returns look like the largest demand-side number but I could not source it.

## Not covered
Image and video processing (codecs, restoration) and human-computer interaction: nothing stalled for design reasons came to mind. Physical-character design, robotics-oriented fabrication, mobile fabrication and architecture-scale robots were seen in the seminar report but not developed. CAD persistent naming (search only) overlaps the held transfer item. Real-time rendering for games and ray tracing hardware work well and were skipped. Hair and fluid animation, and speech processing, were not examined.
