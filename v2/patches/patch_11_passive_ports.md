# Patch 11 (seeded wide patch): passivity and causal size limits, against combustors, dampers and buildings

Written 28 November 2026 by patch worker B.

**Seed:** one result type in two halves. (1) Passivity: a part that can only absorb energy at its ports, connected to anything else passive, can never start an oscillation. Instances in my seed notes: the force from waves a floating body radiates is passive, so motion models built on it are stable for any wave input (RP-523); small-gain and integral-quadratic-constraint theorems for networks (RP-134, RP-135). (2) Causality makes passivity expensive: a passive absorber of thickness d can absorb a band of wavelengths whose logarithmic width is at most a constant times d (Rozanov 2000 for radar, 2017 for sound; RP-626), and the bound "is attained only asymptotically; designs that reach it are not known in general". The same pair in another tree branch is what the owner graded strong in L-005: a condition each inverter checks at its own terminals that makes any network of them stable.

**Read in full:** seed sections for the causal absorber bound, passive wave radiation, the wave-power absorption limit, small-gain and integral-quadratic-constraint network theorems; titles of every leaf in the six seed notes. Value sections read in full: hydrogen burners with no pressure oscillations (V-427), broadband passive combustor dampers (V-438), wind farms as one machine (V-291), robots that cut metal (V-432), broadband active noise cancelling in cars (V-151); titles only for thin sound barriers (V-436), building heating control (V-270), heat-pump control (V-155). Titles of all value leaves in my eight value notes.

**Method:** three searches, summaries only. Nothing is verified; worth statements are guesses; "from memory" marks my own unchecked recollection.

## Candidates, in my order

### P11-A. A burner certified at its own ports, so that any combustor built from certified burners cannot oscillate (L-005 carried to gas turbines)

