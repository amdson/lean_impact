# COMP.networks: Computer networks (value pass)

## Before reading
Computer networks is the field that designs and runs the machinery that moves data: the routing protocols that tie tens of thousands of independently run networks into one internet, the switches and transport protocols inside data centres, the radio networks (Wi-Fi, cellular), the satellite constellations, and the tools operators use to configure and check all of it. Money sits in outages (a single large cloud or backbone failure costs the operator and its customers many millions of dollars an hour, and most outages follow a configuration change), in data-centre capex and power (AI training clusters are limited by the network), and in coverage (satellite internet for places with no cable). Stalled or laboratory-only capabilities I can think of, topic by topic. Network verification: checking a configuration change before it goes live, on real multi-vendor networks; checking latency and throughput, not just reachability. Network configuration synthesis: writing the low-level device settings automatically from a statement of intent. Internet routing: routing policy that provably settles on what its author intended; no oscillation, no accidental stable states ("wedgies"); fast recovery after failures. Transport: multipath transport that is fair to ordinary connections; congestion control that coexists with every other scheme. Data-centre networks: lossless Ethernet (needed for fast remote memory access) without deadlock or congestion spreading; optical packet switching with nanosecond control; topology and traffic scheduling for AI training. Wireless: several Wi-Fi access points transmitting jointly as one big antenna (promised since Wi-Fi 6/7, little in the field); cell-free massive antenna systems (held elsewhere). Satellite: routing across laser links that appear and disappear every few minutes; deep-space delay-tolerant networking with planned contacts. What the field has given up on: formal specs from operators (they do not know what they want), full-network verification from hand-built models, optical packet switching at scale, interdomain routing "correctness" as a designed property. What it would build if a design could be guaranteed correct beforehand: configurations, routing policies and satellite topologies checked against intent before any device is touched. What only works by hand tuning: congestion-control parameters, PFC (pause-frame) thresholds, BGP policy, satellite routing parameters.

## Sources
- S1 | https://conferences.sigcomm.org/hotnets/2025/papers/hotnets25-final13.pdf (Krentsel et al., Google, HotNets 2025, "Towards Accessible Model-Free Verification") | read in full: yes (pdf text extracted and read) | hand-built models of router behaviour never keep up with vendor features and syntax (74% of surveyed operators: tools do not support the protocols they use; Batfish model had 800+ issues in 7 years; 1500 production configs all failed parsing in 2025); multi-vendor interaction bugs invisible to a single reference model; this is a modelling-fidelity and design question, not physics | new leaves: 3
- S2 | https://www.net.in.tum.de/fileadmin/TUM/NET/NET-2025-11-3/NET-2025-11-3_05.pdf (Gassner and Petri, TUM, 2025, congestion control for Multipath QUIC) | read in full: yes | the multipath QUIC draft (13 revisions since 2017) still runs one standard congestion controller per path, which is unfair between paths and harms single-path competitors; coupled controllers from MPTCP (LIA, OLIA) have their own flaws (flappiness, slow reaction); a design question | new leaves: 1
- S3 | https://arxiv.org/pdf/2302.05298 (survey, Optical Switching Data Center Networks: Understanding Techniques and Challenges) | read in full: partly (challenges section, abstract and conclusion read; technology sections skimmed) | nanosecond switch control must run per switch not network-wide; no optical memory so contending packets are dropped, none of the proposed fixes practical at scale; clock recovery takes hundreds of nanoseconds; optics and networking communities solve different halves; mix of design and device physics | new leaves: 1
- S4 | https://blog.apnic.net/2019/09/19/why-is-securing-bgp-just-so-damn-hard/ (Geoff Huston, 2019) | read in full: mostly (first 100,000 of 120,000 characters, via fetch tool) | routing is relayed rumour, relative to each observer, can have several stable states contrary to policy writers' intent; nobody knows how to specify "correct routing"; no reference data; mix of design and governance. Only the non-adversarial part (correctness, specification, multiple stable states) is used here; the security part is excluded | new leaves: 1
- S5 | https://arxiv.org/html/2406.05078v1 (Enhancing LEO mega-constellations with inter-satellite links: vision and challenges, 2024) | read in full: yes (via fetch tool summary of the whole page) | dynamic topology makes routing hard; flooding state causes long convergence; constellation design ignores laser links; link assignment is a huge binary optimisation; laser acquisition and pointing time is physics | new leaves: 1
- S6 | https://ar5iv.labs.arxiv.org/html/2310.07646 (LEO satellite networking relaunched: survey, 2023) | read in full: partly (first 100,000 of 129,000 characters) | IP used as-is could cut usability under 20%; BGP degrades under link intermittency; geographic routing breaks at polar seams; constellations are proprietary and incompatible; mostly design | new leaves: 1
- S7 | web search summaries only (Config2Spec, Propane/AT, NetComplete) | read in full: no | operators will not write formal specifications and often do not know what they want; operators think in roles, synthesisers in concrete topologies; output hard to trust | new leaves: 1
- S8 | web search summaries only (arXiv 2302.03337 hyperscale Ethernet and RDMA; Microsoft deadlock papers) | read in full: no | pause-based flow control spreads congestion trees and can deadlock; two of eight traffic classes usable for lossless traffic | new leaves: 1
- S9 | web search summaries only (Wi-Fi 7 multi-AP surveys) | read in full: no | tight inter-AP synchronisation and channel-sounding overhead | new leaves: 1

