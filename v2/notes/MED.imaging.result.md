# MED.imaging: Medical imaging and diagnostics (result pass)

## Before reading
Medical imaging produces three kinds of mathematics. First, inverse-problem theory: what the measurements determine (uniqueness, stability, which features are visible from limited data), and the exact reconstruction formulas that came out of it for computed tomography. Second, estimation and design theory for acquisition: Cramer-Rao bounds (lower bounds on the variance of any estimator), optimal experiment design and optimal control of spin dynamics for magnetic resonance, coil and pulse design, and ultimate signal-to-noise limits from Maxwell's equations. Third, algorithms with convergence proofs (iterative PET reconstruction, convex coil design, sampling patterns for compressed sensing) and, newly, theory for learned reconstruction and diagnosis (no-free-lunch theorems for hallucination, conformal coverage under scanner change). Before searching I could list from memory: Tuy's data-sufficiency condition and Katsevich's exact helical cone-beam inversion; Quinto's visible and invisible singularities; the Shepp-Vardi expectation-maximisation algorithm and its provably convergent relaxed variants; the ultimate intrinsic signal-to-noise bound in MRI; the structured-sampling theory of compressed sensing with coherence; target-field gradient-coil design as a convex problem; the convergent Born series; non-uniqueness of absorption and scattering in diffuse optical tomography; identifiability of PET compartment models. The searches then added the 2020 to 2026 theory of hallucination, a clean quantitative statement on how learned priors enlarge the stably visible part in limited-angle tomography, and the state of Cramer-Rao-based design for magnetic resonance fingerprinting, including what is explicitly left open.

## Sources
- S1 | https://arxiv.org/html/2605.13146v1 | read in full: no (introduction, main results, Section 3 theorems 3.1 to 3.9, limitations, discussion and conclusion read; experiments and appendix skimmed only) | Iagaru, Gottschling, Hansen, Garnier 2026: necessary and sufficient conditions for hallucination, computable bound from the worst-case kernel size, convergent algorithm for it | new leaves: 5
- S2 | https://arxiv.org/html/2403.11350v2 | read in full: yes (introduction, Sections 2 and 3 with both theorems and proofs, conclusion; experiments section skimmed) | Wang and Zhong 2024: stable recovery of Fourier content in the visible cone, and a larger cone for images from a restricted training set, limited-angle tomography | new leaves: 3
- S3 | https://arxiv.org/html/1710.08062v8 | read in full: no (abstract, introduction, discussion and conclusion read in full; model derivation and experiments section only skimmed) | Zhao, Haldar and others 2018: Cramer-Rao bound for magnetic resonance fingerprinting and optimal experiment design; lists what is open (structure of the optimum, bias, local optima) | new leaves: 4
- S4 | https://arxiv.org/pdf/2001.01258 | read in full: no (abstract, introduction start, Theorem 4.10 and the optimal-map discussion, and the whole of Section 6 conclusions read; other theorem proofs not read) | Gottschling, Antun, Hansen, Adcock 2024 "The troublesome kernel": no-free-lunch theorems for hallucination and the accuracy-stability trade-off | new leaves: 3
- S5 | search summary only (arxiv 2610.32185, 2102.00755, PMC11734264, PMC12381738) | read in full: no (search summary) | breast ultrasound full waveform inversion, cycle skipping, a stated open convergence analysis for plug-and-play flow matching | new leaves: 1
- S6 | search summary only (arxiv 2207.05796, 2206.12008, 2610.09392) | read in full: no (search summary) | conformal prediction for medical imaging devices under scanner and hospital shift | new leaves: 1
- S7 | search summary only (arxiv 2410.06624, 2010.00674, 2106.04740) | read in full: no (search summary) | alternative design bounds (Ziv-Zakai) for magnetic resonance fingerprinting | new leaves: 1

Something a page overturned: I believed hallucination was mostly a training failure that better regularisation would fix. S1 and S4 show it follows from the forward operator itself: any decoder that is accurate enough, or too stable, on a measurement whose set of consistent images is wide must hallucinate details up to half that width, and training with noise jitter does not remove this (S1 Remark 3.7). Also, S2 says the learned-prior stability gain disappears as the training set widens (its conclusion), which contradicts the common impression that "networks learn the invisible".

