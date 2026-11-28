# CHEM.physical.machine-learned-interatomic-potentials: Machine-learned interatomic potentials (result pass)

## Before reading
Machine-learned interatomic potentials replace quantum calculations of the energy of a set of atoms by a fitted function used in molecular dynamics. Theory about them comes in five kinds. (1) Representation theory: which functions of an atomic environment are complete and what symmetric networks can and cannot distinguish (completeness of descriptors is held as RP-806; geometric expressivity and cost reductions are new here). (2) Physical constraints a potential must obey for simulation to make sense: forces as exact derivatives of one energy, long-range electrostatics, smoothness. (3) Error transfer: what an energy error does to sampled averages, rates and stability. (4) Scaling and benchmarking: empirical power laws and the question of how to tell if a model is good. (5) Uncertainty: knowing when the model is out of its depth. Designed content: the constructions here are architectures and training schemes; the open problems ask for guarantees. Already held and not repeated: completeness of atom-centred descriptors (RP-806), finite cutoffs cannot give long-range electrostatics (RP-1254), Ewald error estimates (RP-1253), nearsightedness of electronic matter, symplectic integrators and shadow Hamiltonians (RP-244), complexity of the universal functional, coupled cluster analysis, conformal prediction in general (RP-355). I looked for new statements beyond these.

## Sources
- S1 | https://arxiv.org/html/2606.07327v1 (Creed et al., "Six open questions in machine-learned interatomic potential foundation models", June 2026) | read in full: partly. Read: abstract, the introduction opening, section 1.1 (expressivity) and the opening of 1.2 (scalability), section 3.2 and the start of 3.3 (why local message passing fails at long range and the architectural fixes), section 6 (how to tell whether a model is good) and the conclusion. Not read: sections 2, 4, 5 and the rest of 1 and 3 | open questions framing | new leaves: 4
- S2 | https://arxiv.org/html/2512.18029v1 (Kim and Cheng, "Long-range electrostatics for machine learning interatomic potentials is easier than we thought", perspective, December 2025) | read in full: partly. Read: abstract, the introduction (all), the survey of strategies in Fig. 1, the section "Limitations and open questions" and the conclusion and outlook. Not read: section I (the two principles in detail) and section II | design principles for long-range charge-based potentials | new leaves: 3
- S3 | https://arxiv.org/pdf/2412.11569 (Bigi, Langer, Ceriotti, "The dark side of the forces: assessing non-conservative force models for atomistic machine learning", version 6 of October 2025) | read in full: partly. Read: abstract, introduction, section 3.4 and the opening of section 4 (the theoretical remarks on missing Hamiltonian), the model descriptions, the paragraph on temperature drift and multiple time stepping, and the discussion. Not read: the geometry-optimisation and other molecular dynamics experiments in detail | what goes wrong when forces are not derivatives of an energy | new leaves: 2
- S4 | arXiv abstract pages via the query interface: 2301.09308 (expressive power of geometric graph neural networks), 2302.03655 (reducing SO(3) convolutions to SO(2)) | read in full: no (abstract only, and the first is cut off after its second point) | expressivity and cost of equivariant networks | new leaves: 2
- S5 | WebSearch result summary (one query) | read in full: no (search summary) | pointers only, used to find S1 and S2 | new leaves: 0
- S6 | no page (from memory, marked own) | read in full: not applicable | remaining leaves | new leaves: 6

Overturned by pages: S3 overturned my expectation that a force model without an energy would merely be a little inaccurate: the paper reports that for a direct-force model of liquid water the kinetic temperature drifts without bound in constant-energy dynamics at a rate of order 7000 billion kelvin per second (and ten times worse for a general-purpose pretrained model), thermostats can hide but not remove it, and that this negates the computational advantage of direct-force architectures; the best use is multiple time stepping in which conservative forces are evaluated once every eight steps. S2 overturned my belief that long-range electrostatics in a learned potential needs partial charges taken from density functional theory: the authors argue that training on those partial charges is itself harmful because they are ambiguous, and that a Coulomb form with latent environment-dependent charges learned from energies and forces alone is enough. S1 corrected my loose usage of over-smoothing as an inherent property of deep graph networks: it reports a result that over-smoothing is not inherent to all deep graph networks and that over-squashing arises by two distinct mechanisms.

