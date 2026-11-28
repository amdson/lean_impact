# CHEM.analytical.nuclear-magnetic-resonance-spectroscopy: Nuclear magnetic resonance spectroscopy (result pass)

## Before reading
Nuclear magnetic resonance spectroscopy measures how atomic nuclei with spin respond to radio pulses in a magnetic field. It is an unusually mathematical corner of analytical chemistry because the whole measurement is a designed control problem: pulse sequences steer a quantum ensemble from a start state to a detectable state, and relaxation (loss of signal to the surroundings) fights the design. The result types are: (1) control theory of spin ensembles (best possible transfer between coupled spins with and without relaxation, broadband pulses, ensemble controllability); (2) exponential-signal recovery (the free induction decay is a sum of damped exponentials, so Hankel-matrix rank, Prony-type identifiability, super-resolution limits and sparse sampling guarantees apply); (3) simulation of large coupled spin systems and the conditions under which the cost is polynomial; (4) combinatorial structure determination (assigning peaks to atoms, building 3-D structures from distance bounds); (5) thermodynamic ceilings on polarisation and cooling by algorithm. Before reading I recalled the Cartan decomposition time-optimal control (already held in the parent note), Sorensen's bound on unitary coherence transfer, the Prony method and Moitra's condition number result, the discretizable distance geometry binary tree search, and heat-bath algorithmic cooling. Already held in the parent note and not repeated: time-optimal control of coupled spins (Cartan), distance geometry for NMR structure (NP-hardness and rigidity); held in other notes: composite pulses and gate synthesis (RP-1735 to RP-1737).

## Sources
- S1 | https://arxiv.org/pdf/2007.12646 (Qiu, Wang, Liu, Guo, Qu, Review and prospect: NMR spectroscopy denoising and reconstruction with low rank Hankel matrices and tensors, 2020) | read in full: no (read the abstract, introduction and signal model, section 2.4 conclusion, the whole start of section 3 on non-uniform sampling, the tensor section 3.3 and conclusion 3.4, and the final prospects; skipped the denoising method details and figures) | Hankel low-rank model of the free induction decay and what is and is not guaranteed | new leaves: 3
- S2 | https://arxiv.org/pdf/1503.02893 (Cai, Qu, Xu, Ye, Robust recovery of complex exponential signals from random Gaussian projections via low rank Hankel matrix reconstruction, 2015) | read in full: no (read the abstract, the introduction, the statement and discussion of Theorem 1; skipped the proofs) | the recovery theorem and the stated gap to real sampling | new leaves: 2
- S3 | https://arxiv.org/pdf/1104.3866 (Karabanov, Kuprov and colleagues, On the accuracy of the state space restriction approximation for spin dynamics simulations, 2011) | read in full: no (read the abstract, the introduction, the Liouville-space partition and norm equations up to the error bounds, the discussion of cross-correlated relaxation and the conclusions; skipped the later derivations and figures) | polynomial scaling of simulation and where it holds | new leaves: 2
- S4 | https://arxiv.org/pdf/1111.6647 (Skinner, Glaser and colleagues, Broadband 180 degree universal rotation pulses designed by optimal control, 2011) | read in full: no (read the abstract, introduction, the opening of the algorithm section, the section on two point-to-point pulses and the conclusion; skipped the optimisation algorithm details and experiments) | universal rotation pulses, the construction from point-to-point pulses, the stated open question | new leaves: 2
- S5 | https://arxiv.org/pdf/quant-ph/0208050 (Khaneja, Reiss, Luy, Glaser, Optimal control of spin dynamics in the presence of relaxation, 2002) | read in full: yes, up to the experimental figures and the formal proof appendix | maximum coherence transfer under relaxation for two coupled spins | new leaves: 2
- S6 | https://arxiv.org/pdf/1808.00564 (Klukowski and Gonczarek, Towards fully automated protein structure elucidation with NMR spectroscopy, 2018) | read in full: yes (four pages; skipped the last half page of experiments) | assignment as a mixed integer program | new leaves: 2
- S7 | https://arxiv.org/pdf/2511.19244 (Carvalho, Nielsen and colleagues, Longitudinal pulsed dynamic nuclear polarization transfer via periodic optimal control, 2025) | read in full: no (read the abstract and the introduction; skipped methods) | broadband microwave pulse sequences at low field | new leaves: 1
- S8 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9951229/fullTextXML (Spin hyperpolarization in modern magnetic resonance, Chemical Reviews 2023) | read in full: no (about 3 percent: the introduction on sensitivity, the definition of polarisation and spin order, the passage on dissolution DNP; the review is roughly 840,000 characters) | how polarisation relates to entropy and to loss during dissolution | new leaves: 1