## Result leaves
### R: For an imaging inverse problem (measure y = f(x) + noise, x in a known set of realistic images), any reconstruction method that is consistent with its data and returns realistic images, or that is too stable, must hallucinate (copy a false detail from another image consistent with the data) with detail size up to half the diameter of the set of realistic images consistent with that measurement. The bound depends only on the forward model, the image set and the noise level, not on the method (Bayesian, regularised or diffusion-based).
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- status: proven
- detail: Gottschling, Antun, Hansen, Adcock 2020 to 2024 (linear case, no-free-lunch theorems); Iagaru, Gottschling, Hansen, Garnier 2026 extend to nonlinear forward models with additive noise (Theorem 3.6 of S1). The statement holds for each measurement whose consistent set has positive diameter.
- type: impossibility result for a class of algorithms (method-independent ceiling)
- used: not used outside the field; the ceiling is not yet used as a design target in scanner protocols
- mark: in source
- source: S1

### R: A detail of an image can be falsely transferred by a data-consistent decoder only if the detail is almost invisible in the measurements (its measurement difference is at most twice the noise level), and a decoder hallucinates a given detail if and only if two computable conditions hold (a noisy version of the false image is reconstructed exactly, and all nearby reconstruction errors are at most the detail size).
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- status: proven
- detail: Proposition 3.1 and Theorem 3.2 of S1 (2026). Testing for hallucination in a reconstruction then needs no ground truth, only the decoder and the forward model.
- type: exact characterisation (necessary and sufficient condition)
- used: not used outside the field
- mark: in source
- source: S1

### R: The diameter of the set of realistic images consistent with a measurement can be estimated from a sample of images by an algorithm whose estimate converges to the true value from below as the sample grows, so that "no hallucination larger than d" and "hallucination of size up to d is unavoidable" can both be tested for a given scanner setup and training set.
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- status: partial
- detail: Convergence proved (Theorem 3.9 of S1) when the sampling measure charges every open set. Missing: rates without technical assumptions; extension of the reconstruction-dependent test beyond known linear forward models; guarantees that decoder outputs are realistic, which S1 says is tied to out-of-distribution detection and has no general guarantee.
- type: computable certificate (bound with a convergent estimator)
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: a guarantee that a learned reconstruction decoder only returns images from the realistic set, i.e. general out-of-distribution detection with guarantees for inverse-problem decoders. Today guarantees exist only for particular architectures, inputs or problem classes.
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- status: open
- detail: Named as open by S1 (limitations paragraph). Missing: a decision rule with a proved false-accept rate for decoder outputs that is independent of the architecture.
- type: open problem
- used: not used outside the field
- mark: in source
- source: S1

### R: Accuracy-stability trade-off: a reconstruction map that overperforms on two or more images must be unstable or hallucinate; the failures are not rare events (they occur on balls of images), standard training can encourage them, and for some problems no optimal map exists. Training on a finite set of image-measurement pairs generally does not produce an optimal or approximately optimal map.
- topic: MED.imaging.magnetic-resonance-imaging
- status: proven
- detail: Gottschling, Antun, Hansen, Adcock (S4): Theorems 4.5 to 4.10; Theorem 4.10(i) says that there are uncountably many image sets for which any Lipschitz map fitting a finite training set to within delta, with Lipschitz constant times smallest singular value below 1, is not optimal. Open (S4 conclusion): how to balance accuracy and stability during learning.
- type: no-free-lunch theorem
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: a learned (or learned and model-based) MRI reconstruction that is simultaneously accurate on the realistic image set, stable to worst-case noise and has a certified bound on hallucination matching the kernel limit above. Consistency enforcement and multi-pattern training are proved not to prevent the failure mechanisms; input-dependent unrolled architectures are suggested but not proved to help.
- topic: MED.imaging.magnetic-resonance-imaging
- status: open
- detail: S4 section 6.3 names the balance of model-based robustness against data-driven gain as an open problem. A partial positive result I remember from memory (Colbrook, Antun, Hansen, PNAS 2022) is that stable and accurate networks exist for compressed sensing under a robust null-space condition, by unrolling a restarted primal-dual algorithm; I did not verify that here.
- type: open construction
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: choose the k-space sampling pattern (or the forward model) of an accelerated MRI scan to minimise the worst-case kernel size and the feasible-set diameters over a set of anatomies, so that unavoidable hallucination is below a stated clinical size threshold.
- topic: MED.imaging.magnetic-resonance-imaging
- status: open
- detail: S1 conclusion says avoiding hallucinations needs the training data and forward model to induce a sufficiently well-posed problem and proposes dataset curation and forward-model refinement; no optimisation of the sampling pattern against this criterion is given there. Missing: an algorithm with guarantee for choosing the pattern.
- type: design problem with a stated objective
- used: not used outside the field
- mark: own
- source: S1

