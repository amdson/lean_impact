# ENG.comms: Communications, signals and acoustics (result pass)

## Before reading
Theory in communications is the richest source of "designed system with a proved guarantee" in engineering. The kinds of result: (1) capacity and trade-off theorems for a channel model, with constructions that reach them (multiple antennas, interference alignment, lattice codes, probabilistic shaping); (2) scaling laws for networks (how throughput per user falls or holds as the number of users grows); (3) fixed-point and stability results for distributed control of power and scheduling; (4) impossibility principles for waveforms (no signal is sharp in both time and frequency, the radar ambiguity volume is fixed); (5) sequence and array constructions (Welch bound, difference coarrays); (6) estimation bounds (Cramer-Rao, Ziv-Zakai) that say what a sensor can achieve; (7) physical limits for antennas and sound-field control from wave equations; (8) fast and optimal algorithms for filters and transforms. Open problems cluster where an idealised model meets a real system: optical fibre capacity with Kerr nonlinearity, scalable cooperating base stations, joint radar and communication, short-block codes at terabit rates. I skipped leaves already held in MATH notes: polar and Reed-Muller codes, spatially coupled codes, finite blocklength, network coding, the interference channel to within one bit, Golay and Barker and Costas sequences, compressed sensing, phase retrieval, super-resolution, Beurling-Landau density, Kalman filtering, Bode-Fano limits.

## Sources
- S1 | https://arxiv.org/abs/2007.07328 (Abbas, Tonnellier, Ercan, Gross, first hardware architecture for GRAND; abstract only) plus search summaries on GRAND capacity and the 40 nm chip | read in full: no | abstract read; full text not read | new leaves: 1
- S2 | https://arxiv.org/html/2209.12721 (Hua, Han, Xu, MIMO sensing and communication: Cramer-Rao bound versus rate) plus search summaries on Xiong et al. and Ren et al. | read in full: no | read abstract, introduction and table of contents; proofs not read | new leaves: 1
- S3 | search summaries on the nonlinear Fourier transform for optical fibre (Turitsyn, Prilepsky et al. review) | read in full: no | summaries only | new leaves: 1
- S4 | https://ar5iv.labs.arxiv.org/html/1812.07058 (Gustafsson and Capek, maximum gain, effective area and directivity) plus search summaries on other Gustafsson papers | read in full: no | read abstract and introduction; derivations not read | new leaves: 1
- S5 | search summaries on scalable cell-free massive MIMO (Bjornson and Sanguinetti; Ngo et al.) | read in full: no | summaries only | new leaves: 1
- S6 | search summaries on minimum-satellite continuous coverage | read in full: no | summaries only; no rigorous bound found | new leaves: 1
- S7 | search summaries on degrees of freedom of sound field control (Poletti, Zhang, Menzies) | read in full: no | summaries only; no exact formulas seen | new leaves: 1
- S8 | search summaries on sparse rulers and coprime arrays | read in full: no | summaries only | new leaves: 1

## Result leaves
### R: Diversity-multiplexing trade-off (Zheng and Tse 2003): for a fading channel with M transmit and N receive antennas, the best error-probability exponent at spatial multiplexing gain r is a piecewise-linear curve through the points (k, (M-k)(N-k)); explicit space-time codes from cyclic division algebras (the "perfect" codes of Elia, Kumar and coauthors) reach the whole curve.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: holds for block fading with perfect receiver knowledge of the channel; codes with low decoding complexity that reach the curve for many antennas are known only partially.
- type: optimal trade-off with matching construction
- used: space-time coding in standards, partly
- mark: own
- source: prior

### R: Orthogonal space-time block codes (Alamouti 1998; Tarokh, Jafarkhani, Calderbank 1999): complex orthogonal designs with full rate and no loss of decoding simplicity exist only for two transmit antennas; for more, rate falls (at most about 3/4 for three or four antennas), by Hurwitz-Radon-type results.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: non-orthogonal codes give higher rate at higher decoding cost; the best rate-complexity trade-off for many antennas is open.
- type: impossibility with a small optimal construction
- used: Alamouti code in Wi-Fi and cellular standards
- mark: own
- source: prior

