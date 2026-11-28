# ENG.comms: Communications, signal processing and acoustics engineering (value pass)

## Before reading
This subfield designs the systems that move and sense information through space and fibre: mobile radio networks and their error-correcting codes, antenna arrays and reflecting surfaces, radar, satellite links and navigation, optical fibre links, and sound control (noise cancelling, personal audio). Almost everything in it is built to obey a stated signal model, so exact results about the model carry over to hardware. Money lies in mobile operators' capital spending (more capacity per site, fewer sites), in fibre capacity (most traffic crosses fibre), and in noise: noise cancelling is a large consumer and automotive market, and low-frequency noise is a public-health issue. Candidate stalled or laboratory-only capabilities I could think of before searching, by topic: (a) wireless: cell-free networks (many access points acting as one distributed antenna) that have stayed in demonstrations; joint transmission across base stations (called CoMP, coordinated multipoint) that was standardised in 4G and mostly not used; the company pCell, which tried distributed coherent transmission commercially; dynamic spectrum sharing; (b) antennas: reflecting surfaces that are theory-rich and deployment-poor; (c) radar and sensing: joint sensing-and-communication that needs tight clock sharing; (d) satellites: constellations sharing spectrum; (e) signal processing: sparse sampling that survives hardware; (f) optical: fibre nonlinearity compensation thought "too expensive for real time"; (g) audio: large quiet zones in open spaces, sound zones, adaptive noise cancelling in headphones. Already held in values.csv: V-102 to V-116 and V-564 (cell-free scaling, power control, short codes, reflecting surface design rule, cheap phased arrays, satellite spectrum sharing, dynamic spectrum access, nonlinear-fibre capacity, joint sensing waveforms, radar interference, quiet zones, sound zones, sparse sampling, navigation integrity, ultra-reliable links, crystal-free radio). I tried to find capabilities one level beneath those, where a specific design obstacle is named by the field.

## Sources
- S1 | https://arxiv.org/html/2401.03898v3 | read in full: no (read the abstract, the introduction, Section III-A on why densification is held back, Section V opening on architecture and the Open RAN discussion, Section V-F on synchronization and calibration, the Radio Stripes / pCell / RadioWeaves passage, and the conclusions; skipped the capacity-bound derivations and the massive-access and fronthaul-quantisation subsections) | Ngo, Interdonato, Larsson, Caire, Andrews: theory is well established; practice is hard because user-centric clusters change fast and need control signalling, fronthaul is heavy, and phase synchronization and calibration of cheap drifting oscillators is needed. They say that for densification in general "the main factor is unfortunately cost" (site rental, permits, backhaul), not technical. They say the 4G joint-transmission feature "has not performed very well" because of poor channel knowledge and slow synchronization between base stations, and that the pCell system finds mobility "fundamentally difficult". Mostly design questions (architecture, protocols, algorithms); the cost of sites is economics | new leaves: 4
- S2 | https://arxiv.org/html/2505.15268v1 | read in full: yes (whole page, about 370 lines) | Civelli et al. 2025: digital backpropagation (numerically running the fibre backwards) compensates self-induced distortion within one channel, and "recent advances have significantly reduced its complexity, enabling practical implementations". Probabilistic shaping gains in the nonlinear regime disappear once carrier phase recovery is included; a shaping method that selects whole sequences keeps the gain but "its current complexity remains an obstacle to deployment". Design and algorithm questions, not physics. This page contradicted my belief that single-channel nonlinearity compensation is still impractical | new leaves: 2
- S3 | https://arxiv.org/html/2305.00179 | read in full: no (read the abstract, the introduction, the full text of Challenges 4, 5 and 7, and the conclusion; skimmed the list of the ten challenges; skipped the information-theory sections of Challenges 1 to 3 and the security and recognition challenges) | Lu, Liu, Hanzo and others: joint sensing and communication needs nanosecond-level clock agreement between nodes (communication tolerates microseconds); existing remedies (GPS reference, ultra-wideband timestamp exchange, multi-antenna cancellation) are slow, need two-way exchange or do not suit moving nodes; no framework exists to locate the best achievable trade-off between sensing and communication, so one cannot say how far existing designs are from it; in a sensing network, inter-station interference carries information and should be used, not cancelled. Design questions | new leaves: 2
- S4 | https://arxiv.org/html/2506.19526v1 | read in full: no (read the abstract, the introduction, the industry-perspective passage in Section V, Section V-C on challenges and future directions, and the conclusion; skipped the channel-estimation and optimisation sections and the reference list) | Survey of reflecting surfaces from theory to deployment: authors list near-field effects on large surfaces, "beam split" (a surface of frequency-flat phase shifts cannot serve a wide band), hardware phase limits, mutual coupling between elements ("beyond-diagonal" models mostly theoretical), channel estimation for a nearly passive device, and the lack of outdoor measurements. They quote an industry view that reflecting surfaces need much optimisation to match plain relays, and that commercial viability at millimetre wave "remains uncertain". Mix: model and estimation questions are design; outdoor measurements and manufacturing cost are experiment and economics | new leaves: 2
- S5 | https://arxiv.org/html/2306.01425 | read in full: no (read the abstract, Section 1 history, Section 2 on scientific challenges, Section 3 on societal impact, Section 4 and the conclusion; skipped the reference-heavy parts) | Shi, Lam, Gan, Cheer, Elliott 2023 review of active noise control: commercial systems in ducts and transformers "faltered" in the 1990s on installation, maintenance and robustness cost; the first car system (1992) did not "make economic sense"; road-noise cancellation took until 2018. Headphones use fixed filters because the adaptive versions cannot meet the time limit on headphone-sized processors; nonlinear adaptive algorithms are too heavy; large open-space quiet zones are "the most technically challenging but arguably the most societally impactful" problem; sensor and speaker placement is still trial and error; deep-network controllers stay in simulation because of real-time compute. Mostly design and algorithm limits, with physical causality as a hard bound | new leaves: 2