### R: In limited-angle X-ray tomography (angles within delta of horizontal), the part of the image's Fourier transform inside the visible cone is recovered stably: the norm of that part in H to the minus one half is at most the norm of the data, and this is sharp. Features whose edges are tangent to a measured line (visible singularities) are reconstructed, the others (invisible) are not, and artefacts lie on lines at the edge angles.
- topic: MED.imaging.computed-tomography-and-x-ray
- status: proven
- detail: Quinto 1993 (visible and invisible singularities), Natterer's book 2001 (no stability estimate for the full image), quantitative version Theorem 3.1 of S2 (Wang and Zhong 2024). Used to predict which parts of a breast tomosynthesis or C-arm scan are reliable.
- type: local data-sufficiency and stability result
- used: used qualitatively in tomosynthesis and dental CT design; not used as a certified bound
- mark: in source
- source: S2

### R: If the images are restricted to a set in which the whole image is bounded by N times the part in a slightly enlarged cone, the stable recovery extends to that enlarged cone, with constant 2 (limited-angle Radon transform, Theorem 3.2 of S2). The enlarged cone can cover all of Fourier space for a suitable image set, which explains why trained networks seem to "learn the invisible", but for sets with larger N the artefacts return.
- topic: MED.imaging.computed-tomography-and-x-ray
- status: partial
- detail: Proved for the cone-enlargement statement; the dependence of the size of epsilon on N is not given, and what N is for real training sets of anatomy is not known. Missing: a computable estimate of N and epsilon for a given set of training scans, so that one can state the angular range needed for a reliable learned reconstruction.
- type: stability under a prior
- used: not used outside the field
- mark: in source
- source: S2

### R: Complete data for exact three-dimensional cone-beam reconstruction: if every plane through the object meets the source trajectory in at least one point (Tuy's condition), the object is determined; for a helical trajectory, Katsevich (2002) gave an exact and stable filtered back-projection formula of one-dimensional filtering along chosen lines. Circular trajectories violate the condition and cone-beam artefacts are unavoidable.
- topic: MED.imaging.computed-tomography-and-x-ray
- status: proven
- detail: Tuy 1983 (sufficiency), Kirillov and Katsevich era (exact helical formulas). Missing: the minimal trajectory or source layout for a fixed scanner envelope with a stability bound (see existing leaf T-P40).
- type: exact reconstruction formula and data-sufficiency condition
- used: in every clinical multi-detector helical scanner in approximate form; the exact form is rarely used
- mark: own
- source: prior

### R: Ordered-subset expectation maximisation for positron emission tomography is fast but does not converge to a maximum-likelihood image in general; the relaxed block-iterative algorithms RAMLA and BSREM, with step sizes that decrease at a prescribed rate, are proved to converge to the (penalised) maximum-likelihood solution.
- topic: MED.imaging.nuclear-and-molecular-imaging
- status: proven
- detail: Shepp and Vardi 1982 (monotone likelihood increase of the unaccelerated algorithm), Browne and De Pierro 1996 (RAMLA), De Pierro and Yan 2001 (BSREM). Penalised versions are used in clinical scanners.
- type: algorithm with convergence proof
- used: penalised block-sequential variants are in clinical products; the convergence guarantee is mostly not exploited
- mark: own
- source: prior

### R: Structural identifiability of compartment models for dynamic PET: whether the rate constants of a given compartment model (one-tissue, reversible or irreversible two-tissue) can be determined uniquely from a noise-free time-activity curve and a known input function is decidable by Laplace-transform methods; irreversible and reversible two-tissue models are identifiable, but identifiability with noise and model selection per organ are not settled.
- topic: MED.imaging.nuclear-and-molecular-imaging
- status: partial
- detail: Classical identifiability theory (Bellman and Astrom 1970 and later); missing: a model-selection rule for whole-body parametric imaging with a proved error bound across organs, which total-body PET roadmaps list as unsolved.
- type: classification of identifiable models
- used: used informally when choosing kinetic models
- mark: own
- source: prior

