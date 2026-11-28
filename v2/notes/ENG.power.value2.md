# ENG.power: Electrical power and energy storage (value pass)

## Before reading
This subfield designs and runs the machinery that generates, moves, stores and uses electricity: high-voltage grids, the power converters (inverters) between solar, wind, batteries, vehicles and the grid, protection systems, markets, battery software, chargers, motors, electrolysers, and wind and solar plants. Money lies in avoided build-out (hundreds of billions of dollars a year), avoided waste (curtailment, losses, short battery life) and reliability. The first round mostly added guarantees to things that already work. Technologies that were promised and stalled, topic by topic, as I thought of them before searching. Transmission: superconducting cables (a handful of demonstrations since 2000, no network); meshed direct-current (DC) grids with several terminals (only point-to-point links and a few small multi-terminal systems exist); dynamic line rating and power-flow-control hardware. Converters: solid-state transformers (power-electronic replacements for iron-core transformers, promised for twenty years, still demonstrators); DC distribution in buildings, data centres and ships; grid-forming inverters from many makers working together. Stability and protection: restart of a grid after a total blackout with inverters only; re-certifying stability after a maker pushes a software update. Storage: flow batteries (cheap in principle, expensive in practice), compressed air, gravity storage, superconducting magnetic storage. Charging: roads that charge vehicles while driving (wireless power transfer), vehicle-to-grid. Machines: superconducting motors and generators (aircraft, wind turbines). Hydrogen: electrolysers following wind and solar. Market: pricing of storage with true physics.

## Sources
- S1 | https://arxiv.org/pdf/2106.02825 (superconducting materials, challenges for large-scale applications) | read in full: yes (converted to text; read the power-device sections and the price and cost sections closely, skimmed the magnet and materials chapters) | price of high-temperature superconducting tape is still the main obstacle: about 100 to 200 dollars per kiloampere-metre against an ideal near 25; low yield of long tape, thin superconducting layer; the authors say power applications are "still exploring their niche"; materials and manufacturing, not design | new leaves: 1
- S2 | https://engineering.purdue.edu/ECE/News/2022/electric-roads-tackling-the-roadblocks | read in full: yes | coil design inside pavement for heavy trucks at highway speed, pavement design, alignment, metering and billing, grid supply (substations, rural corridors), cost of millions of dollars per mile, a federal law limiting sale of electricity on interstate right-of-way, missing interoperability standards; a mix of design, economics and regulation, no fundamental physics limit | new leaves: 1
- S3 | https://www.energy.gov/cmei/vehicles/articles/dynamic-wireless-power-transfer-feasibility-1 (Department of Energy project review slides on wireless road charging, optimisation of placement and sizing) | read in full: yes (converted to text) | remaining barriers are system-level: complexity of large transport networks, no real-world data, no experimental validation; the work is an optimisation framework for sizing and placing transmitters, never built | new leaves: 1 (same leaf as S2, strengthened)
- S4 | https://aledan.ece.illinois.edu/files/2022/01/HICSS_2022.pdf (Johnson, Dhople, Domínguez-García and others, generic model of grid-forming inverters for interoperability) | read in full: yes (introduction, architecture, conclusions read; model equations skimmed) | vendors will not disclose control code; nonlinear control, machine learning at the edge and over-the-air software updates to millions of inverters from scores of vendors make system-level stability certification hard; proposed fix is vendor-neutral guidelines and a generic model; a design question | new leaves: 2
- S5 | https://www.faraday.ac.uk/wp-content/uploads/2025/10/FI_flow_battery_report_FINAL_16Oct2025.pdf (Faraday Institution report on flow batteries in developing economies) | read in full: no (read the introduction, the research-gaps chapter and the deployment chapter headings) | upfront cost, vanadium price, no adjacent high-value industry to drive scale, lack of long-term lifetime data, stack and electrode design for metal-plating types, electrolyte transport logistics, unknown degree of automatable maintenance; mostly chemistry, cost and logistics, with a few design gaps | new leaves: 1
- S6 | search results only (not opened): PSERC report https://documents.pserc.wisc.edu/documents/publications/reports/2019_reports/S_76_Final_Report.pdf | read in full: no | multi-terminal DC grid protection is far harder than alternating-current protection: faults must be cleared within milliseconds, converters block and shut down the whole system, mechanical breakers too slow, hybrid breakers cost and overvoltage | new leaves: 1
- S7 | search results only: Energies 15(3) 786 and related reviews of DC microgrids in buildings | read in full: no | no natural zero crossing of current, no agreed voltage levels, grounding and fault protection, lack of products, standards and pilots (an expert survey); still demonstration phase | new leaves: 1
- S8 | search results only: reviews of solid-state transformers (MDPI Electronics 7(11) 298; IEEE Task Force critical review, University of Strathclyde copy) | read in full: no | medium-voltage silicon carbide switching, medium-frequency transformer, reliability, protection and integration in distribution grids listed as open points | new leaves: 1
- Further searches on superconducting cables, compressed air and gravity storage, grid-forming interoperability were summaries only; the one detail kept is that three commercial grid-forming units tested at the National Renewable Energy Laboratory showed instability when made to absorb reactive power, and droop settings decided stability.

