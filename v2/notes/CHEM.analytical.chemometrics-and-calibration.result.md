# CHEM.analytical.chemometrics-and-calibration: Chemometrics and calibration (result pass)

## Before reading
Chemometrics is statistics and linear algebra applied to measurements, so its theory is of five kinds. (1) Exact identities of linear calibration: the net analyte signal, the detection limit, standard addition, the instability of inverse prediction intervals, isotope dilution. (2) Identifiability and uniqueness for mixtures: rotational ambiguity of curve resolution, and the new complexity results on nonnegative matrix factorisation that explain when resolution is possible in polynomial time. (3) Statistical limits of model selection and rank choice: the optimal threshold for singular values, the eigenvalue threshold below which a component cannot be detected, the limits of cross-validation, variable selection with collinear spectra. (4) Transfer: what can be said about moving a model between instruments or between sample types. (5) Open problems where the model assumptions (homoscedastic noise, linear response, fixed instrument) fail. Already held: Kruskal uniqueness and the second-order advantage (RP-756), consistency of partial least squares and the open transfer problem (RP-757), conformal prediction (RP-355), blind calibration of sensors and identifiability of competitive-binding arrays (sensor note), Hankel rank laws and the statistical resolution limit (NMR note), the Fisher-style design theorems (Kiefer-Wolfowitz, T-optimality). I do not repeat those. Unaided list before reading: net analyte signal; Currie detection limit; Fieller interval; standard addition; isotope dilution; Manne resolution theorem; separable NMF; Gavish-Donoho threshold; BBP threshold; cross-validation theory; Lasso and collinearity; calibration transfer; drift removal by projection; optical response limits; Gy sampling.

## Sources
- S1 | https://arxiv.org/pdf/1111.0952 (Arora, Ge, Kannan, Moitra, Computing a nonnegative matrix factorization, provably) | read in full: no (abstract and introduction, about 3 pages; the algorithms and proofs not read) | NP-hardness of nonnegative matrix factorisation, polynomial algorithm for fixed inner dimension, and under the separability condition; notes that chemometrics studied this as self-modelling curve resolution | new leaves: 2
- S2 | https://arxiv.org/pdf/1305.5870 (Gavish and Donoho, the optimal hard threshold for singular values is 4/sqrt(3)) | read in full: no (abstract, introduction, statement of the thresholds; proofs not read) | optimal singular value truncation | new leaves: 2
- S3 | https://arxiv.org/pdf/2104.00673 (Bates, Hastie, Tibshirani, cross-validation: what does it estimate and how well does it do it) | read in full: no (abstract, introduction and the worked example; the proofs and the nested scheme details not read) | what cross-validation estimates and why its intervals undercover | new leaves: 1
- S4 | https://arxiv.org/pdf/2102.03768 (Sun and coauthors, from machine learning to transfer learning in laser-induced breakdown spectroscopy, rock analysis for Mars) | read in full: no (abstract and introduction; the method and results not read) | physical matrix effect between pressed pellets and natural rocks; classification rate from 33.3 to 83.3 percent with transfer learning | new leaves: 1
- S5 | https://hal.science/hal-03237433 (Mishra and coauthors, are standard sample measurements still needed to transfer multivariate calibration models between near-infrared spectrometers, the answer is not always) | read in full: no (abstract only; the PDF is on a host that is not open) | review of calibration transfer, standard-free methods | new leaves: 1
- Search summary only: web search on calibration transfer reviews (Fearn 2001, Feudale and coauthors 2002, Bouveresse and Massart 1996; most standardisation methods require transfer samples measured on both instruments, none gives a recommended number of samples) | read in full: no (search summary) | | new leaves: 0
- Contradicted belief: I assumed the Gavish-Donoho threshold would carry over to spectra. The theorem assumes noise with independent, equal-variance entries; spectra have noise that varies with channel and is correlated, so the constants do not apply as stated (the paper, as far as I read, is silent on this). I also expected cross-validation to estimate the error of the model fitted to my data; S3 proves, for least squares, that it estimates the average error over other training sets.

