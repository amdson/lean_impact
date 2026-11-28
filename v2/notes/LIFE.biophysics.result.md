# LIFE.biophysics: Biophysics (result pass)

## Before reading
Theory in this subfield comes in three groups. (1) Inverse problems for structure determination: recovering a three-dimensional molecule from images taken at unknown angles (cryo-electron microscopy) or from diffraction intensities without phases (crystallography), with theorems on when the answer is unique, how many images are needed and which algorithms are guaranteed. (2) Stochastic thermodynamics of molecular machines: exact trade-offs between precision, speed, error and energy spent, for motors, copying machinery and enzymes, plus exact steady-state formulas for any kinetic scheme (spanning-tree formulas) and bounds on the number of hidden steps. (3) Geometry and transport at membranes: existence and shape of minimum-bending-energy vesicles, diffusion through single-file channels and small pores, mean-field ion channel theory. Each group is mathematically clean, but most of it has not travelled to people who design machines, pores or imaging protocols. Already held and not repeated: phase retrieval in outline (RP-126), thermodynamic uncertainty relation mentioned in CHEM.nano (efficiency of motors, catenane precision), rigidity and origami leaves, sampling theory in MATH. I give the thermodynamic uncertainty relation again here because the page I read says something different from what I had assumed about its proof status.

## Sources
- S1 | https://arxiv.org/pdf/1803.06714 (Singer, "Mathematics for cryo-electron microscopy", International Congress of Mathematicians 2018) | read in full: yes, whole body; reference list skimmed | image model, common lines, low signal-to-noise limits, maximum likelihood, Kam's method, multireference alignment toy model | new leaves: 6
- S2 | https://arxiv.org/pdf/1502.05944 (Barato and Seifert 2015, thermodynamic uncertainty relation for biomolecular processes) | read in full: partly. Read: abstract, introduction, the model section and the main bound (equations 1 to 10), and the conclusion. Not read: the linear-response proof and multicyclic numerics | precision-versus-dissipation bound | new leaves: 2
- S3 | https://arxiv.org/pdf/1504.06407 (Sartori and Pigolotti 2015, thermodynamics of error correction) | read in full: partly. Read: abstract, introduction, discussion. Not read: derivations | copy error bound, three copying regimes, proofreading | new leaves: 2
- S4 | https://arxiv.org/pdf/2002.10081 (Bendory and Edidin 2020, mathematical theory of crystallographic phase retrieval) | read in full: partly. Read: abstract, introduction, section 2 with the list of gaps between model and practice. Not read: computational verification sections, proofs | uniqueness of phase retrieval for sparse signals | new leaves: 2
- S5 | https://arxiv.org/pdf/1504.04189 (Dalphin 2015, uniform ball property and existence of optimal shapes) | read in full: partly. Read: abstract, introduction, statement of Theorem 1.2 and the first application (Canham-Helfrich with area and volume constraints). Not read: proofs, other applications | existence of vesicle shapes | new leaves: 1
- S6 | https://www.osti.gov/pages/biblio/1492086-limits-multifunctionality-tunable-networks (Rocks and coauthors 2019, PNAS) | read in full: no (abstract only) | how many simultaneous input-output responses a tunable network can be given | new leaves: 1
- S7 | search summaries: multireference alignment sample complexity (arXiv 1707.00943); thermodynamic uncertainty relation applications (Seifert motor efficiency bound, arXiv 1609.08046; catenane motors arXiv 2306.03182; Gingrich finite-time proof arXiv 1707.03805); Murugan, Huse, Leibler on kinetic proofreading; Canham-Helfrich existence and regularity literature including one contested 2026 preprint | read in full: no (search summary) | these were named but not opened; leaves that rest on them say so | new leaves: 3

Overturned by pages: (a) I believed the thermodynamic uncertainty relation was proved in the original 2015 paper. S2 says its authors only conjectured the general bound, proved it within linear response theory and for single-cycle networks, and had numerical evidence for multi-cycle ones; the general proof came later (named in search summaries, not read). (b) I believed uniqueness of crystallographic phase retrieval for ordinary crystals was a classical theorem; S4 says even generic uniqueness is a conjecture with computer verification for chosen sizes. (c) I believed Kam's autocorrelation method had been made practical; S1 says it needs uniformly distributed orientations and perfectly centred images, which real data violate.

