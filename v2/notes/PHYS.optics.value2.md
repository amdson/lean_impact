# PHYS.optics: Optics and photonics (value pass, round 2)

## Before reading
Optics designs light-guiding chips, lenses, lasers, fibre and wireless links, displays and cameras. The money is in data-centre and long-haul communication, cameras, and displays. Round 1 mostly proposed guarantees for things that already work (robust chips, lens tolerancing). This round asks what the field promised and dropped. From memory, by topic. Integrated photonics: light links between processors on one chip (promised since about 2000, still not in products), on-chip lasers in silicon, optical networks inside a package. Optical computing: all-optical switches and logic gates (the "optical transistor"), all-optical memory and flip-flops, optical packet buffers and optical packet switching, analog optical accelerators. Lasers and nonlinear optics: low-loss waveguides with strong nonlinearity, chip-scale frequency combs. Fibre: all-optical networks with no electronics in the middle (called the "all-optical myth" by critics), nonlinear capacity limit. Metamaterials: plasmonic circuits (dropped for loss), achromatic broadband flat lenses, three-dimensional photonic crystals with a complete band gap (promised in 1987, never made at useful scale or yield). Quantum optics: loss budgets. Displays: holographic displays. Storage: holographic data storage (InPhase, about $100 million, closed 2010-2011). Communication: free-space optical links through air (terrestrial backhaul, high-altitude platforms, satellites), which stayed a niche because of turbulence and pointing. Computational imaging: lensless cameras. Final questions: What has the field given up on? All-optical logic, plasmonic circuits, 3D photonic crystals, holographic storage, optical packet switching. What would it build if a design could be guaranteed correct before it is made? Cascadable optical logic, tuning-free ring-based networks, switch fabrics with nanosecond reconfiguration. What only works when an expert tunes it? Ring-resonator links (thermal tuning loops), coherent free-space terminals (pointing and frequency loops), holographic drives (servo and media recipes).

