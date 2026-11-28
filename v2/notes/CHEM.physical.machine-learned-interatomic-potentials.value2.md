# CHEM.physical.machine-learned-interatomic-potentials: Machine-learned interatomic potentials (value pass)

## Before reading
A machine-learned interatomic potential (MLIP) is a trained function that gives the energy of a set of atoms, and from it the forces on each atom, at a small fraction of the cost of the quantum calculation (usually density functional theory, DFT) it imitates. It is used to run molecular dynamics, which follows the atoms in time, and to compute barriers, free energies and material properties. What the field builds and runs: architectures (neural networks that exchange information between neighbouring atoms, with built-in symmetry), training sets of DFT calculations, "universal" or "foundation" potentials trained on a large part of the periodic table, and fine-tuning for a specific system. Already held for this unit (V-196): one trustworthy potential across the periodic table that includes charged, long-range and reactive systems and says when it is out of its depth. This pass asks about other designed capabilities: (a) dynamics that never blow up and conserve energy; (b) a stated error on the physical quantity wanted (a rate, a free energy), not only on forces; (c) removing the systematic under-estimate of energy in high-energy configurations; (d) potentials for metal electrodes and interfaces with global charge response; (e) quantum-accurate speed close to a classical force field; (f) training on measured dynamical quantities. Stalled or lab-only items I could think of before searching: stability of long simulations (potentials that make molecules "explode" in rare configurations); universal potentials that fail at barriers and defects; potentials for charge transfer; cost far above classical force fields; learning from experiment. Where the money or welfare lies: simulation at near quantum accuracy for materials and molecules at scales DFT cannot reach. I am not ranking by market size.

## Sources
- S1 | https://arxiv.org/pdf/2503.10538 (Kolluru, Blau, Cheng, Head-Gordon et al., "Foundation Models for Atomistic Simulation of Chemistry and Materials", perspective, 2025) | read in full: no (read abstract, introduction, section 3.1 on architectures, the end of section 3.3 on experimental data, section 3.4 criteria and the closing discussion; skipped data-set catalogues and most references) | The authors say stable dynamics needs no exploding molecules and no energy drift, and force-predicting models that are not energy-conserving produced artificial heating; universal potentials show a systematic softening (under-estimated energy and force) in high-energy configurations, which limits dynamics and rare-event sampling; short-range potentials fail for interfaces, dielectric response and dilute ionic solutions; current potentials are orders of magnitude more expensive than classical force fields and graph networks are inefficient at scale; low force error on a test set does not reliably predict performance in dynamics; foundation potentials are "not yet demonstrably better" than models built from scratch for a task; training on dynamical observables is "the most notable" unresolved technical challenge. They also claim rotational equivariance is "easy" (data augmentation is adequate) and that fewer built-in constraints work better at scale, which contradicted my belief that symmetry must be built in. Mixed: model design, training-data design and cost. | new leaves: 4
- S2 | https://arxiv.org/pdf/2512.18029 (Kim and Cheng, "Long-range electrostatics for machine learning interatomic potentials is easier than we thought", perspective, Dec 2025) | read in full: no (read abstract, introduction, the whole limitations section and the conclusion; skipped the method and examples) | The authors say long-range electrostatics can be added to almost any short-range potential with two rules (a Coulomb form with charges that depend on environment; no training on DFT partial charges), needing only ordinary energy and force data. Limits they state: no global charge response in metals (an electrode), no rule for the dielectric constant at interfaces between different materials, difficulty spreading the force calculation over many GPUs, and no foundation model that includes it. This partly contradicts held leaf V-196, whose long-range obstacle is thus smaller than assumed. | new leaves: 2
- S3 | https://arxiv.org/pdf/2405.07105 (Deng et al., "Overcoming systematic softening in universal machine learning interatomic potentials by fine-tuning", 2024) | read in full: no (read abstract, introduction and the first part of the discussion; skipped the benchmark details) | The authors say three universal potentials under-predict energies and forces for surfaces, defects, solid solutions, phonons, ion migration barriers and high-energy states; the cause is that training data are drawn from relaxation runs near energy minima; a single added data point fixes much of it; they argue for datasets with better sampling of the energy surface. Data design. | new leaves: 1
- S4 | https://arxiv.org/pdf/2611.16528 (Tuzhykov et al., "Edge-scaling softening of a universal machine-learned potential", Nov 2026) | read in full: no (read abstract and the conclusions; skipped the data tables) | The authors report that a recent universal potential (SevenNet, an "omni" version) still under-estimates all 28 vacancy and divacancy energies in a small graphene flake, by 0.30 to 0.74 eV and 0.65 to 1.11 eV growing with the number of broken bonds, while Stone-Wales rotations differ by 0.013 eV; "a single additive offset would not describe the data"; they propose staged use (screen with the potential, confirm with DFT). One system, one model, not an independent confirmation of a general rule. | new leaves: 1
- S5 | not read (arXiv 2312.01416, "Uncertainty-biased molecular dynamics for learning uniformly accurate interatomic potentials", seen only as a title in a listing) | read in full: no (title only) | not read | new leaves: 0

