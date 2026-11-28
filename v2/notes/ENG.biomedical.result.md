# ENG.biomedical: Biomedical engineering (result pass)

## Before reading
Biomedical engineering applies mechanics, control, signal processing and fluid physics to the body and to devices that touch it. Its own theory is thinner and more model-dependent than that of the other engineering units, because the objects of study are fitted models of living tissue, not designed systems. The results that are checkable fall into a few kinds. Well-posedness and reduction theorems for the equations of physiology (the bidomain model of heart tissue, finite elasticity for soft tissue, contact problems for implants). Exact design formulas for devices (dialyser clearance for a counter-current exchanger, hydraulic resistance networks in microchannels, chaotic advection for mixing at low Reynolds number, the minimum-energy stimulus waveform for a leaky neuron). Stability results for interaction with a person (passivity, hybrid zero dynamics for walking). Inverse-problem results (the inverse problem of electrocardiography is unique but ill-posed). And limit theorems that link molecular noise to cell behaviour (ion-channel noise tends to the deterministic model). The open gaps are mostly guarantee gaps: a closed-loop insulin controller whose worst-case glucose excursion is known, a patient heart model that is identifiable before measurement, a brain decoder that stays accurate without recalibration, a compilable programmable microfluidic chip. Before reading I listed the leaves from my own knowledge. Note on method: the shared web-search budget ran out before this unit, so I found pages by following reference lists on pages that did open (Wikipedia pages and the open-access full texts they cite) rather than by search. The sources are therefore weaker than in the earlier units: overviews and one review, with only one mathematical paper. The strongest results below come from my own knowledge, marked "own", and should be treated as unverified recollection.

## Sources
- S1 | https://en.wikipedia.org/wiki/Artificial_pancreas | read in full: no (introduction, the three classes of automated insulin delivery, required components; skipped history of products and trials) | what the commercial systems do and what is still announced by users | new leaves: 1
- S2 | https://en.wikipedia.org/wiki/Bidomain_model | read in full: no (introduction, unknowns, the standard equations, the ionic model, the torso region and the derivation; skipped numerical methods) | formulation of the heart-tissue electrical model | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10403483/fullTextXML | read in full: no (abstract, introduction, the whole section on challenges and threats, conclusion; skipped the bibliometric analysis) | review of brain-computer interfaces (2023) | new leaves: 1
- S4 | https://arxiv.org/pdf/1001.2474 | read in full: no (abstract, introduction and statement of purpose and perspectives; skipped the proofs and numerical sections) | Pakdaman, Thieullen and Wainrib: fluid limit theorems for stochastic hybrid systems with application to neuron models | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Microfluidics | read in full: no (introduction, physics of small scales, section on continuous-flow and droplet systems, headings of application sections) | microfluidic physics and device classes | new leaves: 2
- S6 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7970876/fullTextXML | read in full: no (first half of a short editorial: abstract, introduction and the first two of its three subcategories) | overview of neuroprosthetic devices and their medical applications | new leaves: 0

## Result leaves
### R: The bidomain model of cardiac tissue (two coupled equations for the transmembrane and extracellular potentials, with an ionic model as a set of ordinary differential equations) has weak solutions that exist and are unique for the standard ionic models under stated growth conditions, as a degenerate parabolic-elliptic system
- topic: ENG.biomedical.physiological-modelling
- status: proven
- detail: Colli Franzone and Savare (2002); Bourgault, Coudiere and Pierre (2009), from memory. S2 gives the formulation (anisotropic intracellular and extracellular conductivity tensors, surface-to-volume ratio of the membrane, membrane capacitance, ionic current) and says it generalises cable theory. Missing: well-posedness with the most detailed human ionic models and with a coupled torso and mechanics.
- type: well-posedness theorem
- used: underlies simulation codes
- mark: in source
- source: S2

### R: The monodomain reduction (a single equation for the transmembrane potential) is exactly equivalent to the bidomain model only when the intracellular and extracellular conductivity tensors have equal anisotropy ratios; real cardiac tissue has unequal ratios (about 10 to 1 intracellular, 5 to 2 extracellular), and then the difference is qualitative, not only quantitative, for stimulation, magnetic fields and shock response
- topic: ENG.biomedical.physiological-modelling
- status: proven
- detail: S2 states the unequal-anisotropy facts and examples; the exact equivalence statement is a standard calculation. A page overturned a belief of mine: I had taken monodomain as a small, controlled error. Missing: an error bound for the reduction in terms of the anisotropy mismatch, which would justify when the cheaper model is safe for a patient-specific plan.
- type: reduction condition and gap
- used: monodomain used in routine simulation
- mark: in source
- source: S2

