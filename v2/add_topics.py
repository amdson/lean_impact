"""Adds depth-three topics under the subfields, written by the coordinating model from memory on 27 November 2026.
Safe to rerun: a topic whose id already exists is skipped."""
import csv, pathlib, re, collections
V = pathlib.Path(__file__).resolve().parent
DATA = """
MATH.pure: Algebra and representation theory; Number theory; Algebraic geometry; Differential geometry and topology; Logic and foundations
MATH.analysis: Functional analysis and operator theory; Inverse problems; Integral equations and transforms
MATH.stat: Stochastic processes and queueing; Bayesian computation and sampling; Design of experiments; Time series and forecasting; Causal inference; Statistical learning theory
MATH.numerical: Numerical linear algebra; Numerical methods for differential equations; Computer arithmetic and rounding; Approximation and quadrature; Uncertainty quantification; Randomised numerical methods
MATH.optim: Convex optimisation; Integer and combinatorial optimisation; Nonconvex and global optimisation; Stochastic and robust optimisation; Bilevel and equilibrium problems
MATH.discrete: Graph theory; Combinatorial designs and extremal problems; Computational geometry; Tilings, packings and coverings
MATH.info: Error-correcting codes; Source coding and compression theory; Network information theory; Codes for storage and memories; Sampling and compressed sensing
MATH.mathphys: Kinetic theory and transport; Wave propagation and scattering; Homogenisation and the mathematics of materials
COMP.theory: Computational complexity; Approximation and online algorithms; Data structures; Theory of parallel and distributed algorithms; Streaming and sublinear algorithms; Algorithms with predictions
COMP.formal: Type systems and program semantics; Program verification and static analysis; Automated reasoning and proof assistants; Program synthesis; Software engineering and testing
COMP.systems: Operating system kernels; Virtualisation and cloud resource management; Computer architecture and memory hierarchies; High-performance computing systems; Energy-efficient computing
COMP.data: Data integration and cleaning; Graph data and knowledge bases; Search engines and recommender systems; Time-series and spatial data; Data compression for databases
COMP.networks: Wireless and mobile networking; Data-centre networks; Internet routing and measurement; Network verification; Satellite and space networking
COMP.ai: Deep learning theory and optimisation; Reinforcement learning and planning; Natural language processing; Computer vision; Knowledge representation and reasoning; Verification and robustness of neural networks; Multi-agent systems
COMP.graphics: Rendering and light transport; Physics-based animation; Image and video processing; Computational fabrication; Audio and speech processing; Human-computer interaction
COMP.scientific: Differentiable and probabilistic programming; Reproducibility and floating-point determinism; Simulation frameworks and coupling; Scientific data and workflows; Verified numerics and interval methods
PHYS.quantum: Quantum error correction and fault tolerance; Quantum algorithms; Quantum hardware and control; Quantum communication and networks; Quantum sensing and metrology
PHYS.condensed: Superconductivity; Magnetism and spintronics; Semiconductor physics; Topological and strongly correlated matter; Statistical mechanics and phase transitions
PHYS.plasma: Magnetic confinement fusion; Inertial fusion and high energy density; Plasma accelerators and beams; Space and astrophysical plasmas; Low-temperature plasmas and processing
PHYS.optics: Integrated photonics and photonic devices; Optical design and imaging systems; Lasers and nonlinear optics; Fibre and optical communications physics; Metamaterials and inverse design; Optical computing; Quantum optics; Displays, lighting and photovoltaic optics; Computational imaging and microscopy
PHYS.particle: Lattice field theory; Collider physics and event simulation; Accelerator design and beam dynamics; Detectors, triggers and reconstruction; Nuclear structure and reactions; Neutrino and astroparticle experiments
PHYS.astro: Orbital mechanics and mission design; Cosmological simulation; Radio astronomy and interferometric imaging; Gravitational-wave data analysis; Space debris and orbit tracking; Planetary science and exploration; Telescopes and adaptive optics
PHYS.comp: Molecular dynamics methods; Monte Carlo methods in physics; Turbulence and fluid simulation; Electromagnetic simulation; Multiscale methods; Machine-learned surrogate models
CHEM.physical: Reaction kinetics and mechanisms; Thermodynamics and phase equilibria; Computational spectroscopy; Electrochemistry; Machine-learned interatomic potentials; Photochemistry
CHEM.materials: Crystal structure prediction; Alloys and metallurgy; Ceramics and glasses; Battery and energy materials; Electronic and semiconductor materials; Catalysts and surfaces; Composites and structural materials; Materials discovery and informatics; Porous materials and membranes
CHEM.synthesis: Synthesis planning and retrosynthesis; Homogeneous and organometallic catalysis; Flow chemistry and automated synthesis; Reaction optimisation; Inorganic and solid-state synthesis; Green chemistry and route selection; Stereochemistry and asymmetric synthesis
CHEM.analytical: Mass spectrometry; Nuclear magnetic resonance spectroscopy; Chromatography and separations; Crystallography and diffraction; Chemical sensors; Chemometrics and calibration; Microscopy and single-molecule methods
CHEM.soft: Polymer physics and rheology; Polymer synthesis and sequence control; Block copolymers and directed self-assembly; Colloids and suspensions; Liquid crystals; Gels, foams and emulsions; Polymer recycling and degradation
CHEM.nano: DNA nanotechnology and algorithmic self-assembly; Programmable colloids and patchy particles; Nanoparticle synthesis; Molecular machines and motors; Molecular programming and chemical reaction networks; Nanofabrication beyond lithography; Two-dimensional materials; Atomically precise manufacturing
EARTH.geo: Seismology and earthquake physics; Seismic imaging and inversion; Geodynamics; Flow in porous media and reservoirs; Mineral exploration
EARTH.climate: Numerical weather prediction; Climate modelling; Data assimilation; Ocean modelling; Atmospheric chemistry and air quality; Carbon removal and climate intervention
EARTH.water: Hydrological modelling and flood forecasting; Groundwater; Water distribution networks; Water and wastewater treatment; Irrigation and water allocation; Desalination
EARTH.environment: Ecosystem modelling; Biodiversity monitoring; Pollution transport and remediation; Life-cycle assessment and carbon accounting; Land use and remote sensing; Waste and recycling systems
EARTH.hazards: Earthquake hazard and early warning; Tsunami and storm surge; Wildfire spread; Landslides and avalanches; Volcanic hazards; Flood risk
LIFE.molecular: Gene regulation and cell signalling models; Protein folding and structure; Molecular simulation of biomolecules; Single-cell analysis; Cell imaging and tracking; Metabolism and metabolic networks
LIFE.genomics: Sequence alignment and assembly; Variant calling and genotyping; Phylogenetics; Population and statistical genetics; Association studies and polygenic prediction; Sequencing technology and base-calling
LIFE.biophysics: Structure determination by electron microscopy and crystallography; Molecular motors and mechanics; Membranes and transport
LIFE.neuro: Neural recording and spike sorting; Brain imaging analysis; Connectomics; Computational models of neurons and circuits; Brain-computer interfaces; Neuromorphic computing
LIFE.evolution: Evolutionary dynamics and population models; Ecology and species interaction models; Animal behaviour and movement; Developmental biology and morphogenesis; Plant biology
LIFE.systems: Biological network inference; Stochastic simulation of cellular processes; Bioinformatics algorithms and pipelines
LIFE.synthetic: Genetic circuit design; Metabolic engineering and fermentation; Cell-free systems; DNA data storage; Tissue engineering; Biomanufacturing process control
MED.imaging: Magnetic resonance imaging; Computed tomography and X-ray; Ultrasound; Nuclear and molecular imaging; Digital pathology; Machine learning for image-based diagnosis; Endoscopy and optical imaging
MED.radiotherapy: Treatment planning optimisation; Proton and particle therapy; Dose calculation; Adaptive and image-guided radiotherapy; Brachytherapy
MED.pharma: Pharmacokinetics and dosing; Drug formulation and delivery; Drug manufacturing and quality control; Drug safety monitoring
MED.trials: Adaptive trial design; Dose-finding studies; Survival analysis and endpoints; Observational studies and real-world evidence; Evaluation of diagnostic tests; Meta-analysis and evidence synthesis; Trial logistics and recruitment
MED.public: Infectious disease modelling; Disease surveillance and outbreak detection; Screening programmes; Health economics and cost-effectiveness; Environmental and occupational health; Nutrition and chronic disease epidemiology
MED.devices: Implantable devices and pacemakers; Insulin delivery and closed-loop control; Surgical robotics and planning; Prosthetics and orthotics; Medical device software and certification; Wearables and physiological monitoring; Anaesthesia and critical-care control
MED.delivery: Hospital scheduling and patient flow; Operating theatre scheduling; Emergency services and ambulance dispatch; Organ allocation and matching; Health records and clinical coding; Clinical decision support; Supply of blood and medicines
AGRI.crops: Plant breeding and genomic selection; Crop modelling and yield forecasting; Soil science and nutrient management; Pest and disease management; Irrigation scheduling; Variety trials
AGRI.animals: Livestock breeding and genetics; Animal health and herd management; Aquaculture and fisheries management; Forestry planning and harvest scheduling; Feed formulation
AGRI.food: Food processing and preservation; Food safety and traceability; Cold chain and food logistics; Fermentation and brewing; Food formulation and blending; Packaging
AGRI.engineering: Precision agriculture and variable-rate application; Agricultural robotics and autonomous machinery; Remote sensing for agriculture; Greenhouse and vertical-farm control; Farm planning and supply contracts
ENG.power: Transmission planning and grid expansion; Power electronics and converters; Power system stability and protection; Electricity market design; Battery management systems; Electric vehicle charging; Electric machines and drives; Hydrogen and electrolysers; Solar and wind plant design
ENG.electronics: Analog and mixed-signal design; Memory devices and storage hardware; Photonic and radio-frequency integrated circuits; Packaging, three-dimensional integration and thermal design; Device physics and transistor design; Printed and flexible electronics; Sensors and micro-electromechanical systems; Accelerators for machine learning
ENG.comms: Wireless physical layer and coding; Antennas and radio-frequency design; Radar and sonar; Satellite communications and navigation; Signal processing algorithms; Optical communication systems; Audio and acoustics engineering
ENG.control: Model predictive control; Robust and adaptive control; Motion planning; State estimation and sensor fusion; Multi-robot systems and swarms; Autonomous driving; Drones and low-altitude air traffic; Hybrid systems and safety verification; Industrial automation and programmable controllers
ENG.mechanical: Computational fluid dynamics for design; Structural mechanics and finite elements; Heat transfer and thermal management; Tribology and wear; Mechanism and machine design; Machining and numerical control; Metal forming and casting; Assembly and factory layout; Vehicle dynamics and powertrains; Heating, ventilation and refrigeration; Acoustics and vibration
ENG.aerospace: Aerodynamic design; Aircraft structures and aeroelasticity; Flight control and avionics; Spacecraft design and attitude control; Launch vehicles and trajectories; Air traffic management; Deployable and lightweight structures
ENG.civil: Bridges and long-span structures; Geotechnical engineering and foundations; Earthquake engineering; Construction planning and scheduling; Transport infrastructure and traffic engineering; Building energy and climate control; Urban planning; Offshore and coastal structures; Building information modelling
ENG.chemical: Separation processes and distillation; Reactor design; Process synthesis and flowsheet optimisation; Process control and scheduling; Refining and petrochemicals; Polymer processing; Carbon capture processes; Pharmaceutical and fine-chemical manufacturing; Thermodynamic property models
ENG.energy: Nuclear reactor physics and design; Nuclear fuel cycle and waste; Wind energy; Solar thermal and photovoltaic systems; Hydropower and dams; Hydrogen production and storage; Mining engineering; Energy system planning
ENG.biomedical: Biomechanics; Biomaterials and implants; Medical instrumentation; Physiological modelling; Neural engineering; Microfluidics and lab-on-chip; Rehabilitation engineering
ECON.markets: Auction design; Matching markets; Commodity and electricity market design; Pricing and revenue management; Mechanism design; Macroeconomic and agent-based models; Econometrics; Platform and network economics
ECON.finance: Derivatives pricing; Portfolio optimisation and risk; Market microstructure and trading; Credit risk and banking regulation; Central clearing and settlement; Actuarial science; Accounting and audit
ECON.operations: Vehicle routing; Inventory and supply chain planning; Production scheduling; Warehousing and fulfilment; Public transport planning; Rail operations; Facility location and network design; Queueing and service operations; Workforce scheduling
ECON.management: Project scheduling and portfolio selection; Procurement and contracts; Demand forecasting and planning; Decision analysis; Organisational design; Marketing analytics and experimentation
SOC.law: Computable law and contracts; Regulatory compliance checking; Tax and benefit rules; Intellectual property and standards; Forensic statistics and evidence
SOC.government: Voting systems and apportionment; Redistricting; Public resource allocation; Census and official statistics; Tax administration; Emergency management; Social insurance and pensions
SOC.education: School assignment and timetabling; Assessment and psychometrics; Adaptive learning systems; Curriculum sequencing
SOC.behaviour: Survey methodology; Social network analysis; Demography and population projection; Behavioural experiments and replication
"""
SPEC = {"Optical computing", "DNA nanotechnology and algorithmic self-assembly", "Programmable colloids and patchy particles", "Molecular machines and motors",
        "Molecular programming and chemical reaction networks", "Nanofabrication beyond lithography", "Atomically precise manufacturing", "Magnetic confinement fusion",
        "Inertial fusion and high energy density", "Quantum error correction and fault tolerance", "Quantum hardware and control", "Neuromorphic computing",
        "Brain-computer interfaces", "DNA data storage", "Carbon removal and climate intervention", "Printed and flexible electronics", "Drones and low-altitude air traffic"}
