# CHEM.analytical.microscopy-and-single-molecule-methods: Microscopy and single-molecule methods (result pass)

## Before reading
Microscopy and single-molecule methods turn photons or electrons into positions, counts and structures, so the theory is estimation and inverse-problem theory with a physical noise floor. Result types: (1) information limits: how precisely a position or separation can be estimated from N detected photons, classically (Cramer-Rao) and quantum mechanically; (2) estimators for what single-molecule experiments actually give (trajectories, blinking, counts), with proofs of optimality or ergodicity; (3) reconstruction from many noisy copies in unknown orientation (multi-reference alignment, cryo-electron microscopy, X-ray free-electron laser imaging), with sample-complexity bounds in the noise level; (4) the failure of idealised bounds in real instruments (bias, background, drift) and the missing guarantees for designed scanning policies; (5) dose and damage limits on what can be measured. Already held elsewhere and not repeated: the classical Fisher-information limit of localisation (RP-688), super-resolution separation thresholds (RP-125), degrees of freedom of an image (RP-663), ptychography uniqueness (RP-689); parent-note leaves on particle picking impossibility, autocorrelation and third-moment cryo-EM analysis, multi-reference alignment sample complexity, common lines, conformation recovery and verification of reconstructions. Before reading I recalled: Tsang's quantum limit and spatial-mode demultiplexing; the ergodic least-squares estimators of diffusion; the covariance-based diffusion estimator; Henderson's mass limit; the photon antibunching count g2(0) = 1 - 1/N; the ill-posedness of limited-angle tomography; the Nyquist labelling-density criterion.

## Sources
- S1 | https://arxiv.org/pdf/1511.00552 (Tsang, Nair, Lu, Quantum theory of superresolution for two incoherent optical point sources, 2016) | read in full: no (read the abstract, introduction, the weak thermal source model, the Fisher information results and their discussion up to the SPADE design; skipped the appendices and the continuous-variable generalisations) | quantum limit and attaining measurement for two-source separation | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12783130/fullTextXML (Evaluating MINFLUX experimental performance in silico, Nature Communications 2026) | read in full: no (read the abstract, introduction, the results on misalignment, background, estimators, flicker and tracking, and the discussion; skipped methods) | where the Cramer-Rao bound fails to describe real MINFLUX data | new leaves: 2
- S3 | https://arxiv.org/pdf/1303.4273 (Boyer, Dean, Mejia-Monasterio, Oshanin, Optimal least-squares estimators of the diffusion constant from a single Brownian trajectory, 2013) | read in full: no (read the abstract, the introduction, and the conclusions; skipped the derivations) | estimators of diffusion constants from one trajectory | new leaves: 2
- S4 | https://arxiv.org/pdf/2210.15727 (Bendory and Edidin, The sample complexity of sparse multi-reference alignment and single-particle cryo-electron microscopy, 2022) | read in full: no (read the abstract and the first four pages of the introduction; skipped the proofs and the later sections) | second-moment sample complexity under sparsity | new leaves: 1
- S5 | https://arxiv.org/pdf/2508.07953 (High-background X-ray single particle imaging enabled by holographic enhancement with 2D crystals, 2025) | read in full: no (read the abstract and the introduction; skipped methods and simulations) | holographic reference for single-particle imaging | new leaves: 1
- S6 | https://export.arxiv.org/api/query?id_list=2610.11892 (Femtosecond three-dimensional imaging of single-protein with hard X-ray laser, 2026) | read in full: no (abstract only) | first single molecular complex imaged by X-ray laser; resolution gap | new leaves: 0 (cited in leaf above)
- S7 | arXiv listing pages (titles only) for 2508.08049 (optimal quantum superresolution in two dimensions) and 2501.14674 (weak convexity of Fisher information and blinking sources) | read in full: no (titles only) | follow-up work to S1 | new leaves: 0

## Result leaves
### R: Quantum limit for resolving two incoherent point sources: for two equally bright incoherent point sources separated by an unknown distance, with a Gaussian point spread function of width sigma and N detected photons, the quantum Fisher information about the separation is about N / (4 sigma^2), independent of the separation, whereas the Fisher information of direct imaging (counting photons in image pixels) tends to zero as the separation tends to zero (Rayleigh's curse); a measurement that sorts the light into transverse spatial modes (Hermite-Gaussian basis, spatial-mode demultiplexing) followed by photon counting attains the quantum bound for all separations
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Tsang, Nair and Lu 2016, for weak thermal sources in one transverse dimension, with the centroid known (the paper argues it can be found accurately by direct imaging). This overturns the conventional belief that closeness always makes separation harder to estimate. Follow-up papers (two dimensions; blinking sources) were seen by title only.
- type: estimation limit and an attaining measurement
- used: laboratory demonstrations; not in commercial microscopes or telescopes
- mark: in source
- source: S1