### R: The inverse problem of electrocardiography: finding epicardial potentials from body-surface potentials is a Cauchy problem for the Laplace equation in the torso, which has a unique solution but is exponentially ill-posed (Hadamard), so regularisation is needed; finding the cardiac source itself (current dipoles or transmembrane potentials) from outside potentials is non-unique
- topic: ENG.biomedical.physiological-modelling
- status: proven
- detail: Classical (Helmholtz non-uniqueness; analytic continuation for uniqueness of the Cauchy problem), from memory. S2 notes the torso is modelled by a generalised Laplace equation with isolated boundary, which makes the potential statement a Cauchy problem. Missing: a criterion for what additional measurements or model constraints make cell-level parameters identifiable, V-260's gap.
- type: uniqueness and ill-posedness
- used: used in electrocardiographic imaging
- mark: own
- source: S2

### R: Identifiability before measurement: for a model given by polynomial or rational ordinary differential equations, structural global identifiability of its parameters from stated outputs can be decided by differential-algebra algorithms (Ljung and Glad 1994, and software based on them), but no such decision procedure exists for the bidomain model with a detailed ionic model and body-surface electrocardiogram as output
- topic: ENG.biomedical.physiological-modelling
- status: open
- detail: The ordinary-differential-equation part is from memory. Missing: an identifiability theorem for the partial differential equation model, and a practical identifiability test with noise.
- type: decision procedure with gap
- used: used for small models
- mark: own
- source: S2

### R: Fluid-limit theorems for stochastic ion channels: for a neuron model in which N independent channels jump between open and closed states, coupled through the membrane potential, the potential converges to the deterministic model as N grows, with exponential convergence speed (law of large numbers), a diffusion (Langevin) approximation, and a functional central limit theorem for the fluctuations
- topic: ENG.biomedical.physiological-modelling
- status: proven
- detail: S4 (2009 to 2010). It also gives a quantitative way to ask how many channels a neuron needs to be reliable over a given time, and applies it to a Morris-Lecar model for frequency and spike-timing coding. Missing (from S4): spatial extent, weaker independence assumptions, escape problems and large deviations.
- type: limit theorem linking molecular noise to a cell model
- used: not used outside neuroscience
- mark: in source
- source: S4

### R: Glucose-insulin dynamics have a limit on unannounced-meal control: for any controller that cannot give negative insulin and acts through an insulin pharmacokinetic delay of the order of an hour to peak action, the minimum over all controllers of the worst-case glucose excursion after an unannounced meal of size M, subject to no hypoglycemia for the whole set of patients, is positive and computable for a model family
- topic: ENG.biomedical.physiological-modelling
- status: open
- detail: My own formulation; I did not find a proof in any source. S1 describes the classes of system: low-glucose suspend, hybrid closed loop (users still announce meals and enter doses), and fully closed loop (no meal announcement); fully closed loop is the stated goal. The value-pass note for this subfield says insulin takes about 70 minutes to peak. What is missing: the minimax value for a stated model with bounded parameter uncertainty and a controller achieving it (a theorem that would show whether the goal is possible at all with insulin alone).
- type: fundamental performance limit (minimax) with unknown value
- used: not used
- mark: own
- source: S1

### R: Robust forward-invariant set for glucose control: a controller and a set of glucose and insulin states from which, for every parameter within a stated patient set and every meal in a stated set, the glucose stays between hypoglycemic and hyperglycemic bounds
- topic: ENG.biomedical.physiological-modelling
- status: open
- detail: My own statement. Existing systems use model-predictive extrapolation of glucose (S1: predictive low-glucose suspend uses a model to extrapolate a few readings) and empirical testing. Missing: any proved invariance with a stated parameter set and a validated patient model; a related gap is simulated patients that stand in for part of a trial (V-319).
- type: invariance certificate for a medical controller
- used: not used
- mark: own
- source: S1