## Sources
- S1 | https://iopscience.iop.org/article/10.1088/2040-8986/ab0e66 (2019 roadmap on photonic signal processing) | read in full: partly (first two thirds, about 200,000 of 316,000 characters, through a page reader; remaining third not seen) | Bistable cavities trade low power against speed (high-Q is slow); SOA gates need over 100 mA bias, noise figure 5 to 6 dB, no universal optical transistor; interference gates have unstable phase control and under 6 dB contrast; nonlinear gates need 100 MW/cm2 to 1 GW/cm2 against about 10 kW/cm2 wanted; cascaded gates need exact resonance and Q matching and suffer back-reflection; Kerr platforms with strong nonlinearity also have high loss; datacentre targets under 1.5 W per 100 Gb/s, switching under 2 ns, over 1000 ports. Mixed: some design, much materials. | new leaves: 4
- S2 | https://arxiv.org/pdf/1802.01469 (Boriskina et al., "Losses in plasmonics") | read in full: mostly (introduction, sections 2 to 5 and summary read from text; sections 6 and 7 on heat applications not read) | Authors say loss is intrinsic: electron collision damping and Landau damping rise with confinement (strong damping below about 10 nm confinement in gold), "cannot be completely eliminated"; mitigation by geometry (interference, hybrid photonic-plasmonic, passive radiative cooling) is a design question, the floor is physics; use stayed in sensing and heat-assisted recording where loss does not matter. | new leaves: 2
- S3 | https://www.techradar.com/pro/this-obscure-company-couldve-taken-the-storage-market-by-storm-but-building-commercially-viable-holographic-storage-was-simply-a-bridge-too-far | read in full: yes (short news article) | Reported causes: recording medium formulation and material sensitivity, drive motors and laser control not precise enough, control algorithms, unrealistic schedule, then money. Mostly materials and engineering, partly design of the control and coding. | new leaves: 1
- S4 | https://arxiv.org/pdf/1705.10630 (Kaushal and Kaddoum, optical communication in space) | read in full: partly (challenge and inter-satellite sections, future scope and conclusion; not the coding sections line by line) | Turbulence, pointing and tracking, point-ahead angle, Doppler shift (about 7.5 GHz between low and geostationary orbits), acquisition, and platform vibration; mitigation is adaptive optics, tracking loops, coding and diversity. These are described as design and control problems; weather is physics. | new leaves: 2
- S5 | Wan et al. 2025, Nature Reviews Electrical Engineering, "Integrating silicon photonics with CMOS technologies" (https://optoelectronics.ece.ucsb.edu/sites/default/files/2025-11/Wan%202025%20Integrating%20silicon%20photonics%20with%20complementary%20metal%E2%80%93oxide%E2%80%93semiconductor%20technologies.pdf) | read in full: partly (about half, text extracted from the PDF: lasers, trends, electronics and link architecture) | Authors name thermal pathways and manufacturing yield as the near-term bottlenecks; ring modulators need thermal tuning loops; system energy target about 100 fJ per bit with only 10 to 20 fJ for the light source; phase-change materials limited by endurance and wafer-scale uniformity. Mixed design and process. | new leaves: 2
- S6 | Search summaries only: all-optical switching critics (Computerworld "all optical myth"), photonic crystal fabrication reviews (Braun; 2024 two-photon lithography review), free-space optics survey | read in full: no | cascading, no optical buffering or Layer 1 routing; 3D photonic crystals limited by defect-free fabrication at scale | new leaves: 2

## Value leaves
### V: Optical switching fabrics for data centres that reconfigure in nanoseconds across a thousand ports and are scheduled so that traffic is never stranded
- topic: PHYS.optics.fibre-and-optical-communications-physics
- wants: data-centre operators, AI cluster builders (network power and cost)
- state: works at toy scale
- worth: speculative: network is a large share of cluster cost and power; optical circuit switches use no per-packet electronics, so power per port could fall by an order of magnitude, applied to hundreds of billions of dollars of data-centre capital
- model: designed
- obstacles: roadmap targets under 2 ns switching and over 1000 ports and sub-nanosecond clock recovery (S1, design plus device physics); no optical buffer, so the schedule must avoid contention (design question, mathematical); S1 authors name DSP and CMOS limits
- practice: millisecond-scale micro-mirror circuit switches with slowly changing traffic plans; electrical packet switches elsewhere
- math: scheduling and routing theory for networks that reconfigure with a fixed dead time and have no buffers; throughput-optimal schedules with proved delay bounds
- mark: own (with S1 targets)
- source: S1

### V: Cascadable all-optical logic, in which a signal is restored at each stage so that hundreds of stages can be chained
- topic: PHYS.optics.optical-computing
- wants: optical network and processor makers wanting processing without conversion to electrons
- state: abandoned
- worth: speculative: if it worked it would remove electro-optic conversion from routers and from low-latency processing; no sizing in source
- model: designed
- obstacles: S1 (Dong, Hu, Tanabe) attribute failure to no universal optical transistor, noise accumulation from amplifier-based gates, unstable phase control (under 6 dB contrast), nonlinear power needing 10^4 to 10^5 times the on-chip budget, resonance and Q matching in cascades, back-reflection (a mix of design and materials); a patent record cites researchers leaving the field after the 1980s
- practice: single gates demonstrated in the laboratory; everything cascaded is converted to electrons in between
- math: conditions for cascadability (gain, nonlinearity shape, noise margin) as a theorem about an analog gate model; designs with restoration (fan-out and noise margins as in digital logic) and tolerance to fabrication spread
- mark: in source
- source: S1

### V: All-optical memory and flip-flops large enough to buffer packets (millions of bits, not tens of thousands)
- topic: PHYS.optics.optical-computing
- wants: optical routers, low-latency processors
- state: stalled
- worth: speculative: lack of optical buffers is the main argument against all-optical routing
- model: designed
- obstacles: S1 (Tanabe) reports 10^5 bits only in a simple parallel layout; tandem coupling needs exact resonance and Q matching; low power and high speed trade against each other through cavity Q (physics trade-off, design within it); fabrication error
- practice: electronic buffering after conversion; fibre delay loops
- math: buffer architectures that use delay loops and few active devices, with proved loss and size bounds; analysis of power versus speed trade-off in coupled cavity arrays
- mark: in source
- source: S1

### V: Optical links between and inside processors that run at energy per bit below electrical wiring with no tuning loops
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: processor and memory makers, AI accelerator companies
- state: works at toy scale (pluggables ship; in-package optics still limited)
- worth: speculative: S5 targets 100 fJ per bit total with 10 to 20 fJ for the source; memory bandwidth and package pin counts limit large AI systems
- model: designed
- obstacles: thermal pathways, yield, thermal tuning energy (S5; design plus process); rings drift so each needs a heater loop
- practice: heaters and monitor photodiodes tune each ring; wafer-scale burn-in; known-good die
- math: system-level energy bound for a link as a function of device tolerances and temperature range; wavelength-multiplexed link layouts whose tolerance to resonance drift is proved (for example, codes or switching schemes that need no absolute wavelength alignment)
- mark: in source
- source: S5

### V: Free-space optical links that deliver a stated availability through turbulence and pointing error at city and satellite scale
- topic: PHYS.optics.fibre-and-optical-communications-physics
- wants: network operators (backhaul without trenching), satellite constellation operators, rural access
- state: stalled (terrestrial), works at cost (satellite pairs)
- worth: speculative: S4 cites 10 Gb/s class backhaul without digging streets; fibre trenching is a large share of access network cost
- model: fitted (turbulence statistics) with designed coding and control
- obstacles: turbulence fades and pointing error force costly mitigation that keeps the product a niche (patent and S4); point-ahead angle, Doppler (about 7.5 GHz), acquisition and tracking; fog and rain are physics
- practice: margin in link budget, adaptive optics, tracking loops, forward error correction
- math: coding and retransmission schemes with proved throughput under slow fading with delayed feedback; joint tracking-loop and code design with a proved outage probability; routing in time-varying satellite and aerial platform networks
- mark: in source
- source: S4

### V: Holographic data storage with a drive that works in the field: terabyte archival cartridges
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- wants: archival storage buyers (cold data centres, media), the 300 GB cartridge was planned in 2006
- state: abandoned (company closed, assets sold 2012; research continues at large companies)
- worth: speculative: archive storage is a very large and growing market; claimed benefit is long life and parallel readout
- model: fitted (media response)
- obstacles: S3 attributes failure to material sensitivity, medium formulation, motor and laser control precision, control algorithms, and unrealistic schedule (mostly materials and engineering, some design); no root cause is isolated
- practice: tape and disk dominate on price per terabyte
- math: constrained two-dimensional codes and multiplexing schemes with proved capacity under page crosstalk, shrinkage and misalignment; servo design with a guaranteed tolerance
- mark: in source
- source: S3

### V: Flat lenses that are achromatic over the whole visible band at useful aperture
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: phone and car camera makers, headset makers
- state: works at toy scale
- worth: speculative: replaces multi-element lens stacks; camera lens market is tens of billions of dollars a year (see round 1)
- model: designed
- obstacles: a known trade-off between aperture, focal length and bandwidth set by the delay available in thin structures (physics bound, so only designs approaching it are open); fabrication
- practice: single-colour metalenses, computational correction of colour in software
- math: a proved bound on bandwidth-aperture product and a construction that reaches it; computed-optics co-design with the bound
- mark: own
- source: prior

### V: Plasmonic modulators, detectors and circuits that beat dielectric ones at the same loss budget
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: chip and transceiver makers needing compact fast devices
- state: stalled
- worth: speculative: S1 notes a plasmonic-organic modulator at 170 GHz bandwidth, but circuits remain proof of concept
- model: designed (with fitted material parameters)
- obstacles: S2 says loss is intrinsic and rises with confinement (Landau damping), cannot be eliminated; mitigation by geometry and hybrid photonic-plasmonic devices is a design question, the floor is physics; heating (design plus physics)
- practice: use limited to sensing (surface-enhanced Raman) and heat-assisted magnetic recording, where loss is wanted
- math: figure-of-merit bounds for confinement against loss in a general geometry; optimal hybrid structures with a certificate that nothing beats them at given loss
- mark: in source
- source: S2

### V: Three-dimensional photonic crystals with a complete band gap that are made at wafer scale with proved tolerance to defects
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: chip makers, laser and sensor makers (light confinement in all directions)
- state: stalled
- worth: speculative: no number in source; promised since 1987
- model: designed
- obstacles: slow or low-yield fabrication (layer-by-layer, two-photon lithography) and random defects that spoil the gap (reviews summarised in S6; process and design)
- practice: two-dimensional crystals in slabs ship; three-dimensional ones are made one by one
- math: structures whose band gap persists under bounded disorder (certified gap robustness); designs fabricable by a stated process with a topology proof
- mark: in source (summary only)
- source: S6

### V: Coherent optical receivers with simple analog front ends that cut transceiver power below 1.5 W per 100 Gb/s
- topic: PHYS.optics.fibre-and-optical-communications-physics
- wants: data-centre interconnect makers
- state: works at toy scale
- worth: moderate: S1 gives targets (under 1.5 W per 100 Gb/s; predicted 2 W with analog homodyne in 90 nm); transceiver market is tens of billions of dollars
- model: designed
- obstacles: DSP scaling limited by CMOS (S1, physics of chips); optical carrier recovery and sub-nanosecond clock recovery (design)
- practice: digital signal processing in advanced CMOS
- math: loop designs (phase and clock recovery) with proved lock and noise performance under laser linewidth and drift
- mark: in source
- source: S1

### V: Programmable photonic processors with non-volatile weights that stay correct after many reprogramming cycles
- topic: PHYS.optics.optical-computing
- wants: AI hardware makers, microwave photonics
- state: works at toy scale
- worth: speculative: removes holding power in analog optical matrix engines
- model: fitted (material response)
- obstacles: cycling endurance, switching energy, wafer-scale uniformity of phase-change materials (S5, materials and process)
- practice: write-and-check loops on small meshes
- math: write-verify programming algorithms with proved convergence under random write error; error bounds for meshes of variable elements
- mark: in source
- source: S5

## Impressions
The stalled technologies split cleanly. Plasmonics and some all-optical gates are blocked by physics floors (loss grows with confinement; nonlinear power is orders too high), so mathematics can only certify the best possible design. Where mathematics looks decisive: (1) optical circuit-switched networks, where the hard part is scheduling without buffers and the demand side is a large, identifiable purchaser; (2) cascadability theory for analog optical gates, which would say what noise and gain margins make deep logic possible, similar to the digital abstraction that made electronic logic scale; (3) coding and control for free-space links. Holographic storage and 3D photonic crystals were killed mainly by materials and fabrication, so a math result would help only at the edges (codes, robust gaps). Surprise: the roadmap, written by practitioners, states targets as numbers (under 2 ns, over 1000 ports, under 1.5 W per 100 Gb/s), which makes the switching and receiver leaves easy to test against a model.

## Not covered
Lidar, solar and lighting optics, lithography optics, quantum-light sources in detail, optical clocks, the last third of the roadmap (S1), sections 6 and 7 of S2, and the full coding sections of S4. The first-round leaves on robust photonic chips, metasurface aperture, lens certificates and hologram computation were not repeated. I read pages through a fetch tool that summarises, and through extracted text for PDFs, so only S3 was read cover to cover; S2 and S5 were read in large parts.