## Result leaves
### R: Net analyte signal: for a linear mixture model in which a spectrum is x = K c + noise (K the matrix of pure spectra of all components), the part of the analyte's pure spectrum that is orthogonal to the pure spectra of all interferents is its net analyte signal; the best unbiased linear estimate of the analyte concentration has noise variance sigma^2 divided by the squared length of this vector, the selectivity (the cosine of the angle between the analyte spectrum and its net signal) lies between 0 and 1 and equals 1 exactly when the analyte spectrum is orthogonal to the interferents, and sensitivity falls to zero when the analyte spectrum lies in the span of the interferents.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Lorber 1986 (from memory, not read); exact for the model with all interferents known and noise white, the quantities defined by least-squares geometry. Missing: the same limit when interferents are not all known (only a subspace estimated from calibration data) and noise is not white, with a bound on the loss.
- type: exact limit of precision in linear calibration
- used: yes, to quote multivariate figures of merit
- mark: own
- source: prior

### R: Calibration intervals can be unbounded: in straight-line calibration (response y = a + b x) the confidence set for the unknown x that produced a new response y0, obtained by inverting the prediction band (Fieller's theorem), is a finite interval only if the slope is significantly different from zero; otherwise it can be the whole line or the complement of an interval, and the classical (regress response on concentration then invert) and inverse (regress concentration on response) estimators differ, the inverse having smaller mean square error inside the calibration range and bias toward the mean.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Fieller 1954; Krutchkoff controversy 1967 and the resolution by Brown and others (from memory). Missing: the multivariate generalisation with a stated coverage for models fitted by partial least squares with a latent-variable choice; the available intervals are asymptotic or sample-specific approximations.
- type: exact shape of an interval
- used: yes, standard in quantitative analysis
- mark: own
- source: prior

### R: Detection limit: for a signal that is the true value plus Gaussian noise of known standard deviation sigma0 at zero concentration, with false-positive rate alpha and false-negative rate beta, the critical level is z(1-alpha) sigma0 and the minimum detectable value is (z(1-alpha) + z(1-beta)) sigma0, which is 3.29 sigma0 for alpha = beta = 0.05 and 3 sigma0 for the common convention (Currie 1968); with estimated standard deviation the factors are Student quantiles and the detectable value is defined through a noncentral t distribution.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Exact under the stated model (from memory). Missing: a detection limit for a multivariate method (the net analyte signal gives one for linear models), and one that holds for the heavy-tailed, drifting noise of real instruments with a stated coverage.
- type: exact threshold
- used: yes, in all regulated analytical work
- mark: own
- source: prior

### R: Standard addition: adding known amounts of the analyte to aliquots of the sample and extrapolating the response line to zero response gives the original concentration exactly when the matrix changes only the slope of the response (multiplicative interference, the response remains linear in the analyte) and the blank is correct, and fails for additive background, nonlinear response, or when the added analyte is not in the same chemical form as the native one; the multivariate generalisation is exact for a linear model when the matrix only scales the analyte response.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Elementary, with the multivariate version by Saxberg and Kowalski 1979 (from memory). Missing: a version that identifies both a multiplicative and an additive matrix effect from the same additions with a stated number of additions and a proof of identifiability for nonlinear (saturating) responses.
- type: identifiability of calibration free of the matrix
- used: yes
- mark: own
- source: prior

### R: Isotope dilution is calibration-free with a best blend: adding a known amount of an isotopically enriched spike (isotope ratio R_y) to a sample of unknown amount (ratio R_x) and measuring the blend ratio R_b gives the unknown amount exactly as n_x = n_y (R_y - R_b)/(R_b - R_x) times a ratio of atomic abundances of the reference isotope, independent of recovery losses after mixing and equilibration, and the relative error magnification of an error in the measured blend ratio is smallest when R_b is the geometric mean of R_x and R_y (Riepe and Kaiser 1966).
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Exact algebra for two isotopes (from memory, not read). Missing: the design for multi-isotope systems with several unknowns and for mass-bias drifts of the instrument with a stated bound; the method needs the analyte to have two stable isotopes or a labelled form, which limits it.
- type: exact quantification scheme and optimal design
- used: yes, as a primary method in reference measurement
- mark: own
- source: prior

