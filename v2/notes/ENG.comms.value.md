# ENG.comms: Communications and signal processing (value pass)

## Before reading
This subfield designs the waveforms, error-correcting codes, receivers, antennas, radar and sonar processing, satellite links, fibre systems and audio systems that carry information and sense the world. Almost everything is a designed object obeying a specified model (a code, a detector, a beamformer, a filter), so exact results carry over to the built thing, although channels are often fitted. Money lies in mobile networks (a trillion-dollar-class industry, with spectrum licences worth tens of billions per auction and capital spending of roughly 150 to 200 billion dollars a year), in fibre capacity, in satellite broadband, in radar for cars and air traffic, and in hearing and noise comfort. Leaves I thought of unaided, by topic. Wireless physical layer: codes within a hair of capacity at short block length and low delay; receivers that approach optimal detection for many antennas at low energy; cell-free networks where every user is served by nearby antennas with no cell edges; provable multi-user scheduling and power control (these are non-convex and done by heuristics); reliable low-delay links with a stated failure rate. Antennas: arrays with cheap, coarse parts and guaranteed beam shape; reflecting surfaces with designed phase patterns; self-calibrating arrays. Radar and sonar: waveform sets with guaranteed low interference between hundreds of car radars; joint sensing and communication waveforms. Satellite: constellation interference management with proved bounds; navigation signals with guaranteed integrity. Signal processing: sparse recovery with guarantees on real hardware; cheap exact filters; sampling below the usual rate with guarantees. Optical: modulation and coding that beat the nonlinear fibre limit in practice; multi-core fibre crosstalk design. Audio: sound zones and quiet zones over rooms; hearing aids with guaranteed feedback stability.

## Sources
- S1 | https://arxiv.org/pdf/2004.07130 | Ten physical-layer challenges for 6G (reflecting surfaces, cell-free, terahertz) | new leaves: 2
- S2 | https://arxiv.org/pdf/1902.11275 and https://arxiv.org/pdf/1906.10853 | Scalability of cell-free massive MIMO (many antennas, many users) | new leaves: 1
- S3 | https://arxiv.org/pdf/1802.09120 and https://cacm.acm.org/?p=82547 | Nonlinear Shannon limit in fibre; modern systems already near it; compensation gains modest | new leaves: 1
- S4 | https://ar5iv.labs.arxiv.org/html/1209.2154 and https://people.kth.se/~sungkw/files/zander_sung_etal_ieeewc_2013.pdf | Why cognitive radio and dynamic spectrum sharing did not reach deployment | new leaves: 1
- S5 | https://arxiv.org/pdf/2201.04498 | Joint sensing and communication waveform design open challenges | new leaves: 1
- S6 | https://arxiv.org/pdf/1803.00187 and https://arxiv.org/pdf/2510.08011 | Active noise control over large spaces; in-orbit array calibration | new leaves: 2

## Value leaves
### V: Cell-free wireless networks that scale: every user served by nearby antennas, with provable processing, power-control and fronthaul cost per antenna that does not grow with the number of users
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: mobile operators, stadium and factory network owners
- state: works at toy scale
- worth: speculative: removes cell-edge outages and could cut density cost; share of a roughly 150 billion dollars a year radio-network spend is uncertain
- model: designed
- obstacles: power control and pilot assignment that scale (design question); fronthaul capacity (design plus cost); frequency-division operation (design)
- practice: heuristic user-centric clustering, simulation
- math: scalable clustering and distributed optimisation algorithms with proved performance loss bounds
- mark: in source
- source: S2

### V: Power control and scheduling for dense networks with a guaranteed fraction of the optimum, replacing heuristics
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: mobile operators
- state: works at cost
- worth: speculative: a few percent more capacity on a large installed network is worth billions a year
- model: designed
- obstacles: problem is non-convex and discrete (design question)
- practice: weighted-minimum-mean-square-error style iterations, now learned heuristics; tuned in the field
- math: approximation algorithms with proved ratios, or certificates of how far a solution is from optimal
- mark: own
- source: prior

