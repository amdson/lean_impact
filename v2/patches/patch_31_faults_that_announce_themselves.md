# Patch 31 (seeded wide): faults that announce themselves in grids of programmable sources

Written 28 November 2026 by the coordinating model.

**Seed:** the open result leaf RP-1089 on protection of inverter networks (a setting rule proved to detect and isolate every fault and never trip a healthy line, when fault current is near rated current), read with the idea of identifying codes and resolving sets in graphs (a set of observers such that every location gives a different pattern of observations).

**What was read:** in full, three result sections of `ENG.power.result.md` (protection settings, exhaustive converter design, switched-capacitor bound); the value leaf titles of `ENG.power.value2.md` and `ENG.energy.value2.md`. Two web searches, summaries only. Nothing is verified. Worth statements are my guesses.

## Candidates, in my order

### F1. Protection by designed signals: inverters programmed so that every fault produces a pattern a local relay cannot mistake

- **Where it came from:** the leaf says protection fails because inverters limit fault current, so "the signals are weak". But an inverter's fault response is software. Ask the coding question: choose what each source does during a disturbance so that the fault's place can be decoded.
- **Capability:** inverter-only networks, direct-current buildings and ships, and meshed direct-current grids with protection that is selective by construction, with no dependence on large fault currents.
- **Model:** designed: network graph and line impedances, each source's programmed response (for example a small injected tone or pulse sequence unique to the source), relays that see local voltage and current.
- **Failure:** inside the model: with all sources limiting current alike, a fault on one line and a fault on its neighbour look the same to magnitude-based relays, and direction elements misread inverter currents.
- **Target:** for a class of networks, an assignment of response signatures to sources and a local decision rule at each breaker such that (a) every fault on every line trips exactly the breakers at its ends, (b) no load change or source trip is read as a fault, (c) it holds for any subset of sources online; with the fewest distinct signatures and a bound on decision time under measurement noise. The combinatorial core is an identifying code on the network graph weighted by impedance.
- **Search result:** protection of all-inverter microgrids is an acknowledged open problem; one paper says research "has not yet led to a commercially available microgrid relay"; proposed methods are new measured features and machine-learned classifiers. The search found no scheme that designs the source response as a code, and nothing with a guarantee. Not found but likely to exist: injection-based impedance measurement by single converters.
- **Worth:** speculative; it is one of the named blockers for direct-current buildings (V-304) and for inverter-only grids (kin of L-005).
- **Weak point:** standards fix what inverters may do during faults, which is coordination between parties; and (c) may force the number of signatures to grow with network size.
- **Kin:** L-005, L-039, L-103 (switching fabrics for direct-current buildings), V-304, V-302.

### F2. Fewest sensors that locate every fault in a meshed direct-current grid from wave arrival times

- **Capability:** a fault anywhere on a meshed grid located within a millisecond from the arrival times of its travelling wave at a few stations.
- **Model:** designed: a graph with known line lengths and wave speeds; a fault at an unknown point of an edge at an unknown time; each sensor reports an arrival time.
- **Target:** the smallest sensor set such that arrival-time differences determine the fault point uniquely, for points on edges (not only at nodes), with the largest timing error tolerated; and how the number grows for grid-like graphs.
- **Search result:** partly done. A 2021 paper (Maritz, Maritz and Salehi) bases a placement strategy on the metric dimension of the grid graph and vertex covers. I did not see whether it treats faults inside edges, unknown fault time, or timing error.
- **Worth:** low to speculative.
- **Kin:** RP-1088 (sensor placement as power domination), F1.

## Considered and not written up

- **A lower bound on loss over all converter topologies (the open leaf on exhaustive design):** a guarantee about designs that already work; no idea for the relaxation.
- **Optimal switched-capacitor topology for a ratio:** known for small sizes by search; routine beyond.
- **Restart sequence of an inverter grid after blackout, proved beforehand:** falls under L-005 and L-039.

## What I noticed

- "The device is programmable, so design its failure behaviour to be decodable" may apply elsewhere: motors, batteries and robots that are built to signal their own faults. I did not follow it further.

## Sources for the searches

- https://arxiv.org/abs/2405.07310 , https://nrel.gov/docs/fy24osti/84518.pdf , https://vbn.aau.dk/ws/files/337061078/Fault_Detection_and_Protection_Strategy_for_Islanded_Inverter_Based_Microgrids.pdf
- https://doaj.org/article/e272d45d3e5d4670970b08dbd39fa5b0 , https://eprints.whiterose.ac.uk/143056/