## Result leaves
### R: Angular reconstitution: for a generic molecule with no symmetry, noise-free common lines among three projection images determine the three relative rotations up to one global reflection. The molecule's handedness cannot be determined from single-particle images at all, since a molecule and its mirror image give identical image sets with conjugated rotations.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: proven
- detail: Vainshtein and Goncharov 1986; van Heel 1987. With real noise, the share of correctly found common lines is about 0.1 at typical signal-to-noise levels, so three correct lines have probability about 0.001 and sequential assignment accumulates errors (S1, table 1).
- type: uniqueness with an inherent ambiguity
- used: yes, the starting point of image processing pipelines
- mark: in source
- source: S1

### R: At very low signal-to-noise ratio even an oracle that knows the true molecule cannot assign rotations to individual images reliably, so no algorithm that estimates rotations image by image can succeed; methods must estimate the structure without assigning orientations.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: partial
- detail: S1 argues this by the oracle-matching argument, not as a numbered theorem. A rigorous version is the sample complexity theory in the next leaves. Missing: a sharp threshold signal-to-noise ratio below which orientation assignment is impossible, as a function of molecule size.
- type: impossibility argument
- used: motivates moment methods and maximum likelihood with marginalised rotations
- mark: in source
- source: S1

### R: Kam's method: if viewing directions are uniformly distributed over all rotations, the covariance matrix of the two-dimensional images determines, for each spherical-harmonic order l, the radial coefficient matrix A_l up to an unknown orthogonal matrix; higher correlations (triple and quadruple products) fix those matrices. The correlations determine the three-dimensional structure uniquely, or up to finitely many possibilities, and the number of images needed scales like 1/SNR cubed at low signal-to-noise ratio.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: partial
- detail: Kam 1980; uniqueness and the cubic scaling shown by Bandeira, Blum-Smith, Kileel, Perry, Weed, Wein and coauthors (named in S1). Missing for practice: non-uniform orientation distribution, varying contrast transfer between micrographs, imperfect centring. The method makes one pass over the data and needs no starting model, so it could run on the fly.
- type: method of moments with a sample-complexity law
- used: not used in routine cryo-electron microscopy; of interest for X-ray free-electron lasers
- mark: in source
- source: S1

### R: Multireference alignment (a signal seen after a random cyclic shift plus Gaussian noise of standard deviation sigma): with uniformly random shifts the number of observations needed grows like sigma^6 (1/SNR cubed) and no method can do better, achieved by inverting the bispectrum (the triple correlation, which carries phase and generically determines the signal up to a global shift). If the shift distribution is not periodic, the first two moments suffice and the cost is 1/SNR squared. If shifts are known, 1/SNR suffices.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: proven
- detail: Bandeira, Rigollet, Weed; Perry, Weed, Bandeira, Rigollet, Singer (S1 states the three scalings; the optimal-rate paper itself is known to me only from a search summary, S7). Open items listed in the search summary: sparse versions, heterogeneity.
- type: sample complexity law for a group-orbit problem
- used: a test model for cryo-electron microscopy; also relevant to any measurement with unknown pose
- mark: in source
- source: S1

### R: Open problem stated in S1: what is the sample complexity of the cryo-electron microscopy reconstruction problem, and does maximum likelihood achieve it? The maximum likelihood estimate of the structure with rotations treated as nuisance (hidden) parameters is consistent, but expectation-maximisation only converges to local optima and depends on the starting model.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: open
- detail: The joint estimate of structure and all rotations is not guaranteed consistent (the number of parameters grows with the data, a Neyman-Scott situation). Missing: a global convergence guarantee for iterative refinement, or a certificate that a returned map is the global optimum.
- type: open guarantee for a standard algorithm
- used: refinement software is used daily, without a guarantee
- mark: in source
- source: S1

### R: Heterogeneity problem: recover the distribution over molecular shapes from images at unknown orientations when each image is of a possibly different conformation. It is well posed only under a restrictive model (finitely many conformations, or a low-dimensional manifold of conformations). Conditions under which the shapes, the count and the distribution are identifiable from images, and an estimator with a guarantee, are not known.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: open
- detail: S1 calls it the most important current challenge and says methods are still being developed. The search summary (S7) says a method of moments in the heterogeneous multireference alignment toy model avoids shift estimation and clustering. Missing: identifiability theorem for the conformational manifold, and sample complexity.
- type: identifiability problem
- used: heuristic software in use (manifold embedding, neural methods), without guarantees
- mark: in source
- source: S1

