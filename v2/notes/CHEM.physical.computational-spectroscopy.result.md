# CHEM.physical.computational-spectroscopy: Computational spectroscopy (result pass)

## Before reading
Computational spectroscopy produces five kinds of result. (1) Exact constraints on spectra and on what they can reveal: sum rules and dispersion relations (held), selection rules, and non-uniqueness of the inverse problem (several molecules or force fields give the same spectrum). (2) Statistical-mechanical identities that relate the quantity a simulation computes to the quantity an experiment measures: the standard, Kubo-transformed and Wightman time correlation functions of quantum statistical mechanics are related exactly in frequency space, which is the basis of every quasi-classical spectrum method. (3) Estimation limits: how well peaks can be placed given finite data or finite propagation time (Cramer-Rao bounds, super-resolution), and what a residual says about an eigenvalue (Temple and Kato bounds). (4) Algorithm statements: sampling-based, quantum-computer and machine-learned procedures, nearly all stated without error guarantees. (5) Inverse design: proposing a structure from a spectrum, which is a generation problem with no completeness statement. Designed systems here are measurement schemes and the software that reads them; the strongest open items ask for guarantees (error bars, completeness) on methods that now run without them. Already held and not repeated: sum rules and Kramers-Kronig (RP-795), vibronic spectra by boson sampling (hafnian hardness), restricted state-space error for nuclear magnetic resonance spin dynamics, super-resolution threshold (RP-125), compressed sensing (RP-124), counting of isomers (RP-1833), time-dependent density functional theory foundations (RP-809), Hamiltonian simulation (RP-696).

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12530207/fullTextXML (Das and Merz, "Exploring the frontiers of computational NMR: methods, applications, and challenges", Chemical Reviews 2025) | read in full: partly. Read: abstract, the start of the introduction, the part of section 2 on challenges of quantum-chemical methods (opening and the closing limitations paragraph on solvent and conformational flexibility), section 3.1 and 3.2 (role of machine learning, data resources), the whole of "Challenges and future prospects" and the quantum-computing section 6 (progress and hardware limits). Not read: the sections on QSAR, protein NMR, metabolomics, paramagnetic systems | computed nuclear magnetic resonance and where it stops | new leaves: 5
- S2 | https://arxiv.org/html/2502.09897v1 (Guo et al., "Artificial intelligence in spectroscopy: advancing chemistry from prediction to generation and beyond", survey, 2025) | read in full: partly. Read: the table of contents, the whole of section 3.3 on the inverse problem (spectrum to molecule), section 4 on challenges and opportunities, and the conclusion. Not read: section 3.1, 3.2, 3.4 and the appendices | machine learning for spectra, forward and inverse | new leaves: 2
- S3 | https://arxiv.org/pdf/1711.00646 (Ivanov, "Quasi-classical approaches to vibronic spectra revisited", 2017) | read in full: partly. Read: abstract, introduction (all), and conclusions and outlook; not read: the derivations and the model tests | trajectory-based vibronic spectra and which correlation function to start from | new leaves: 2
- S4 | arXiv abstract pages via the query interface: 2103.04094 (anharmonic phonons from Kubo-transformed correlators in path-integral simulation), 2611.19645 (Brownian chain molecular dynamics and a path-resolved quasi-density operator) | read in full: no (abstract only) | path-integral estimators of vibrational spectra | new leaves: 2
- S5 | WebSearch result summaries (one query on machine learning in spectroscopy: Westermayr and Marquetand 2025, a vibrational spectroscopy review, an older perspective) | read in full: no (search summary) | none used as leaf source | new leaves: 0
- S6 | no page (from memory, marked own) | read in full: not applicable | remaining leaves | new leaves: 6

Overturned by pages: S1 contradicted my belief that quantum computers were not yet used for liquid-state high-field NMR: a 2024 study ran spectral simulations of molecules with up to 11 coupled proton spins (about 47 atoms) on a 127-qubit gate-based device, in qualitative agreement with 400 megahertz experiments, with first-order Trotterisation, compressed sensing and error mitigation. S3 contradicted a belief that the Kubo-transformed correlation function, the standard starting point for quasi-classical ground-state spectra, would carry over to vibronic (electronic absorption) spectra: the paper states that for vibronic transitions the Kubo form is either numerically intractable or becomes a complex function, hence the need for a generalised correlation function with an imaginary-time shift and a weighting function. S1 states that the quantum-chemistry NMR calculation is usually done on static geometries, which I had thought was standard, but also that it fails to capture time-evolving solvation, so the static picture is a limit and not a detail.