### R: Optimal experiment design for magnetic resonance fingerprinting: the Cramer-Rao lower bound on the variance of tissue parameter estimates (T1, T2, spin density) for a sequence of flip angles and repetition times can be computed exactly by iterating a set of difference equations along the spin dynamics, and the weighted A-optimal design problem (minimise weighted sum of relative variances) can be solved to a local optimum by sequential quadratic programming under physical constraints.
- topic: MED.imaging.magnetic-resonance-imaging
- status: partial
- detail: Zhao, Haldar and others 2018 (S3); optimised sequences gave about a factor of two lower standard deviation for T2 at similar T1. The problem is non-convex and only local convergence is guaranteed. Dynamic-programming solutions (Maidens and others) exist only for highly simplified settings because of dimension.
- type: bound plus algorithm for acquisition design
- used: used in research sequences; some adoption in commercial quantitative MRI
- mark: in source
- source: S3

### R: Open: explain the structure of the optimal MRI fingerprinting sequence. The optimised repetition times come out binary (bang-bang) and flip angles highly structured, for several very different starting points the problem with a flip-angle variation constraint reaches the same optimum, and a proof from optimal control theory (Pontryagin's minimum principle) is not yet given.
- topic: MED.imaging.magnetic-resonance-imaging
- status: open
- detail: S3 discussion says the behaviour is first reported there and "worth an in-depth theoretical study". Missing: a theorem that the optimum of the CRB-based design is bang-bang under stated constraints, and a closed-form or global-optimality certificate that would replace the numerical search.
- type: open problem with numerical evidence
- used: not used outside the field
- mark: in source
- source: S3

### R: Open: a bias bound for quantitative MRI. The Cramer-Rao design minimises variance of unbiased estimators, but the real error includes bias from partial-volume effects, model mismatch, B1 inhomogeneity and no ground truth in vivo; no general bound on bias, nor a design that controls bias and variance together, is known for fingerprinting.
- topic: MED.imaging.magnetic-resonance-imaging
- status: open
- detail: S3 states a thorough assessment of bias is an open problem for fingerprinting and for quantitative MR imaging in general. Missing: a model of the mismatch with a worst-case bound, and a design rule that makes the estimate agree across scanners.
- type: open problem
- used: not used outside the field
- mark: in source
- source: S3

### R: A design bound other than Cramer-Rao for fingerprinting: the Ziv-Zakai bound, which accounts for the probability of confusing two parameter values over the whole parameter range rather than only locally at high signal-to-noise, gives better-predicted accuracy and different optimal sequences than the Cramer-Rao bound.
- topic: MED.imaging.magnetic-resonance-imaging
- status: partial
- detail: Reported in a 2024 arXiv paper (2410.06624); I saw only the search summary. Missing: a proof of tightness, and a link to the actual dictionary-matching decoder.
- type: bound for experiment design
- used: not used outside the field
- mark: in source
- source: S7

### R: Ultimate intrinsic signal-to-noise ratio of magnetic resonance: for a given body, field strength and frequency, the best signal-to-noise any receive coil array could achieve is bounded by an expression computed from Maxwell's equations (a basis of current patterns on a surface enclosing the sample, with its Green's function), and at low field the bound is reached by modest numbers of coils while at high field it needs many.
- topic: MED.imaging.magnetic-resonance-imaging
- status: proven
- detail: Ohliger, Grant and Sodickson 2003 and Lattanzi and Sodickson 2012 (from memory, not verified here). Gives a certified benchmark for coil designs; whether real portable low-field designs approach it is not settled.
- type: ultimate bound from physics for a designed system
- used: used as a coil design benchmark in research; not routine
- mark: own
- source: prior

### R: Gradient and shim coil design as convex optimisation: for a prescribed target field in a region, the current distribution on a surface with minimum stored energy (inductance) or minimum power is the solution of a convex quadratic problem in a stream function, with regularisation to limit the wire density.
- topic: MED.imaging.magnetic-resonance-imaging
- status: proven
- detail: Turner 1986 target-field method and later boundary-element formulations; convex in the stream function. Discrete wire winding of the stream function is not covered by the guarantee. Missing: a bound for the loss from discretising to wires with fixed count and a tolerance guarantee.
- type: convex formulation of a design problem
- used: standard in MRI gradient and shim coil design
- mark: own
- source: prior