### R: Rotation estimation by synchronisation: all rotations can be estimated simultaneously from the common lines between all image pairs by a semidefinite programming relaxation (in the spirit of the Goemans-Williamson max-cut algorithm), or by a spectral relaxation whose performance can be quantified with representation theory but which requires uniformly distributed viewing directions. A further relaxation handles the unknown common lines by weighting all possibilities.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: partial
- detail: Singer and Shkolnisky 2011; Hadani and Singer 2011; Bandeira, Chen, Singer 2015 (all named in S1). Missing: recovery guarantees under realistic noise and non-uniform orientations.
- type: relaxation with partial guarantees
- used: used for initial models
- mark: in source
- source: S1

### R: Crystallographic phase retrieval (recovering a K-sparse periodic signal of length N from the magnitude of its Fourier transform, equivalently from its periodic autocorrelation). Conjecture: the magnitude determines a generic signal uniquely, up to sign, shift and reflection, whenever K/N is at most 1/2; and for K/N below 1/2 the set of non-unique signals has measure zero. A dimension count shows uniqueness is impossible above about N/2.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: open
- detail: Bendory and Edidin 2020 give a computational technique that confirms uniqueness for any chosen (K, N) and prove the support condition |S - S| > K holds with probability one as N grows through primes. Real protein crystals have K/N about 0.01, far inside the range. Missing: a proof; a version with a finite alphabet of atom types; noisy data; and an algorithm with a guarantee, since the best methods are non-convex Douglas-Rachford variants whose analysis is lacking. A search summary adds that homometric subsets of the cyclic group (different atom sets with the same autocorrelation) are classified only for sets of size up to 4, with size 5 treated in a 2024 paper.
- type: uniqueness conjecture with computer verification
- used: structure solving in practice uses heuristics (molecular replacement, direct methods, iterative projections)
- mark: in source
- source: S4

### R: Provable phase retrieval algorithm for crystallographic sparsity: no algorithm is known that provably recovers an atomic structure from Bragg intensities at realistic sparsity with noise. The leading algorithms are non-convex projection methods that work in practice.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: open
- detail: Listed in S4 as a gap. Missing: either a guarantee for a stated algorithm under a stated model, or a complexity-theoretic hardness result (S4 refers readers to an appendix on computational complexity that I did not read).
- type: missing algorithm with guarantee
- used: not used outside the field
- mark: in source
- source: S4

### R: Limited-angle tomography (missing wedge, as in cryo-electron tomography): which features of an object are stably visible from projections within a limited range of angles is characterised by microlocal analysis: boundaries (edges) whose normal directions are covered by the available directions are reconstructed stably, edges whose normals are in the missing range are invisible and reconstruction is severely ill-posed.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: proven
- detail: Quinto 1993 and later (from memory, not read here). Missing: a design rule for tilt schemes that guarantees all features of a given class are visible, and a use of this in sub-tomogram averaging.
- type: visibility theorem
- used: informally in understanding artefacts
- mark: own
- source: prior

### R: Molecular distance geometry (find three-dimensional coordinates consistent with a set of measured distances, as in nuclear magnetic resonance structure determination) is NP-hard in general. For instances with a vertex order in which each atom is tied to at least three earlier atoms (discretisable instances), a branch-and-prune search takes time exponential only in a parameter set by the order, and is fast on protein-like data.
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- status: proven
- detail: Saxe 1979 (hardness); Lavor, Liberti, Maculan, Mucherino and coauthors (from memory, not read). Missing: guarantees with noisy, interval-valued distances.
- type: hardness plus tractable class
- used: used in structure calculation software variants
- mark: own
- source: prior