## Result leaves
### R: Maximum transfer efficiency under relaxation for two coupled spins: for an isolated pair of spins I and S with scalar coupling J, dipole-dipole relaxation rate k in the slow tumbling (spin diffusion) limit, and fast spin-selective control, the largest possible efficiency of the transfer of in-phase coherence on I into two-spin order 2 I S is eta = sqrt(1 + xi^2) minus xi with xi = k / J, reached when the controls keep the ratio of the two-spin term to the in-phase term fixed at eta throughout; the standard INEPT sequence is below this bound
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Khaneja, Reiss, Luy and Glaser 2002, by reducing the spin dynamics to a two-variable control system and solving it by optimal control. The resulting relaxation-optimised pulse elements (ROPE) beat INEPT, with the paper reporting gains that grow with xi and level off (its figure labels two asymptotic gain values which I did not verify). This overturned the common belief that standard NMR transfer schemes were near-optimal.
- type: exact optimum of a control problem with relaxation
- used: relaxation-optimised experiments for large proteins
- mark: in source
- source: S5

### R: Open: the maximum coherence or polarisation transfer efficiency in the presence of relaxation for more than two spins, for general relaxation (including cross-correlation between dipolar and shift-anisotropy relaxation) and for arbitrary start and target operators, as an explicit bound with controls that reach it
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: open
- detail: S5 poses the upper limit under relaxation as the unsolved problem (A) and solves it only for the two-spin case in one relaxation limit; it says the method is general in principle. Missing: a bound obtained as an optimisation over the allowed completely positive maps, or a hardness result showing none can exist in closed form.
- type: transfer ceiling with decoherence
- used: gradient-based numerical optimisation gives pulses with no ceiling
- mark: in source
- source: S5

### R: Unitary ceiling on coherence transfer: without relaxation, the largest achievable overlap Tr(B U A U-dagger) over all unitary propagators U (generated by any controls) equals the sum of products of the eigenvalues of A and B each sorted in decreasing order, so the best possible transfer efficiency between two operators of a spin system is fixed by their spectra alone
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Sorensen 1989 and Glaser and co-workers' later work (S5 refers to such bounds without relaxation); the formula is von Neumann's trace inequality. Controllability of the spin system by the available pulses is a separate assumption. Statement recalled from memory and not seen in the pages.
- type: spectral ceiling on unitary steering
- used: benchmark for polarisation transfer experiments
- mark: own
- source: prior

### R: State space restriction: for a large coupled spin system whose density matrix starts and is detected in the subspace of one-spin correlations, the weight of correlations involving many spins stays small when relaxation acts on the time scale of the experiment, and the error of keeping only low correlation orders obeys derived upper bounds with minimal basis set sizes, so simulation cost grows polynomially, not exponentially, with the number of spins
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: partial
- detail: Karabanov, Kuprov and co-workers 2011: bounds from norm equations for the correlation-order subspaces, keeping only the single-subspace relaxation term and checked numerically with cross-correlated relaxation switched off. It contradicts my earlier belief that simulating liquid-state NMR of dozens of coupled spins was exponentially hard. The bounds are conditioned on the relaxation time scale approximately matching the experiment time scale; authors say this does not make the simulation easy, only polynomial.
- type: polynomial-cost simulation under a stated condition
- used: Spinach and other simulation packages
- mark: in source
- source: S3

### R: Open: certified simulation of coupled spin systems when relaxation is weak compared with the couplings (solids, long-lived singlet states, quantum-sensor spin clusters): a classification of which spin graphs, relaxation regimes and observables admit a classical algorithm of polynomial cost with a proved error bound, and which are as hard as simulating a quantum computer
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: open
- detail: The condition of S3 fails exactly there. Worst-case simulation of many-body quantum dynamics is believed hard (Hamiltonian simulation is complete for efficient quantum computation), but NMR observables are ensemble averages and mixed states, so the hardness of the particular observables is not settled. Missing: the classification and error bounds for truncated bases, tensor networks or cluster expansions.
- type: simulability boundary
- used: no
- mark: own
- source: S3