### R: Interference alignment (Cadambe and Jafar 2008): in a fully connected wireless network of K transmitter-receiver pairs with time-varying channels, each pair can get half of the interference-free rate at high signal power, giving total K/2 degrees of freedom instead of one.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: needs exact channel knowledge at all transmitters and very long symbol extensions; robust and practical alignment with imperfect knowledge is open.
- type: surprising achievability by clever construction
- used: not used in deployed systems
- mark: own
- source: prior

### R: Massive MIMO asymptotics (Marzetta 2010): with unlimited base-station antennas and time-division duplexing, noise and fast fading vanish, simple linear processing is optimal, and the only limit is pilot contamination (reuse of training signals by other cells). Scalable cell-free versions with dynamic cooperation clusters (Bjornson and Sanguinetti 2019) keep per-station cost bounded as users grow, but guarantees are from simulation and bounds on rates, not a complete theorem for imperfect channel knowledge or frequency-division duplexing.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: partial
- detail: favourable-propagation results are theorems under random channel models; for real, correlated channels they are bounds; scalability with proved rate within a factor of the unscalable optimum is open.
- type: asymptotic law plus open scalable design
- used: massive MIMO in 5G; cell-free is research
- mark: in source
- source: S5

### R: Capacity scaling of wireless networks: for n randomly placed nodes each wanting to talk to a random partner, per-node throughput is of order 1/sqrt(n log n) with multi-hop routing (Gupta and Kumar 2000), of order 1/sqrt(n) with a better argument (Franceschetti et al.), and nearly linear in n is achievable with hierarchical cooperation (Ozgur, Leveque, Tse 2007).
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: bounds depend on the path-loss model; cooperation scheme needs idealised synchronisation and is not used in real systems.
- type: scaling law with construction
- used: informs ad hoc and mesh design qualitatively
- mark: own
- source: prior

### R: Distributed power control (Foschini and Miljanic 1993; Yates 1995): if a set of target signal-to-interference levels is feasible (spectral radius of a gain matrix below one), the simple update where each link scales its power by target over measured level converges to the smallest powers meeting all targets, and the same holds for any "standard interference function" (positive, monotone, scalable).
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: covers feasibility with fixed targets; maximising total rate is a different, hard problem (next leaf).
- type: local rule that guarantees a global property
- used: power control in cellular standards
- mark: own
- source: prior

### R: Weighted sum-rate maximisation over transmit powers in an interference network is NP-hard (Luo and Zhang 2008), but a polynomial-time method with a guaranteed fraction of the optimum is not known for the general case; it is solved globally for small links by monotonic optimisation (exponential time) and locally by weighted-minimum-mean-square-error iterations (Shi, Razaviyayn, Luo, He 2011) without a ratio guarantee.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: open
- detail: approximation ratios exist for special structures (two users, high signal-to-noise); a general constant-factor guarantee, or hardness of approximation, is not settled.
- type: approximation with guarantee wanted
- used: heuristics in network optimisation
- mark: own
- source: prior

### R: Max-weight scheduling (Tassiulas and Ephremides 1992) stabilises every arrival rate inside the capacity region of a queueing network with interference constraints; distributed carrier-sense (CSMA) schedules with adaptive back-off are throughput-optimal in a proved sense (Jiang and Walrand 2010), at the cost of long delays.
- topic: IND-11
- status: proven
- detail: throughput-optimal and low-delay together, with distributed implementation and a proof, is open for general interference graphs.
- type: stability theorem for a designed protocol
- used: ideas in cellular schedulers and some Wi-Fi tuning
- mark: own
- source: prior

### R: Lattice codes with lattice decoding achieve the capacity of the Gaussian channel (Erez and Zamir 2004), via nested lattices, a dither, and minimum mean-square-error scaling; good lattices exist, but explicit lattices with a fast decoder achieving this at moderate length are not known.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: existence uses random constructions; practical families (Construction A from good binary codes, low-density lattice codes) approach but are not proved to reach capacity.
- type: existence with open explicit version
- used: basis of compute-and-forward and some dirty-paper schemes
- mark: own
- source: prior

