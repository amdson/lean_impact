# ENG.electronics.analog-and-mixed-signal-design: Analog and mixed-signal design (result pass)

## Before reading
The theory around analog and mixed-signal circuits falls into groups. (1) Conversion between analog and digital: how fast the reconstruction error can fall when a signal is coded with very coarse quantisation and a high sampling rate (sigma-delta modulation), with upper and lower bounds. (2) Feedback loops with nonlinearity, above all phase-locked loops: when a loop locks without slipping, how large a frequency step it tolerates, and when it is stable. (3) Limits set by noise and matching: thermal-noise energy bounds on precision, what noise does to the computing power of an analog machine, mismatch shaping in converters. (4) Network synthesis: which impedance functions are realisable by which elements and with how many. (5) Models of analog computation itself: what continuous-time analog computers can compute in what time. Held already and not repeated: analog circuit sizing as a geometric program; the sigma-delta noise-shaping integral (Bode-type); oscillator phase noise; Fano-Bode matching bounds; realisability of positive-real impedances; switched-capacitor converter output resistance; metastability; Elmore delay; analog error-correcting codes. From memory before reading: exponential accuracy of one-bit sigma-delta; Gardner's lock-in problem; stability limit of charge-pump loops; the equivalence of the general purpose analog computer to polynomial time; noisy analog computation limited to regular languages; the thermal-noise energy per conversion; data-weighted averaging.

## Sources
- S1 | https://arxiv.org/pdf/1001.5079 (Deift, Gunturk, Krahmer, "An Optimal Family of Exponentially Accurate One-Bit Sigma-Delta Quantization Schemes", 2010) | read in full: no (abstract, introduction, start of section 2; the optimisation sections 3 to 6 and the Chebyshev-polynomial derivations not read) | best known exponential error decay for one-bit oversampled conversion | new leaves: 2
- S2 | https://arxiv.org/pdf/1004.3517 (Krahmer and Ward, "Lower bounds for the error decay incurred by coarse quantization schemes", 2010) | read in full: no (abstract, introduction in full, start of section 2; the large-deviation proof not read) | first lower bound specific to coarse quantisation | new leaves: 1
- S3 | https://arxiv.org/pdf/1609.08059 (Bournez, Graca, Pouly, "Polynomial Time Corresponds to Solutions of Polynomial Ordinary Differential Equations of Polynomial Length", J. ACM) | read in full: no (abstract, table of contents, start of section 1, section 2.3 to 2.5 on analog models, algorithms and related work; the proofs not read) | polynomial time characterised by ordinary differential equations; analog computer equals Turing machine | new leaves: 2
- S4 | https://arxiv.org/pdf/1705.05013 (Kuznetsov, Leonov, Yuldashev, Yuldashev, "Solution of the Gardner problem on the lock-in range of phase-locked loop", 2017) | read in full: no (abstract, introduction through Definition 1, the first part of the conclusion; the nonlinear analysis and figures not read) | rigorous lock-in and pull-in range of phase-locked loops | new leaves: 2
- S5 | arXiv abstracts only (fetched through the arXiv programming interface): 2607.12234 ("Bounded Analog Complexity", 2026); 2609.06047 ("Representation of arbitrary rational functions and polynomials by non-Foster resistor-capacitor-inductor networks", 2026); 1407.8246 ("Exponential decay of reconstruction error from binary measurements of sparse signals"); 2112.01604 ("The Gardner problem and cycle slipping bifurcation for type 2 phase-locked loops") | read in full: no (abstract only for each; marked "read in full: no (abstract)") | four further results | new leaves: 4
- (own recollection, no page read: leaves marked prior)

## Result leaves
### R: One-bit sigma-delta conversion with exponential accuracy: for a bounded bandlimited signal sampled at oversampling ratio lambda (sampling rate over Nyquist rate), there are one-bit sigma-delta schemes (greedy quantisation rule with minimally supported recursion filters) whose reconstruction error in the maximum norm is O(2 to the power minus r lambda), with r about 0.076 (Gunturk), 0.088 (a later modification), and about 0.102 (Deift, Gunturk, Krahmer 2010), the last being optimal within the class of minimally supported filters; the optimal filters have supports given by scaled zeros of Chebyshev polynomials of the second kind.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: S1. They solve a relaxed version of the optimisation problem exactly and derive asymptotically optimal solutions of the real, discrete problem; extension to multi-level alphabets is in section 6. Missing: any scheme outside this class, and non-integer filter parameters (stated as unknown in a remark).
- type: explicit quantiser family with optimal rate in a class
- used: not used in commercial converters (they use low-order loops with simple stability margins); a design target for high-resolution conversion
- mark: in source
- source: S1