### R: Polyconvex stored-energy functions guarantee existence of minimisers in finite elasticity (Ball 1977), and anisotropic fibre-reinforced soft-tissue models can be built polyconvex (Balzani, Neff, Schroeder and Holzapfel 2006), which gives a well-posed base for heart, artery and organ models
- topic: ENG.biomedical.biomechanics
- status: proven
- detail: From memory. Missing: well-posedness and real-time error bounds for viscoelastic, growing and remodelling tissue, and for fast-enough simulation to steer a surgical robot on soft tissue (V-314).
- type: existence theorem for a model class
- used: used in cardiac and vascular simulation
- mark: own
- source: prior

### R: Frictionless unilateral contact (Signorini problem) between an implant and bone has a unique solution (Fichera 1964), while with Coulomb friction existence is proved only for small friction coefficients and uniqueness can fail
- topic: ENG.biomedical.biomaterials-and-implants
- status: proven
- detail: Fichera (1964); Necas, Jarusek and Haslinger (1980), from memory. Missing: well-posed frictional contact with the micromotion and bone remodelling that drive implant loosening, and a validated loosening criterion (the value-pass note for this subfield states that loosening criteria are not agreed).
- type: well-posedness with a friction gap
- used: underlies finite element analysis of implants
- mark: own
- source: prior

### R: Bone remodelling around an implant: adaptive-elasticity models in which bone density adjusts to a mechanical stimulus have equilibria that are optimal in a stiffness-at-fixed-mass sense (a link to minimum-compliance topology optimisation), but a proved-well-posed remodelling model with a validated prediction of stress shielding and long-term loosening does not exist
- topic: ENG.biomedical.biomaterials-and-implants
- status: open
- detail: Cowin and Hegedus (1976), Huiskes and colleagues (1987 onward), from memory; the equilibrium-optimality link is my understanding and unverified. Missing: existence and stability of remodelling solutions, and clinical validation; this is the gap behind V-268 and V-322.
- type: model well-posedness and validation gap
- used: used in research implant design
- mark: own
- source: prior

### R: Minimum-energy stimulus waveform for a leaky integrate-and-fire neuron: among current waveforms that bring the membrane to threshold at a given time, the one with minimum integrated squared current is an exponentially rising pulse, not a rectangular one
- topic: ENG.biomedical.neural-engineering
- status: proven
- detail: A direct Cauchy-Schwarz / variational calculation in the passive-membrane model (derived by me; the matching literature on non-rectangular waveforms for nerve stimulation is from memory). Missing: the result for Hodgkin-Huxley-type dynamics with proved optimality, and for safety limits on charge per phase.
- type: closed-form optimum
- used: not used as stated
- mark: own
- source: prior

### R: Closed-loop neurostimulation with proved stability: a controller that tunes stimulation amplitude from a recorded biomarker (for example beta-band power for Parkinson's tremor), with a proof that the biomarker stays within a safe band for a stated set of patient dynamics
- topic: ENG.biomedical.neural-engineering
- status: open
- detail: S3 and the neuroprosthetics editorial S6 describe responsive neurostimulation and deep brain stimulation only as clinical practice. The value-pass note says limited understanding of the disease dynamics stops retuning without a specialist. Missing: a dynamical model class, an identifiability result, and a guarantee.
- type: closed-loop guarantee for an implant
- used: some responsive systems are used clinically without proof
- mark: own
- source: S3

### R: A brain decoder that keeps its accuracy under bounded drift of the recorded neural signals without new labelled data
- topic: ENG.biomedical.neural-engineering
- status: open
- detail: S3 states that most brain-computer interface applications need calibration data to undo changes from neural plasticity or micromovement of electrode arrays, so decoder retraining is frequent; a cited brain-to-text handwriting study still needed daily retraining. A stable low-dimensional neural manifold is reported empirically in the wider literature (from memory, not read). Missing: a drift model under which unsupervised alignment provably restores accuracy with a stated sample size.
- type: robustness guarantee gap
- used: not used
- mark: in source
- source: S3