### R: Compute-and-forward (Nazer and Gastpar 2011): a relay can decode an integer combination of lattice-coded messages from the received sum of signals, at a rate set by how well channel gains match integers; this extends to networks as a linear network code over the air.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: partial
- detail: achievable rates proven; whether it beats other relaying in practical settings, and optimal choice of integer coefficients (a lattice problem), are open in general.
- type: construction with achievable rate
- used: not used outside research
- mark: own
- source: prior

### R: Guessing random additive noise decoding (Duffy, Medard and coauthors, 2019): decode by testing noise patterns from most to least likely until the result is a codeword; this is exactly maximum-likelihood decoding for any codebook, linear or not, and with random codebooks reaches capacity; hardware decoders exist (a 40 nm chip at about 30 picojoules per bit; a synthesised 65 nm design with abandonment after three flipped bits does 32 to 64 gigabits per second at length 128 and rate above 0.75, needing only about 1.2 percent as many time steps as noise-pattern queries).
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: practical only for high-rate codes of moderate redundancy; a code family plus guesser with proved complexity at near-capacity for medium redundancy is not known.
- type: universal decoder
- used: prototype chips; not in standards
- mark: in source
- source: S1

### R: Open: a family of codes of length 100 to 1000 with a decoder of fixed hardware cost per bit at terabit speed whose block error rate is within a stated gap of the finite-blocklength bound for all rates.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: open
- detail: polar, low-density parity-check and GRAND-decoded codes come close in simulation; no theorem pairs a decoder cost bound with a distance to the bound.
- type: capacity-approaching code with cost guarantee
- used: not used
- mark: own
- source: S1

### R: Balian-Low theorem: a Gabor system of time-frequency shifts of one window forming an orthonormal basis (or a Riesz basis) cannot have a window that is well localised in both time and frequency (finite variance in both); the Zak transform and the Wexler-Raz identity characterise Gabor frames, and offset-QAM multicarrier avoids the theorem by using real-valued symbols.
- topic: ENG.comms.wireless-physical-layer-and-coding
- status: proven
- detail: limits any waveform family with a lattice structure and critical density; frames at density above one avoid the theorem at a cost in rate.
- type: impossibility principle for waveforms
- used: explains choices among OFDM, filter-bank and delay-Doppler waveforms
- mark: own
- source: prior

### R: Sensing-versus-communication trade-off for a multi-antenna transmitter: the best achievable pairs of data rate and angle-estimation Cramer-Rao bound form a region whose two end points are known (all power to sensing-optimal beam; all to capacity-optimal beam) and whose boundary is traced by a rate-maximisation problem over the transmit covariance matrix under a Cramer-Rao constraint; for a point target the optimum has a semi-closed form (singular value decomposition of a combined channel plus water-filling-like power split), and for an extended target (three error measures: trace, largest eigenvalue, determinant) the optimum splits power between channels used for both tasks and channels used only for sensing; time sharing gives a strictly worse inner bound (Hua, Han, Xu 2022; Xiong et al.; Ren et al.: optimal covariance generally full rank).
- topic: ENG.comms.radar-and-sonar
- status: partial
- detail: results are for specific sensing parameters (angle of a point target) and Gaussian signals; a statement for communication with general modulation and for sensing of extended targets and clutter is incomplete.
- type: Pareto region characterised by convex program
- used: design guidance for 6G research
- mark: in source
- source: S2

### R: Correlation bounds for sequence sets: any set of M sequences of length N with unit-size entries has maximum cross-correlation at least about sqrt((M-1)/(MN-1)) times N (Welch 1974, with Sidelnikov and Levenshtein bounds for larger sets); Gold and Kasami sequences meet it within a small factor; Zadoff-Chu sequences have perfect periodic autocorrelation.
- topic: ENG.comms.radar-and-sonar
- status: proven
- detail: bounds are tight only for special parameters (M near N for Welch; some families for Levenshtein); sets of hundreds of waveforms with near-optimal correlation at the lengths radars can use are not constructed in general.
- type: bound with partially matching constructions
- used: spreading codes for navigation and cellular systems; automotive radar uses random-like codes
- mark: own
- source: prior