## Value leaves
### V: Checking a configuration change on a large multi-vendor production network before it goes live, so that the common cause of big outages (a change that breaks reachability or routing) is caught in advance
- topic: COMP.networks.network-verification
- wants: operators of backbones, cloud networks, large enterprises and ISPs (Internet service providers)
- state: stalled
- worth: speculative: most large outages follow configuration changes and cost the operator and customers millions of dollars an hour; a method that works on real devices would be in every large operator's change process
- model: designed
- obstacles: the model of each vendor's router software must be hand-written and never keeps up (design question; Google reports its own 2017-2021 attempt failed and 1500 production configurations all failed to parse, S1; the authors attribute failure to reliance on hand-crafted models); bugs from interaction between two vendors' software are invisible to any single reference model (design question, S1); timing-dependent behaviour and "any k link failures" search blow up (design / computation)
- practice: pre-deployment emulation of vendor software images in containers (Google prototype, 30 routers converged in about 3 minutes, 1000 devices on 17 machines), canary rollouts, staged changes, human review; exhaustive guarantees are not delivered
- math: a verification method whose guarantees are stated over a precisely specified, small, composable core (for example protocol semantics as abstract convergent systems, with emulation supplying only the vendor-specific parts) and a way to cover all failure scenarios without enumerating them
- mark: in source
- source: S1

### V: Checking latency, throughput and congestion (not only reachability) of a network design for all allowed demands before building or changing it
- topic: COMP.networks.network-verification
- wants: cloud and carrier operators; AI cluster builders
- state: works at toy scale
- worth: speculative: S1 notes many outages are performance bugs, not reachability bugs; capacity headroom is a large share of network cost, so provable headroom lets operators run networks hotter
- model: designed
- obstacles: emulation cannot explore the whole demand space; symbolic performance models exist only for constrained workloads (S1; design question)
- practice: load tests, traffic replays, over-provisioning
- math: bounds on queue and delay behaviour over whole families of demand patterns that compose across the network
- mark: in source
- source: S1

### V: Writing network behaviour as high-level intent and having correct device configurations produced automatically that operators actually trust and use
- topic: INF-19
- wants: network operators and cloud providers
- state: stalled
- worth: speculative: configuration errors are the main cause of network outages; networks run thousands of changes a day (S1)
- model: designed
- obstacles: operators will not write formal specifications and often do not know what they want (Config2Spec authors, S7; partly a human question, partly design of specification languages); synthesisers work on concrete topologies while operators think in roles (Propane/AT authors, S7; design question); synthesised output is hard to interpret or trust, and rollout of a network-wide change is itself risky (S7)
- practice: template-based automation and scripts, with human review; intent products exist but intents are partial
- math: specification languages and synthesis procedures that work on role-level patterns, with guaranteed safe step-by-step transition between old and new configuration
- mark: in source
- source: S7