### V: Error-correcting codes and decoders for terabit links that reach near-capacity at short block length with low decoder energy
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: chip makers, handset makers, data-centre and fibre operators
- state: works at toy scale
- worth: speculative: decoder power is a major share of high-rate modem power; at terabit rates it limits designs
- model: designed
- obstacles: decoder parallelism and wiring (design); finite-length bounds not met by known codes (design)
- practice: simulation-tuned low-density parity-check and polar codes
- math: code constructions with provable finite-length performance and decoder structure friendly to hardware
- mark: own
- source: prior

### V: Reconfigurable reflecting surfaces with a design rule that proves coverage gain given realistic phase quantisation and mutual coupling
- topic: ENG.comms.antennas-and-radio-frequency-design
- wants: operators, building owners
- state: works at toy scale
- worth: speculative: coverage in millimetre-wave bands where blockage forces dense sites
- model: fitted
- obstacles: channel estimation overhead (design); coupling between elements (physics modelled, design question); no operator business case (market)
- practice: measurement campaigns, optimisation per site
- math: bounds on achievable gain under quantised, coupled elements
- mark: in source
- source: S1

### V: Phased arrays built from cheap coarse parts (few-bit phase shifters, drifting elements) with guaranteed null depth and sidelobe level, and calibration that is fast and run in orbit
- topic: ENG.comms.satellite-communications-and-navigation
- wants: satellite broadband operators, terminal makers
- state: works at toy scale
- worth: speculative: user terminals cost hundreds of dollars each, and millions are sold; satellite interference limits cap constellation capacity
- model: designed
- obstacles: calibration time grows with elements times beams (design); drift (physics but modelled)
- practice: factory calibration, element-by-element over-the-air methods
- math: array design with proved robustness to quantisation and drift; calibration schedules with error bounds
- mark: in source
- source: S6

### V: Spectrum sharing among many satellite constellations and ground networks with a proved interference budget, so more services fit in the same band
- topic: ENG.comms.satellite-communications-and-navigation
- wants: regulators, constellation operators, mobile operators
- state: stalled
- worth: speculative: spectrum is auctioned for tens of billions of dollars; sharing could free equivalent value
- model: fitted
- obstacles: rules written from simple interference models (design/policy); sensing unreliable (design); economics (market)
- practice: conservative exclusion zones, case-by-case coordination
- math: aggregate interference bounds for random geometries; certified sharing protocols
- mark: own
- source: S4

### V: Dynamic spectrum access that works at scale (cognitive radio revived), with guarantee that primary users are never harmed
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: regulators, operators, unlicensed users
- state: abandoned
- worth: speculative: unused licensed spectrum is a large unused asset; benefit has been partly captured by database-based sharing (the 3.5 GHz US scheme)
- model: designed
- obstacles: sensing cannot guarantee protection (design); no scalable economics (market)
- practice: databases and fixed rules instead of sensing
- math: detection and sharing protocols with proved harm bounds under model uncertainty
- mark: in source
- source: S4

### V: Fibre transmission schemes that beat the nonlinear capacity limit in deployed systems (coding and shaping designed for the nonlinear channel)
- topic: ENG.comms.optical-communication-systems
- wants: network operators, subsea cable owners
- state: stalled
- worth: speculative: modern systems are already close to the limit for current designs, so gains are modest (S3), but cable fibre is costly (subsea cables cost hundreds of millions of dollars each)
- model: designed
- obstacles: signal-noise interaction not invertible (design/theory); decoder power (design)
- practice: digital back-propagation and learned compensation give small gains
- math: capacity-approaching constellation and coding for the nonlinear channel; tight bounds
- mark: in source
- source: S3

### V: Joint sensing and communication waveforms with guaranteed trade-off between data rate and radar accuracy
- topic: ENG.comms.radar-and-sonar
- wants: 6G vendors, automotive makers, drone operators
- state: works at toy scale
- worth: speculative: reuse of spectrum and hardware across radar and radio for cars and infrastructure
- model: designed
- obstacles: random data versus deterministic radar signal; constant-envelope demand (design questions)
- practice: add sensing to OFDM, simulate and test
- math: Pareto frontier of rate against estimation error, with achieving constructions
- mark: in source
- source: S5