## Value leaves
### V: A potential that runs molecular dynamics for microseconds without a single unphysical event or energy drift, with the guarantee built into the model
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: simulators of reactions, materials and biomolecules
- state: works at cost
- worth: speculative: a failed run late in a long simulation wastes the whole run; a certificate removes the need to check every trajectory
- model: designed
- obstacles: S1 says stability needs no exploding molecules (from gaps in the data) and no energy drift (non-conservative force models heat the system); it states as open whether the symplectic structure of the equations of motion can be learned or must be built in. Design question.
- practice: energy-conserving models (forces as gradient of energy), checks after training, retraining when a failure appears
- math: a model class whose energy is provably bounded below, with a repulsive core guaranteed at short distance and a smoothness bound (Lipschitz) that fixes a safe time step, for every configuration and not only near the data
- mark: in source
- source: S1

### V: A stated error bar on a physical result (a rate, a free energy, a diffusion constant) computed from a potential, derived from the potential's force errors
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: users of potentials for kinetics and thermodynamics
- state: stalled
- worth: speculative: today a user trusts a potential because the force error on a test set is small; S1 says that does not reliably predict how well dynamics comes out
- model: fitted
- obstacles: S1 reports no direct correlation between reduced force error and performance in dynamics; the missing piece is error propagation from potential to averaged observables. Mathematics question (sensitivity of thermodynamic averages to perturbations of the energy).
- practice: run the observable with several independently trained potentials and compare the spread; confirm against DFT on small cases
- math: bounds on the change of a free-energy difference or a rate under a perturbation of the potential of stated size in a stated norm; linear-response formulas exist, bounds with guarantees for rare events do not
- mark: in source
- source: S1

### V: A universal potential whose error does not grow in high-energy and far-from-equilibrium configurations (barriers, defects, radicals, surfaces)
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: users of universal potentials for catalysis, battery and defect studies
- state: works at cost
- worth: speculative: reaction rates and defect energies depend on exactly the configurations where today's universal potentials under-estimate
- model: designed
- obstacles: S3 attributes the softening to training data sampled near energy minima and shows one added point fixes much; S4 shows a recent "omni" potential still under-estimates every radical-type defect energy by 0.3 to 1.1 eV in one system, with no single offset. S1 says larger datasets with off-equilibrium sampling "show promise". A data-design question (which configurations to include) that has a mathematical form; the training cost is large but known.
- practice: fine-tune per system on a few DFT points; staged workflow of screening then DFT confirmation (S4)
- math: a sampling design for configuration space with a proof that the energy-surface error is uniformly bounded on the region the intended simulation will visit; links to certified active learning
- mark: in source
- source: S3

### V: A potential that treats a metal electrode at fixed voltage, with global charge response, together with the electrolyte at near quantum accuracy
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: electrochemists simulating interfaces (it is the missing piece of held V-197)
- state: works at toy scale
- worth: speculative: gives the electrochemical interface a tractable simulation at long times
- model: designed
- obstacles: S2 says its method gets long-range electrostatics easily for insulating and ionic systems but cannot give global charge equilibration in a metal, and has no rule for the dielectric constant at interfaces between materials; a remedy coupling to an explicit metal-electrode model was tried (LES with a metal-wall model). Design question; a held leaf (V-196) lists long-range as an obstacle, which S2 shows is smaller than assumed.
- practice: ab initio molecular dynamics for tens of picoseconds; classical constant-potential models with fitted parameters
- math: a consistent formulation of local charge learning with a global constraint (a charge equalisation with a proof of uniqueness and of size consistency); partly known from fluctuating-charge models
- mark: in source
- source: S2