## Value leaves
### V: A meshed direct-current transmission grid with many terminals, where faults are located and cleared within milliseconds without taking the whole network down
- topic: ENG.power.power-system-stability-and-protection
- wants: transmission owners connecting offshore wind farms and distant solar to load centres; European and Chinese grid planners
- state: stalled
- worth: speculative: offshore wind build-out of hundreds of gigawatts needs shared offshore hubs; point-to-point cables cost perhaps 10 to 30 percent more than a shared grid in published North Sea studies (from memory); tens of billions of dollars over a build-out
- model: designed
- obstacles: PSERC report and the 2021 reviews (S6, search only) say DC faults rise faster than any breaker clears them, converters shut down the entire system on a fault, and breaker cost and overvoltage are high (design question: protection coordination and converter fault behaviour; breaker physics is partly physics); no multi-vendor standards (design and industry)
- practice: point-to-point links; a few multi-terminal projects in China with simple topology; per-project protection studies by simulation
- math: a selectivity condition for protection in a network of converters and breakers that guarantees only the faulted segment opens, checkable on any topology
- mark: in source
- source: S6

### V: Solid-state transformers that replace iron-core transformers on distribution feeders, giving voltage control, DC ports and fault isolation in one box
- topic: ENG.power.power-electronics-and-converters
- wants: utilities, data centres, fast-charging stations, railways
- state: stalled
- worth: speculative: distribution transformers are tens of millions of units worldwide; a unit with controllable voltage, fault current limiting and direct DC output could remove separate chargers and inverters; tens of billions of dollars if cost parity were reached
- model: designed
- obstacles: reviews (S8, search only) list medium-voltage silicon carbide switches, the medium-frequency transformer, reliability of the many series modules, and integration and protection in distribution grids (mix of materials cost and design question: redundancy, topology, control of many cascaded modules); the iron transformer is cheap, efficient and lasts forty years
- practice: demonstrators of tens to hundreds of kilovolt-amperes; no utility fleet
- math: module topology and redundancy design with a proved lifetime and fault-tolerance bound, and a control law for many cascaded modules with proved stability
- mark: in source
- source: S8

### V: Buildings, data centres and ships that run on a direct-current bus with safe, standard protection and no alternating-current conversion stages
- topic: ENG.power.power-electronics-and-converters
- wants: data centre operators, building owners with solar and batteries, ship builders
- state: stalled
- worth: speculative: conversion stages lose perhaps 5 to 10 percent of power in buildings with solar and batteries; data centres use a few percent of world electricity, so about a percent of that is billions of dollars a year
- model: designed
- obstacles: no natural current zero crossing for breakers, grounding and fault protection, no agreed voltage levels, few products and no pilots (S7, search only; mostly design question and standards); converter cost
- practice: demonstration buildings, proprietary data-centre buses at 380 volts DC; each project designed by hand
- math: a protection and grounding scheme for DC networks of arbitrary tree or mesh shape with a proved bound on fault current and touch voltage; voltage-level choice as an optimisation with a proof
- mark: in source
- source: S7