### R: Lower bound for coarse quantisation: for any K-bit quantisation scheme with an evenly spaced alphabet on [-1, 1] spending m bits per unit time on bandlimited signals of amplitude at most mu below 1, the error cannot decay faster than 2 to the power minus alpha m, with alpha equal to 1 minus (1 over K) times (1 minus the binary entropy of (1 plus mu) over 2); so the best possible decay constant tends to zero as the signal amplitude tends to the full range, and it holds for every encoding algorithm, with no white-noise assumption.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Krahmer and Ward 2010 (large deviation theory). The decay constant 0.102 in S1 is only achieved for amplitude at most 0.05, so it does not contradict this. Before this paper only the general information-theoretic bound (error cannot beat 2 to the minus m, the rate of plain binary coding) and white-noise-based heuristics existed. Missing: matching upper and lower bounds at any amplitude; the gap between 0.102 and the information bound of 1 is still large.
- type: lower bound on error decay
- used: not used outside the field
- mark: in source
- source: S2

### R: The exact optimal error decay rate of one-bit oversampled conversion of bandlimited signals is open: the general upper limit on r is below 1 by information arguments, the best known achievable value is about 0.102 (small input amplitude), and it is not known whether the information bound is tight for one-bit quantisation or what the optimum is at larger amplitudes.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: open
- detail: S1 introduction ("the fundamental question of how to carry out optimal quantization remains open", "it is not known if this upper bound is tight") and S2. What would settle it: a one-bit scheme whose rate exceeds the Krahmer-Ward bound at some amplitude (disproving tightness of that bound) or matching upper bound for every amplitude.
- type: gap between achievable and best-known impossible rate
- used: not applicable
- mark: in source
- source: S1

### R: One-bit compressed sensing with adaptive thresholds: an s-sparse signal in n dimensions can be reconstructed from m one-bit measurements with error decaying as e to the power minus Omega(lambda), where lambda is m over (s log(n over s)), by choosing the quantisation thresholds adaptively, by polynomial-time algorithms based on convex programming or hard thresholding; with fixed thresholds the error cannot decay faster than order 1 over lambda.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Baraniuk, Foucart, Needell, Plan, Wootters (abstract only read here). Improves on adaptive thresholding of the sigma-delta type for this setting. Missing: robustness of the exponential rate to threshold error and noise in real hardware (the abstract does not say), and the extension to structured or non-Gaussian measurements.
- type: recovery guarantee with adaptive quantisation
- used: not used outside the field
- mark: in source
- source: S5

### R: Stable higher-order one-bit sigma-delta schemes exist in a mathematical sense: for every order r, there are one-bit schemes whose state stays bounded for inputs of bounded amplitude and whose error decays like lambda to the minus r (Daubechies and DeVore 2003), but the loops used in practice (higher-order loops built from a chosen noise transfer function with a rule-of-thumb out-of-band gain limit) have no general proof of stability for orders above two, and limit cycles and instability at large input are found by simulation only.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: partial
- detail: First part recalled from the mention in S1 and my memory of Daubechies-DeVore (not re-read); the practical-stability statement is own recollection and I did not find a page confirming it is still open. Missing: a stability criterion that applies to engineered noise transfer functions (a checkable condition on the filter that guarantees a bounded state for inputs up to a stated amplitude).
- type: stability guarantee for a nonlinear feedback converter
- used: practical designs rely on simulation and margins
- mark: own
- source: prior

### R: Gardner's problem on the lock-in range of a phase-locked loop (posed in the 1979 edition of Phaselock Techniques: there is no natural way to define a unique lock-in frequency) has a rigorous solution: define the pull-in range as the largest symmetric frequency interval for which the loop acquires lock from any initial state, and the lock-in range as the part of it where, after any abrupt frequency change within the interval, the loop acquires lock without cycle slipping; for second-order loops with a lead-lag or an active proportional-integral filter the lock-in frequency is computed from the phase portrait on the cylinder (separatrices of the saddle) and can be read from design curves.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Kuznetsov, Leonov, Yuldashev, Yuldashev 2017. A related paper (abstract only) obtains the exact solution for a second-order type 2 loop with a piecewise-linear phase detector from a cycle-slipping bifurcation analysis, improving the engineering estimates. Missing: higher-order loops (third-order loops from an extra filter pole), charge-pump loops with sampled detectors, and loops with noise; the page does not treat those.
- type: rigorous definition and exact computation
- used: used to estimate the lock-in range of two-phase loops and Costas loops
- mark: in source
- source: S4

### R: Gardner problem and cycle slipping bifurcation for a second-order type 2 phase-locked loop with a piecewise-linear phase detector characteristic: the lock-in range is obtained exactly from the cycle-slipping bifurcation, and differs from the well-known engineering estimates.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Abstract only (2021 paper); I did not read the result's form. Missing: the exact value in closed form for a sinusoidal detector, and for higher-order loops.
- type: exact lock-in range
- used: not used outside the field
- mark: in source
- source: S5

