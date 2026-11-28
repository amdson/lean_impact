# ENG.aerospace: Aerospace engineering (value pass)

## Before reading
Aerospace engineering designs aircraft, spacecraft, launchers and the air traffic system around them. Its money lies in airline fuel and maintenance (fuel is a quarter or more of airline cost), in development and certification cost (a new airliner costs billions, much of it in proof by test), in launch cost, and in what space assets earn (communications, observation). Before searching, here is what I could think of that was promised and then stalled, abandoned or lab-only, topic by topic. Aerodynamic design: supersonic passenger flight over land; flow control that spends less energy than it saves; hypersonic air-breathing engines. Aircraft structures: composite airframes certified with much less physical testing than the present pyramid of tests. Flight control and avionics: electric vertical-take-off aircraft (air taxis) that pass certification. Spacecraft: robots that capture tumbling debris; satellites that repair or assemble each other; swarms of spacecraft flying as one telescope; space solar power. Launch and trajectories: landing on the Moon or Mars at a chosen spot with hazards avoided. Air traffic: dense unmanned traffic. Deployable structures: large structures assembled in orbit. Method note: in a first step no web page could be opened and I wrote the note from search summaries. In a second step (network widened) I read four pages (S9 to S12 below), revised the note and added leaves; corrections are stated in the obstacles lines. S1 to S8 are still search summaries only. Several attempts to read more (a PubMed Central page behind a human-check wall, Springer pages redirecting to a blocked login host, a core.ac.uk file refusing access) were not worked around.