### R: Hankel rank law: the time signal of a spectrum with R peaks, a sum of R damped complex exponentials, gives a Hankel matrix (each row a shift of the signal) whose rank equals R for any sufficiently large matrix size, so denoising and reconstruction of missing points can be posed as finding the lowest-rank Hankel matrix consistent with the data; the same holds for N-dimensional signals through block Hankel matrices and for a low-rank tensor model
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Elementary (the Hankel matrix factorises as a Vandermonde product); S1 gives it as the basis of the Cadzow, LRHM and tensor methods and calls it theoretically best adapted to NMR signals. Practical limits stated in S1: slow computation for many points or many dimensions, and non-exponential signal components.
- type: structure law enabling recovery
- used: widely in NMR processing
- mark: in source
- source: S1

### R: Recovery theorem: for a signal that is a sum of R complex exponentials of length 2N - 1, if the measurements are M = of order R (ln N) squared random Gaussian projections (with the weighting suited to Hankel structure) then, with probability at least 1 minus 2 exp(-(M-1)/8), nuclear norm minimisation over the Hankel matrix returns the exact signal in the noise-free case and a stable one with error of order the noise level divided by the square root of M with noise; no incoherence or minimum frequency separation is required
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Cai, Qu, Xu and Ye 2015, Theorem 1; earlier results needed incoherence or separation, which excludes damped NMR signals and requires knowledge of the spectrum. The theorem is for Gaussian measurements, which are not what an NMR instrument can take.
- type: measurement-count theorem
- used: cited to guide the sampling fraction in non-uniform sampling
- mark: in source
- source: S2

### R: Open: a recovery guarantee for the sampling actually used in multidimensional NMR (a chosen subset of time points of the indirect dimensions, randomly or by structured schedules such as Poisson gap), for damped exponentials with unknown decay, stating how many points and which schedule give stable recovery of every peak position and its relative intensity, in two, three and higher dimensions
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: open
- detail: S2 says the guarantees with arbitrary measurements are hard, proves only the Gaussian case and says the earlier point-sampling guarantees need incoherence conditions; S1 reports that for three or more dimensions rank minimisation of the large block Hankel matrix is too expensive and that the tensor method has theory only through its convergence of the solver. Missing: a point-sampling theorem without a frequency separation condition, and a bound on the intensity (not only position) error.
- type: recovery guarantee for structured sampling
- used: reconstruction is routine but without guarantee of intensities
- mark: in source
- source: S1, S2

### R: Identifiability and stability for sums of exponentials: R distinct complex exponentials are determined exactly by 2R consecutive noiseless samples (Prony), and the stable recovery from noisy samples by the matrix pencil method is possible when the poles are separated by more than about the inverse of the number of samples relative to the noise, with the condition number of the Vandermonde matrix controlling error
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Prony 1795; stability and separation results for super-resolution by Moitra (2015) and by Candes and Fernandez-Granda; from memory, not seen in the pages. The separation condition for damped poles (decay moves poles inside the unit circle) is less sharp than for pure sinusoids.
- type: identifiability threshold
- used: linear prediction in NMR; matrix pencil and filter diagonalisation methods
- mark: own
- source: prior

### R: Statistical resolution limit: two spectral lines of equal strength in noise cannot be told from one line of combined strength when their separation falls below a threshold that shrinks only as a small power of the signal-to-noise ratio (roughly its fourth root, from the Cramer-Rao bound for two close sinusoids), independent of the Fourier limit of one over the recording time
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: partial
- detail: Recalled from the signal-processing literature on resolution thresholds (Lee 1992, Smith 2005); not seen in the pages and the exponent should be checked. Missing for NMR: the corresponding limit for damped Lorentzian lines with unknown decay rates and for overlapping multiplets.
- type: resolution bound from estimation theory
- used: no
- mark: own
- source: prior

### R: Open: identifiability of a coupled spin system from its spectrum: for n spins, a classification of the shift and coupling parameter sets (including the signs of couplings and the coupling graph) that give the same one-dimensional spectrum, and an algorithm that returns all of them, replacing local iterative fitting that returns one
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: open
- detail: My own formulation: strongly coupled spectra are fitted by simulation and iteration in practice, with no statement of uniqueness; the spectrum fixes only some sign combinations for first-order systems. Related to the value pass leaf on mixture identification (peak overlap, shift variation). Missing: even a count of isospectral parameter sets for small systems.
- type: parameter identifiability
- used: spin simulation fitting; no uniqueness statement
- mark: own
- source: prior