### R: Open: spatial-mode demultiplexing superresolution for many sources, extended objects, three dimensions, unknown point spread function and misaligned optics, with a Fisher information (or minimax error) bound and an attaining measurement that is robust to the pixel and centroid errors of real instruments
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: My formulation. S1 proves the two-source, one-dimension, known-centroid case and proposes linear optical designs; the many-source case reduces to a matrix of mode overlaps whose quantum Fisher information is not given in closed form there. Missing: bounds for general objects and robustness theorems.
- type: optimal measurement for general scenes
- used: no
- mark: own
- source: S1

### R: The classical Cramer-Rao bound is not the performance of a real localisation microscope: in MINFLUX (localisation by scanning a doughnut-shaped excitation minimum), misaligned phase masks produce a position-dependent bias and extra error, background and imperfect zero of the beam produce a strong bias of the standard estimator, fluorophore flickering adds an error of up to about 10 nanometres that does not depend on the photon count, so that the observed variance is the sum of the flicker term squared and the Cramer-Rao term squared, and the bias from background disappears if the background is estimated and subtracted or fitted
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: partial
- detail: SimuFLUX paper (S2): simulation study with new iterative and closed-form estimators. It reports that the additive form was found in simulation, not proved, and that 3D doughnut patterns are more sensitive to aberration and background than 2D ones. Missing: a theory of bias and variance under these imperfections with a bound, and estimators with a guarantee.
- type: gap between a theoretical bound and the instrument
- used: simulation to optimise experiments
- mark: in source
- source: S2

### R: Open: an adaptive scanning and tracking policy for a localisation microscope with a proved bound on the probability of losing a diffusing molecule and on estimation error, as a function of the diffusion coefficient, photon budget, pattern size and dwell time
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: S2 reports that when a molecule jumps farther than the pattern can follow, the track is lost; that limited time resolution underestimates the diffusion coefficient and makes the mean square displacement nonlinear; and that a numerical optimisation of laser power, pattern size, photon limit and dwell time raised the largest diffusion coefficient followed (half of tracks successful). Missing: a control-theoretic bound and a policy with proof; the value pass leaf asks for a microscope that decides where to look with a performance guarantee.
- type: sequential estimation with a loss guarantee
- used: parameter tuning by simulation
- mark: in source
- source: S2

### R: Ergodic least-squares estimators of the diffusion constant: for standard Brownian motion, among the family of weighted least-squares estimators built from time-averaged squared displacement of one trajectory, one particular member has the ergodic property (its estimate converges to the true value in the limit of infinite precision of the time grid), and the variance of such one-time estimators decays only like 1 / ln(T) in the observation time T, whereas estimators based on two-time correlation functions have variance decaying like 1 / T even with localisation error
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Boyer, Dean, Mejia-Monasterio and Oshanin 2013 (S3, conclusion). The result concerns the continuum-time limit; real trajectories are sampled at finite spacing with localisation noise, where the covariance-based estimator (below) is the practical choice.
- type: estimator with a convergence guarantee
- used: analysis of single-particle tracking
- mark: in source
- source: S3

### R: Open: an ergodic, optimal estimator of the diffusion coefficient for a particle in a random potential (disordered medium); S3 finds numerically that the weight exponent alpha minimising the variance tends to 2 as the disorder strength grows, and that trajectory-to-trajectory fluctuations grow in proportion to the disorder, but says the existence of an ergodic estimator for disordered potentials needs further investigation
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: S3's last paragraph. Missing: a theorem for existence and optimality of an estimator under disorder, which is the realistic case in cells.
- type: estimator existence
- used: no
- mark: in source
- source: S3

### R: Covariance-based diffusion estimation: for a freely diffusing particle observed with localisation error and motion blur at finite time steps, the estimator built from the mean squared displacement and the mean product of consecutive displacements is unbiased and, in the regime tested, reaches the Cramer-Rao bound, with an analytic variance
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Vestergaard, Blainey and Flyvbjerg 2014; recalled from memory and not seen in these pages (S3 cites the two-time estimators only in general). I did not check the regimes in which the bound is reached.
- type: optimal estimator with an attained bound
- used: tracking analysis software
- mark: own
- source: prior