rows = list(csv.DictReader(open(V / "topics.csv"))); cols = list(rows[0].keys())
have = {r["id"] for r in rows}; titles = {r["topic"].lower() for r in rows}
new = []
for line in DATA.strip().splitlines():
    sub, items = line.split(": ", 1); assert sub in have, sub
    for t in items.split("; "):
        slug = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:40].rstrip("-")
        i = f"{sub}.{slug}"
        if i in have or t.lower() in titles: continue
        have.add(i)
        new.append(dict(id=i, parent=sub, topic=t, depth=3, status="queued", tags="speculative" if t in SPEC else "", sources_read="",
                        result_leaves=0, value_leaves=0, last_visit="", note="added from memory by the coordinating model, 27 November 2026; not from a source"))
# insert each new topic after the last existing child of its parent
out = []
byp = collections.defaultdict(list)
for n in new: byp[n["parent"]].append(n)
kids = collections.defaultdict(list)
for r in rows: kids[r["parent"]].append(r)
def walk(r):
    out.append(r)
    for k in kids[r["id"]]: walk(k)
    out.extend(byp.get(r["id"], []))
for r in kids[""]: walk(r)
with open(V / "topics.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)
print("added", len(new), "topics; total", len(out), "| tagged speculative:", sum(bool(n["tags"]) for n in new))
