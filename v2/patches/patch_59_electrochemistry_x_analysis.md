# Patch 59 (two-note): electrochemistry values against the analysis results (inverse problems, stability, averaging, homogenisation)

Written 28 November 2026 by patch worker N (Opus), in the form of patch 5.

**Read in full:** `v2/notes/CHEM.physical.electrochemistry.value2.md` (11 value leaves, sources, impressions) and `v2/notes/MATH.analysis.result.md` (32 result leaves, link hints, impressions). Nothing else, apart from search summaries.

**Method:** two web searches and two free arXiv queries, summaries only, no page opened. Nothing is verified by one search. Worth statements are guesses. Statements marked "from memory" are mine.

**First impression:** the analysis note is mostly guarantees (uniqueness, stability, bounds), and the electrochemistry note's two strongest leaves, by its own author's reading, are measurement and waveform design. So this patch leans toward measurement objects, which the owner rates below new hardware. I say so here rather than dress the candidates up.

## Candidates, in my order

### N-7. The diffraction limit of voltammetry: a resolution threshold for species with close redox potentials, and a waveform that breaks it by reading a second coordinate

- **Where it came from:** V-1151 (one cheap electrode identifies several species from one sweep, with proof they can be told apart) read against RP-125 (super-resolution: point sources closer than about one over the highest measured frequency cannot be stably separated; sources further apart are recovered exactly by convex minimisation) and RP-124 (compressed sensing). In a voltammogram each species is a peak at its formal potential, convolved with a shape whose width is fixed by thermodynamics (for a reversible one-electron couple, about 90 millivolts at half height, from memory). The search found a 1995 paper (reposted to arXiv in January 2026) saying overlap is worse in voltammetry than in chromatography or spectroscopy "because peak width is a large fraction of the accessible potential range". That is exactly the setting of super-resolution: point sources (species), a blurring kernel of known shape (the Nernst peak), a sparse mixture.
- **Capability:** electrochemical sensors that measure several species with overlapping peaks from one cheap electrode, without separation and without per-sample-type calibration (today: chemometrics trained per sample type, the source says).
- **Model:** designed measurement: the waveform (potential as a function of time) is chosen freely; the response of each species follows known diffusion and electron-transfer equations with a few parameters (formal potential, rate constant, diffusion coefficient, electron count).
- **Failure:** inside the model. Because the Nernst peak is smooth, its Fourier transform decays exponentially, so (by the super-resolution theory, my inference) two species closer than a separation that grows with the logarithm of the signal-to-noise ratio cannot be resolved by any analysis of an equilibrium-like sweep. Current practice (semi-derivatives, curve fitting, filters) works case by case at 40 millivolts and above.
- **Target:** (a) a theorem: for a sweep whose response is a convolution with the Nernst kernel, the smallest stably resolvable potential separation as a function of noise and number of species, with an algorithm (convex or matrix-pencil) attaining it; (b) the escape: species with different electron-transfer rates or diffusion coefficients respond differently to the time scale of the waveform, so a waveform that sweeps both potential and time scale (pulses of several widths, or a designed multi-frequency drive) turns the problem into two-dimensional super-resolution in the plane of potential and rate; a design of such a waveform with a separation threshold in that plane and a recovery guarantee; (c) the optimal waveform under a measurement-time budget by Fisher information, with a proof of optimality within a stated class.
- **Search result:** I found curve-fitting, Kalman-filter and semi-derivative methods (1979 to 2017), rules of thumb for "resolved", and nothing on a theoretical minimum separation, Cramér-Rao bounds or optimal waveform design for mixtures.
- **Worth:** speculative. Multi-analyte sensing without separation is the stated value; a threshold also tells sensor makers which mixtures no waveform can handle.
- **Weak point:** real electrodes add adsorption, fouling and capacitive background, which are fitted rather than designed; the rate constants that the second coordinate relies on are often poorly reproducible from electrode to electrode. It is a measurement design, not a new device.
- **Kin:** V-1151, RP-125, RP-124, L-178 (NMR experiments generated with a Cramér-Rao-type comparison), N-3 (frequency plans).

### N-8. An impedance measurement that fixes one model: relaxation processes separated in the plane of time constant and activation energy, with a uniqueness threshold