### V: Roads that charge vehicles while they drive, with transmitter placement and power levels chosen by a computed optimum for a whole highway network
- topic: ENG.power.electric-vehicle-charging
- wants: highway agencies, truck fleets, grid operators
- state: stalled
- worth: speculative: S3 finds that charge-sustaining operation on highways needs about 200 to 250 kilowatts at 8 to 12 percent road coverage; the capital cost is "millions of dollars per mile" (S2); if it replaced even a tenth of heavy-truck batteries, the saved battery cost is tens of billions of dollars
- model: designed
- obstacles: coil design in pavement for heavy trucks at speed, alignment, metering and billing, grid supply along rural corridors, a federal law blocking sale of power on interstate right-of-way, no interoperability standard (S2: engineering design, economics and regulation, no fundamental physics limit); no road-condition tests (S3)
- practice: a quarter-mile pilot in Detroit (2023) and a truck test in Indiana; laboratory coils
- math: joint sizing and placement of transmitters and batteries along a route and network with an approximation guarantee; a standard coupling interface with proved efficiency under misalignment
- mark: in source
- source: S2, S3

### V: A grid made of inverters from many makers that can restart itself after a total blackout, with the restart sequence shown correct beforehand
- topic: ENG.power.power-system-stability-and-protection
- wants: system operators in places with high solar, wind and battery share
- state: works at toy scale
- worth: speculative: a multi-day blackout of a region costs tens of billions of dollars; the Iberian blackout of 2025 and Texas 2021 are the kind of event; assurance of restart is a precondition for retiring steam plants
- model: designed
- obstacles: black start today relies on a few large synchronous machines; inverters have current limits, so switching on transformers and lines causes inrush they cannot carry; makers keep control code private (S4); no standard test (design question plus industry practice)
- practice: black-start demonstrations with one battery and one inverter; restoration plans written by hand for each region
- math: a sequencing and sizing result showing that a set of current-limited voltage sources can energise a network step by step with bounded inrush and stability at every step
- mark: own
- source: prior (S4 for the vendor context)

### V: A software update to millions of inverters re-certified for grid stability in minutes, not by repeating studies for each plant
- topic: ENG.power.power-electronics-and-converters
- wants: inverter makers, grid operators, regulators
- state: stalled
- worth: speculative: the interconnection backlog (first round leaf) is partly study repetition; updates pushed over the air could, without certification, break stability fleet-wide; avoiding either delay or a stability event is worth billions of dollars
- model: designed
- obstacles: S4 says vendors will not disclose control code, and nonlinear control, machine learning at the grid edge and over-the-air updates "compound challenges" for scalable stability certification (design question: a certification that does not need the code)
- practice: per-project electromagnetic transient studies with vendor black-box models, repeated after each major update
- math: an input-output condition (a measured frequency response bound) that composes: if each device meets it, any network of them is stable; related to the held inverter-only grid leaf but the target is the update process
- mark: in source
- source: S4

### V: Superconducting cable links in congested cities carrying several times the power of a copper cable in the same duct
- topic: ENG.power.transmission-planning-and-grid-expansion
- wants: urban utilities where new right-of-way is impossible
- state: stalled
- worth: speculative: urban corridor expansion costs hundreds of millions of dollars per mile in some cities; a handful of demonstrations (a 1-kilometre, 23-kilovolt link in Korea in 2019; two city projects in China) show feasibility
- model: designed
- obstacles: S1 says the price of the tape (about 100 to 200 dollars per kiloampere-metre against about 25 wanted), low yield of long tapes, and a thin superconducting layer; cooling plant and reliability of refrigeration; fault current behaviour (mostly materials and manufacturing cost, with a design part: where to place links in a network and how to size cooling)
- practice: demonstration links; each hand designed
- math: weak: placement and sizing of a few superconducting links in a network with a bound relative to the best placement, but the barrier is tape cost, not mathematics
- mark: in source
- source: S1