### R: Chemical shift assignment as a mixed integer linear program: given peak lists with detection scores and the amino acid type probabilities of each peak, choose for each spectrum a one-to-one matching of peaks to tuples of atoms maximising the total score subject to the requirement that a matched peak lies within a tolerance of the chemical shifts assigned to its atoms; this gives a global optimum for medium-length proteins but was not shown to scale beyond them
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: partial
- detail: Klukowski and Gonczarek 2018: formulation with indicator constraints, state-of-the-art peak picking (precision gains of 0.10 to 0.27 over three tools) and spin system identification (better in 31 of 36 tests). The paper says the community has struggled for 30 years and that a survey lists 44 assignment methods. Missing: a condition under which the relaxation of the program returns the true assignment, and a certificate when it does not.
- type: assignment as combinatorial optimisation
- used: research prototype
- mark: in source
- source: S6

### R: Backbone resonance assignment (matching peaks to residues of a protein with a known sequence under connectivity constraints) is computationally hard in the worst case (NP-hard) even though instances from real data are often solved by branch-and-bound
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: From my memory of the literature on assignment algorithms (Lin, Xu, Chen, Jiang, Wen and Xu 2002 give a branch-and-bound method for the assignment problem and describe its hardness); I did not see the statement in the pages and the exact problem variant should be checked. S6 only calls assignment a bottleneck.
- type: hardness of the interpretation problem
- used: motivates heuristics
- mark: own
- source: prior

### R: Discretizable distance geometry: if the atoms of a molecule can be ordered so that each atom has exact distances to three earlier atoms (as in the protein backbone), the 3-D structure is found by a branching search in which each atom has at most two candidate positions, giving a binary tree of at most 2 to the power n candidates, which is pruned by the remaining distances; with probability one the number of incongruent solutions is a power of 2
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: partial
- detail: Lavor, Liberti, Mucherino and co-workers; the power-of-two result is by Liberti and co-workers. Recalled from memory, not from the pages. The worst case is exponential and the problem is NP-hard in general (parent note); exact distances are required, whereas NOE data are intervals with errors. Missing: a fixed-parameter bound for interval distances with error.
- type: structured search with symmetry
- used: research code for protein fragments
- mark: own
- source: prior

### R: Universal rotation pulses from point-to-point pulses: a pulse that rotates every magnetisation vector by the same angle about a fixed axis (universal rotation, needed for refocusing) of any flip angle can be built from a point-to-point pulse of half the flip angle preceded by its time-reversed and phase-reversed waveform, so that a 180 degree universal rotation needs two 90 degree point-to-point pulses
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: S4 attributes the construction to the authors' earlier work; the same paper shows a refocusing sequence of two 180 degree point-to-point pulses can replace a universal rotation, and that there is little room to improve it. De novo optimal control pulses (broadband universal rotation by optimised pulses) give a modest gain, mostly when tolerance to radio-frequency inhomogeneity is included.
- type: construction reducing one pulse class to another
- used: Bruker pulse libraries
- mark: in source
- source: S4

### R: Open: whether composite constructions from point-to-point pulses achieve the best possible performance for universal rotation, and a tight lower bound on pulse duration as a function of bandwidth, peak radio-frequency amplitude and tolerance to inhomogeneity
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: open
- detail: S4 states it is an open question whether the composite constructions are best possible, and finds only modest gains from optimisation; optimisation gives local optima without a ceiling. Missing: a duration lower bound (for example from the Lie-algebraic controllability structure) and a matching construction.
- type: pulse optimality bound
- used: no
- mark: in source
- source: S4

### R: Ensemble controllability of the Bloch equations: for spins that differ only in resonance offset and radio-frequency strength, any target rotation (including a uniform rotation on a whole interval of offsets) can be approximated to any desired accuracy by a time-varying control, although the pulse length or energy needed to reach accuracy epsilon is not given by the existence result
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: partial
- detail: Li and Khaneja 2009; Beauchard, Coron and Rouchon 2010. Recalled from memory, not seen in the pages. The theorems prove approximability, so a broadband pulse always exists in principle; missing is the cost scaling with bandwidth, which is the content of the lower-bound problem above.
- type: controllability of an infinite ensemble
- used: justifies broadband pulse design
- mark: own
- source: prior