## Result leaves
### R: Conservative forces are needed for dynamics: if forces are predicted directly rather than as the derivative of one energy, no Hamiltonian exists for the dynamics, so the symplectic structure and the equipartition theorem lose their proofs; empirically a direct-force water model heats without bound in constant-energy dynamics (a rate of order 7000 billion kelvin per second for a custom model, ten times more for a pretrained general-purpose model), thermostats must be tuned and then disturb time-dependent properties and sampling efficiency, and geometry optimisation has ill-defined convergence.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: S3. The theoretical part is an argument (no Hamiltonian, so the shadow-Hamiltonian guarantee of RP-244 does not apply), the rest is measurement. Missing: a theorem bounding the drift or the sampling bias of dynamics driven by a force field with a given curl (non-conservative part) in terms of the size of that part.
- type: necessary condition for stable simulation
- used: used to decide model architecture in current potentials
- mark: in source
- source: S3

### R: Multiple time stepping with a direct-force model: a model trained to predict both direct and conservative forces (pretrained on direct forces and fine-tuned by backpropagation) can be run with the cheap direct forces at most steps and the conservative forces once every few steps (eight in the test), which recovers stable constant-energy dynamics (kinetic temperature fluctuating about the initial value) while keeping most of the speed advantage.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: S3, tested on liquid water with one architecture family. Missing: a proved stability and error bound for the multiple-time-step scheme with non-conservative inner forces, as exists for classical reversible multiple time stepping.
- type: hybrid scheme with empirical validation
- used: used in published pretrained potentials
- mark: in source
- source: S3

### R: Open: a cheap diagnostic of non-conservative behaviour. Rotational symmetry violation is easy to monitor and correct at inference, but assessing non-conservative behaviour needs the explicit Jacobian of the force field (its antisymmetric part), as both a diagnostic and a loss term; a certified bound on the curl of a learned force field over the region visited by a simulation would let one decide when direct forces are safe.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: S3 discussion. Missing: a sampling-based or analytic certificate for the antisymmetric part of the Jacobian over the visited configurations.
- type: missing certificate
- used: not used outside the field
- mark: in source
- source: S3

### R: Latent Ewald summation design principles: a short-range machine-learned potential can be augmented with long-range electrostatics by (i) adding a Coulomb energy (evaluated by Ewald summation) with environment-dependent latent atomic charges computed from local features, and (ii) not training on density-functional partial charges, which are ambiguous; only standard energy and force labels are required, many short-range architectures can be extended (reported for MACE, NequIP, Allegro and others), and dipoles and Born effective charges can then be extracted.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: S2 (perspective by the method's authors, so claims of ease are theirs; the held leaf RP-1254 says finite-cutoff models cannot represent long-range electrostatics). Missing: an approximation theorem for what class of long-range energies is representable by latent local charges, and independent benchmarks.
- type: design rule for incorporating a physical term
- used: used in published models (MACE LES variants trained on molecular datasets)
- mark: in source
- source: S2

### R: Open: global charge equilibration in metals and with mobile carriers. In latent-charge models the charges follow from local features, so there is no mechanism for truly long-range charge transfer mediated by mobile carriers; in a metal or a delocalised system an applied field redistributes charge globally, for example the induced surface charge on a macroscopic electrode, and a purely local scheme fails; the proposed remedy is to couple the learned model to an explicit metallic boundary model.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: S2 limitations section. Missing: a learned potential whose total energy includes constant-potential electrode response with a proof or test of correctness (see electrochemistry topic, V-197).
- type: missing nonlocal capability
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: Born effective charges and response properties at interfaces. Extracting Born effective charge tensors for periodic systems requires a constant high-frequency dielectric permittivity of a homogeneous bulk; for interfaces between materials with different permittivities it is not clear how to choose or generalise it.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: S2. Missing: a consistent definition of response properties for inhomogeneous systems within learned potentials.
- type: missing definition
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: a foundation potential, trained over broad chemical space, that includes long-range electrostatics and keeps the gains seen on molecular data; a latent-electrostatics variant trained on a molecules-and-clusters dataset is more accurate than its short-range counterpart and predicts dipoles and Born effective charges reliably, but it is unknown whether the gain survives larger molecular and bulk datasets.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: S2 limitations. A 2026 paper by Sanocki and Zavadlav is reported (in a search summary, S5, not read) to say that strictly local models such as Allegro likely overestimate short-range interactions to compensate for missing long-range terms, which is a reason such a model may be needed. Missing: a benchmark showing the benefit across a diverse bulk and interface dataset.
- type: missing large-scale test
- used: not used outside the field
- mark: in source
- source: S2