## Result leaves
### R: Open: computed NMR shifts and couplings with an error bound that includes solvation, rovibrational motion and conformational averaging. Quantum-chemical NMR calculation (usually density functional theory on static structures) is limited by electron correlation, relativistic effects and the neglect of structure dynamics; it fails to follow solvation structures that change with temperature, pressure, pH and composition; one example reassignment of ring carbons in a chlorophyll derivative shifted values by more than 5 ppm after geometry optimisation, while nitrogen shifts agreed poorly without environment effects.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: S1. Missing: an ensemble-averaging scheme with a stated error on shifts (the population error from a free-energy error of 1 kilocalorie per mole is a factor of about 5, which already moves averaged shifts), and relativistic and correlation corrections with a bound. Related to V-203.
- type: missing error bound for computed observable
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: transfer from computed to experimental NMR parameters with a guarantee. Machine-learned shift and coupling predictors (ShiftML, IMPRESSION, CASCADE and similar) trained on density-functional shifts reach high accuracy at small cost but inherit the density-functional error and depend on input structure quality; S1 calls for hybrid models that combine computed and curated experimental data by transfer learning or domain adaptation, with solvation, conformer dynamics and instrument effects reconciled.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: S1 challenges section. Missing: calibrated (coverage-guaranteed) prediction intervals for experimental shifts, and a domain-shift bound between computed and measured data.
- type: missing generalisation guarantee
- used: used in routine structure assignment tools
- mark: in source
- source: S1

### R: Quantum-computer simulation of liquid-state NMR: Trotter-decomposed spin Hamiltonians (chemical shifts plus scalar couplings) for molecules with up to 11 coupled proton spins were run on a 127-qubit superconducting processor, with compressed sensing and error mitigation, giving qualitative agreement with 400 MHz spectra; circuit depth grows roughly quadratically with spin number, and scaling to 20 spins is described as plausible with devices of 1000 or more two-qubit gates.
- topic: CHEM.physical.computational-spectroscopy
- status: partial
- detail: S1 section 6 reporting Burov et al. 2024 (original not read). Missing: a proved resource count against the best classical method (the restricted state-space leaf held in the parent note says classical NMR simulation has no rigorous bound either), and accuracy at the level of J-splittings.
- type: quantum simulation demonstration with scaling estimate
- used: not used outside the field
- mark: in source
- source: S1