### R: Large-tip-angle radiofrequency pulse design for parallel transmit MRI is non-convex and has no global guarantee, while the small-tip-angle version is a linear least-squares problem; the specific absorption rate (heating) constraint adds a quadratic constraint per point, giving a convex problem only in the small-tip regime.
- topic: MED.imaging.magnetic-resonance-imaging
- status: partial
- detail: Grissom and others 2006 (small-tip, linear); large-tip designs rely on optimal control (gradient ascent pulse engineering) with local optima. Missing: a method with a proved global or approximation guarantee for large tip angle under a heating bound.
- type: convex in a limit, non-convex in general
- used: used in research ultra-high-field MRI; clinical use limited
- mark: own
- source: prior

### R: Structured sampling for compressed sensing: when the image is sparse in a wavelet basis and measured with Fourier samples, uniform random sampling fails because of coherence, but sampling density that varies by frequency scale (multilevel sampling) recovers any image with sparsity in levels from a number of samples proportional to the sparsity per level times a logarithmic factor, with a proof.
- topic: MED.imaging.magnetic-resonance-imaging
- status: proven
- detail: Adcock, Hansen, Poon and Roman 2017 (from memory; not verified here). Matches the variable-density patterns used in accelerated MRI. Guarantees are for ideal measurements; Hardware errors are not covered (compare value V-114).
- type: recovery guarantee with a design rule
- used: the idea (variable-density sampling) is used in clinical compressed-sensing MRI; the guarantee is not quoted
- mark: own
- source: prior

### R: Convergent Born series: the Born series for wave scattering, which diverges for strong scatterers, can be made to converge for every medium by a modified iteration with an added preconditioner (a constant complex shift, with a fast-Fourier-transform step), with the number of iterations proved to scale with the size of the medium in wavelengths.
- topic: MED.imaging.ultrasound
- status: proven
- detail: Osnabrugge, Leedumrongwatthanakun, Vellekoop 2016 (from memory; not verified here); a forward solver that scales with the same cost as one Fourier transform per iteration. Missing: a rigorous inverse (imaging) algorithm built on it with convergence from a rough starting sound-speed map.
- type: algorithm with convergence proof (forward solver)
- used: used in optics and wave simulation research; not in ultrasound scanners
- mark: own
- source: prior

### R: Open: convergence analysis for waveform-inversion imaging. Full waveform inversion of breast ultrasound data minimises a non-convex misfit and settles in a wrong local minimum (cycle skipping) when the starting sound-speed map is wrong by more than about half a wavelength of the data; the practical cures (low frequencies, frequency or multi-scale strategies, plug-and-play priors) are not accompanied by convergence guarantees, and the paper on plug-and-play flow matching states a convergence analysis of its iteration is open.
- topic: MED.imaging.ultrasound
- status: open
- detail: From search summaries only (S5). Missing: a precise condition on starting model and frequency band guaranteeing convergence to the true sound-speed map for a ring array, or a convex reformulation (extended-source or optimal-transport misfit).
- type: open problem (global convergence of a non-convex imaging algorithm)
- used: not used outside the field
- mark: in source
- source: S5

### R: Non-uniqueness in diffuse optical tomography: with the diffusion approximation and steady-state (continuous-wave) light, absorption and scattering coefficients cannot both be recovered uniquely from boundary measurements; with time-resolved or frequency-domain data uniqueness for both is not proven in general, only under extra assumptions.
- topic: MED.imaging.endoscopy-and-optical-imaging
- status: partial
- detail: Arridge and Lionheart 1998 (non-uniqueness for steady state, from memory); uniqueness for the full problem and stability bounds for realistic noise are missing.
- type: non-uniqueness theorem and open uniqueness question
- used: guides measurement design (use of time or frequency data)
- mark: own
- source: prior