### R: Limits of local message passing: models whose messages are limited to a cutoff neighbourhood have receptive fields growing with depth, suffer from over-smoothing (node embeddings becoming alike), over-squashing (exponentially many messages compressed into a fixed-size vector, by a computational-tree mechanism or a topological bottleneck) and under-reaching (K hops need K layers); one analysis shows over-smoothing is not inherent to all deep graph networks and that over-squashing has these two distinct mechanisms.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: S1 section 3.2 (results attributed to Arnaiz-Rodriguez and Errica, and Blayney et al.; not read). Missing: a quantitative statement of which long-range interaction strengths a given depth and cutoff can represent to a given accuracy, for the 1/r decay of electrostatics.
- type: representability limit of an architecture
- used: used to explain failures of local potentials
- mark: in source
- source: S1

### R: Geometric expressivity: invariant message-passing layers cannot distinguish geometric graphs that are identical within one hop of every node, whereas equivariant layers with tensors of higher order can; the expressive power can be characterised by a geometric version of the Weisfeiler-Leman test that respects permutation, rotation, reflection and translation, which shows how design choices (invariant versus equivariant, tensor order, body order) set what can be told apart.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: proven
- detail: abstract of arXiv 2301.09308 (S4, abstract only and truncated after its second point; Joshi et al.). Missing: the connection to atomic-environment completeness (RP-806: counterexamples exist for four or more neighbours with body-ordered descriptors), including which equivariant architectures are complete.
- type: expressivity hierarchy
- used: used as a design guide for equivariant networks
- mark: in source
- source: S4

### R: Cost reduction for equivariant convolutions: the SO(3)-equivariant tensor product used in message passing can be replaced, by rotating each node embedding so that its primary axis points along the edge vector, with a mathematically equivalent convolution in SO(2), reducing the cost from order L to the power 6 to order L cubed, where L is the maximum degree of the representation.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: proven
- detail: abstract of arXiv 2302.03655 (S4, abstract only; Passaro and Zitnick 2023, introducing eSCN). Missing: the extension to many-body messages and to higher body order without losing exactness.
- type: exact algorithmic reduction
- used: used in large pretrained potentials
- mark: in source
- source: S4

### R: Atomic cluster expansion completeness: the invariant polynomials of the neighbour environment of an atom of increasing body order form a complete basis for all smooth permutation-, rotation- and reflection-invariant functions of the environment within a cutoff, the cost of evaluating a given body order grows only linearly in the number of neighbours by summing a one-particle basis first, and a priori convergence rates and stability estimates in the polynomial degree are proved.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: proven
- detail: Drautz 2019 and Bachmayr, Csanyi, Dusson, Etter, van der Oord, Ortner 2021 (from memory, not read). S1 says recent architectures (MACE, GRACE) combine this many-body expansion with message passing. Missing: how many body orders are needed for a stated accuracy for a class of materials; S1 footnote says orders beyond three are rarely significant in crystalline solids by analogy with cluster expansions, which is an unproved claim.
- type: completeness and complexity theorem for a basis
- used: used in several widely used potentials
- mark: own
- source: prior

### R: Open: a theory of scaling laws for potentials. Performance as a function of dataset size, parameters and compute follows empirical power laws with exponents that are fitted, not predicted; no theory predicts the exponents from the data distribution, the architecture and the symmetry group.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: S1 section 1.2 states the form of the laws (loss proportional to N to the power minus alpha, and likewise for parameters and compute) and treats them as empirical; the held generic leaf RP-835 asks the same for neural scaling laws. Missing: a derivation for smooth atomistic targets, where approximation theory (completeness leaf) could supply the exponent.
- type: missing exponent theory
- used: used empirically to plan training
- mark: in source
- source: S1

### R: Open: a benchmark whose ranking predicts downstream simulation reliability. The dominant materials benchmark is saturating (the stability-classification score is saturated, other metrics cluster at the top), benchmarks that measure what is easy risk the McNamara fallacy, and pragmatic benchmarks (how long a stable molecular dynamics run lasts before the energy diverges) are exposed to Goodhart's law once they become targets.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: S1 section 6. Missing: a representational measure (computable from the model and a test set) with a proved or measured relation to stability time, rates and phase diagrams.
- type: missing predictive validity of a metric
- used: not used outside the field
- mark: in source
- source: S1