### V: A quantum-accurate potential whose cost per atom per step is within a factor of ten of a classical force field
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: simulators of large systems (millions of atoms) and long times
- state: works at toy scale
- worth: speculative: S1 says current potentials are orders of magnitude more expensive than classical force fields, limiting realistic systems
- model: designed
- obstacles: S1 says graph networks are inefficient at scale and long-range terms add cost; S2 adds that the force calculation through a global energy is hard to spread over many processors. Architecture and algorithm design, with engineering.
- practice: simpler body-ordered models are faster but less accurate; distilled small models
- math: approximation results giving the least number of terms for a stated accuracy in the energy expansion (body-order and cutoff trade-offs); partly known for the atomic cluster expansion
- mark: in source
- source: S1

### V: Potentials fitted to measured dynamical quantities (diffusion, spectra, rates) with gradients that are cheap and have bounded variance
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: groups who want potentials to agree with experiment, not only with DFT
- state: stalled
- worth: speculative: DFT has its own errors; experimental data would correct them, which S1 stresses
- model: fitted
- obstacles: S1 calls training with dynamical observables the most notable unresolved technical challenge, because differentiating through the whole simulation is too expensive and, in chaotic dynamics, gradients can blow up; reweighting, implicit differentiation and adjoint methods work for equilibrium quantities. Method (mathematics) question.
- practice: fit equilibrium averages such as radial distribution functions; leave dynamics to chance
- math: gradient estimators for time-correlation functions in chaotic systems with bounded variance (linear-response or shadowing based)
- mark: in source
- source: S1

### V: Infrared spectra and dielectric response of liquids and interfaces computed from potential-driven dynamics, without a fit
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: spectroscopists who need long, converged simulations (links to computational spectroscopy and held V-203)
- state: works at toy scale
- worth: speculative: a spectrum needs dipole and polarisation along a long trajectory, which DFT cannot supply
- model: designed
- obstacles: S2 says its approach gives dipoles and Born effective charges from ordinary energy and force data, but needs one fixed high-frequency dielectric constant for bulk and has no consistent choice for inhomogeneous systems. Design question at interfaces.
- practice: short ab initio runs; empirical charge models
- math: a rule for the screening constant across interfaces (a consistency condition for polarisation in inhomogeneous media)
- mark: in source
- source: S2

### V: Foundation potentials that, after a small amount of fine-tuning, beat a model trained from scratch on the same task, with measured scaling laws
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: all users of potentials
- state: works at toy scale
- worth: speculative: the case for the whole foundation-model programme
- model: fitted
- obstacles: S1 says foundation potentials are "not yet demonstrably better" than from-scratch models and that scaling laws are not shown; also notes that some large training sets (those behind commercial models) are not released. Mostly data, compute and coordination, not design; weak for this search.
- practice: fine-tuning with a few points (S3)
- math: none seen
- mark: in source
- source: S1

### V: One potential trained across several levels of quantum theory (DFT and more accurate methods) that recovers the accurate level where it is available
- topic: CHEM.physical.machine-learned-interatomic-potentials
- wants: chemists who need better than DFT accuracy for barriers and weak interactions
- state: works at toy scale
- worth: speculative: DFT errors set the ceiling of every current potential
- model: fitted
- obstacles: S1 lists different levels of theory among the tasks a foundation model should handle, and notes that training across multiple types of datasets is difficult; high-level reference calculations are expensive (cost). Mostly cost and data.
- practice: train on DFT; correct small systems with higher-level calculations
- math: multi-fidelity learning with an error bound relating levels
- mark: in source
- source: S1

## Impressions
The leaves with a clean mathematical object are stability by construction, error propagation from forces to observables, uniform accuracy by sampling design, and gradients for dynamical observables. Each has an obstacle that the field's own perspectives name in design terms. Two pages changed what I had assumed: S2 shows the long-range problem is simpler than the held leaf V-196 states (the open piece is metals and interfaces), and S1 argues that symmetry need not be built in, which makes guarantees such as stability (not symmetry) the part where design still counts. The softening result is the best-documented failure: it was seen in 2024 for three models and again in November 2026 in a newer one, though the latter is a single small system. Mathematics would clearly not help with the size of training sets, access to commercial data, or the cost of higher-level reference calculations.

## Not covered
Spin and magnetic systems; electronic-temperature effects; excited-state potentials (see photochemistry); polymers and biomolecule force-field replacement; the uncertainty-biased molecular dynamics paper (2312.01416, not read); the Chem. Rev. review of machine-learned force fields (not opened); benchmark studies of elasticity and phonons with universal potentials (listed, not read).