### R: Conformal coverage for imaging devices under scanner shift: conformal prediction gives a guaranteed finite-sample coverage of prediction sets only if calibration and test cases are exchangeable; under change of hospital or scanner the guarantee fails, weighted conformal prediction restores it under a known covariate shift (Tibshirani and others 2019), and recent work uses conformal scores to estimate the performance of a device on an unlabelled new site.
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- status: partial
- detail: Search summaries only (S6: 2207.05796, 2206.12008, 2610.09392). Missing: a guarantee for shifts of unknown type with a bound on the loss of coverage as a function of a measurable distance between the sites, and tested on real multi-site data.
- type: guarantee under assumption, and gap when the assumption fails
- used: used in research on medical imaging uncertainty
- mark: in source
- source: S6

### R: Stain separation in pathology as non-negative matrix factorisation: under the Beer-Lambert law the colour image is a non-negative mixture of stain absorbance vectors; if each stain has at least one pixel containing only that stain (separability), the stains and their concentrations are uniquely recoverable in polynomial time, and under this condition standard stain-normalisation methods are determined by the data.
- topic: MED.imaging.digital-pathology
- status: proven
- detail: Arora, Ge, Kannan, Moitra 2012 (separable non-negative factorisation, from memory); the stain-normalisation use is my own connection. Missing: a bound on how scanner colour response and stain batch changes the recovered stain vectors, and tolerance for the separability assumption when stains overlap.
- type: uniqueness and algorithm under a structural condition
- used: related methods (Macenko, Vahadane) are used; the guarantee is not
- mark: own
- source: prior

### R: Non-rigid structure from motion for deforming tissue seen by a single endoscope camera is under-determined; with an isometric (length-preserving) surface model a local solution exists, with an inextensible-surface assumption not matching real soft tissue; no global guarantee of correct 3D shape is known for tissue.
- topic: MED.imaging.endoscopy-and-optical-imaging
- status: open
- detail: From memory (Bartoli and colleagues 2015 for the isometric case); not verified here. Missing: a model of tissue deformation with a proved uniqueness or error bound for monocular reconstruction.
- type: open problem (ambiguity of an imaging model)
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Kernel-size hallucination bound with V-487: a bound on what the data leave undetermined is exactly the quantity that Theorem 3.6 of S1 makes computable.
- Hallucination ceiling with V-483: an advance bound on how much a diagnostic model can fail when the scanner changes can be built from the feasible-set diameter plus conformal shift bounds.
- Computable feasible-set diameter with V-488: gives a "do not know" rule that hands cases to a human when the diameter exceeds a clinical threshold.
- Fingerprinting design (Cramer-Rao) with V-478: repeatable tissue numbers across scanners needs the bias bound that is open here.
- Bias bound for quantitative MRI with V-490: a phantom standard needs a defined error model that the bias question would provide.
- Ultimate intrinsic signal-to-noise with V-479: gives the certified target for light low-field coil arrays.
- Low-field acceleration sampling (structured sampling theory) with V-491: accelerated low-field diffusion imaging needs recovery guarantees under interference noise.
- Convergent Born series with V-481 and V-489: a convergent fast forward solver for breast sound-speed imaging, with the open inversion convergence question.
- Waveform-inversion convergence with V-481: removes the cycle-skipping risk named by the same capability.
- Diffuse optical uniqueness with V-485: gives the data type needed for a stable map of blood and oxygen.
- Total-body PET model identifiability with V-482: model selection per organ is the stop named there.
- Stain unmixing uniqueness with V-484: gives colour-independent stain concentrations if separability holds.
- Structured sampling with V-114: recovery guarantees that survive hardware error are the open part.

## Impressions
The most transferable result type here is the "ceiling independent of method": a bound that depends only on the forward operator and the set of realistic images. It transfers to seismic imaging, microscopy, radar and any learned reconstruction. The second is the experiment-design pattern (compute the best-possible estimator variance for a dynamic system, optimise inputs, observe bang-bang structure), which is a template for any measurement sequence with a state-space model, and where a proof of structure is open. Limited-angle stability with a learned prior is a clean statement waiting for a computable constant. Everything on ultrasound inversion is thin in proofs; the Born-series result is a proven piece not used in the field.

## Not covered
Image segmentation guarantees, image registration theory, Doppler and elastography, photoacoustic tomography (a sizeable inverse-problem literature), magnetic particle imaging, radiology workflow and reader studies, and the pages not read in full noted above.