### R: Rotational ambiguity of curve resolution: a bilinear data matrix D = C S^T (concentration profiles times spectra, as from liquid chromatography with a diode array) does not determine the factors uniquely: the factors can be rotated by any invertible matrix T that keeps both C T^-1 and S T^T nonnegative (the feasible set), for two components the feasible set is an interval whose bounds are found from the points where one profile first touches zero (Lawton and Sylvestre 1971), and the profile of a component is determined uniquely if it has a region of the measurement axis where it is the only one present (selective region), or more generally under the zero-region conditions of Manne (1995), for example local rank conditions in a chromatographic window.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: From memory, not read (Lawton and Sylvestre; Manne; Borgen and Kowalski 1985 for three components). The theory gives bounds for the possible quantification error of an analyte when its profile is not unique; for three or more components the exact feasible region can be computed (Borgen plots) but its extent in noisy data is not bounded. Missing: bounds that hold with noise and for more than three components, and a proof under which constraints (unimodality, closure) the solution becomes unique.
- type: uniqueness conditions and exact feasible set
- used: yes, in multivariate curve resolution software
- mark: own
- source: prior

### R: Nonnegative matrix factorisation is hard in general but easy with pure variables: exact nonnegative factorisation of a matrix M (n by m) into A W with inner dimension r is NP-complete (Vavasis), solvable in time polynomial in n and m for every fixed r (Arora, Ge, Kannan, Moitra 2011), not solvable in time (nm)^o(r) unless 3-satisfiability has a sub-exponential algorithm, and solvable in time polynomial in n, m and r under the separability condition of Donoho and Stodden (every component has a "pure" row, a variable where only it is present), by a simple algorithm that tolerates noise under benign conditions.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: From S1 (abstract and introduction read). Separability is the pure-variable assumption of chemometric resolution (SIMPLISMA, successive projection algorithms; the page names chemometrics and "self modeling curve resolution" as the oldest application). Missing: robustness guarantees with baselines, scatter, overlapping bands in which no variable is pure, and unknown noise level; whether real spectra of mixtures satisfy separability to a quantifiable degree.
- type: complexity classification with a tractable class
- used: used in topic modelling; the link to spectroscopy is not exploited
- mark: in source
- source: S1

### R: Resolution of spectra without pure variables has no guarantee: when no variable is pure for any component (heavily overlapping bands), neither the separable algorithms nor the uniqueness theorems apply, and the set of nonnegative factorisations that fit within the noise level can be large; a method that returns the analyte profile with a proved bound on the error from the noise level, the overlap and the assumed shape constraints is not available.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: open
- detail: Stated by me from S1 and the rotational ambiguity leaf. Missing: a quantitative notion of how far from separable a data matrix is (for example the distance of the pure columns to the convex hull of the data) and a recovery bound in that distance; plus the same with a known band shape family (a parametric model) in place of pure variables.
- type: robustness gap
- used: not used
- mark: own
- source: S1