### R: Michaels' formula for a counter-current dialyser: the solute clearance K of a hollow-fibre dialyser is K = Qb (exp(Z) minus 1) divided by (exp(Z) minus Qb/Qd), where Z = (KoA/Qb)(1 minus Qb/Qd), Qb and Qd the blood and dialysate flows and KoA the mass-transfer area coefficient; and single-pool urea kinetics decay exponentially with rate K/V
- topic: ENG.biomedical.medical-instrumentation
- status: proven
- detail: Michaels (1966), from memory; exact for the idealised counter-current exchanger. Missing: a design theorem for a wearable continuous system with sorbent regeneration, safe handling of gas bubbles and kinks (V-262's stated obstacles), with proved limits on bubble transport in the circuit.
- type: exact design formula
- used: dialyser design and dosing
- mark: own
- source: prior

### R: Compressed sensing in magnetic resonance: random uniform undersampling of Fourier data fails for wavelet-sparse images because of coherence between the Fourier and wavelet bases; variable-density sampling matched to sparsity-in-levels (more samples at low frequencies) gives recovery guarantees
- topic: ENG.biomedical.medical-instrumentation
- status: proven
- detail: Adcock, Hansen, Poon and Roman (2017) from memory. The general compressed sensing theorem is held as RP-124. Missing: guarantees for the clinical sampling trajectories (spirals, radial) and for learned reconstructions, which can be unstable (see held RP-127).
- type: sampling guarantee under structure
- used: clinical accelerated MRI uses variants
- mark: own
- source: prior

### R: Verification of implanted cardiac devices against a heart model: a pacemaker modelled as timed automata can be checked exhaustively against a set of timing properties, but a proof of safety in the closed loop with a heart requires a heart model whose parameters are validated, and none is
- topic: ENG.biomedical.medical-instrumentation
- status: partial
- detail: Pacemaker formal-methods challenge and closed-loop verification with heart models (Jiang, Pajic, Mangharam and others, 2010s), from memory. Missing: a validated, parameter-set-covering heart model and a proved safety envelope for defibrillators (V-318).
- type: formal verification with a modelling gap
- used: used in research and by regulators as a challenge problem
- mark: own
- source: prior

### R: Chaotic advection: at low Reynolds number (Stokes flow, reversible), stirring cannot be achieved by reversal and diffusion alone has mixing length growing in proportion to the Peclet number, but a flow with chaotic streamlines (a staggered-herringbone pattern or alternating cross-flows) mixes with length growing only with the logarithm of the Peclet number
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- status: proven
- detail: Aref (1984); Stroock and colleagues (2002), from memory; S5 states that the Reynolds number in microchannels becomes very low and laminar flow results. Missing: a guaranteed homogeneity (mixing quality at a stated time with stated tolerance on geometry and flow rate) for a programmable chip, V-266's requirement.
- type: scaling law for a design principle
- used: used in micromixer design
- mark: in source
- source: S5

### R: Fluidic networks at low Reynolds number: the pressure-flow relation of a channel network is linear (Hagen-Poiseuille hydraulic resistances obeying a Kirchhoff-type law), so flows in any network of channels with fixed pressures or flows are given by a Laplacian linear system and each such network can be analysed by superposition; programmed valves provide the nonlinearity
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- status: proven
- detail: Standard consequence of Stokes flow, from memory; S5 describes passive capillary flow control with elements like flow resistors, and continuous-flow systems. A held leaf T-M10 covers flow-splitting layouts with a bound on imbalance. Missing: compilation from an assay protocol to a valve-and-channel layout with proved timing and mixing (V-266).
- type: linear-network structure
- used: used in design
- mark: in source
- source: S5

### R: Valve multiplexing: in a large-scale integrated microfluidic chip, n control lines can address 2 to the power n over 2 independent flow channels by binary multiplexing, because each channel is closed by the combination of valves it passes
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- status: proven
- detail: Thorsen, Maerkl and Quake (2002), from memory. Missing: a compiler that takes an assay protocol, places and routes channels and valves with guaranteed timing and no cross-contamination, with a proved optimality or approximation bound; deciding the best layout is combinatorial and I believe NP-hard (not found in a source).
- type: combinatorial design result plus open compilation problem
- used: used in commercial chips
- mark: own
- source: prior

### R: Droplet routing on a digital (electrowetting) microfluidic grid, avoiding unintended mixing of droplets that stay at least a fixed number of cells apart, is a multi-agent path problem with fluidic constraints
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- status: open
- detail: S5 describes digital microfluidics as droplets manipulated on a substrate by electrowetting, by analogy to digital microelectronics. My assumption of its complexity (NP-hard in general) is from memory and not verified. Missing: a complexity classification and an algorithm with a guarantee of completion time with no deadlock and no unintended contact; the held leaf RP-084 covers local rules for gathering and coverage by robots.
- type: path-planning with safety separation
- used: used heuristically in chip design software
- mark: own
- source: S5

### R: Walking with hybrid zero dynamics: for a planar biped with impulsive foot impact, a controller can enforce a virtual constraint that makes a periodic walking gait an exponentially stable limit cycle, and stability of the impact-to-impact map (Poincare map) reduces to a one-dimensional map on the zero-dynamics manifold; passive dynamic walkers achieve stable limit cycles down a slope
- topic: ENG.biomedical.rehabilitation-engineering
- status: proven
- detail: McGeer (1990) for passive walking; Westervelt, Grizzle and Koditschek (2003) and Grizzle and colleagues (2001), from memory. Missing: guarantees on robustness to terrain and to an unknown human partner, and the extension to prostheses that must infer the wearer's intent on any person without training (V-261).
- type: limit-cycle stability construction
- used: used in exoskeleton and prosthesis research
- mark: own
- source: prior

### R: Coupled stability of a robot interacting with a human limb: a controller that is passive (with respect to the interaction port) interacting with any passive environment is stable, so an assistive device with passive impedance control is safe whatever the limb does; a powered device that injects energy is not passive, and "energy tank" schemes restore a bound by limiting stored energy
- topic: ENG.biomedical.rehabilitation-engineering
- status: proven
- detail: Colgate and Hogan (1988) for passive coupled stability; energy-tank methods by Ferraguti and colleagues (2013), from memory. Missing: a guarantee for powered devices that adapt their assistance by learning, and for the nonpassive behaviour of a limb with spasticity or reflex.
- type: stability from passivity
- used: used in rehabilitation robots
- mark: own
- source: prior

### R: Surface-signal control of a prosthetic hand: a classifier or regressor on surface muscle signals whose output intent is provably invariant to electrode shift, sweat and fatigue drift, so the hand does not need frequent retraining
- topic: ENG.biomedical.rehabilitation-engineering
- status: open
- detail: My statement of the gap named in the value-pass note (V-316: signals drift with sweat, fatigue, limb position and electrode shift) and parallel to the brain decoder leaf above (calibration data and retraining named by S3 as the barrier to convenience). Missing: a drift model with an invariance guarantee and bound on the loss.
- type: robustness guarantee gap
- used: not used
- mark: own
- source: S3

## Link hints
- Fully closed-loop insulin limit (open) with V-258 and V-312: an artificial pancreas needing no meal announcement; the minimax theorem would say if it is possible with insulin alone.
- Robust invariant set for glucose with V-319: simulated patients standing in for a clinical trial, needing a covering patient set.
- Bidomain well-posedness and monodomain error with V-259: a heart model that plans ablation reliably.
- Inverse problem of electrocardiography and identifiability with V-260: checking identifiability before the patient is measured.
- Pacemaker verification with V-318: pacemakers proved safe against the heart they sit in.
- Fluid-limit theorem for ion channels with V-315 and V-263: channel noise and signal variability in neural interfaces (quantifying reliability from number of channels).
- Brain decoder drift gap with V-263: years of use without recalibration.
- Prosthetic-hand drift gap with V-316 and V-261: intuitive control that users keep wearing.
- Hybrid zero dynamics and passivity with V-261: a leg prosthesis that infers intent on any person.
- Dialyser design formula with V-262: wearable artificial kidney.
- Valve multiplexing and chaotic advection with V-266: microfluidic circuits compiled from an assay protocol with timing and mixing guaranteed.
- Droplet routing with V-266 and V-124: guaranteed completion for many agents.
- Signorini contact and remodelling gap with V-268 and V-322: patient-specific implants provably not loosening.
- Polyconvex soft-tissue models with V-314: surgery robots on soft tissue.
- Closed-loop neurostimulation guarantee with V-315: self-retuning stimulators.

## Impressions
This unit gave the thinnest evidence of the six. The transferable results are exact device formulas and well-posedness theorems, which are clean but small. The biggest idea is a pair of precise open questions that I formulated myself: the minimax performance limit for glucose control with a delayed, one-sided actuator, and an invariance proof for a medical controller. Both are statements about designed systems (controllers) in a fitted model, and a proof or counter-example could be checked by machine in the model. A page overturned a belief on monodomain reduction. All drift problems (neural decoders, prosthetic hands) have the same unresolved shape: no model of the drift under which recalibration-free accuracy is provable.

## Not covered
Medical imaging reconstruction beyond the compressed sensing leaf, biosignal processing, cell and tissue mechanics, drug delivery pharmacokinetics, hemodynamics (Windkessel and one-dimensional blood flow models), tissue engineering, radiotherapy planning optimisation, hearing and vision prostheses, respiratory models. Web search was not available for this unit.