## Value leaves
### V: Joint transmission from many nearby access points that stays phase-aligned with cheap, drifting oscillators and needs no wired clock distribution
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: mobile operators; builders of indoor and factory networks; Radio Stripes-style low-cost deployments
- state: works at toy scale
- worth: speculative: the capacity gains of cell-free networks are only reachable if access points are phase-coherent; expensive synchronisation is one reason densification stays costly (S1)
- model: designed
- obstacles: joint downlink beamforming needs all access points calibrated to a common phase; free-running cheap oscillators may need re-calibration many times a second, and over-the-air calibration costs signalling and breaks the transmit-receive timing (S1 Section V-F). The authors treat this as a design question (calibration protocol and processing), tested only on small commercial radios
- practice: wired reference distribution (fibre or cable) or over-the-air calibration rounds in lab testbeds; no wide deployment
- math: a calibration or beamforming scheme whose gain provably degrades gracefully with oscillator drift rate and calibration overhead, maybe by treating drift as a model parameter in the precoder design
- mark: in source
- source: S1

### V: A control protocol for user-centred access-point clusters that follow moving users without a central controller bottleneck
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: mobile operators; vendors of Open RAN equipment
- state: stalled
- worth: speculative: if the clustering cannot be controlled cheaply, the scalable cell-free design has no deployable form (S1)
- model: designed
- obstacles: the authors say the "main challenge" is how to control the clusters, which change quickly with user load and position; each cluster conventionally needs a central processor, and the hybrid scheme "is still fully network-controlled" with huge connection needs. The Open RAN standard "lacks a well-defined framework" for coordination between its distributed units (S1 Section V). All design and standardisation questions
- practice: simulations with fixed or slowly updated clusters; trials with off-the-shelf radios for downlink only
- math: a distributed handover and cluster-assignment protocol with a proved bound on signalling per user and on performance loss against the centrally computed optimum
- mark: in source
- source: S1

### V: Distributed coherent transmission that keeps working for users moving at vehicle speed (the capability the pCell company aimed at)
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: mobile operators; fixed-wireless and venue networks
- state: abandoned
- worth: speculative: S1 reports the approach gave strong performance for static users, so the gap is mobility only
- model: designed
- obstacles: S1 says "It is fundamentally difficult in pCell, or any such CF-MMIMO system, to support substantial mobility, given the CSI [channel state information] and user-centered synchronization requirements". Also the 4G coordinated-joint-transmission feature "struggled to gain wide deployment" because of poor downlink channel knowledge and slow inter-base-station synchronization. Authors attribute failure to the design (feedback and synchronisation timing), not to physics. I do not know the commercial status of pCell today and did not verify it
- practice: operators use ordinary cells plus conventional massive MIMO; beam tracking
- math: channel-prediction and precoding schemes with a proved rate under a stated Doppler and feedback delay; a bound on how much joint transmission can gain as speed grows
- mark: in source
- source: S1

### V: Radios with cheap power amplifiers in large arrays whose out-of-band emissions provably meet the regulatory mask
- topic: ENG.comms.antennas-and-radio-frequency-design
- wants: operators and vendors of large antenna arrays and cell-free networks; regulators
- state: works at cost
- worth: speculative: lets arrays use low-cost, low-power amplifiers instead of linear expensive ones
- model: designed
- obstacles: S1 notes nonlinear distortion is a deterministic function of the signal, correlated across antennas, so distortion is radiated with array gain like the signal; it states this is qualitatively similar for cell-free and co-located arrays. Whether a precoder can shape that distortion to meet the mask at low cost is a design question. I extended this beyond what S1 states
- practice: backing off amplifiers and per-antenna digital predistortion tuned by hand
- math: a precoder with a proved bound on emitted distortion in each direction given an amplifier model
- mark: own
- source: S1