### R: Stability limit of charge-pump phase-locked loops: a charge-pump loop with a sampled phase-frequency detector is stable only if the loop bandwidth is below a fraction of the reference frequency (Gardner 1980, of order one third of the reference frequency for the simplest model, from the z-domain analysis of the sampled loop), and the exact stability region of the third-order loop as a function of the filter zero and pole ratios is known (Hanumolu et al. 2004).
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Own recollection, no page read; I am not sure of the exact fraction and number. Missing: a global stability (not local) statement for the sampled nonlinear loop under large initial phase error, with cycle slips counted.
- type: stability boundary of a sampled loop
- used: used in every integrated frequency synthesiser design
- mark: own
- source: prior

### R: General purpose analog computer equals polynomial time: the functions that a Shannon-style continuous-time analog computer (a system of polynomial differential equations) computes in polynomial "length" of its solution curve are exactly the functions computable in polynomial time over the reals in the sense of computable analysis, and a language is in polynomial time if and only if it is decided by a polynomial differential equation whose solution has polynomial length; the same holds for computability.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Bournez, Graca, Pouly (J. ACM). Time measured by the ODE's time variable is meaningless because a differential equation can be sped up by an exponential or contracted to a bounded interval (the paper shows the examples), so length is the robust cost. The characterisation uses rational coefficients in a refined version. Missing: complexity for differential equations with analytic non-polynomial right-hand sides over unbounded domains (the authors say it is unknown), and a time notion that accounts for real analog hardware limits (see bounded analog complexity below).
- type: equivalence of analog and digital complexity
- used: not used outside the field
- mark: in source
- source: S3

### R: Solving a polynomial differential equation over an unbounded time domain, counting the length of the solution curve as the cost, is complete for polynomial time; so general ODEs cannot be solved faster than by following the solution curve, as numerical methods do.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: S3 section 2.2 (stated informally on the page I read). Missing: polynomial-length solvers or hardness for classes of dynamical systems that arise in analog circuits (for example gradient flows of convex functions used by analog optimisation solvers), where the paper suggests interior-point methods might be covered by the same length-of-curve view.
- type: completeness result for continuous-time computation
- used: not used outside the field
- mark: in source
- source: S3

### R: Bounded analog complexity: a compilation framework transforms any unbounded polynomial differential-equation system into one whose state variables all stay in compact intervals, with wall-clock time of the bounded system polynomial in the arc length and time of the original; concrete bounded systems compute the constant 1 with time-to-precision of order r log r (using the Lambert W function) or with arbitrarily high complexity (an iterated-logarithm tower); bounded analog computers are closed under exponentiation with the time of the harder input; and the pipeline from analog computer to chemical reaction network preserves time complexity class.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: 2026 paper, abstract only read. Missing: a bounded theory that includes noise (the abstract does not mention it) and the hardware-level costs of voltage ranges and supply.
- type: complexity theory for physically bounded analog computers
- used: not used outside the field
- mark: in source
- source: S5

### R: Noise limits what an analog machine can compute: a discrete-time analog computation (a state in a real vector space updated by a fixed noisy map) with analog noise of bounded or Gaussian type can recognise only regular languages, in contrast with the noise-free case where such machines compute beyond the Turing limit and with digital machines which use restoring logic against noise.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Own recollection of Maass and Orponen (1998) and Maass and Sontag (1999); not read here. Missing: the corresponding statement for continuous-time analog circuits with restoring elements (a flip-flop is an analog circuit that restores), and a quantitative statement of how many bits of precision per node are retained for a given noise level in a feed-forward analog network.
- type: impossibility result for noisy analog computation
- used: not used outside the field
- mark: own
- source: prior

### R: Thermal-noise energy bound on analog precision: sampling a signal on a capacitor C adds noise power kT over C regardless of the resistance, so for a full-scale sinusoid of amplitude V over 2 the signal-to-noise ratio is C V squared over 8 kT, and charging C to V from a supply of V costs at least C V squared, which is at least 8 kT times the signal-to-noise ratio; thus the energy per analog sample grows as 4 to the power of the number of bits (about 12 kT times 4 to the number of bits) while a digital operation grows polynomially with bits.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: Own derivation from the equipartition theorem; the line of argument is due to Vittoz and others. Missing: whether circuit techniques (charge recycling, noise shaping, averaging many cheap samples) can beat this bound by more than a constant in a stated architecture class; the bound assumes one charging event of a capacitor to the full swing.
- type: fundamental energy lower bound
- used: used to size analog front ends and to compare analog and digital computation
- mark: own
- source: prior