### V: Waveform sets for automotive radar with proved low mutual interference among hundreds of vehicles
- topic: ENG.comms.radar-and-sonar
- wants: automakers, road safety agencies
- state: stalled
- worth: speculative: radar-based driver assistance is in tens of millions of vehicles a year; interference degrades detection in dense traffic
- model: designed
- obstacles: no coordination between vendors (standards); limited code families (design)
- practice: random frequency hopping and field tests
- math: code families with bounded cross-correlation for large sets under hardware limits
- mark: own
- source: prior

### V: Quiet zones in rooms and cabins (active noise control over a region, not at one point) that stay valid across frequency and position
- topic: ENG.comms.audio-and-acoustics-engineering
- wants: airlines, carmakers, open-plan offices, hospitals
- state: works at toy scale
- worth: speculative: noise causes measurable health costs; hard to size
- model: fitted
- obstacles: needs many microphones to meet spatial sampling (design); zone shrinks with frequency (physics, but modelled exactly by wave equation)
- practice: filters tuned per room, small headphone-sized zones only
- math: sparse wave-domain designs with proved region performance and sensor counts
- mark: in source
- source: S6

### V: Sound zones (personal audio for different listeners in one room) with proved isolation
- topic: ENG.comms.audio-and-acoustics-engineering
- wants: carmakers, home audio makers, museums
- state: works at toy scale
- worth: speculative: premium feature in cars, niche market
- model: fitted
- obstacles: room response varies (physics but measurable); filter robustness (design)
- practice: per-room measurement and tuning
- math: robust filter design with isolation certificate
- mark: own
- source: prior

### V: Sparse recovery and sub-rate sampling with guarantees that survive real hardware (calibration error, quantisation)
- topic: ENG.comms.signal-processing-algorithms
- wants: wideband receivers, medical imaging makers, radio astronomy
- state: works at toy scale
- worth: speculative: cheaper analogue-to-digital converters are a large cost and power share of wideband receivers
- model: designed
- obstacles: guarantees assume ideal measurements (design)
- practice: tuned reconstruction, learned
- math: recovery guarantees with structured, imperfect measurement
- mark: own
- source: prior

### V: Satellite navigation receivers with proved integrity bounds in cities and under interference
- topic: ENG.comms.satellite-communications-and-navigation
- wants: autonomous vehicle and aviation makers
- state: works at toy scale
- worth: speculative: navigation underpins a large share of economic activity; integrity in cities is not met today
- model: fitted
- obstacles: multipath not well modelled (physics/model); needs bounds (design)
- practice: multi-sensor fusion with safety margins
- math: bounds on position error under adversary-free but unknown multipath; certified fusion
- mark: own
- source: prior

### V: Ultra-reliable low-delay links with a stated failure rate below one in a hundred million, shown by design instead of by testing
- topic: ENG.comms.wireless-physical-layer-and-coding
- wants: factory automation, remote surgery, vehicle platooning
- state: stalled
- worth: speculative: promised 5G capability that had little uptake; a proof of failure rate is what testing cannot give
- model: fitted
- obstacles: rare events cannot be measured at that rate (design/testing); channel model uncertainty (physics, outside model)
- practice: over-provisioning
- math: finite-block-length reliability bounds with channel-uncertainty-robust codes
- mark: own
- source: S1

## Impressions
The strongest leaves are where practitioners already blame design: scaling of cell-free networks, interference limits for satellite and automotive radar, and calibrated arrays from cheap parts. Fibre looks weak: the field says current systems are near the limit, so a result would add little. Cognitive radio shows a stalled technology partly killed by economics and by databases, so a proof would not be decisive. Subfield is mature and heavily mathematical already; many leaves are "better bounds" that mostly refine existing practice, so the value of new results is real but incremental in most places. Reliability claims that testing cannot show (very low failure rates) are the clearest case where a guarantee is worth more than tuning. Dollar values are mostly speculative, and I did not look up figures.

## Not covered
Antenna electromagnetic design in detail (physics-heavy), terahertz hardware, quantum and molecular communication, speech and music coding, hearing aids, underwater acoustic networks, and sonar in particular. Searches returned mostly summaries and patents, and I opened no pages in full.