### V: Sensing-and-communication nodes that reach nanosecond-level agreement of clocks using only their own signals, including when nodes move
- topic: ENG.comms.radar-and-sonar
- wants: operators planning sensing as a network service; automotive and drone sensing
- state: works at toy scale
- worth: speculative: ranging error from clock offset is about 0.3 m per nanosecond, so distributed sensing and positioning at metre scale cannot work without it (S3)
- model: designed
- obstacles: S3 says communication tolerates 0.2 to 12.8 microseconds between base stations but metre-level ranging needs nanosecond or below; GPS-based methods need long synchronisation time and do not suit mobility; the ultra-wideband timestamp method needs two signal trips and suits slow movement; multi-antenna cancellation is less accurate. Design questions, with the authors suggesting near-field processing as one path
- practice: a shared GPS reference at a few nodes, wired timing, or restricting to monostatic radar (sender and receiver co-located)
- math: estimators for range and Doppler that are invariant to unknown clock offset and drift, with a proved accuracy bound
- mark: in source
- source: S3

### V: Networks of base stations that use each other's signals as sensing data rather than cancelling them as interference
- topic: ENG.comms.radar-and-sonar
- wants: operators selling sensing as a service; road and airspace monitoring
- state: works at toy scale
- worth: speculative: sensing by the existing cellular grid would avoid separate radar installations
- model: designed
- obstacles: S3 (Challenge 7): in a sensing network, inter-station "interference" carries information about targets and must be exploited, which breaks the design rules (frequency reuse, interference cancellation) of communication-only cells; multistatic cooperation also needs precise clock sync and suffers clutter. Design question
- practice: sensing demonstrated one station at a time or in small testbeds
- math: a frequency-reuse and cooperation rule that is proved near-optimal for a joint sensing-plus-communication objective; plus the achievable trade-off region itself, which S3 (Challenge 5) says nobody can yet locate, so that "how far from optimal" cannot be answered
- mark: in source
- source: S3

### V: Fibre transmitters and receivers that use sequence-selected, nonlinearity-aware modulation at practical hardware cost
- topic: ENG.comms.optical-communication-systems
- wants: fibre network operators; makers of coherent optical transceivers
- state: works at toy scale
- worth: speculative: S2 gives about 0.1 bit per second per hertz over standard shaping with matched processing; across all deployed fibre even a few percent more capacity per wavelength is a large saving
- model: designed
- obstacles: S2: sequence selection keeps its nonlinear gain even after carrier phase recovery, while the simpler shaping loses it, but "its current complexity remains an obstacle to deployment". An algorithm and code-design question. The model (nonlinear Schrödinger equation with noise) is exact enough; the gain is small in absolute terms
- practice: standard probabilistic shaping and digital backpropagation of limited steps
- math: a selection rule or code with a proved nonlinear-interference reduction at linear-in-length cost
- mark: in source
- source: S2

### V: Real-time compensation of distortion between neighbouring wavelength channels in deployed fibre receivers
- topic: ENG.comms.optical-communication-systems
- wants: fibre network operators
- state: stalled
- worth: speculative: inter-channel distortion is the part that single-channel processing cannot remove (S2)
- model: designed
- obstacles: S2 says single-channel backpropagation only handles within-channel effects, so cross-channel effects need "complementary approaches"; wider processing bandwidth and more steps cost more computation. S2 says recent advances have made single-channel versions practical, which overturned my belief that the whole family was impractical; the multichannel version remains costly. Complexity is an algorithm question; knowledge of neighbouring channels (they may belong to different operators or transceivers) is a systems question
- practice: carrier phase recovery and tailored modulation absorb part of the effect
- math: low-complexity approximations of the multi-channel propagation map with a proved error bound against the true fibre model
- mark: in source
- source: S2

### V: A reflecting surface that serves a wide frequency band with a single passive design
- topic: ENG.comms.antennas-and-radio-frequency-design
- wants: operators wanting cheap coverage at high frequencies; building owners
- state: works at toy scale
- worth: speculative: coverage fill-in at millimetre wave without new base stations; the industry quoted in S4 says commercial viability is uncertain
- model: designed
- obstacles: S4 (V-C 2): elements have frequency-independent phase shifts, so beams for different frequencies point in different directions ("beam split"); only subcarriers near the centre frequency get full gain and wideband gains are offset. The authors say new approaches are required. Design question for the element and surface, with manufacturing cost and outdoor channel data as separate economic and experimental issues
- practice: narrowband designs; the existing held leaf V-105 is a design rule for coverage gain
- math: a surface layout whose response is proved within a stated gain across a stated band under coupling between elements (the "beyond-diagonal" model of S4 V-C 4)
- mark: in source
- source: S4