### R: Woodward's ambiguity-volume invariance and the Moyal identity: the integral of the squared radar ambiguity function (response versus delay and Doppler shift) over the whole plane equals the squared signal energy for every waveform, so improving resolution in one region of the delay-Doppler plane moves ambiguity elsewhere.
- topic: ENG.comms.radar-and-sonar
- status: proven
- detail: exact; consequence for designing waveform sets whose combined ambiguity is low over a prescribed region (rather than one waveform) is only partially solved.
- type: conservation law
- used: standard radar design
- mark: own
- source: prior

### R: Identifiability of time-varying channels (Kailath 1962; Bello 1969; Kozek and Pfander 2005; Pfander and Walnut): a linear channel whose delay-Doppler spreading function is supported on a set of area at most one can be identified from a single suitable probe signal, and area above one cannot; the same operator-identification statement bounds how many targets a radar can separate.
- topic: ENG.comms.radar-and-sonar
- status: proven
- detail: the support must be known or sparse with unknown location handled by sparse recovery; sample-complexity optimal estimators for unknown support in noise are partial.
- type: identifiability threshold
- used: delay-Doppler channel estimation (research), radar theory
- mark: own
- source: prior

### R: Physical limits on small antennas: the quality factor of an antenna fitting in a sphere of radius a is at least about 1/(ka)^3 + 1/(ka) (Chu 1948; Harrington; McLean 1996), and for arbitrary shapes the best possible gain, effective area and directivity are optima of convex problems in the current density on a given region, with constraints such as self-resonance or partial control, all reducing to eigenvalue problems (Gustafsson, Sohl, Kristensson; Gustafsson and Capek 2018). Directivity alone is unbounded, but only at the cost of Q-factor and efficiency; gain is bounded as soon as any loss is present, and improves only logarithmically as resistivity falls. Whether a real structure can reach the bound for a given shape is checked case by case.
- topic: ENG.comms.antennas-and-radio-frequency-design
- status: partial
- detail: bounds proven for passive linear antennas with given shape and material; construction of an antenna reaching the bound for an arbitrary shape and feed is open.
- type: bound by convex relaxation, achievability open
- used: benchmark for antenna design
- mark: in source
- source: S4

### R: Fejer-Riesz factorisation makes magnitude-only far-field pattern synthesis a convex problem for uniform linear arrays: any non-negative trigonometric polynomial is the squared magnitude of a polynomial, so any realisable power pattern gives array weights; for arbitrary array geometry or phase-only weights the problem is non-convex with only relaxations (Lebret and Boyd 1997).
- topic: ENG.comms.antennas-and-radio-frequency-design
- status: partial
- detail: Dolph-Chebyshev (1946) gives the pattern with the narrowest beam for a given sidelobe level in a uniform array, exactly; global optimum for general geometries is not guaranteed.
- type: exact for a structured case, hard otherwise
- used: array pattern design
- mark: own
- source: prior

### R: Sparse arrays and difference coarrays: N sensors placed at nested, coprime or minimum-redundancy positions can resolve of order N squared uncorrelated sources, because the set of pairwise differences contains of order N squared consecutive lags (Pal and Vaidyanathan 2010). The exact minimum number of sensors for a contiguous coarray of length L (the sparse ruler problem, from Erdos and Gal 1949) is open; exhaustive search has computed optimal rulers up to some length and the best known constructions are within a small factor of the counting bound.
- topic: ENG.comms.antennas-and-radio-frequency-design
- status: partial
- detail: constructive nested arrays give about N squared over 4 or better; the asymptotic constant for optimal rulers is not determined.
- type: construction with open optimum
- used: direction-finding research and some radar
- mark: in source
- source: S8