### R: Sparse multi-reference alignment and cryo-electron microscopy under high noise: the second moment of the observations determines the signal up to a set of unitary matrices whose dimension is set by the decomposition of the signal space into irreducible representations of the group; if at most one third of the coefficients of the molecular structure are non-zero, the signal can be recovered from the second moment, so that the number of observations needed grows as the noise variance squared, n = omega(sigma^4), instead of sigma^6 for generic signals, and this bound is near optimal
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Bendory and Edidin 2022 (abstract and introduction read; proofs by representation theory and algebraic geometry not read). The paper also states bounds for recovering a sparse signal from its power spectrum, which is the computational problem of X-ray crystallography. It sharpens the generic third-moment result held in the parent note; whether molecular structures in a chosen basis are in fact sparse to one third is not tested here.
- type: sample complexity under a sparsity condition
- used: not used in cryo-EM software
- mark: in source
- source: S4

### R: Holographic single-particle imaging: placing a strongly scattering two-dimensional crystal lattice near the object, so that its Bragg peaks act as a coherent reference, allows structure retrieval (by a custom reconstruction of latent parameters) from simulated patterns even when the background is up to 100,000 times the signal of the object, which could make single-particle imaging possible at synchrotrons in a fixed-target arrangement
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: partial
- detail: S5, computational study only. Missing: a recovery guarantee and sample complexity for the latent-parameter reconstruction, and experiment. Context from S6 (abstract only): the first single molecular complex (erythrocruorin) imaged with an X-ray laser gave two-dimensional classes to 15 angstrom and three-dimensional images to about 20 to 30 angstrom although intensity extended past 20 angstrom, the gap attributed to heterogeneity.
- type: measurement design that raises signal over background
- used: no
- mark: in source
- source: S5, S6

### R: Dose limit and smallest particle for single-particle electron microscopy: with a radiation damage budget of a few electrons per square angstrom and the contrast of a protein in ice, the number of particles needed to determine orientations and the smallest molecular mass that can be aligned (about 38 kilodaltons in the original estimate) follow from signal-to-noise arguments
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: partial
- detail: Henderson 1995; recalled from memory, constants unchecked. The value pass reports structures of proteins near and below 50 kilodaltons solved with help from scaffolds, which suggests the limit is soft and depends on the alignment method; this is the quantitative content behind the parent note's open sample complexity question.
- type: estimate of an information limit from first principles
- used: planning of cryo-EM projects
- mark: own
- source: prior

### R: Open: quantum-enhanced electron microscopy that beats the radiation dose limit for the same information, for example by interaction-free measurement of a sample with electrons (repeated passes through a resonator), with a proof of the achievable information per damaging interaction and a design that is not defeated by decoherence of the electron
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: Proposals exist (Putnam and Yanik 2009; the quantum electron microscope design of Kruit and co-workers 2016), recalled from memory; no source read. Missing: a bound on information per damaging event for realistic loss, and a working demonstration.
- type: quantum measurement bound for dose-limited imaging
- used: no
- mark: own
- source: prior

### R: Limited-angle tomography is uniquely solvable but exponentially ill-posed: the Fourier transform of a compactly supported object is analytic, so the missing wedge of tilt angles in electron tomography determines the unmeasured part uniquely in principle, but the instability of the extension grows exponentially in the size of the unmeasured region, so artefacts remain without strong prior information
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Classical (Davison 1983; Louis 1986; Quinto); recalled from memory, not read. The value pass asks for a tomogram that marks which features were measured and which filled in; no theorem gives such a map with guarantees.
- type: uniqueness with exponential instability
- used: explains missing wedge artefacts in cryo-electron tomography
- mark: own
- source: prior

### R: Open: a map, produced together with a reconstruction from limited-angle or noisy data, that states which features of the image are determined by the data to a given accuracy and which come from the prior, with a proof of the claim
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: My formulation (value pass: map of measured versus filled in features). Candidate tools are the Backus-Gilbert resolution kernel (RP-920) for linear problems, and conformal-style bounds for learned reconstructions; for nonlinear priors nothing is proven. Missing: an uncertainty certificate for tomographic reconstruction with learned priors.
- type: uncertainty certificate
- used: no
- mark: own
- source: prior