- **Where it came from:** V-1150 (an impedance scheme so that two groups fitting the same data get the same circuit; the tutorial source says any spectrum can be fitted by a complicated circuit) read against RP-125 and the logarithmic-stability leaves of the Calderón problem. In impedance spectroscopy each physical process (charge transfer, diffusion, a surface film) contributes a relaxation with its own time constant; the "distribution of relaxation times" is an inversion with a smooth kernel, so close processes cannot be separated from one spectrum. But each process also has its own activation energy, so measuring at several temperatures moves the processes by different amounts.
- **Capability:** battery and fuel-cell diagnostics whose fitted parameters mean the same thing in every laboratory, so ageing can be tracked by physics rather than by an analyst's choice of circuit.
- **Model:** a linear electrochemical system that is a sum of relaxation processes, each with an Arrhenius time constant; measurement frequencies, temperatures and states of charge chosen by design.
- **Failure:** inside the model: from one spectrum, the inversion is unstable and models are non-unique.
- **Target:** a theorem that impedance measured at K temperatures over a stated frequency band determines all processes uniquely, and recovers them stably by a convex method, when they are separated by a stated distance in the plane of (log time constant, activation energy), with matching impossibility below; and the fewest temperatures and frequencies needed.
- **Search result:** partly done in practice. Multi-temperature analysis of relaxation times is published (2024 "dimensional extension" of the method; a 2024 Gaussian-process method analysing many spectra jointly with uncertainty, Maradesa, Py and Ciucci). I found no uniqueness theorem or separation threshold.
- **Worth and weak point:** modest: practitioners already add temperature, so the theorem would mostly certify existing practice; processes with similar activation energies stay merged, and real cells change while being heated.
- **Kin:** V-1150, RP-125, RP-121 (Lipschitz stability for a few pieces), L-171.

### N-9. What a waveform can and cannot do in electrosynthesis: the band of switching rates in which alternating polarity changes product ratios, and the reachable ratios inside it

- **Where it came from:** V-1149 (a rule that picks pulse shape, switching rate and electrode for a chosen product ratio; selectivity is found by trial; a theory exists only for fully reversible reactions, as a preprint) read against RP-137 (averaging and singular perturbation with explicit bounds).
- **Capability:** electrosynthesis in which the product is chosen by programming the current, replacing reagent choice; the source calls this one experiment family that could replace many.
- **Model:** designed waveform; diffusion near the electrode, electron transfer of finite speed and one or two follow-up chemical steps (an "EC" mechanism), with measured rate constants.
- **Failure:** inside the model: no theory says which waveform gives which ratio when steps are partly reversible.
- **Target:** (a) by averaging: above a switching frequency set by the fastest chemical step and the diffusion-layer time, the product ratio converges to that of a steady current with explicit error, so no waveform faster than that helps; below a frequency set by the slowest step, each half-cycle acts alone; (b) inside the band between, the exact set of product ratios reachable by any periodic waveform of bounded current, and a waveform reaching each one; (c) a statement of which mechanisms admit any selectivity change at all.
- **Search result:** no new search beyond the source's summary (a preprint theory for reversible redox reversal; mechanism studies thin); an arXiv query found nothing on this.
- **Worth and weak point:** modest; the result is a reachable set for a fitted mechanism, and the same shape of target is already held for surface reactions (L-219) and ratchets (L-193). I rate it below N-7.
- **Kin:** V-1149, RP-137, L-193, L-195, L-219.

## Considered and not written up

- **The Calderón problem for batteries (many-terminal current collectors that map internal state):** a safety guarantee for a working technology; the logarithmic stability leaf says resolution would be poor except for few-piece models.
- **Attainable pairs of ionic and electronic conductivity in three-phase battery electrodes (Hashin-Shtrikman-type bounds and laminate microstructures that reach them):** the three-phase bounds are open (the note says the full set is unknown for elasticity, partial for conductivity), but thick-electrode design by aligned channels is already empirical practice, and calendering is a manufacturing limit.
- **Flow-battery membrane selectivity from cross-property bounds:** selectivity is molecular sieving, local physics, not microstructure.
- **Electrode shape for uniform current (an overdetermined, free-boundary problem):** known mathematics, used in electrochemical machining; the scale-up leaf blames bubbles and heat.
- **Selective ion extraction by a voltage programme (proofreading):** held as L-213.

## What I noticed

- The pairing gave measurement designs, not new devices. The analysis note has almost nothing constructive with explicit constants, which its own author names as the main gap.
- The one phrase that made a candidate was in a 1995 paper found by search, not in either note: peak width is a large fraction of the potential range. It turns voltammetry into a super-resolution problem with a fixed, known kernel, which is cleaner than most imaging settings.

## Sources for the searches

- https://arxiv.org/abs/2601.18808 (Huang, Henderson, Bond and Oldham, resolution of overlapped voltammetric peaks, reposted 2026), https://link.springer.com/article/10.1007/s10008-016-3461-7 (semi-derivative peak resolution, 2017), Boudreau and Perone 1979 (programmed potential-step voltammetry); search summary only
- https://pubs.rsc.org/en/content/articlehtml/2025/eb/d5eb00092k , https://epub.uni-bayreuth.de/8223/1/1-s2.0-S0378775324011881-main.pdf , https://publications.rwth-aachen.de/record/995228/files/995228.pdf (multi-temperature relaxation-time analysis); search summary only
- arXiv queries on relaxation-time resolution and on alternating-polarity electrolysis (no relevant hits)