## Sources
- S1 | search summaries on supersonic flight (https://jalopnik.com/what-the-hell-happened-to-supersonic-passenger-flights-1849717381, https://www.nationalgeographic.com/science/article/supersonic-flight-jets-nasa-boom, a Cranfield thesis) | read in full: no (fetch blocked) | writers say the boom (and the 1973 US ban on overland supersonic flight), fuel use, and Concorde economics stopped it; NASA's X-59 tries a low-boom shape; a German Aerospace Center researcher doubts shaping handles the intense booms from acceleration; mostly a design question plus regulation | new leaves: 1
- S2 | https://www.bristol.ac.uk/research/groups/ndt/projects/certest_certification_for_design_reshaping_the/ and https://aerospaceamerica.aiaa.org/departments/the-case-for-more-virtual-testing/ | read in full: no (fetch blocked) | authors say the building block approach (a pyramid of coupon, element and component tests) has severe limits: cost, time to market, inability to predict limit states, and it holds back innovative composite use; virtual testing is not yet used on a large scale in type certification; modelling question | new leaves: 1
- S3 | https://www.mdpi.com/2226-4310/12/9/819 and the NASA ISAM State of Play reports (https://ntrs.nasa.gov/api/citations/20240012414/downloads/ISAM_State_of_Play_2024_final.pdf) | read in full: no (fetch blocked) | authors say precise safe manipulation in microgravity, autonomy, standard interfaces, remote verification and policy barriers keep servicing and assembly from being routine; mixed | new leaves: 1
- S4 | https://arxiv.org/pdf/2311.06482 and https://www-live.dfki.de/fileadmin/user_upload/import/7941_GNC_architecture_for_robotic_capture-MJankovic.pdf | read in full: no (fetch blocked) | authors say tumbling, unknown target mass and friction, appendages creating moving keep-out zones, and unreliable vision stop debris capture; shown in laboratory only; design and control question | new leaves: 1
- S5 | search summaries on scramjets (https://arxiv.org/pdf/2405.17671, https://arxiv.org/pdf/2101.12385, https://www.mdpi.com/2226-4310/12/6/503) | read in full: no (fetch blocked) | authors say the inlet unstarts when combustion heat disturbs the flow, margins are narrow, mixing time is milliseconds, onset is poorly predicted, flight tests cannot reproduce conditions so CFD is the main tool; X-43A and X-51A had unexpected failures; physics and modelling | new leaves: 1
- S6 | search summaries on air taxis (https://aviationtoday.com/2021/05/24/evtol-certification-now-challenges-still-lie-ahead, https://www.icas.org/icas_archive/ICAS2020/data/papers/ICAS2020_0231_paper.pdf, Gulf News) | read in full: no (fetch blocked) | sources say certification of new configurations (distributed electric propulsion, fly-by-wire, automation, high voltage, noise) is the bottleneck, plus battery energy density and noise; regulatory and design | new leaves: 1
- S7 | NASA, Boeing, NATO summaries on active flow control (https://ntrs.nasa.gov/citations/20220006728, https://www.sto.nato.int/publications/STO Meeting Proceedings/STO-MP-AVT-324/MP-AVT-324-11.pdf) | read in full: no (fetch blocked) | authors say the power an on-board system needs is a strong barrier, conventional high-lift devices improved, a Boeing-led NASA study found about 0.1 percent block-fuel saving from slat-region control, integration and reliability open; design and economics | new leaves: 1
- S8 | NASA landing technology pages (https://ntrs.nasa.gov/citations/20160014508, https://www.nasa.gov/centers-and-facilities/johnson/nasa-advances-precision-landing-technology-with-field-test-at-kennedy/) | read in full: no (fetch blocked) | NASA says terrain-relative navigation gives landing within tens of metres, lidar hazard detection signal strength on lunar and Martian surfaces is not fully known, onboard computing was a constraint; partly experiment | new leaves: 1
- S9 | https://arxiv.org/pdf/2101.12385 (Liu et al., method to increase thrust of high Mach number scramjets, Chinese Academy of Sciences) | read in full: abstract, introduction, conclusions; middle theory sections skimmed | authors say engine unstart has not been resolved; unstart happens when a shock wave from combustion is faster than the flow in the isolator; they propose the Chapman-Jouguet detonation velocity (strongest combustion shock in theory) as the stable operating boundary, claim theory agrees with existing experiments, and say at high Mach number there is margin for more fuel; HyShot II tests showed unstart near equivalence ratio 1.0; physics and modelling | new leaves: 0 (corrected the scramjet leaf)
- S10 | https://arxiv.org/pdf/2311.06482 (Aghili, autonomous robots for active removal of orbital debris, Canadian Space Agency) | read in full: abstract, introduction, conclusion; derivations skimmed | author says vision-guided capture is hard because vision is undependable, environments are uncertain and constraints many; he shows an optimal-control, self-tuning method with recovery when vision is blocked, capturing a tumbling and drifting target on a two-arm laboratory testbed; control design, laboratory only | new leaves: 0 (corrected the debris leaf)
- S11 | https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2023.1109131/full (Virginia Tech, BORG gigatruss assembly trade study) | read in full: introduction, conclusion and background; trade-study body skimmed | authors say no large-scale robotic truss assembly has flown, other missions are mostly teleoperated, and the key research needs are modular design for scalable repeated structures, local metrology (a global system is impractical), collaboration of different robots, structural damage detection, and confidence in autonomy; servicing is hard unless parts are assembled at component level; design and engineering | new leaves: 2 (and corrected the assembly leaf)
- S12 | https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2021.686723/full (survey of robotic manipulation and capture in space) | read in full: introduction, conclusion and the passages on open difficulties found by keyword; the technical body only skimmed | authors say capturing tumbling non-cooperative targets is very challenging, contact modelling is still challenging, relative-navigation loss is a catastrophic hazard to be addressed before routine deployment, telerobotic capture is hampered by delay and limited view, and large space robots cannot be tested in real 3D on the ground; design, modelling and verification | new leaves: 2
- Two leaves (formation flying telescope, space solar power) are my own, no search.

## Value leaves
### V: Passenger aircraft that fly supersonic over land, with a boom (including the harder boom during acceleration) quiet enough to be allowed
- topic: ENG.aerospace.aerodynamic-design
- wants: airlines and business-jet operators; long-distance travellers
- state: stalled
- worth: speculative: Concorde-class flight halved long-haul times and has been absent since 2003; supersonic jets burn up to several times the fuel of conventional ones (S1)
- model: designed
- obstacles: the boom and the overland ban; fuel burn; a researcher cited in S1 doubts X-59-style shaping covers acceleration booms. Mostly a design question (the shape-to-boom mapping), with regulation and economics beside it.
- practice: NASA's X-59 flight tests; wind-tunnel and CFD shaping; Mach cutoff routing
- math: an aircraft-shape-to-ground-pressure-signature map with a proved bound that holds through the whole climb, turn and acceleration, and a shape construction that meets it
- mark: in source
- source: S1

### V: Composite airframes certified with a small fraction of today's physical test pyramid, on the strength of validated computation
- topic: ENG.aerospace.aircraft-structures-and-aeroelasticity
- wants: aircraft makers, regulators, suppliers
- state: stalled
- worth: speculative: S2 authors say the pyramid is costly and time consuming and constrains innovation; a new aircraft programme's certification test cost runs to a large share of development
- model: fitted
- obstacles: failure starts at the fibre and resin scale and limit states are hard to predict; virtual testing is not yet used on a large scale in type certification (S2). Modelling question; materials data are fitted.
- practice: building block approach, thousands of coupons, then component and full-scale tests
- math: error bounds that carry from a validated small-scale model to a large structure, in the multi-scale model, with the bound accepted as a certificate
- mark: in source
- source: S2

### V: A hypersonic air-breathing engine that cannot unstart, with margin built in rather than found in test
- topic: ENG.aerospace.aerodynamic-design
- wants: defence and civil high-speed flight; cheap access to space
- state: stalled
- worth: speculative: scramjets would give air-breathing flight above Mach 5; none is in service after decades
- model: designed
- obstacles: unstart triggered by combustion heat, narrow margin, millisecond mixing, onset hard to predict, flight testing cannot reproduce conditions (S5). S9 (read in part) says the problem is unresolved but proposes a theory boundary: stable if the isolator flow is faster than the Chapman-Jouguet detonation speed of the combustion products, which would mean a design rule exists in outline, tested only against existing experiments; it also says high Mach engines have spare margin. Physics and modelling; control of the margin is a design question.
- practice: short ground tests, CFD, flight demonstrators with failures
- math: prove or refute the proposed boundary (isolator speed above the Chapman-Jouguet speed) for realistic three-dimensional inlets and give a controller that stays inside it
- mark: in source
- source: S5, S9

### V: Air taxis (electric vertical take-off aircraft) whose hover-to-cruise flight control is proved safe across failures, making certification quick
- topic: ENG.aerospace.flight-control-and-avionics
- wants: operators of urban and regional air mobility; the makers
- state: stalled
- worth: speculative: several firms have raised billions yet none had certification on schedule (S6 sources)
- model: designed
- obstacles: new configurations fall outside existing rules, distributed electric propulsion, automation, battery and noise (S6); regulatory, with the flight-control certificate a design question. Overlaps held V-075 and V-082.
- practice: flight test campaigns, special conditions, long approval negotiations
- math: a controller guaranteed stable through all transition phases and rotor failures, with the proof accepted as certification evidence
- mark: in source
- source: S6

### V: Active flow control on airliner wings that saves more energy than the system spends
- topic: ENG.aerospace.aerodynamic-design
- wants: airliner makers, airlines
- state: abandoned
- worth: speculative: a Boeing-led NASA study (S7) found about 0.1 percent block-fuel saving in the slat region, so the payoff would have to come from a better design
- model: designed
- obstacles: S7 authors say power and system weight are a strong barrier, conventional high-lift devices improved, integration and reliability open. Design (net-energy accounting and actuator placement) and economics.
- practice: research and military aircraft only; blowing and synthetic jets
- math: optimal actuator placement and schedule with a proved net energy gain, or a proof that none exists for a given wing family
- mark: in source
- source: S7

### V: Servicing spacecraft that capture a tumbling, non-cooperating object (dead satellite, rocket stage) and bring it down or repair it
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: satellite operators, space-traffic managers
- state: works at toy scale
- worth: speculative: debris removal is widely cited as needed for orbital safety; demonstrated in laboratories only (S4)
- model: designed
- obstacles: tumbling, unknown mass and friction, appendages creating moving no-go zones, unreliable vision (S4). S10 (read in part) shows a self-tuning optimal controller capturing a tumbling, drifting laboratory target while the vision is partly blocked, so a laboratory solution exists; S12 (read in part) adds that contact modelling is still hard and loss of relative navigation is a catastrophic hazard. Design and control; the gap is from laboratory to orbit.
- practice: laboratory arms and nets; cooperative targets with grapple fixtures
- math: a capture and detumble policy with a guarantee under bounded uncertainty in the target's mass and spin
- mark: in source
- source: S4, S10, S12

### V: Large space structures (telescopes, antennas, stations) built from standard modules by robots in orbit, with no person on site
- topic: ENG.aerospace.deployable-and-lightweight-structures
- wants: space agencies, telescope builders
- state: stalled
- worth: speculative: apertures bigger than any launch fairing; the 2022 editorial predicting in-space manufacturing soon has not aged well (S3 summary)
- model: designed
- obstacles: safe precise manipulation in microgravity, autonomy, standard interfaces, remote verification, policy (S3). S11 (read in part) adds: no large-scale robotic truss assembly has flown, the ISS is the only host of assembly demonstrations, and the needs are modular design, local metrology, different robots working together, damage detection and confidence in autonomy. Mixed; interface and verification are design questions.
- practice: robotic arms on the space station, tele-operated demonstrations
- math: a module-and-interface design with a proof that a robot can always complete assembly from any admissible start
- mark: in source
- source: S3, S11

### V: Lunar and Martian landers that pick a safe spot and reach it, with a stated probability of success under sensor uncertainty
- topic: ENG.aerospace.launch-vehicles-and-trajectories
- wants: space agencies and lander companies
- state: works at cost
- worth: speculative: landing near resources or a base requires tens-of-metres accuracy and hazard avoidance
- model: designed
- obstacles: how much lidar signal returns from dark lunar and Martian soil is not fully known; onboard computing limited (S8). Partly physics and experiment; the decision logic is a design question. Overlaps held V-079.
- practice: terrain-relative navigation (flown on Mars 2020), field tests through 2026
- math: a guidance law with a proved landing probability from the sensor's detection-miss rate
- mark: in source
- source: S8

### V: Swarms of spacecraft flying as one giant telescope or antenna with sub-millimetre relative position
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: astronomers, communications operators
- state: works at toy scale
- worth: speculative: a distributed aperture would out-resolve any single mirror; formation flight is shown at small scale only
- model: designed
- obstacles: relative sensing, fuel use for position keeping, control of many bodies; no source read; my view is that fuel-optimal formation design is a mathematical question.
- practice: pairs of spacecraft, starshade studies, ground-testbeds
- math: formation trajectories and controllers with a proved fuel bound and collision avoidance
- mark: own
- source: prior

### V: Space solar power stations, with thousands of lightweight elements phased and kept aligned by design
- topic: ENG.aerospace.deployable-and-lightweight-structures
- wants: energy buyers; space agencies
- state: stalled
- worth: speculative: gigawatt-class continuous power from orbit; never built beyond tests
- model: designed
- obstacles: mass per area, assembly, in-orbit alignment and cost; no source read; part design (structure and phasing), part launch cost.
- practice: small ground and orbital demonstrators
- math: a distributed alignment scheme with a proved bound on pointing error from local sensing only
- mark: own
- source: prior

### V: Large trusses assembled from many struts to a stated precision with no global measurement system, because errors are corrected locally as they appear
- topic: ENG.aerospace.deployable-and-lightweight-structures
- wants: builders of large antennas, telescopes and habitats in orbit
- state: works at toy scale
- worth: speculative: needed before gigatruss-scale structures can be built; none flown (S11)
- model: designed
- obstacles: S11 (read in part) says a global metrology system is impractical, errors accumulate across the truss, and correcting small errors strut by strut is hard to implement; damage detection is needed both during and after assembly. Design question (assembly sequence and local sensing).
- practice: component-level assembly on the ground; deployable trusses folded for launch
- math: an assembly sequence and local-sensing rule with a proved bound on accumulated shape error
- mark: in source
- source: S11

### V: Relative navigation to a non-cooperative spacecraft that cannot fail catastrophically, with a proved safe fallback when sensing is lost
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: servicing and debris-removal operators, space-traffic insurers
- state: works at toy scale
- worth: speculative: S12 calls loss of relative navigation a catastrophic hazard to be solved before routine deployment
- model: designed
- obstacles: S12 (read in part) names it; S10 (read in part) shows recovery from temporary vision blockage in a laboratory; undependable vision and uncertain targets. Design and control question.
- practice: cooperative targets with markers; ground operators in the loop where delay allows
- math: an estimator-plus-fallback pair with a proved collision-free outcome for any sensing dropout up to a stated length
- mark: in source
- source: S12

### V: Large space robots proved to work before launch, though they cannot be tested in real three-dimensional motion on Earth
- topic: ENG.aerospace.deployable-and-lightweight-structures
- wants: space agencies and commercial servicing firms
- state: stalled
- worth: speculative: ground testing is the main gate to flight; S12 says long lightweight robots built for microgravity cannot do real 3D operations on the ground
- model: designed
- obstacles: S12 (read in part) says verification of large space robots on the ground is challenging, agencies built special facilities; testing is physics-limited, so a validated model is the only route. Modelling and verification question.
- practice: air-bearing tables, hardware-in-the-loop facilities, partial-motion tests
- math: error bounds that carry validated partial-gravity tests to the full microgravity case
- mark: in source
- source: S12

### V: Satellites designed from the start to be repaired, refuelled and upgraded by robots, with standard grapple points and interfaces
- topic: ENG.aerospace.spacecraft-design-and-attitude-control
- wants: satellite operators; servicing firms
- state: stalled
- worth: speculative: most satellites are non-cooperative targets because they were not built to be serviced (S10, S12 introductions)
- model: designed
- obstacles: cost and mass of interfaces, no common standard, operators' incentives; S3 summaries name standard interfaces as a need. Mostly design and economics; my own framing as a design-rule leaf.
- practice: disposable satellites; a few purpose-built servicing demonstrations
- math: none seen
- mark: own
- source: S3

## Impressions
The second step read four pages (S9 to S12). It showed that a laboratory solution exists for tumbling-target capture (S10) and that a candidate design rule for scramjet unstart exists (S9), so those leaves are about proof and scale-up, and that assembly in orbit lacks a flown demonstration (S11). Where authors name a cause, it is often the model: failure prediction at fibre scale for composites, unstart onset for scramjets, net energy for flow control, boom during acceleration for supersonic flight. Certification by analysis (S2) and a certificate for hover-to-cruise flight control look the most mathematics-ready, since a validated error bound is exactly what the regulator lacks. Debris capture and in-orbit assembly depend on robust control and also on cost and policy. Scramjets and flow control are mostly physics and economics and a result would help only part of the way.

## Not covered
S1 to S8 not opened. Four pages read in the second step (fewer than the five or six aimed at); sources for composite certification (Bristol CERTEST, Springer survey), air-taxi challenges (a PubMed Central review) and low-boom design could not be opened, so those leaves still rest on search summaries. Four further searches in the second step. Not searched: airport capacity beyond held leaves, hydrogen-fuelled aircraft, reusable launcher guidance beyond landing, aeroelastic design for very flexible wings.