### R: Open: a satellite constellation with the minimum number of satellites providing continuous global coverage above a stated elevation angle, with the optimum proved; the classical lower bound by covering the sphere with caps is not tight, and published optima come from search (Walker patterns, street-of-coverage, integer programming) for specific parameters.
- topic: ENG.comms.satellite-communications-and-navigation
- status: open
- detail: covering the sphere with the fewest equal caps has proven optima only for small counts; with time variation (moving satellites), no general lower bound is matched by a design.
- type: optimal design
- used: Walker constellations in practice
- mark: in source
- source: S6

### R: Estimation bounds for time delay and position: the Cramer-Rao bound on delay variance is inversely proportional to signal-to-noise ratio times the squared root-mean-square bandwidth (Gabor), the Ziv-Zakai bound adds the threshold below which estimators break down, and for four or more navigation satellites the geometric dilution of precision is a closed-form function of the satellite directions, minimised by a regular spread across the sky.
- topic: ENG.comms.satellite-communications-and-navigation
- status: proven
- detail: bounds hold for known signals and Gaussian noise; with multipath, jamming or unknown signal parts, tight bounds are partial and estimators reaching them are not known.
- type: bound
- used: receiver and signal design for navigation
- mark: own
- source: prior

### R: Sparse Fourier transform: a signal of length n with k significant frequencies can be transformed with about k log n operations (Hassanieh, Indyk, Katabi, Price 2012), with sample count of order k log(n/k) shown necessary for general signals (Indyk, Price et al.); exactly sparse and noisy versions both have algorithms.
- topic: ENG.comms.signal-processing-algorithms
- status: proven
- detail: deterministic algorithms with the same cost and noise tolerance are not known; constants limit practical gains over the fast Fourier transform to very sparse cases.
- type: algorithm with matched lower bound on samples
- used: spectrum sensing prototypes
- mark: own
- source: prior

### R: Fast Fourier transform operation counts: n log n operations suffice (Cooley and Tukey 1965), split-radix algorithms need about 34/9 n log2 n real operations (Johnson and Frigo 2007), and a lower bound of order n log n holds for linear algorithms with bounded coefficients (Morgenstern 1973); no unconditional proof that general algorithms need more than linear time exists.
- topic: ENG.comms.signal-processing-algorithms
- status: open
- detail: exact minimum multiplication count for powers of two is known (Winograd, Heideman and Burrus); whether n log n is optimal without restrictions is open.
- type: upper bound with restricted lower bound
- used: universal
- mark: own
- source: prior

### R: Optimal filters by equioscillation: the best equiripple finite impulse response approximation to a desired response is characterised by the alternation theorem (Chebyshev; Remez; Parks and McClellan 1972), and the best rational (elliptic) filter for a band is given by Zolotarev functions (Cauer), with closed-form error that decays geometrically in the degree.
- topic: ENG.comms.signal-processing-algorithms
- status: proven
- detail: exact for the stated norm; multi-band, group-delay and finite-word-length designs with a proved optimum are partial (mixed-integer problems).
- type: exact optimum
- used: all filter design tools; Zolotarev rational approximation used in numerical linear algebra
- mark: own
- source: prior

### R: Sampling signals with finite rate of innovation (Vetterli, Marziliano, Blu 2002): a stream of K pulses with unknown positions and amplitudes (2K unknowns per period) can be recovered exactly from 2K samples through a low-pass filter, by the annihilating-filter method; noise robustness degrades with ill-conditioning and the best noise-stable scheme is partial.
- topic: ENG.comms.signal-processing-algorithms
- status: partial
- detail: noiseless recovery is a theorem; stable sub-Nyquist radar and ultrasound prototypes exist (Eldar and coauthors); optimal stability bound is open.
- type: sampling theorem for a structured class
- used: sub-Nyquist radar prototypes
- mark: own
- source: prior