### R: From energy error to sampling error: if a learned potential differs from the true potential by at most epsilon everywhere, then every Boltzmann probability density changes by a factor within exp(plus or minus 2 beta epsilon), where beta is the inverse temperature (a factor within about 29 for 1 kilocalorie per mole at 300 K, because 2 beta epsilon is about 3.4); average-error (root-mean-square) bounds give no such guarantee, since errors can concentrate in rarely sampled but important regions such as transition states.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: proven
- detail: elementary consequence of the Gibbs measure definition (my own derivation, quick, not checked against a source). Missing: bounds on sampled averages, rates (the barrier error enters exponentially, see the kinetics note) and phase boundaries from root-mean-square error and a model of where the error is largest.
- type: worst-case sensitivity bound
- used: not used outside the field
- mark: own
- source: prior

### R: Open: reporting when a potential is out of its depth, with a guarantee. Distribution-free coverage (conformal prediction, held as RP-355) assumes exchangeable data, whereas configurations along a molecular dynamics trajectory are correlated and drift into unseen regions by design; ensemble spread is not calibrated; a stated coverage for the energy or force error along a simulated trajectory is not available, which is the second half of V-196.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: from memory; no page read on this point. Missing: coverage guarantees under the covariate shift produced by the dynamics itself, for example weighted or online conformal methods applied to the sequence of visited configurations.
- type: missing uncertainty guarantee under dynamic shift
- used: not used outside the field
- mark: own
- source: prior

### R: Exact symmetrisation of an unconstrained model: a point-cloud model that is not built to be rotation-invariant (such as the rotationally unconstrained PET) can be made exactly invariant by averaging over rotations with a smooth weighting, and its remaining symmetry error can be measured at inference and reduced by data augmentation; that is, symmetry can be treated as a learned and monitored property rather than a hard-wired one, in contrast with energy conservation, which cannot be corrected after the fact.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: S3 mentions the unconstrained PET architecture (Pozdnyakov and Ceriotti 2023) and says rotational error is easy to monitor and correct at inference (Langer et al. 2024); the exact-symmetrisation construction is from memory and the statement of smoothness is as I recall it. Missing: a bound on the error of the approximate average used in practice.
- type: construction making a learned model satisfy a symmetry
- used: used in published potentials
- mark: in source
- source: S3

## Link hints
- Latent electrostatic charges and the global charge equilibration open problem with V-197: electrode simulation at a chosen voltage needs a learned potential with metal response.
- Latent electrostatics and long-range open problems with V-198: electrolytes designed by computer need ion pairing and collective properties from a potential that has long-range physics.
- Reporting when out of depth with V-196: this open leaf is the stated second half of that capability.
- Energy-to-sampling bound with V-004: computed energies accurate to 1 kilocalorie per mole matter because the worst-case sampling factor is exponential in the error.
- Conservative-force requirement and curl certificate with V-779: molecular dynamics reaching slow processes automatically depends on stable long dynamics from a learned potential.
- Conservative-force requirement with V-780: rate recovery from accelerated simulation requires dynamics driven by a legitimate Hamiltonian.
- Completeness theorem and geometric expressivity with V-196: a learned stand-in trustworthy across the periodic table needs a representation known to be complete and not to confuse distinct environments.
- Benchmark validity open problem with V-005: crystal structure prediction with a guarantee that no more stable form was missed depends on potentials whose error near competing structures is certified.
- Learned potentials with V-195: complete reaction network maps need a surrogate for barriers over many structures, with the error bound the sampling leaf asks for.
- Energy-to-sampling bound with V-200: finite-temperature phase diagrams from chemistry would carry a bound on phase boundary error derived from potential error.
- Scaling-law theory with V-202: an energy approximator whose error is known before use needs a theory of how error decreases with data.

## Impressions
The most transferable pieces are: (a) the requirement that forces are the derivative of one energy, which is a stated necessary condition for any learned dynamics and could be verified; (b) the exactness results about equivariant networks (cost reduction by axis alignment, completeness of the cluster expansion, a hierarchy of geometric expressivity), which are precise statements and about designed systems; (c) the open guarantees (curl certificate, coverage under dynamic shift, energy-error-to-sampling-error transfer for realistic error distributions). The theory of potentials is thin where simulation users most need it, in error transfer to rates and phase diagrams. The statements from S2 about ease of implementing long-range charges are the authors' own claims for their method.

## Not covered
Training-set generation and active learning (selection of configurations with guarantees), magnetic and spin-dependent potentials, potentials for excited states and nonadiabatic coupling (see photochemistry), potentials with explicit charge states and redox, differentiable simulation and learned coarse-grained models, and distillation of foundation models into fast local ones (S1 section 5, not read).