### R: Optimal singular-value truncation: for a low-rank matrix observed in noise with independent, identically distributed entries of variance sigma^2, in the limit of large size with fixed signal strength, hard thresholding of singular values at (4/sqrt(3)) sqrt(n) sigma for an n by n matrix (2.858 times the median observed singular value when sigma is unknown) minimises the asymptotic mean square error among all hard thresholds, beats truncation at the true rank, and has error at most 3 n r sigma^2 for a rank r matrix, compared with 5 n r sigma^2 for truncation at the true rank, 6 n r sigma^2 for tuned soft thresholding and 2 n r sigma^2 for the best conceivable shrinkage of the singular values.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Gavish and Donoho (S2, abstract and introduction read; arXiv 2013, journal 2014). The setting needs independent equal-variance noise; for spectra with channel-dependent or correlated noise and a few samples relative to channels (a non-square matrix, the constants differ) the rule needs whitening and is not proved there. Missing: the optimal threshold for known heteroscedastic, correlated noise, and a rank choice for chemical mixtures whose component number is the open question.
- type: optimal estimator in a limit model
- used: used in data science; not standard in chemometrics, which uses scree plots and cross-validation
- mark: in source
- source: S2

### R: Detection threshold for weak components: in a model where a data matrix of n samples and p channels is noise plus a few weak components, the eigenvalues of the sample covariance matrix show a component only if its strength exceeds a threshold of order sigma^2 times the square root of p/n (the Baik, Ben Arous and Peche phase transition 2005; Paul 2007), and below this threshold the leading sample eigenvector is asymptotically unrelated to the true component and no spectral method, indeed no method in the same asymptotics, can detect it; so a trace analyte contributing a weak component cannot be found by principal component analysis from too few mixtures.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: From memory, not read (the rank threshold in S2's setting is the same square-root law at its edge). Missing: the threshold when the noise is not white and the component is nonnegative (non-negativity may help), and sample-size rules for designed mixtures that guarantee detection of a component of stated strength.
- type: phase transition for detectability
- used: used in random matrix statistics, rarely in chemometrics
- mark: own
- source: S2

### R: What cross-validation estimates: for the linear model fit by ordinary least squares, K-fold cross-validation estimates the average prediction error of models fit on other training sets drawn from the same population, not the prediction error of the model fitted to the data at hand (its mean square error is larger as an estimate of the latter), the same holds for data splitting, the bootstrap and Mallows' C_p, and the usual confidence interval for prediction error can have coverage far below nominal because the fold errors are correlated, which an alternative scheme (nested cross-validation) corrects approximately in examples (a sparse logistic regression with 90 samples and 1000 features gave intervals with miscoverage two to three times the nominal rate).
- topic: CHEM.analytical.chemometrics-and-calibration
- status: partial
- detail: S3 (abstract and introduction read); proofs for least squares; the nested scheme is supported empirically, not proved to have correct coverage. Missing: a proved confidence interval for the error of the model at hand for partial least squares and for models chosen by cross-validation, as used to select the number of latent variables.
- type: limit of an estimator
- used: cross-validation is the standard way to choose the number of latent variables in chemometrics
- mark: in source
- source: S3

### R: Classical limits of cross-validation for model selection: leave-one-out cross-validation is not consistent for choosing among linear models (it keeps too many variables with positive probability even for large samples, Shao 1993), consistency needs the validation fraction to approach 1 as the sample grows, and no estimator of the variance of the K-fold cross-validation estimate is unbiased for all data distributions (Bengio and Grandvalet 2004).
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: From memory, not read. Missing: for chemometrics, a rule for the number of latent variables of partial least squares with a proved bound on the excess error that holds with the small samples (tens of samples, thousands of channels) typical of calibration.
- type: impossibility and inconsistency results
- used: not used outside statistics
- mark: own
- source: prior

### R: Wavelength selection and collinearity: the Lasso selects exactly the true set of relevant variables (with the right signs) with high probability only if the irrepresentable condition holds (the correlation of irrelevant with relevant variables, weighted by the inverse relevant covariance, is below 1 in every component; Zhao and Yu 2006, Zou 2006), and strongly collinear spectral channels (adjacent wavelengths) typically violate this, so Lasso selection of wavelengths is unreliable in the sense that it can pick a wrong subset however much data there is; best-subset selection is NP-hard in general.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: From memory, not read. Missing: a selection method with guarantees for spectra with smooth, highly correlated columns (for example on the basis of band structure or sparse expansions in a dictionary of peaks) and a proof of what is identifiable when two components share almost the same band.
- type: failure of a selection method under collinearity
- used: used as a warning in variable selection
- mark: own
- source: prior