- **Where it came from:** the value note on hydrogen burners: oscillations "are today found late in test rigs", fixes are "ad hoc and ruinously expensive" (Juniper and Sujith, quoted in the note), hydrogen flames shift instabilities up to about 2000 hertz, and passive dampers work within about 5 percent of their target frequency. Read beside L-005, the shape is identical: an active element (the flame, like an inverter) inside a passive network (the combustor's acoustics, like the grid), with stability today checked case by case for each assembled system.
- **Capability:** gas turbines and furnaces that switch between natural gas, hydrogen and blends without new rig campaigns, because each burner carries a certificate and every combustor assembled from certified burners is stable by construction; annular combustors with many burners whose coupled (around-the-ring) modes are excluded by the same certificate.
- **Model:** designed: the burner, its fuel injection and its local damping are designed; the flame response (how heat release answers a velocity fluctuation) is measured or computed per fuel, which is the weak point.
- **Failure:** inside the model. The flame adds acoustic energy over a band; whether the system oscillates depends on the whole combustor, which is why testing finds it late.
- **Target:** three linked results. (a) A port condition on the burner-plus-flame acoustic two-port (its scattering matrix) that guarantees stability in any passive surroundings, and that is not ultra-conservative: it should allow a stated amount of known loss in the surroundings. (b) A design rule that achieves it: geometry, distributed fuel injection (spreading the flame's time delays so its gain falls) and a damper co-located at the burner, with the condition holding over a stated family of flame responses (all blends from 0 to 100 percent hydrogen). (c) The least damper volume that makes a given flame pass the condition over its band, from the causal bound, which turns (b) into a sizing law.
- **Search result:** the port idea exists and is named. Aurégan and Starobinski's "whistling potentiality" of a two-port; Polifke's activity/passivity figure of merit for flames; Kornilov and de Goey's use of microwave unconditional-stability tests on the flame scattering matrix; a 2021 criterion based on acoustic energy flux; bounds on the acoustic losses that guarantee stability with a given flame; a 2024 "stability quality factor" to compare burners. The search summary says the passivity criterion is regarded as ultra-conservative (the flame counts as passive only in a very narrow band) and found nothing presenting it as a plug-in rule for any combustor or as a design rule that makes burners pass.
- **Worth:** speculative but large: oscillation is the named obstacle to hydrogen-ready turbines in the value note. The open part is (b) and (c), a design that makes a flame plus its damper passive over the whole band, which is a new object; (a) is largely known.
- **Weak point:** the flame response for hydrogen is partly laboratory work, and real flames saturate nonlinearly; a linear certificate covers onset only. Also the causal bound says broadband passivity costs volume, so (c) may show the damper is too big at low frequencies, which would itself be a useful answer.
- **Kin:** L-005, L-039 (the inverter version and its software-update use), V-427, V-438, P11-B.

### P11-B. A damper that reaches the causal limit of absorption against size, built from graded resonators

- **Where it came from:** the seed's own open line ("designs that reach it are not known in general") read against V-438, whose math field asks for exactly this.
- **Capability:** passive dampers for combustors, exhausts, ducts and cabins covering an octave or more with no tuning, at the smallest thickness physics allows.
- **Model:** designed (resonator geometry, linear acoustics); high-amplitude and hot-flow behaviour of perforates is fitted.
- **Target:** a constructive family of graded resonator arrays whose absorption reaches the causal bound up to a constant factor over any prescribed band, with a proof; and the two-port version needed inside a combustor (where the damper sits in a flow path, not against a wall).
- **Search result:** the bound is widely used as a benchmark, and several design approaches approach it; a review says optimal broadband absorbers emerge from diverse designs; a 2025 paper generalises the bound to two-port and scattering cases. No proof of a construction attaining it was found, and nothing specific to combustors.
- **Worth:** moderate. Weak point: in practice designers already get close by optimisation, so heuristics may give most of the benefit; the combustor setting (hot, high amplitude, with flow) is where the linear theory is least reliable.
- **Kin:** P11-A, V-436, V-438.

### P11-C. A local stability condition for building heating and cooling controllers, so loops tuned separately cannot hunt together

- **Where it came from:** the passivity seed read against building control (V-270, V-155). Zone controllers on one pipe network interact through pressure and flow; valves "hunt" (oscillate) because of that coupling, and commissioning tunes each loop by hand.
- **Capability:** building controls that are installed and work without commissioning engineers, supporting the 15 to 25 percent savings in the V-270 title.
- **Target:** a condition each zone controller and valve can be checked against alone (a passivity or small-gain margin with respect to the pipe network's pressure coupling) such that any building assembled from such parts is stable; and a controller design meeting it with little performance loss.
- **Search result:** the coupling and the hunting are documented (an MDPI paper defines hunting, and reports that cascaded control removed it in simulation; industry notes blame valve authority). A passivity-based power-shaping controller for a two-zone building exists. No decentralised, any-building condition found.
- **Worth:** low to moderate. Weak point: practitioners already remove hunting with cascaded control and better valve sizing, so heuristics probably get most of the benefit; the savings in V-270 are blocked mainly by installation cost and sensor data.
- **Kin:** L-005, RP-134.

## Considered and not written up

- **Wind farms as one machine:** the wake model is fitted and the note puts failure in model fidelity and validation; passivity says nothing about wakes.
- **Robots that cut metal:** chatter is a delayed feedback (regeneration of the previous cut's waviness), not an energy-adding port that passivity can tame; the stability maps exist (milling chatter result in MATH.analysis).
- **Active noise cancelling in cars:** delay and incoherent sources limit it; the note marks it partly physics.
- **Arrays of wave-energy devices sharing the absorption limit:** array gain theory exists from the 1980s (from memory); the obstacle is survivability and cost.
- **Tokamak control:** the plasma model is fitted and no port structure is natural.

## What I noticed

- The strongest link here is a re-homing of a strong-graded link (L-005) to a new field, found because the value note's obstacle text described the same structure (active part, passive surroundings, stability found late by testing). The port idea itself is known in combustion; the missing object is a burner design that passes it.
- The causal bound turned out useful twice: as a sizing law inside A and as an open construction in B.
- Less bold than patch 9: the territory's values are mostly guarantees on systems that already work.

## Sources for the searches

- https://portal.fis.tum.de/en/publications/a-criterion-f-thermo-acoustic-stability-based-on-the-flux-of-acou/ , https://research.tue.nl/en/publications/flames-in-context-of-thermo-acoustic-stability-bounds/ , https://journals.sagepub.com/doi/10.1177/17568277241288372 , https://sage.cnpereading.com/doi/10.1177/17568277221088465 (thermoacoustic passivity criteria)
- https://arxiv.org/pdf/1609.09561 , https://www.mdpi.com/2076-3417/8/8/1247/html , https://arxiv.org/pdf/2601.02630v2 , https://par.nsf.gov/servlets/purl/10574789 (causal absorber limit)
- https://mdpi.com/2075-5309/12/11/1814 , https://blog.se.com/buildings/2026/07/30/5-reasons-why-hvac-control-valves-hunt/ , https://www.academia.edu/65883239/Building_HVAC_Systems_Control_Using_Power_Shaping_Approach (building loop interaction)