### R: Representation of any rational function by networks with possibly negative elements: while the Bott-Duffin theorem says any positive-real rational function can be realised by finitely many positive resistors, capacitors and inductors, dropping positivity lets any rational function or polynomial of any order be represented by a network of (possibly negative) inductors, capacitors and resistors; with distinct roots it is a sum of sub-circuits of at most four components, with repeated roots it needs iterated Wheatstone bridges of a special form.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: proven
- detail: 2026 paper, abstract only read. Missing: how to realise negative elements with active circuits (negative impedance converters) with stability and noise guarantees.
- type: constructive realisation theorem
- used: not used outside the field
- mark: in source
- source: S5

### R: Minimal element count of passive realisations: the Bott-Duffin construction realises any positive-real function of degree n without transformers but with a number of elements that grows exponentially with the degree, and the least number of resistors, inductors and capacitors needed for an arbitrary positive-real function of degree n (with no transformers) is not known; for biquadratic functions classes needing at most five elements exist.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: open
- detail: Own recollection (Bott and Duffin 1949; Jiang and Smith on five-element realisability, with applications to mechanical networks using inerters); not read. Missing: a polynomial (or proved lower-exponential) bound on the minimal number of elements, or a proof that exponential growth is needed.
- type: minimal complexity of a synthesis problem
- used: used in vibration absorbers (mechanical networks) and filter design
- mark: own
- source: prior

### R: Mismatch shaping in digital-to-analog converters: in a converter built from unit elements that differ by small random errors, selecting units by data-weighted averaging (cyclically continuing from where the last selection ended) turns the mismatch error into first-order high-pass shaped noise (Baird and Fiez 1995); higher-order shaping needs more complicated selectors (vector-quantiser based, Galton 1997; tree-structured), at a cost in complexity and sometimes in signal-dependent tones.
- topic: ENG.electronics.analog-and-mixed-signal-design
- status: partial
- detail: Own recollection, no page read. Missing: a selector for unit-element converters with arbitrary shaping order, proved free of signal-dependent tones, with logic cost near that of data-weighted averaging.
- type: noise-shaping construction for element mismatch
- used: used in audio and communications converters
- mark: own
- source: prior

## Link hints
- Thermal-noise energy bound with V-220: analog in-memory chips at a tenth of the energy; the bound says the saving shrinks as precision grows.
- Thermal-noise energy bound with V-135: analog in-memory computing with an accuracy guarantee under noise.
- Noisy analog computation limited to regular languages with V-563: analog co-processors with certified accuracy; the limit says what noise forbids without restoring stages.
- Polynomial-time equivalence of the general purpose analog computer with V-563: certified convergence time for analog solvers.
- Bounded analog complexity with V-563: analog solver whose state stays inside the supply range, with time-to-precision.
- Noisy analog computation with V-173: optical neural-network meshes whose error stays bounded as the mesh grows.
- Gardner problem solution with V-564: single-chip radio sensors without a crystal, whose loop must acquire lock after each drift.
- Gardner problem and cycle slips with V-562: circuits that generate their own clock by local coupling, which need a lock-in range guarantee.
- One-bit compressed sensing with adaptive thresholds with V-114: sparse recovery with guarantees that survive quantisation.
- Sigma-delta lower and upper bounds with V-130: analog converters generated from a specification with a proof across process variation.
- Mismatch shaping with V-131: analog layout that meets noise and distortion by construction (the mismatch is moved in frequency instead of reduced).
- Sigma-delta stability with V-007: converters designed without stacked margins would need a checkable stability criterion.

## Impressions
The two groups of result with the clearest transfer value are the energy and noise limits (thermal-noise energy per sample, noisy analog computation recognising only regular languages), because they say what analog computing can and cannot buy, and the exact analyses of nonlinear loops (Gardner problem), because they replace rules of thumb by definitions with proofs. The sigma-delta theory is mathematically deep but disconnected from practice: its exponential schemes work at small amplitude only and the gap between them and the lower bound is wide. The analog computation theory (length of the solution curve as the cost) gives a precise statement of what an analog solver can promise, but it does not yet include noise or bounded voltage with a quantitative noise model. A page contradicted one belief: I expected the lock-in range to be informal everywhere, and S4 gives a precise definition and exact computation for second-order loops.

## Not covered
Time-interleaved converter errors and calibration theory; comparator metastability beyond the held leaf; sampling and reconstruction with jitter; non-uniform sampling and sub-Nyquist analog front ends (Landau density, multi-coset sampling); analog layout theory (common-centroid conditions, switching sequences for current-steering converters); circuit simulation convergence (existence and uniqueness of DC solutions); statistical yield analysis; low-noise amplifier and filter limits beyond Fano-Bode; the periodic noise analysis of switched circuits.