### R: Identifiability in independent component analysis (Comon 1994, from Darmois-Skitovich): independent sources mixed linearly can be recovered up to order and scale from the mixtures if and only if at most one source is Gaussian; multichannel blind deconvolution of an unknown mixing filter is similarly identifiable from non-Gaussian sources.
- topic: ENG.comms.signal-processing-algorithms
- status: proven
- detail: sample-complexity and algorithm convergence for overcomplete mixtures (more sources than sensors) are partial.
- type: identifiability theorem
- used: source separation, some audio and biomedical processing
- mark: own
- source: prior

### R: Capacity of the nonlinear optical fibre is not known; achievable rates peak at an optimal launch power and fall beyond it (nonlinear Shannon limit; Mitra and Stark 2001; Essiambre et al. 2010; Gaussian noise model), and whether capacity falls to a finite value or keeps growing with power for the full nonlinear Schrodinger channel with noise is open.
- topic: ENG.comms.optical-communication-systems
- status: open
- detail: lower bounds from models; upper bounds loose; models treat nonlinear interference as noise, and schemes beating them are not proven to reach any capacity.
- type: capacity open problem
- used: limit used in system design
- mark: own
- source: S3

### R: Nonlinear Fourier transform transmission: for the integrable nonlinear Schrodinger equation (lossless noiseless fibre), the Zakharov-Shabat scattering data evolve linearly and independently along the fibre, so data placed on the nonlinear spectrum travels without nonlinear crosstalk; fibre loss and amplifier noise break integrability and the achievable rate of such schemes in real links is open.
- topic: ENG.comms.optical-communication-systems
- status: partial
- detail: the mathematics is proven (Zakharov-Shabat 1972); algorithms for fast direct and inverse transforms exist; no demonstrated gain over conventional shaping in realistic links.
- type: exactly solvable model used for coding
- used: experiments only
- mark: in source
- source: S3

### R: Probabilistic amplitude shaping (Bocherer, Steiner, Schulte 2015): choosing signal amplitudes with a non-uniform distribution while keeping a standard binary error-correcting code gives rates within a small fraction of a decibel of Gaussian-channel capacity at all rates, recovering most of the 1.53 decibel maximum shaping gain; shaping for the nonlinear fibre channel (reducing nonlinear interference) with a proved gain is partial.
- topic: ENG.comms.optical-communication-systems
- status: proven
- detail: Gaussian channel statement is a theorem about an achievable rate; nonlinear-fibre gains are numerical or experimental.
- type: construction reaching capacity within a margin
- used: commercial coherent optical transceivers
- mark: own
- source: prior

### R: Degrees of freedom of a sound field in a region: a field in a ball of radius R at wave number k is described, up to small error, by spherical-wave modes up to order about kR (so about (kR) squared modes in three dimensions, about 2kR in two), so controlling the field in a zone needs at least that many loudspeakers and microphones; acoustic contrast between a bright and a dark zone is maximised by a generalised eigenvalue problem at each frequency.
- topic: ENG.comms.audio-and-acoustics-engineering
- status: partial
- detail: the mode-count statement is a standard approximation, with sharp exponential decay beyond order about e k R / 2; exact isolation limits that include room reflections and robustness to position error are not established.
- type: counting bound with closed-form optimiser
- used: design rules for loudspeaker arrays
- mark: in source
- source: S7

### R: Multichannel inverse filtering (MINT, Miyoshi and Kaneda 1988): if several microphone-room impulse responses to one source share no common zero in the z-plane, there are finite-length inverse filters that recover the source exactly (Bezout identity), with required length about the response length minus one over the number of channels minus one.
- topic: ENG.comms.audio-and-acoustics-engineering
- status: proven
- detail: needs exact knowledge of the responses; robustness when responses are estimated with error or change with moving people is only bounded in special cases.
- type: exact inversion theorem
- used: room equalisation and dereverberation methods
- mark: own
- source: prior

