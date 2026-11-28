# ENG.aerospace: Aerospace engineering (value pass)

## Before reading
Aerospace engineering designs aircraft, spacecraft, launchers and the air traffic system around them. Its money lies in airline fuel and maintenance (fuel is a quarter or more of airline cost), in development and certification cost (a new airliner costs billions, much of it in proof by test), in launch cost, and in what space assets earn (communications, observation). Before searching, here is what I could think of that was promised and then stalled, abandoned or lab-only, topic by topic. Aerodynamic design: supersonic passenger flight over land; flow control that spends less energy than it saves; hypersonic air-breathing engines. Aircraft structures: composite airframes certified with much less physical testing than the present pyramid of tests. Flight control and avionics: electric vertical-take-off aircraft (air taxis) that pass certification. Spacecraft: robots that capture tumbling debris; satellites that repair or assemble each other; swarms of spacecraft flying as one telescope; space solar power. Launch and trajectories: landing on the Moon or Mars at a chosen spot with hazards avoided. Air traffic: dense unmanned traffic. Deployable structures: large structures assembled in orbit. Honest limit of this note: no web page could be opened in this session (the network blocked every fetch), so everything rests on search summaries and I read no page in full.

## Sources
- S1 | search summaries on supersonic flight (https://jalopnik.com/what-the-hell-happened-to-supersonic-passenger-flights-1849717381, https://www.nationalgeographic.com/science/article/supersonic-flight-jets-nasa-boom, a Cranfield thesis) | read in full: no (fetch blocked) | writers say the boom (and the 1973 US ban on overland supersonic flight), fuel use, and Concorde economics stopped it; NASA's X-59 tries a low-boom shape; a German Aerospace Center researcher doubts shaping handles the intense booms from acceleration; mostly a design question plus regulation | new leaves: 1
- S2 | https://www.bristol.ac.uk/research/groups/ndt/projects/certest_certification_for_design_reshaping_the/ and https://aerospaceamerica.aiaa.org/departments/the-case-for-more-virtual-testing/ | read in full: no (fetch blocked) | authors say the building block approach (a pyramid of coupon, element and component tests) has severe limits: cost, time to market, inability to predict limit states, and it holds back innovative composite use; virtual testing is not yet used on a large scale in type certification; modelling question | new leaves: 1
- S3 | https://www.mdpi.com/2226-4310/12/9/819 and the NASA ISAM State of Play reports (https://ntrs.nasa.gov/api/citations/20240012414/downloads/ISAM_State_of_Play_2024_final.pdf) | read in full: no (fetch blocked) | authors say precise safe manipulation in microgravity, autonomy, standard interfaces, remote verification and policy barriers keep servicing and assembly from being routine; mixed | new leaves: 1
- S4 | https://arxiv.org/pdf/2311.06482 and https://www-live.dfki.de/fileadmin/user_upload/import/7941_GNC_architecture_for_robotic_capture-MJankovic.pdf | read in full: no (fetch blocked) | authors say tumbling, unknown target mass and friction, appendages creating moving keep-out zones, and unreliable vision stop debris capture; shown in laboratory only; design and control question | new leaves: 1
- S5 | search summaries on scramjets (https://arxiv.org/pdf/2405.17671, https://arxiv.org/pdf/2101.12385, https://www.mdpi.com/2226-4310/12/6/503) | read in full: no (fetch blocked) | authors say the inlet unstarts when combustion heat disturbs the flow, margins are narrow, mixing time is milliseconds, onset is poorly predicted, flight tests cannot reproduce conditions so CFD is the main tool; X-43A and X-51A had unexpected failures; physics and modelling | new leaves: 1
- S6 | search summaries on air taxis (https://aviationtoday.com/2021/05/24/evtol-certification-now-challenges-still-lie-ahead, https://www.icas.org/icas_archive/ICAS2020/data/papers/ICAS2020_0231_paper.pdf, Gulf News) | read in full: no (fetch blocked) | sources say certification of new configurations (distributed electric propulsion, fly-by-wire, automation, high voltage, noise) is the bottleneck, plus battery energy density and noise; regulatory and design | new leaves: 1
- S7 | NASA, Boeing, NATO summaries on active flow control (https://ntrs.nasa.gov/citations/20220006728, https://www.sto.nato.int/publications/STO Meeting Proceedings/STO-MP-AVT-324/MP-AVT-324-11.pdf) | read in full: no (fetch blocked) | authors say the power an on-board system needs is a strong barrier, conventional high-lift devices improved, a Boeing-led NASA study found about 0.1 percent block-fuel saving from slat-region control, integration and reliability open; design and economics | new leaves: 1
- S8 | NASA landing technology pages (https://ntrs.nasa.gov/citations/20160014508, https://www.nasa.gov/centers-and-facilities/johnson/nasa-advances-precision-landing-technology-with-field-test-at-kennedy/) | read in full: no (fetch blocked) | NASA says terrain-relative navigation gives landing within tens of metres, lidar hazard detection signal strength on lunar and Martian surfaces is not fully known, onboard computing was a constraint; partly experiment | new leaves: 1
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
- obstacles: unstart triggered by combustion heat, narrow margin, millisecond mixing, onset hard to predict, flight testing cannot reproduce conditions (S5). Physics and modelling; control of the margin is a design question.
- practice: short ground tests, CFD, flight demonstrators with failures
- math: stability certificate for the coupled inlet-isolator-combustor flow with a proved safe operating region and a controller that stays inside it
- mark: in source
- source: S5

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
- obstacles: tumbling, unknown mass and friction, appendages creating moving no-go zones, unreliable vision (S4). Design and control; some missions are experiment-limited.
- practice: laboratory arms and nets; cooperative targets with grapple fixtures
- math: a capture and detumble policy with a guarantee under bounded uncertainty in the target's mass and spin
- mark: in source
- source: S4

### V: Large space structures (telescopes, antennas, stations) built from standard modules by robots in orbit, with no person on site
- topic: ENG.aerospace.deployable-and-lightweight-structures
- wants: space agencies, telescope builders
- state: stalled
- worth: speculative: apertures bigger than any launch fairing; the 2022 editorial predicting in-space manufacturing soon has not aged well (S3 summary)
- model: designed
- obstacles: safe precise manipulation in microgravity, autonomy, standard interfaces, remote verification, policy (S3). Mixed; interface and verification are design questions.
- practice: robotic arms on the space station, tele-operated demonstrations
- math: a module-and-interface design with a proof that a robot can always complete assembly from any admissible start
- mark: in source
- source: S3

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

## Impressions
Where authors name a cause, it is often the model: failure prediction at fibre scale for composites, unstart onset for scramjets, net energy for flow control, boom during acceleration for supersonic flight. Certification by analysis (S2) and a certificate for hover-to-cruise flight control look the most mathematics-ready, since a validated error bound is exactly what the regulator lacks. Debris capture and in-orbit assembly depend on robust control and also on cost and policy. Scramjets and flow control are mostly physics and economics and a result would help only part of the way.

## Not covered
No page read in full; eight searches. Not searched: airport capacity beyond held leaves, hydrogen-fuelled aircraft, reusable launcher guidance beyond landing, aeroelastic design for very flexible wings.