### R: Thermodynamic uncertainty relation: for a steady-state molecular process driven out of equilibrium, the relative uncertainty epsilon of any counted output (steps of a motor, product molecules) and the total heat dissipated obey dissipation at least 2 k_B T / epsilon squared, independent of how long the process runs. A one percent precision needs at least 20,000 k_B T. Conjectured with proofs for small-affinity (linear response) and for single-cycle networks and numerical evidence for multi-cycle networks by Barato and Seifert in 2015; search summaries report general proofs by Gingrich and coauthors (2016, and a finite-time version) and a motor efficiency bound derived by Seifert's group.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: S2 for the statement and its proof status in 2015; the general proof is from search summaries (S7) and was not opened. Corollary in S2: a sharper bound on the Fano factor (variance over mean) of a single-cycle network that depends on the affinity. The same summary says that simulated catenane motors reach precision far below the bound, so designed machines are far from the limit. Missing: bounds that use more than dissipation (for example the number of states or timescales), and designs that approach the limit.
- type: universal precision-cost trade-off
- used: used to bound motor efficiency from measurable quantities; not used in synthesis design
- mark: in source
- source: S2

### R: Statistical kinetics lower bound on hidden steps: the squared coefficient of variation of the waiting time of any continuous-time Markov chain with n transient states reaching an absorbing state is at least 1/n (Aldous and Shepp 1987), so a measured randomness parameter r = variance/mean squared of dwell times implies at least 1/r rate-limiting steps in the cycle of an enzyme or motor. For driven single-cycle networks S2 sharpens this with a term that depends on the driving affinity.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: Aldous and Shepp from memory; the use for enzymes is cited in S2 as a central result of statistical kinetics. Missing: the matching bound for multi-cycle schemes with reversible steps, and use in design (a timer or oscillator of given precision needs at least this many states).
- type: lower bound on machine complexity from fluctuations
- used: used to infer step counts in single-molecule experiments
- mark: in source
- source: S2

### R: Thermodynamics of copying: for a machine copying a template polymer, the copy error eta is limited by the second law. Three regimes exist (error amplification, error correction, and one in which the machine extracts work while correcting errors, like a Maxwell demon). For any effective proofreading scheme, error reduction below the equilibrium error is limited by the chemical driving of the proofreading reaction: with one GTP hydrolysis (about 20 k_B T) the reduction factor eta over eta_equilibrium cannot go below about 10^-9.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: Sartori and Pigolotti 2015, within a model of template-assisted polymerisation where the machine keeps no memory of past monomers (stated limitation). Close to equilibrium the error is exp of minus the energy gap, independent of the protocol; DNA duplication at equilibrium would give about 10^-2 while the observed error is about 10^-9. Missing: bounds for machines with memory.
- type: error bound from the second law
- used: used to interpret polymerase fidelity; not used for synthetic copying design
- mark: in source
- source: S3

### R: Kinetic proofreading: with n energy-consuming proofreading stages the error can fall to roughly the equilibrium error raised to the power n plus one (Hopfield 1974, Ninio 1975), at the cost of speed and dissipation; Murugan, Huse and Leibler (2012) identified regimes in which a large speed-up costs only a modest rise in error.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: Classical results from memory; the 2012 paper is named in a search summary (S7) and its abstract was not opened. Used in tile assembly (Winfree and Bekbolatov proofreading tile sets, from memory).
- type: trade-off law
- used: explains translation and DNA replication fidelity; proofreading designs used in DNA tile assembly
- mark: own
- source: S7

### R: Jarzynski equality and Crooks fluctuation theorem: the equilibrium free energy difference between two states equals minus k_B T times the log of the average of exp(-W / k_B T) over repeated nonequilibrium drivings, and the forward and reverse work distributions are related exactly.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: Jarzynski 1997; Crooks 1999 (from memory). Missing: error control on the estimate from finitely many pulls, and use for designing machines.
- type: exact nonequilibrium identity
- used: yes, to extract free energies from single-molecule pulling experiments
- mark: own
- source: prior

### R: Thermodynamic length bound: in linear response, driving a molecular system through a parameter path in finite time tau dissipates at least L squared over tau, where L is the length of the path in the metric of the system's fluctuations; the optimal protocols follow geodesics of that metric.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: Sivak and Crooks 2012 (from memory, not read). Missing: bounds beyond linear response and a way to compute the metric for designed nanomachines.
- type: minimum dissipation law
- used: not used outside the field
- mark: own
- source: prior