### R: Feedback and feedforward limits for active noise control: a feedforward canceller works only if the electrical path plus loudspeaker delay is shorter than the acoustic travel time from the reference sensor to the listener, and any feedback noise-cancelling loop obeys the Bode sensitivity integral (waterbed effect), so reduction in one band is paid for by amplification in another.
- topic: ENG.comms.audio-and-acoustics-engineering
- status: proven
- detail: causality bound is exact for the delay model; how much broadband cancellation is possible with multiple sensors and a given delay is only partially worked out.
- type: fundamental limit
- used: headphone and cabin noise cancelling design
- mark: own
- source: prior

### R: Stochastic geometry of cellular coverage (Andrews, Baccelli, Ganti 2011): with base stations at the points of a Poisson process and standard path-loss and Rayleigh fading, the probability that a user's signal-to-interference-plus-noise ratio exceeds a threshold has a closed form independent of base-station density when noise is ignored.
- topic: IND-11
- status: proven
- detail: the Poisson model is only a rough fit to real layouts (planned networks are more regular); results for other point processes are by approximation or numerical fit.
- type: closed-form performance law
- used: network planning rules of thumb
- mark: own
- source: prior

## Link hints
- Interference alignment and massive MIMO with V-245: several access points acting as one antenna in homes needs the joint-processing capacity theory.
- Scalable cell-free results with V-102: whether proved scalable cooperation exists is exactly the open question.
- Capacity scaling with V-102: cooperation scaling laws set what cell-free could achieve.
- Weighted sum-rate hardness with V-103: a guaranteed fraction of the optimum for power control and scheduling is open.
- Distributed power control and max-weight scheduling with V-103: proved rules for stable dense networks.
- GRAND with V-104: universal decoder with a proof, relevant to short-block terabit codes.
- Short-code open problem with V-104: direct statement of the missing result.
- Sensing-communication region with V-110: the trade-off region is the guarantee asked for.
- Sequence correlation bounds with V-111: waveform sets with low mutual interference among hundreds of vehicles.
- Ambiguity invariance and identifiability with V-111: limits on what a set of automotive radar waveforms can achieve.
- Nonlinear capacity and nonlinear Fourier transform with V-109: coding beyond the nonlinear limit.
- Nonlinear capacity and shaping with V-179: proved achievable rate beyond today's limit.
- Sound field degrees of freedom with V-113: isolation limits for sound zones.
- Sound field degrees of freedom with V-235: quiet zones without headphones.
- Multichannel inversion with V-113: room response inversion for zone control.
- Estimation bounds with V-086: error bound for navigation when satellite signals are degraded.
- Constellation coverage with V-107: spectrum sharing among constellations needs geometry of interference.
- Constellation coverage with V-244: routing in moving constellations depends on coverage geometry.
- Antenna bounds with V-110: antennas that reach gain-bandwidth limits support joint sensing and communication.
- Compute-and-forward with V-241: multipath transport over several wireless links.

## Impressions
Most transferable: (1) conservation laws and identifiability thresholds (Balian-Low, ambiguity volume, delay-Doppler area one) that say what any waveform can do; they apply to radar, sonar, channel estimation and ultrasound. (2) Convex or eigenvalue formulations of limits (antenna bounds, acoustic contrast, sensing-rate region) that turn "how good can any design be" into a computation; the open step in each is building a design that reaches the bound. (3) Distributed rules with fixed-point proofs (power control, back-off scheduling) which are a model for guaranteed behaviour of dense networks. The nonlinear fibre capacity and scalable cooperating base stations are the two largest open items with direct deployment value.

## Not covered
Page reads were blocked while this note was first written. Afterwards three pages (S1, S2, S4) were opened, but only abstracts and introductions were read, so no source was read in full; the rest are search summaries plus prior knowledge, and numbers and years should be checked. Eight searches were used. Not covered: multiuser detection and CDMA theory, ultra-wideband, beam-forming codebook theory, sonar-specific propagation results, channel coding theorems for fading beyond those listed, audio codec rate-distortion theory, cognitive radio theory (V-108), satellite inter-link routing results (V-244 beyond a hint), and exact formulas for sound-field degrees of freedom (only the order kR statement is given).