### R: Algorithmic cooling ceiling: heat-bath algorithmic cooling, in which spin bits are compressed reversibly and one bit is reset to the thermal bath, can raise the polarisation of one spin out of n to about 2 to the power (n minus 2) times the bath polarisation epsilon (for small epsilon), and no scheme using unitary operations and one reset bit exceeds this
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: proven
- detail: Boykin, Mor, Roychowdhury, Vatan and Vrijen 2002 (the scheme); Raeisi and Mosca 2015 (the asymptotic limit); from memory, not seen in the pages. S8 defines spin order through the von Neumann entropy of the spin system, which unitary control cannot lower, so any enhancement beyond thermal polarisation has to move entropy to a bath; this is why the cooling bound is the right ceiling for unitary polarisation schemes.
- type: thermodynamic ceiling on polarisation
- used: few-qubit NMR demonstrations
- mark: own
- source: S8

### R: Open: a bound on the bandwidth of microwave pulse polarisation transfer (from electron spins to nuclei) in terms of the peak microwave amplitude and the electron line shape, with sequences reaching it, in particular at the fields of research NMR
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- status: open
- detail: S7 designs sequences by optimal control that exceed 100 megahertz of bandwidth with a 32 megahertz peak microwave amplitude, but at 0.35 tesla only, and reports the hardware problems (power limits, inhomogeneity, phase transients). Missing: a theoretical bandwidth ceiling and behaviour at high field where available microwave amplitude is smaller and the electron line much broader; the high-field statement is my own knowledge.
- type: transfer bandwidth bound
- used: no
- mark: in source
- source: S7

## Link hints
- Relaxation-optimal transfer bound with V-479: low-field magnetic resonance scanners that need every bit of signal
- Unitary ceiling and algorithmic cooling bound with V-479: how much polarisation a designed sequence can possibly add
- Hankel recovery theorem and sampling open problem with V-487: accelerated scans that cannot invent or hide structure need a recovery theorem with a stated bound
- Hankel recovery theorem with V-114: sparse recovery with guarantees that survive real hardware (calibration, non-ideal sampling)
- Exponential-sum identifiability with V-486: a computationally designed pulse sequence with proved properties
- Pulse optimality open problem with V-354: quantum control that finds its own gate settings with a bound on error
- Ensemble controllability with V-1018: gate pulses robust to spread across many ions or spins
- State space restriction bounds with V-784: classical simulation of strongly interacting spins with honest error
- Simulability boundary open problem with V-350: which chemistry or spin problems stay out of classical reach
- Peak assignment programme with V-573: fully automatic protein structure from raw magnetic resonance data with error tolerance
- Discretizable distance geometry with V-573: structure from sparse noisy distance data
- Spin system identifiability with V-490: traceable quantitative magnetic resonance standards need uniquely identified parameters

## Impressions
NMR carries the cleanest control-theoretic results in the analytical sciences: an exact optimum under relaxation for two spins, a spectral ceiling for unitary steering, a classification-style controllability theory, and an optimal-control toolbox. The open step is exactly the generalisation of the exact optimum beyond two spins, which looks like a missing idea (a bound over completely positive maps), not effort. The second strong group is the exponential-sum recovery theory: Hankel-rank and nuclear-norm theorems exist for random measurements, and the gap to the sampling a spectrometer can actually take is precise. Those two transfer to magnetic resonance imaging (accelerated scans with guarantees, pulse sequence design with proved limits), to quantum gate calibration and to other measurements of decaying signals. A page (S3) contradicted my belief that large liquid-state spin systems cannot be simulated efficiently; the open case is weak relaxation.

## Not covered
Solid-state NMR averaging theory (magic angle spinning, average Hamiltonian and Floquet theory); spin relaxation theory (Redfield, Bloch-Redfield-Wangsness) as such; diffusion NMR and Laplace inversion (an ill-posed inverse problem of obvious interest); quantum sensing with NMR; zero-field NMR; the full hyperpolarisation review (read about 3 percent); structure calculation from NOE data beyond distance geometry; the proof sections of S2 and S5.