### R: Counting emitters by photon antibunching: for N identical, independent, ideal single-photon emitters the zero-delay second-order correlation is g2(0) = 1 - 1/N, so the number of emitters in a spot follows from the depth of the antibunching dip, but the precision of the count falls quickly as N grows because the dip approaches one
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Quantum optics (Hanbury Brown and Twiss correlation of identical emitters); recalled from memory, not read. Real dyes add blinking and non-ideal brightness differences, which is exactly the setting where the cluster-counting leaf of the value pass is unresolved.
- type: counting formula with a precision limit
- used: counting of quantum emitters; not routine for fluorophore counting in cells
- mark: own
- source: prior

### R: Open: the number of molecules in a nanoscale cluster from localisation microscopy with an error bar: an estimator with identifiability and a proved confidence interval under unknown blinking kinetics, detection efficiency and localisation error, including the minimum number of repeated observations
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: From the value pass (counting leaf). Existing methods count blinking events with calibrations; identifiability when on-off rates differ between molecules is not established. Missing: an identifiability theorem and sample complexity.
- type: identifiability and estimation under hidden-state dynamics
- used: calibrated counting protocols
- mark: own
- source: prior

### R: Labelling density limit: for a structure sampled by localisation of labels, the Nyquist-Shannon sampling theorem requires the mean distance between labels to be at most half the desired resolution length, so the resolution of a localisation image cannot be better than twice the mean label spacing however precise each localisation is
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: proven
- detail: Shroff et al. 2008 and later work, recalled from memory; the statement is a sampling theorem for a continuous structure and does not apply when the structure is known to be a few discrete points. It is why localisation precision (S1, S2) alone does not set image resolution. A resolution measure that cannot be inflated by analysis choices is the open question in the value pass.
- type: sampling limit
- used: planning of labelling and acquisition
- mark: own
- source: prior

### R: Open: a resolution measure for localisation and reconstruction methods that has a proof that it cannot be increased by analysis choices (thresholds, filtering, priors), for example a statistical test of whether two structures at a stated distance are distinguishable at a stated error rate
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- status: open
- detail: Fourier ring and shell correlation depend on a threshold and on masks; resolution claims can be raised by processing. The detectability formulation uses the same hypothesis testing as the quantum two-source problem of S1 (separation estimation versus detection). Missing: a test with proved error rates for images that come from nonlinear reconstruction.
- type: statistical definition with guarantee
- used: no
- mark: own
- source: prior

## Link hints
- Quantum limit for two incoherent sources with V-771: imaging a planet next to a star needs separation estimation beyond the Rayleigh limit
- Spatial-mode demultiplexing open problem with V-770: high-dynamic-range radio and optical imaging with provable resolution
- Sparse multi-reference alignment second moment with V-524: structures of small proteins by cryo-electron microscopy without per-image alignment
- Sparse multi-reference alignment with V-523: recovering the range of shapes of a flexible molecule from images
- Holographic single-particle imaging with V-572: a single biological molecule at atomic resolution from coherent X-ray pulses
- Limited-angle uniqueness with exponential instability and the certificate open problem with V-480: reconstruction from few views with a stated bound on what is invented
- Tracking policy open problem with V-600: following single molecular walkers at nanometre and millisecond precision
- Ergodic diffusion estimators with V-780: recovering rates and kinetics, not only averages, from trajectories
- Cramer-Rao gap in MINFLUX with V-543: error bars on every link of a tracked lineage
- Quantum electron microscopy with V-524: lowering the dose limit for small proteins
- Resolution measure open problem with V-543: error statements that can be trusted in image-derived lineages

## Impressions
The most striking transferable result is the quantum Cramer-Rao analysis of two-source separation: it removes a century-old limit by changing the measurement, not the optics, and its generalisation to realistic scenes is an open and checkable problem. The second is the sample complexity theory of multi-reference alignment, which already ties the noise level to the number of images through moments and algebraic geometry, and whose sparse second-moment variant has not reached practice. A recurring pattern is that a bound for ideal estimators (Cramer-Rao, Fisher information) is not what the instrument delivers, and no theory covers bias from background and drift; the designed-policy problems (scanning, tracking, resolution measure) are missing ideas, not effort. A page (S2) showed that simulation alone has exposed behaviours that the bound hides.

## Not covered
Fluorescence resonance energy transfer distance accuracy and the information in lifetime; stimulated emission depletion and structured illumination theory; optical diffraction tomography; atomic electron tomography; electron ptychography; Bayesian model selection for single-molecule time series (hidden Markov models, change-point detection); photobleaching step counting; optical tweezers and force spectroscopy theory; cell tracking by deep learning. The proofs of S4 and the quantum appendices of S1 were not read.