### R: Standards needed for calibration transfer: if the difference between two instruments acts as a linear map on spectra (x2 = T x1 + b, as in direct standardisation), then to determine T on the whole p-dimensional space from transfer samples measured on both instruments one needs at least p samples in general position, and on an r-dimensional subspace that contains all future samples r samples suffice (rank r), with noise amplified by the condition number of the sample matrix; shifts in wavelength axis or band width are not linear maps, but to first order a shift delta changes a spectrum by delta times its derivative, so calibrating on spectra augmented with their derivatives gives a model insensitive to small shifts.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Linear algebra; the first-order augmentation is the idea behind tangent-space invariance (from memory). Missing: a bound on the error of the transferred prediction as a function of the subspace mismatch and the number and choice of standards; the reviewed standard-free methods (S5) have no such bound (the review concludes they "hold promise").
- type: exact count plus first-order perturbation
- used: yes, as the basis of piecewise and direct standardisation
- mark: in source
- source: S5

### R: Transfer from pellets to rocks, and standard-free transfer, have no guarantee: a classifier of rock types trained on laser-induced breakdown spectra of pressed pellets classified natural rocks correctly in 33.3 percent of cases, rising to 83.3 percent when trained together with suitable information from rocks (transfer learning), because of the physical matrix effect (surface roughness and density differ between pellets and natural rock); a review of calibration transfer says approaches that avoid measuring standards on both instruments "hold promise" but gives no performance guarantee.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: open
- detail: S4 (abstract and introduction read; the number of rock samples is small, per the abstract's rates) and S5 (abstract). Missing: a theorem or calibrated bound for the prediction error on target-domain samples in terms of a measurable divergence between the source and target spectral distributions and the data needed to estimate it, with the physical matrix effect as a known perturbation (the held general transfer bound of Ben-David and coauthors is not tight enough to be useful here).
- type: domain-shift guarantee gap
- used: transfer learning is used on Mars rover data
- mark: in source
- source: S4, S5

### R: Drift removal by projection: if sensor responses drift only within a known low-dimensional subspace D (estimated from reference measurements over time), projecting every measurement onto the orthogonal complement of D removes the drift exactly, and the price is that the part of the analyte response that lies in D is also removed, giving a bias equal to the length of the projection of the analyte signature onto D; so drift removal works exactly when the analyte signature is nearly orthogonal to the drift subspace, and fails when drift and analyte share directions (common for chemiresistive sensor arrays where humidity and ageing change the same channels).
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: Linear algebra; the idea underlies component correction methods in electronic noses (from memory). Missing: a design of the sensor array whose drift subspace is provably orthogonal to the analyte directions (the capability V-574), and drift models that are not subspace-valued (nonlinear drift).
- type: exact condition for removability
- used: yes, in electronic nose drift correction
- mark: own
- source: prior

### R: Optical limits of the Beer-Lambert calibration line: for monochromatic light the absorbance is exactly linear in concentration (without scattering, fluorescence and stray light); for light with a spread of wavelengths the measured absorbance is below the linear prediction (by Jensen's inequality the transmitted mean of an exponential is above the exponential of the mean), so calibration curves bend downward with bandwidth, and with stray light fraction s the measured absorbance cannot exceed log10((1 + s)/s), which is about 2 for s = 1 percent; for diffuse reflectance of scattering powders the two-flux Kubelka-Munk relation (K/S = (1 - R)^2 / (2 R) for an infinitely thick layer) is exact in its model but not for strongly absorbing or thin samples.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: proven
- detail: From memory, not read. Missing: calibration models for nonlinear regimes with a proved error bound in terms of bandwidth and stray light, and a scattering model more accurate than two-flux that is usable in calibration with a handful of parameters.
- type: exact limits inside optical models
- used: yes, to choose the working range of spectrometers
- mark: own
- source: prior

### R: Sampling error of particulate material: for a lot of material with particles of size d, the relative variance of the fundamental sampling error of a sample of mass M_s from a lot of mass M_L is (1/M_s - 1/M_L) times f g c l d^3, with shape factor f, size-distribution factor g, composition factor c and liberation factor l (Gy's formula), so the variance falls as 1/M_s and rises as d^3, which fixes the minimum sample mass for a given precision and the benefit of grinding before sampling.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: partial
- detail: Gy 1979 (from memory, not read); a model with stated assumptions, with the composition factor needing measurement of the material. Missing: a theory bounding the sampling error of a lot with spatial correlation and segregation (the grouping and segregation error), which usually dominates.
- type: variance law for sampling
- used: yes, in mining, food and environmental sampling
- mark: own
- source: prior

### R: No exact prediction interval for partial least squares: the prediction error of a partial least squares model is estimated by linearisation formulas and resampling, but the regression vector depends on the responses non-linearly through the latent-variable construction, so the available intervals are approximate; split-conformal prediction (held) gives distribution-free coverage averaged over the calibration set and the new sample, but not coverage conditional on the sample or under a change of instrument.
- topic: CHEM.analytical.chemometrics-and-calibration
- status: open
- detail: From memory of the literature (Faber and Kowalski and later work); not read. Missing: a finite-sample interval for a prediction at a specific sample with a proved coverage, or a proof that none can exist without further assumptions (the conditional-coverage impossibility results of the conformal literature say none can exist in full generality).
- type: coverage guarantee gap
- used: approximate intervals are used in routine analysis
- mark: own
- source: prior

## Link hints
- Net analyte signal with V-574: whether an array can identify gas components under changing humidity depends on the net signal of each component.
- Drift removal by projection with V-574: exact condition under which ageing and humidity drift can be removed without losing the analyte.
- Drift removal by projection with V-134: cancelling drift without per-device calibration in sensors that share a drift subspace.
- Standards needed for calibration transfer with V-570: models that transfer between instruments without recalibration; count of standards and first-order shift invariance.
- Transfer from pellets to rocks and standard-free transfer with V-570: the open guarantee.
- Nonnegative matrix factorisation is hard in general but easy with pure variables with V-569: resolving mixtures in spectra; separable algorithms for mass spectra of components.
- Resolution of spectra without pure variables has no guarantee with V-568: structure from spectra needs resolution of mixtures with overlap.
- What cross-validation estimates with V-488: a model that knows when it does not know needs intervals for the error of the fitted model.
- No exact prediction interval for partial least squares with V-320: tracking blood pressure from signals needs honest intervals under drift.
- Optimal singular-value truncation with V-114: recovery of low-rank structure with guarantees from noisy measurements; the spectrum case lacks the noise model.
- Isotope dilution is calibration-free with V-570: a path that needs no transfer, at the cost of a labelled spike.
- Rotational ambiguity of curve resolution with V-569: bounds on error when decomposing mixed spectra.
- Detection threshold for weak components with V-568: trace components in complex samples are below the spectral detection threshold unless many mixtures are measured.

## Impressions
Two kinds of transfer stand out. First, several exact statements from machine learning and random matrix theory (separable nonnegative factorisation, optimal singular value thresholds, the weak-component detection threshold, the limits of cross-validation) address chemometrics questions that chemometrics settles by convention (pure-variable methods, scree plots, leave-one-out), but their assumptions (white noise, independent samples) fail for spectra, so the missing step is a version for structured noise. Second, the transfer between instruments or sample types has an exact linear part (standards count) but nothing for the nonlinear, physical part. Items marked "from memory" were not verified.

## Not covered
Process analytical chemistry and soft sensors, classification methods (discriminant analysis, support vector machines) and their error rates, hyperspectral imaging, metabolomics statistics and false discovery control, nonlinear calibration by neural networks, quality-by-design design spaces.