### R: King-Altman and Hill diagram method: the steady state of any finite Markov kinetic scheme (an enzyme cycle, a pump, a motor) is given exactly by sums of weights of spanning trees of the state graph (matrix-tree theorem), and net cycle fluxes by sums over cycles; this gives closed forms for fluxes of arbitrary schemes.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: proven
- detail: Hill 1966 and Schnakenberg 1976, from memory. Missing: nothing mathematical; it is under-used for synthetic machine design, where enumerating cycles of a candidate design would give flux and efficiency at once.
- type: exact formula for steady states
- used: used in enzymology textbooks
- mark: own
- source: prior

### R: Multifunctionality limit of tunable networks: when links of a mechanical or flow network are added and removed to program a set of input-output responses, the number of simultaneous responses that can be satisfied shows a sharp transition with the same finite-size scaling for both types of network, analysed as a constraint-satisfaction problem. A proof of the exact capacity is not known.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: open
- detail: Rocks, Ronellenfitsch, Liu, Nagel, Katifori 2019 (abstract only, S6). Missing: a theorem giving the maximum number of allosteric-type responses a network of given size and degrees of freedom can host, and a design algorithm with a proof.
- type: capacity of a design space
- used: not used outside the field
- mark: in source
- source: S6

### R: Designed synthetic motors operate far below the precision allowed by the thermodynamic uncertainty relation; a design rule that brings a chemically fuelled synthetic motor (such as a catenane motor) near the bound, in terms of driving force, fuel decomposition rate, fuel-motor coupling and the undriven motor rate, is not available.
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- status: open
- detail: From a search summary of the Gingrich group study (S7); the paper was not opened. Missing: a theorem relating motor design parameters to achievable precision, with matching construction.
- type: design gap to a universal bound
- used: not used outside the field
- mark: in source
- source: S7

### R: Existence of vesicle shapes: for the Canham-Helfrich bending energy of a closed surface with prescribed area and volume, a minimiser exists in the class of surfaces satisfying a uniform ball condition (no corners, cusps or self-contact), and it is C^1,1 regular; the same existence theorem holds for general energies depending on normal, mean and Gaussian curvature.
- topic: LIFE.biophysics.membranes-and-transport
- status: proven
- detail: Dalphin 2015 (S5, statement and first application read). Regularity of minimisers in larger classes remains open, and whether the red blood cell's biconcave shape is a minimiser is not settled; a search summary reports one 2026 preprint arguing a specific biconcave profile is not a free minimiser (unreviewed, contested), and that red cells differ from vesicles because of their protein skeleton. Missing: classification of minimisers by area-to-volume ratio.
- type: existence theorem
- used: not used outside the field
- mark: in source
- source: S5

### R: Willmore conjecture: a torus embedded in three-dimensional space has bending energy (the integral of the squared mean curvature) at least 2 pi squared, with equality for the Clifford torus.
- topic: LIFE.biophysics.membranes-and-transport
- status: proven
- detail: Marques and Neves 2012-2014 (min-max theory), from memory. The sphere is the global minimiser of bending energy among closed surfaces without constraints; the constrained minimisers relevant to vesicles with fixed area and volume remain to be classified, see the previous leaf.
- type: sharp inequality
- used: used as a reference in vesicle theory
- mark: own
- source: prior

### R: Single-file diffusion: particles that cannot pass each other in a narrow channel have mean-square displacement growing like the square root of time rather than linearly, and the flux through a long single-file channel falls like one over channel length.
- topic: LIFE.biophysics.membranes-and-transport
- status: proven
- detail: Harris 1965 (from memory). Used for water and ion movement in narrow pores and zeolites. Missing: a design formula for flux through channels that mix single-file and open stretches, with bounds.
- type: scaling law
- used: used to interpret nanopore and zeolite transport
- mark: own
- source: prior

### R: Narrow escape: the mean time for a diffusing particle to find a small absorbing window of radius a on the boundary of a three-dimensional domain of volume V is about V/(4 a D) with D the diffusion constant (with logarithmic corrections for curved boundaries); for many well separated windows the capture rates add to leading order. This is the rigorous form of the Berg-Purcell argument that a few small receptors can capture nearly as well as a fully absorbing surface.
- topic: LIFE.biophysics.membranes-and-transport
- status: proven
- detail: Singer, Schuss, Holcman 2006; Cheviakov and Ward 2010 (from memory, not read). Missing: a design rule that picks number and placement of transporters on a vesicle or membrane to hit a stated capture time, with an error bound at finite window size.
- type: asymptotic law
- used: used in cell biology models
- mark: own
- source: prior