### V: Internet-scale routing policy that provably settles on the outcome its author intended, with no oscillation, no unintended stable state and bounded recovery time after failures
- topic: COMP.networks.internet-routing-and-measurement
- wants: network operators, everyone who depends on routing staying up
- state: stalled
- worth: speculative: routing leaks and misconfigurations cause regional outages for millions of users several times a year; no figure checked
- model: designed
- obstacles: each of tens of thousands of networks sets local policy privately, interactions create several stable states, some contrary to what the writer intended ("route pinning"), and nobody has a definition of "correct routing" to audit against (Huston, S4; Gao, Rexford and colleagues' 2004 HotNets paper, seen only as a search summary, says policy brings oscillation); partly design, partly governance
- practice: local sanity filters and monitoring; convergence guaranteed only under restrictive business-relationship rules (Gao-Rexford conditions) that real networks violate
- math: conditions on local policies, checkable by each network alone without disclosing it, that guarantee a unique stable state and fast convergence
- mark: in source
- source: S4

### V: Multipath transport (a connection using Wi-Fi and cellular, or several network paths, at once) that is fair to ordinary connections by construction
- topic: ACM-network-protocols
- wants: phone and device makers, content providers, satellite and mobile operators
- state: stalled
- worth: speculative: higher throughput and no dropped connection when a phone moves between networks; hard to price, large user-experience value on billions of phones
- model: designed
- obstacles: the standard draft (13 revisions since 2017) uses one controller per path, unfair between paths and harming single-path flows; coupled controllers fix this but flap or react slowly; shared-bottleneck detection is a heuristic (S2; the authors call it a design shortfall)
- practice: multipath TCP deployed by a few vendors for specific uses, tuned by trial; fairness shown by simulation
- math: a congestion-control law for coupled paths with proved fairness to single-path flows, convergence and no flapping, valid with unknown shared bottlenecks
- mark: in source
- source: S2

### V: Lossless Ethernet at data-centre scale (needed for fast remote memory access and AI training traffic) that never deadlocks or spreads congestion across the network
- topic: COMP.networks.data-centre-networks
- wants: cloud operators and AI cluster operators
- state: works at cost
- worth: speculative: AI clusters spend a large share of cost on networking and idle waiting for it; removing the need to over-provision and tune is worth hundreds of millions of dollars per large cluster
- model: designed
- obstacles: pause-based flow control can create cycles that freeze traffic, and congestion trees jam innocent flows; only two of eight traffic classes usable (S8 search summaries, Microsoft and the 2023 hyperscale Ethernet paper; authors see it as design of the protocol and routing)
- practice: hand-tuned pause thresholds, deadlock-free routing restrictions, watchdogs, careful topology
- math: flow-control and routing rules proved free of cyclic waiting and of congestion spreading under any failure pattern
- mark: in source
- source: S8

### V: Optical packet switching in data centres, so that switches route light directly at nanosecond speed with no conversion to electronics
- topic: COMP.networks.data-centre-networks
- wants: cloud and AI operators (power and cost of switching)
- state: works at toy scale
- worth: speculative: switching is a growing share of data-centre power; slow optical circuit switches (not packet) are already deployed (Google, S3 search results), packet-level is the stalled part
- model: designed
- obstacles: control must be computed per switch in nanoseconds; no optical memory so contending packets are dropped and no remedy (wavelength conversion, delay lines, deflection routing) is practical at scale; receivers need hundreds of nanoseconds to lock the clock (S3; the survey says optics and networking communities each solve half; the last two are device physics, the control and scheduling part is design)
- practice: slow circuit switching with scheduled traffic, edge buffering
- math: schedules and topologies that deliver contention-free routing with proved throughput under bursty demand using only edge buffers
- mark: in source
- source: S3

### V: Routing for low-Earth-orbit satellite constellations that stays stable and low-latency while laser links come and go, with topology and routing designed together
- topic: COMP.networks.satellite-and-space-networking
- wants: satellite operators, remote communities, airlines, ships
- state: works at toy scale
- worth: speculative: satellite internet is a multi-billion-dollar-a-year market; reliable low latency over the constellation is still listed as an open challenge (S6), and ordinary internet protocols could cut usability under 20% (S6)
- model: designed
- obstacles: topology changes every few minutes; flooding state causes slow convergence; geographic routing breaks at polar seams; link assignment is a huge binary optimisation (S5; mostly design); laser pointing and acquisition time and interference are physics (S5); constellations are proprietary and incompatible (S6)
- practice: operators run proprietary routing with centralised control; published information is limited
- math: topology and link schedules chosen so that routes are predictable in advance, with proved delay and capacity bounds under satellite failures
- mark: in source
- source: S5, S6

### V: Several Wi-Fi access points acting together as one large antenna in ordinary homes and offices (joint transmission, coordinated beamforming)
- topic: COMP.networks.wireless-and-mobile-networking
- wants: homes, offices, venues, equipment makers
- state: stalled
- worth: speculative: Wi-Fi carries most traffic in homes and offices; coordinated access points would remove dead spots and interference in dense buildings
- model: designed
- obstacles: tight synchronisation between independently placed access points and channel-sounding overhead (Wi-Fi 7 review, S9, search summary; partly hardware timing, partly protocol design); performance depends on whether the setting is interference- or noise-limited and on unlicensed spectrum use, so designers cannot predict gain (S9)
- practice: manual channel planning, mesh products with vendor tuning
- math: coordination rules with proved gain and overhead bounds without tight timing, choosing between modes by measured conditions
- mark: in source
- source: S9

### V: Delay-tolerant data networking for the Moon and deep space with contact schedules planned so that data delivery and storage are guaranteed
- topic: COMP.networks.satellite-and-space-networking
- wants: space agencies, commercial lunar operators
- state: works at toy scale
- worth: speculative: lunar and Mars programmes will need relay networks; each lost or late data return is mission value
- model: designed
- obstacles: the search found only that network management of delay-tolerant networks is a challenge (APL, 2011 summary); the software is operating on the space station; planning large contact schedules across many operators is not described in the sources I read (design question, unsupported by a source)
- practice: hand-built contact plans by mission operations staff
- math: contact-schedule and storage allocation procedures with proved delivery within deadlines under link failures
- mark: own
- source: prior

## Impressions
The strongest signal from the reading is that the field's stalled technologies are blamed by the field itself on models and specifications, not on physics. The Google operators say verification stalled because hand-written models cannot keep up with vendor software; the configuration synthesis people say operators cannot state intent; the routing people say nobody can state what correct routing is. A result here would be most decisive where it supplies a small, exact specification that composes (interdomain routing policy conditions, fair coupled congestion control, deadlock-free flow control) and least decisive for verification of vendor software, where the Google authors conclude the answer is to stop modelling and emulate. Optical packet switching and laser pointing are partly physics. Surprise: Google's optical circuit switches are in production, so the stalled part is only the packet-speed version. The first round probably recorded guarantees added on top of working systems; the leaves here are mostly capabilities that are not reliably available (verification on real networks, trusted synthesis, fair multipath, lossless fabrics).

## Not covered
Security and privacy (excluded, including origin validation and path validation for routing). Cellular radio access internals and 6G (held in ENG.comms). Content delivery, video streaming and adaptive bitrate (topic INF-20, held partly in INF-12). Network measurement and topology inference. Time synchronisation. Pages not opened in full: Wi-Fi, lossless Ethernet, configuration synthesis (search summaries only); no post-mortem on satellite or optical programmes beyond the two surveys.