### V: Reflecting-surface control whose channel-learning cost does not grow with the number of elements
- topic: ENG.comms.antennas-and-radio-frequency-design
- wants: operators; vendors
- state: stalled
- worth: speculative: S4 says surfaces need hundreds of elements, so per-element estimation is the main running cost
- model: designed
- obstacles: S4 industry view: as nearly-passive devices, surfaces face channel-estimation and dynamic scheduling problems, so efficient algorithms and low-power control signalling are needed; estimation for multiple surfaces stops at two in the literature; near-field effects make far-field codebooks "suboptimal". Design questions; the benefit against a simple relay is also unproven (S4)
- practice: grouping elements, fixed beams, learning-based estimation in simulation
- math: codebooks and estimation schemes with a proved overhead independent of element count in a stated channel class
- mark: in source
- source: S4

### V: Adaptive noise cancelling that runs on headphone-sized hardware and tracks changing noise within the time limit
- topic: ENG.comms.audio-and-acoustics-engineering
- wants: headphone and hearing-device makers; their users
- state: stalled
- worth: speculative: a very large consumer market; S5 says adaptive algorithms "offer significantly superior noise reduction" but products use fixed filters
- model: designed
- obstacles: S5 Section 2: tiny headphones leave almost no acoustic delay between the reference and error microphones, so the processing window is short, and cost, size and power forbid strong processors; hence fixed coefficients. Authors attribute it to the causality constraint plus compute limits, which is physical (delay) but the algorithm and chip design are free. Deep-network controllers stay in simulation because of real-time cost (S5 Section 4)
- practice: fixed hand-tuned filters; limited adaptive features
- math: an adaptive filter with a proved convergence rate and attenuation that meets a stated latency budget and fixed-point precision; plus a causality bound telling designers how much is achievable
- mark: in source
- source: S5

### V: Automatic design of where to place microphones and speakers for multi-channel noise control in a large open space, with a guarantee on quiet-zone size and spillover
- topic: ENG.comms.audio-and-acoustics-engineering
- wants: builders of cabins, offices, and urban noise-barrier systems
- state: stalled
- worth: speculative: S5 calls a large quiet zone in open space the most societally impactful, and most technically challenging, ANC target
- model: designed
- obstacles: S5 Section 2: placement is by trial and error or metaheuristics needing human measurements; algorithms ignore the boundary conditions of the control region, causing "spillover" (sound raised outside the zone); wave-domain methods that include the boundaries are too heavy for real time. Physical limits (zone shrinks with frequency, from the Kidner-style review in the search summary, not read) set the ceiling; the placement and algorithm design is free. Overlaps with held V-112
- practice: trial and error, genetic-algorithm search, head tracking to move small zones
- math: submodular or convex placement with a certificate on achievable attenuation and spillover for a given room operator
- mark: in source
- source: S5

## Impressions
The cleanest finding is a pattern: the cell-free network, the reflecting surface, and distributed sensing all have a working theory and fail on the same thing, namely keeping many cheap, separate devices phase-aligned and cheaply informed about channels. Synchronisation and channel-knowledge overhead is a design question, which makes this a place where a theorem (a scheme with provable degradation against drift, delay and overhead) would unblock several leaves at once. S1 also warns that for densification generally the main brake is the cost of sites, permits and backhaul, so some of these leaves could be correct and still not economic; I recorded that in `worth`. S2 overturned a belief: nonlinearity compensation is no longer "impractical" within one channel, which narrows the remaining gap to cross-channel and shaping-by-selection. The noise-control history in S5 is an unusual stalled-then-revived record: every decade the missing piece was cost and robustness of a design, and revival came from integration into existing audio hardware, not from a better theorem. Mathematics looks decisive for: calibration under drift, cluster control protocols, ISAC trade-off boundary, placement with certificates. It looks unlikely to help: site costs, reflecting-surface manufacturing, outdoor measurements, consumer adoption.

## Not covered
Satellite constellations and navigation (no page read this pass; V-107 and V-115 are held), radar interference, error-correcting codes and decoders (V-104), spectrum access, sparse sampling, ultra-reliable links, and audio sound zones. I did not read the third source cited by the first search on GNSS integrity (only summaries seen: not used as a source). Did not check the current state of pCell beyond S1.