### R: Poisson-Nernst-Planck theory of ion channels (ions as continuous densities moving by drift and diffusion in the electric field they create): steady states exist and are unique in standard settings, and current-voltage relations can be derived in asymptotic regimes (for example large fixed charge in the channel). The mean-field picture fails in narrow channels where ion size and correlations matter. A theory that predicts selectivity and conductance of a designed channel from its geometry and charge, with a bound on the error, is not known.
- topic: LIFE.biophysics.membranes-and-transport
- status: partial
- detail: Eisenberg, Liu and coauthors (from memory, not read). Missing: either a corrected model with a proved error estimate, or a verified procedure from atomic structure to current.
- type: model theory with known failure regime
- used: used in channel modelling
- mark: own
- source: prior

### R: Ussing flux-ratio test: for ions crossing a membrane by independent passive movement, the ratio of unidirectional influx to efflux equals the concentration ratio times exp of z F V / (R T); a measured exponent n greater than one in the flux ratio shows coupled movement such as single-file motion, and bounds the number of ions in the pore.
- topic: LIFE.biophysics.membranes-and-transport
- status: proven
- detail: Ussing 1949; Hodgkin and Keynes 1955, from memory. Missing: nothing mathematical; it is an inexpensive certificate that a designed pore moves ions independently or in step.
- type: test with exact prediction
- used: used in channel physiology
- mark: own
- source: prior

## Link hints
- Kam's method and multireference alignment scalings with V-523: recovering the whole range of shapes of a flexible molecule needs a sample complexity law and an identifiability theorem.
- Cryo-EM sample complexity question with V-524: structures of small proteins routinely, through designed image collection (the 1/SNR cubed law says how many images are needed for a given size).
- Crystallographic uniqueness conjectures with V-199: a reliable list of every crystal form of a drug molecule depends on being sure that powder or crystal data fix the structure.
- Crystallographic phase retrieval with V-212: automatic identification of what a powder diffraction pattern contains.
- Limited-angle visibility with V-480: CT at a small fraction of the dose needs the same theory of what a few views can see.
- Thermodynamic uncertainty relation with V-525: man-made motors that pull against a load have a hard precision-cost frontier.
- Aldous-Shepp bound with V-040: motors following a designed cycle without stalling; a timer cycle of given precision needs a minimum number of states.
- Kinetic proofreading and copying bound with V-558: faithful self-copying; also with V-522 (low error rate in protein self-assembly) and V-009 (tile error).
- Thermodynamics of copying with V-565: copying master templates with a designed enzyme-free set of reactions has a fidelity floor set by the driving.
- Thermodynamic length with V-530: switches and motors in solution that move in step, with minimal dissipation protocols.
- Tunable-network capacity with V-521: switching between chosen shapes on a signal, including allostery inside one domain, needs a bound on how many responses a design can host.
- Matrix-tree steady states with V-528: designed pumps and transporters; flux and efficiency of a candidate scheme in closed form.
- Narrow escape and single-file laws with V-027 and V-528: pore networks and designed transporters.
- PNP failure regime with V-528 and V-198: designed channels and electrolytes need models with bounded error.

## Impressions
The most transferable pieces are the universal bounds (precision against dissipation, copy error against driving, minimum steps from fluctuations) and the method-of-moments sample-complexity laws, because they give a floor that a design must respect or a count that an experiment must meet. The structure determination part is the best-formed set of open problems: exact questions with a record of attempts and a computable test (check uniqueness for a given size). The membrane part is thin on theorems that apply to designed objects; most results are asymptotic laws or existence theorems. None of the leaves needs new mathematics to state, which is a plus for later formalisation. Overall: strong on bounds, weak on constructions.

## Not covered
Protein folding and design theory (LIFE.molecular, LIFE.synthetic); molecular dynamics integrators and sampling (COMP.scientific); neuron and cell electrophysiology models; optical tweezers and imaging theory beyond tomography; polymer physics of chromatin; cryo-electron microscopy contrast transfer and motion correction; NMR spectral assignment algorithms.