### V: Flow batteries for ten-hour storage whose stack, electrode and flow design is computed to give uniform performance at multi-megawatt size
- topic: ENG.power.battery-management-systems
- wants: utilities and mines needing four to twenty hours of storage
- state: works at cost (vanadium) but stalled in scale
- worth: speculative: long-duration storage is a market of hundreds of billions of dollars by 2040 in many forecasts; flow batteries have not captured it
- model: fitted
- obstacles: S5 says upfront cost and vanadium price, no adjacent high-value industry to drive scaling, no lifetime data, and for metal-plating types electrode and stack design (metal falls off the electrode); pressure drop and uneven flow when scaling up; shunt currents between cells (mostly chemistry and cost; flow-field and stack design are design questions)
- practice: tested stacks, empirical flow-field design, conservative sizing
- math: weak: flow and current distribution design with proved uniformity in a manifold; unlikely to change cost
- mark: in source
- source: S5

### V: Meshed offshore wind collection and hub design chosen automatically with proved-correct protection and cost optimality
- topic: ENG.power.solar-and-wind-plant-design
- wants: offshore developers
- state: works at toy scale
- worth: speculative: offshore wind capital cost per plant is billions of dollars; a few percent of electrical layout cost is hundreds of millions per plant
- model: designed
- obstacles: combined cable layout, converter placement and protection is a discrete design problem; links to the first leaf (design question)
- practice: expert layouts of radial strings, simulation of faults case by case
- math: layout optimisation with a protection feasibility constraint and an approximation bound
- mark: own
- source: prior

### V: Superconducting or high-power-density electric propulsion and generators designed as one system with cooling, converter and machine together
- topic: ENG.power.electric-machines-and-drives
- wants: aircraft makers, wind turbine makers
- state: stalled
- worth: speculative: electric regional aircraft; S1 notes NASA and Airbus projects need superconducting power chains because cooling and weight limits are tight
- model: designed
- obstacles: S1: conductor cost and cooling capacity on aircraft (materials and physics mostly); co-design of machine, converter and cryogenics is a design problem
- practice: laboratory demonstrators, ground tests
- math: weak: co-optimisation with certified bounds; physics dominates
- mark: in source
- source: S1

## Impressions
Strongest here are the stalled technologies where the people in the field blame design and coordination, not materials: multi-terminal DC protection, DC buildings (no current zero crossing, no agreed protection), certification of inverter software updates, black start with inverters, and wireless road charging as a sizing and placement problem. In each, a composable, checkable condition (selectivity for protection, an input-output bound that composes, a sequencing result) would remove a stated obstacle. Superconducting cables and flow batteries are the opposite: their own authors attribute the stall to material price, tape yield and chemistry, so I recorded them weakly and mathematics looks nearly irrelevant. Solid-state transformers are a middle case: silicon carbide cost is physics and manufacturing, but module redundancy, cascade control and fault isolation are design questions. The surprise is how many of these are the same unresolved problem seen from different sides: the lack of a rule that lets parts from different makers be combined with a guarantee, in grids, in DC buses and in charging coils. Several first-round leaves are cousins of this (plug-in stability rule), so the real new leaves are the DC family and the update-certification leaf. Honest note on evidence: the DC grid, DC building and transformer leaves rest on search summaries, not on pages I read; the four full reads were the superconductor review, the Purdue page, the Department of Energy slides and the grid-forming interoperability paper, and several fetches of other pages failed (blocked or unreadable), so the worth numbers marked from memory were not checked.

## Not covered
Compressed air and gravity storage (searched, only news summaries found, no leaf worth recording), vehicle-to-grid, superconducting magnetic energy storage, wireless power over long distance, demand response, nuclear and fusion power plants, dynamic line rating hardware, and the mechanical design of breakers.