### R: Sample-based quantum diagonalisation with fragment embedding: quantum samples define a subspace in which the Hamiltonian is diagonalised classically; combined with density matrix embedding of fragments and an implicit solvent model it is reported to give chemical accuracy relative to classical full configuration interaction for supramolecular interactions, with shallow circuits that suit near-term devices.
- topic: CHEM.physical.computational-spectroscopy
- status: partial
- detail: S1 section 6 reporting Merz and coworkers (original not read; accuracy claims are the authors'). Missing: a guarantee on the subspace error and a statement of when the sampled subspace contains the ground state, relevant to V-350.
- type: hybrid quantum-classical algorithm without proved error
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: certified structure elucidation. Machine-learned inverse models (transformer decoders from tokenised NMR or infrared spectra to molecular strings; graph search guided by spectral cues; contrastive retrieval) return one or a few guesses with no statement that the true structure is among them, and no statement of which other structures would produce the same spectrum within tolerance; a complete procedure would enumerate all structures compatible with a formula and a set of spectral constraints (isomer generation is complete and exact, RP-1833) and rank them with a calibrated probability.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: S2 section 3.3 describes the model families; the completeness requirement is my own framing. Missing: a combined generator and scorer with a guarantee (all candidates within spectral tolerance are returned), and a calibrated probability for each.
- type: missing completeness guarantee for inverse design
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: calibrated and multi-technique spectral prediction. Experimental spectra vary with noise, baseline drift and instrument; datasets are small and imbalanced; combining infrared, mass spectra and NMR needs fusion across different scales and formats; foundation models raise hallucination, inconsistency and robustness issues, and S2 calls for built-in error detection and uncertainty quantification.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: S2 section 4. Missing: any guarantee on fused predictions or on rejection of out-of-domain spectra.
- type: missing uncertainty guarantee for multimodal learning
- used: not used outside the field
- mark: in source
- source: S2

### R: Non-uniqueness of the vibrational inverse problem: the vibrational frequencies of a molecule do not determine its force field (the GF matrix problem has many solutions, especially for molecules of low symmetry); adding isotopologue frequencies and intensities reduces but does not remove the ambiguity.
- topic: CHEM.physical.computational-spectroscopy
- status: proven
- detail: Wilson's GF method; Crawford and Overend, and others on the counting of unknowns versus data (from memory, not read). Missing: a precise statement of which extra data (isotopic substitution, intensities, overtone data) make the force field unique up to a stated symmetry class.
- type: non-uniqueness result
- used: used in force-field refinement practice
- mark: own
- source: prior

### R: Standard, Kubo and Wightman correlation functions are exactly related: the quantum time correlation function that governs the measured spectrum, the Kubo-transformed function (real, even in time, the most classical-like) and the symmetrised function differ in frequency space by an explicit temperature-dependent factor (beta h-bar omega over one minus e to the minus beta h-bar omega for the standard form against the Kubo form), so a quasi-classical simulation of the Kubo function gives the spectrum after one exact frequency-dependent correction; the classical limit is recovered when beta h-bar omega is small.
- topic: CHEM.physical.computational-spectroscopy
- status: proven
- detail: standard quantum statistical mechanics (from memory); S3 says the Kubo function succeeds for ground-state dynamics because of its symmetry properties. Missing: the dynamics itself, since ring-polymer and centroid methods approximate the Kubo function only approximately (with known artefacts); the correction does not repair an error in the dynamics.
- type: exact identity between correlation functions
- used: used in path-integral simulation of infrared and Raman spectra
- mark: own
- source: S3

### R: The Kubo-transformed correlation function does not extend cleanly to vibronic absorption: for transitions between electronic states with different surfaces, the direct Kubo form is either numerically intractable or becomes a complex function; a generalised correlation function obtained by an imaginary-time shift and a weighting function contains many earlier correlation functions as special cases (including the averaged classical limit, which runs dynamics on the mean of the two surfaces), and comparison with exact results on a one-dimensional two-level anharmonic model shows that dynamics-in-the-ground-state methods (dynamical classical limit) give wrongly symmetric band shapes and lose excited-state dynamics.
- topic: CHEM.physical.computational-spectroscopy
- status: partial
- detail: S3 (Ivanov 2017); tested only on one-dimensional model systems at finite temperature. Missing: a quasi-classical vibronic spectrum method with a proved or numerically bounded error on realistic molecules, including dissociation and light-atom tunnelling.
- type: choice of starting correlation function
- used: not used outside the field
- mark: in source
- source: S3

### R: Zero-time Kubo-transformed correlators from path-integral molecular dynamics determine anharmonic vibrational properties: force-force quantum correlators give the fundamental frequencies and thermodynamic properties of the quantum system, displacement-displacement correlators probe the lowest-energy phonon excitations, and the use of generalised eigenvalue equations is proved to improve the estimates.
- topic: CHEM.physical.computational-spectroscopy
- status: partial
- detail: abstract of arXiv 2103.04094 (S4, abstract only, not read further); derivations and toy-model tests are stated. Missing: tests on molecules and a bound for the error from finite discretisation of the path.
- type: estimator with analytic derivation
- used: not used outside the field
- mark: in source
- source: S4

### R: Exact Kubo function in the fine-discretisation limit without linearity: a path-resolved quasi-density operator gives, for two position-diagonal observables, an exact expression for the Kubo-transformed correlation function in the limit of fine path discretisation, without requiring either observable to be linear; Brownian chain molecular dynamics, with Newtonian centroids and overdamped non-centroid path variables, is shown to be a phenomenological time-homogeneous Markov approximation to the exact reduced propagation.
- topic: CHEM.physical.computational-spectroscopy
- status: partial
- detail: abstract of arXiv 2611.19645 (S4, abstract only). Missing: a bound on the error of the Markov approximation and a test on spectra.
- type: exact representation plus approximation
- used: not used outside the field
- mark: in source
- source: S4

### R: Cramer-Rao bound for frequencies from finite data: for a single sinusoid of amplitude A in white noise of variance sigma squared sampled at N equally spaced times, the variance of any unbiased frequency estimate is bounded below by a constant times sigma squared divided by (A squared times N cubed) (the constant depends on whether the signal is real or complex, and on whether phase is known), and the maximum-likelihood estimate reaches the bound above a signal-to-noise threshold; precision therefore improves with the observation length to the power 3/2 in standard deviation, so a simulation or free-induction decay twice as long places an isolated peak about 2.8 times more precisely.
- topic: CHEM.physical.computational-spectroscopy
- status: proven
- detail: Rife and Boorman 1974 (from memory, not read; I left out the numerical constant because I am not sure of it). Missing: the bound for many overlapping damped modes with unknown number, as arises in spectra from simulation and NMR free-induction decays, and a stated threshold signal-to-noise for them.
- type: estimation limit
- used: used in design of experiments and of spectrum fitting
- mark: own
- source: prior

### R: Certified excitation energies from a residual: for a Hermitian operator and a computed approximate eigenpair with residual norm r, an eigenvalue lies within r of the computed value (Kato), and a one-sided bound that is quadratically small in r holds (Temple) provided a lower bound on the gap to the next eigenvalue is known, so a computed excitation energy can be certified if the gap is.
- topic: CHEM.physical.computational-spectroscopy
- status: proven
- detail: Kato 1949; Temple 1928 (from memory, not read). Missing: gap lower bounds for the many-electron molecular Hamiltonian, which is exactly what stops the use of these bounds in electronic structure, and a residual evaluation that is not exponentially expensive.
- type: a posteriori eigenvalue bound
- used: not used in quantum chemistry codes at scale
- mark: own
- source: prior

### R: Mutual exclusion rule and gauge-origin independence: in a molecule with a centre of inversion, no vibrational mode is active in both infrared absorption and Raman scattering (modes are odd for infrared and even for Raman); and magnetic shielding computed with gauge-including atomic orbitals is independent of the choice of gauge origin for any finite basis set, whereas computations with common-origin orbitals converge to the right answer only in the complete-basis limit.
- topic: CHEM.physical.computational-spectroscopy
- status: proven
- detail: group theory and London 1937, Ditchfield 1972 (from memory, not read). Not used outside the field in a general-purpose way; here for completeness of constraints that a learned model could be required to satisfy exactly. Missing: nothing for the statement; the open point is equivariant machine-learned models that satisfy such symmetry and gauge constraints exactly for tensor properties.
- type: exact constraints on spectra and computed properties
- used: used in spectroscopic assignment and in quantum chemistry codes
- mark: own
- source: prior

### R: Open: ground-state overlap for spectral quantum algorithms. Phase estimation and related methods for spectra need an initial state with non-negligible overlap with the target eigenstate; whether cheap trial states (Hartree-Fock, coupled-cluster, matrix product states) keep an overlap that decays no faster than polynomially with system size across the molecules of interest is unsettled, and the evidence that it decays exponentially for some classes is numerical.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: from memory (Lee, Lee, Zhai, Tong, Dalzell, Kumar, Helms, Gray, Cui, Liu, Kastoryano, Babbush, Preskill, Reichman, Campbell, Valeev, Lin, Chan 2023 on evidence for exponential quantum advantage); not read. Missing: a theorem relating overlap to correlation structure, or a class of molecules where polynomial overlap is proved. See V-350.
- type: missing overlap theorem
- used: not used outside the field
- mark: own
- source: prior

### R: Open: anharmonic vibrational spectra with controlled truncation. The exact vibrational configuration interaction treatment of a molecule with M modes has cost growing exponentially in M; the usual n-mode expansion of the potential and the usual truncation of the basis have no error bound, so the accuracy of overtone and combination bands of flexible molecules in solution (V-203) is not known without fitting.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: from memory. Missing: a truncation scheme for the potential and the wavefunction with a rigorous error bound, for example using low-rank tensor structure of the potential.
- type: missing error bound
- used: used in anharmonic infrared simulation
- mark: own
- source: prior

## Link hints
- Open error bound for computed NMR with V-203: spectra of large flexible molecules in solution that match experiment without fitting need conformer and solvent averaging with a stated error.
- Quantum simulation of NMR and sample-based diagonalisation with V-350: a chemistry calculation on a quantum computer with an agreed resource count; NMR spin systems are the smallest realistic test.
- Ground-state overlap open problem with V-350: resource counts are disputed because the overlap scaling is unknown.
- Certified structure elucidation with V-212: automatic identification of what a powder pattern contains is also an inverse problem needing a complete list of compatible structures and a probability.
- Calibrated multi-technique prediction with V-213: conditions that carry over to new molecules need predictors that say when they are out of domain.
- Kubo identity and vibronic generalised correlation function with V-203: spectra of flexible molecules by quasi-classical dynamics rest on this choice.
- Cramer-Rao bound with V-478: quantitative magnetic resonance numbers that agree across scanners rest on estimation limits for frequency and relaxation parameters.
- Certified excitation energies with V-202: one energy functional with error known before use would use residual-and-gap bounds.
- Anharmonic truncation open problem with V-196: a trustworthy machine-learned stand-in for quantum calculations reporting when it is out of its depth faces the same missing truncation bounds for vibrational properties.
- Computed-to-experimental transfer guarantee with V-196: a single learned stand-in for quantum calculations needs a stated domain-shift bound.

## Impressions
The transferable results are the exact identities and bounds (Kubo and Wightman relation, Cramer-Rao bound for frequencies, Kato and Temple residual bounds, selection rules and gauge-origin independence): short statements with precise hypotheses that a prover could check and that constrain any learned or quantum method for spectra. The open items are almost all of one form: a method that works without error bars and needs them (computed NMR, quasi-classical vibronic spectra, anharmonic truncation, structure elucidation). The most designed-system-like open problem is certified structure elucidation, a generator with a completeness guarantee that can be combined with exact isomer enumeration. The quantum-computing items are mostly demonstration reports and disputed resource counts.

## Not covered
Electron paramagnetic resonance and paramagnetic NMR, X-ray and electron spectroscopies (core-level spectra), time-resolved and two-dimensional spectroscopy theory, resonance Raman intensities, plasmonic enhancement, and nonlinear response theory.
