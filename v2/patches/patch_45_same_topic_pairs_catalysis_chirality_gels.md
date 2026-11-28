# Patch 45 (same-topic pairs): open results and the capabilities they would unlock, in six chemistry topics not paired before

Written 28 November 2026 by patch worker K (Opus), in the same-topic form of patch 30.

**Form:** for six topics that have both a single-topic result note and a value note and were not used by patches 30, 34 or 39 (molecular machines and motors; gels, foams and emulsions; stereochemistry and asymmetric synthesis; homogeneous and organometallic catalysis; catalysts and surfaces; chemical sensors), I listed every result leaf that is open or partial (about 60) and every value leaf (about 70) from the csv files, marked those already in a link, and paired an open result with a value where the open result is what the capability lacks.

**What was read in full:** the csv rows of all listed leaves; for every pair kept, the full result row (statement, note, source) and the full value section in the note: RP-2096 with V-1223, RP-1811 and RP-1810 with V-1125, RP-2341 with V-1335, RP-1857 with V-1032, RP-1365 with V-596, and RP-2101 (scaling relations, kept low). **Not read:** the papers behind the leaves.

**Method:** three web searches (one for each pair rated mid-high or above), summaries only. Each "open" is on the word of the worker who wrote the leaf plus one search. Nothing is verified. Ratings are mine. Machine-found mathematics is appearing quickly in 2026, so openness should be re-checked at the date of any claim.

## Pairs written up, in my order

### K-11. A catalyst driven past equilibrium: the least work per molecule that a periodic stimulus must supply to pump a reaction uphill, and the program that comes closest

- **Value leaf:** V-1223, a catalytic ratchet that drives a reaction past its equilibrium conversion with the energy input accounted for. Its source says microkinetic models of stimulated ruthenium catalysts predict ammonia yield beyond the static equilibrium limit, but that "energy delivery and artefacts such as local heating cannot yet be separated from true ratcheting" and that no clean experiment past equilibrium is reported.
- **Result leaf:** RP-2096 (open): the minimum work per turnover needed to drive a reaction past equilibrium by programmed catalysis; the sources define an efficiency but give no bound, "so it is not known how close any program can come to a thermodynamic limit or whether a given program is a true ratchet or just heating".
- **Capability:** reactions now limited by equilibrium at workable temperature (ammonia synthesis is the named case) run to higher conversion at moderate pressure, powered by an oscillating voltage, strain or light on the catalyst instead of by pressure and recycle. A catalyst that is a machine.
- **Model:** designed: the surface reaction network with binding energies tied by scaling relations, the waveform of the stimulus (amplitude, duty cycle, frequency), and the temperature.
- **Failure:** inside the model. Not every waveform pumps; above a cutoff frequency the ratchet stops working (from the search); and without a bound nobody can say whether a predicted effect is a ratchet or a heater, which blocks both design and the interpretation of experiments.
- **Target:** (a) for a surface network with stated scaling relations and a stimulus of bounded swing, a lower bound on the work per molecule converted beyond equilibrium, from the entropy production of the driven cycle (stochastic thermodynamics of a periodically driven network); (b) the maximum conversion reachable at given work per turnover; (c) a waveform that attains the bound within a stated factor; (d) a test separating ratcheting from heating, usable on experimental data. This is the "uphill" companion of L-193 (the best time-averaged rate over all programs), which concerns speed below equilibrium.
- **Search result:** one search. A 2024 "catalytic resonance theory" paper gives a ratchet directionality metric from the duty cycle and rate constants and a cutoff frequency; a 2024 paper gives closed-form criteria for limits to supra-equilibrium conversion; a review covers ratcheted synthesis. No minimum-work bound per turnover was found.
- **My rating:** high. A designed machine with a model fully stated, a new capability, and a clean thermodynamic target; the 2024 closed-form limits need reading before a claim that the bound is open.
- **Kin:** L-193, V-1222, RP-2095, L-179 (proofreading catalytic cycle), K-5 in patch 43 (separation by proofreading).

### K-12. Making the "other half" for compounds that do not form conglomerates: a theory of when a driven crystal-and-solution cycle turns a racemic compound into one enantiomer, and how long the window stays open

- **Value leaf:** V-1125, deracemisation that converts a 50:50 mixture of almost any chiral compound fully into one enantiomer, with a design rule for catalyst and driving cycle; the source says "there is no general principle for which driven cycle suits which compound".
- **Result leaves:** RP-1811 (open): grinding with racemisation in solution works only for conglomerate formers (about 5 to 10 percent of chiral compounds); salts that form conglomerates extend the reach, but in the one tested system the metastable conglomerate converts to more stable phases and the enantiomer excess falls if the process runs on; "missing: a theorem for the time window as a function of the relative stabilities of the phases". RP-1810 (open): symmetry breaking in the full aggregation-fragmentation model of grinding is not proved; truncated models disagree.
- **Capability:** single-enantiomer chiral intermediates from the racemate at nearly full yield for the 90 to 95 percent of compounds that crystallise as racemic compounds, without a chiral catalyst for each one.
- **Model:** designed: the set of solid phases (racemic compound, conglomerate or salt, solvates) with their free energies and growth and dissolution rates, the racemisation rate in solution, and the driving cycle (grinding intensity, temperature cycles, seeding). This is the tie-breaking question in its purest form: mirror symmetry makes the two enantiomers an exact tie, and the process must break it and keep it broken while a third, more stable phase competes.
- **Failure:** inside the model. The wanted state is metastable relative to the racemic compound; the process must reach full excess before the stable phase nucleates and spends it. Practice finds working conditions case by case.
- **Target:** for a phase set with stated free-energy differences and rates, (a) a condition under which a driving cycle makes the homochiral state an attractor of the crystal-size dynamics despite a more stable racemic phase, extending the symmetry-breaking analysis of RP-1810 to three phases; (b) the time window, before the stable phase takes over, as a function of the stability gaps and the nucleation rate of the stable phase; (c) the cycle that maximises excess at the end of the window; (d) the threshold of stability gap below which no cycle works, which tells a chemist from a crystal-structure prediction whether to try.
- **Search result:** one search. Experimental routes are reported one by one: a metastable racemic compound ground with enantiopure seeds (2017), deracemisation proceeding in the presence of a racemic compound when dissolution of the racemic crystals is rate-limiting (Xiouras and coauthors), conglomerate salts with temperature cycling (2016), chiral additives, and cycling in a eutectic mixture (2021). No general theory of the window or of which cycle suits which phase diagram was found.
- **My rating:** mid-high. Chemistry as a designed system with an exact tie; a design rule more than a guarantee. Kin to L-181 and T-P78 (approximate-majority reduction for conglomerates), but this pair concerns the much larger class of compounds those links exclude.
- **Kin:** L-181, T-P78, RP-1810, RP-1811, V-1122 (a removable derivative that forces any compound to form a conglomerate).

### K-13. Where to put the crystals: a reinforcement pattern for soft gels that raises fatigue threshold to cartilage level without raising stiffness

- **Value leaf:** V-1335, a synthetic hydrogel with the fatigue resistance, water content and softness of cartilage. Its source gives the gap (most gels 1 to 100 joules per square metre, best 418; cartilage above 1,000), says a general design strategy "has remained as a critical need", and notes the crystalline-domain mechanism raises stiffness unless crystallinity is patterned.
- **Result leaf:** RP-2341 (open): which spatial pattern of crystalline or highly cross-linked regions maximises fatigue threshold or life subject to limits on average stiffness and water content; patterns tried by hand gave 236 and 290 joules per square metre from a base of 15.
- **Capability:** soft, wet, fatigue-proof materials for meniscus and disc replacement, soft robots and wearables.
- **Model:** designed: the pattern of reinforced regions, with a fracture-threshold law for each phase (the Lake-Thomas estimate for the network, a law for crystalline domains) and an elastic model.
- **Failure:** inside the model: uniform reinforcement buys toughness with stiffness; hand-drawn patterns help but nobody knows the optimum or the limit.
- **Target:** a topology-optimisation formulation with a fatigue-threshold constraint (crack must cross a reinforced region within every path of length d), the optimal pattern class, and a bound on the reachable threshold at given average stiffness, possibly a homogenisation statement that the best pattern gives a threshold set by crystalline domains while stiffness stays near that of the soft phase.
- **Search result:** not searched (rated mid). The leaf says only the static elastic part has a formal statement.
- **My rating:** mid. A design rule with a clear margin; the weak points are that fatigue laws are partly fitted and that long-term implant use is decided by biology and regulation.
- **Kin:** V-1335, RP-2340 (Lake-Thomas energy), L-074 (lattices whose damage goes where the designer put it).

### K-14. A one-element chemical nose that reads the noise: how many gases the adsorption-desorption fluctuations of a designed film can tell apart

- **Value leaf:** V-1032, identifying a molecule from the time pattern of its landing on and leaving a single sensor instead of from an array; the source is a prospect that speciation of similar molecules from kinetics was not shown.
- **Result leaf:** RP-1857 (open): whether adsorption-desorption fluctuations carry analyte-specific information beyond the equilibrium response, with a bound on the number of analytes separable by the fluctuation spectrum.
- **Capability:** one small sensing element that identifies gases (breath, process, environment) instead of an array of different films.
- **Model:** designed for the film (the distribution of site binding energies can be chosen), fitted for the gas-site rates.
- **Target:** an identifiability theorem for a stochastic adsorption model: from a noise spectrum that is a sum of Lorentzian components (one per site class and gas), the number of gases separable at given measurement time and noise, and the site-energy distribution of the film that maximises it, so the film is designed as a code.
- **Search result:** one search. "Fluctuation-enhanced sensing" is an established experimental line (Kish and coauthors, from about 2002): each adsorption site class gives a Lorentzian, a few gases have been told apart with one sensor, and noise components have been separated. No formal identifiability limit or designed site distribution was found.
- **My rating:** low-mid. The idea is two decades old in practice; the theorem would be new but the gas-site rates are fitted, and arrays with machine learning already work.
- **Kin:** L-172 (chemical nose designed as a code), V-1029 (heated sensor with a designed temperature waveform).

### K-15. A synthetic motor that shifts gear by itself: kinetics that select the most efficient cycle under any load, with the power-efficiency trade-off at that gear

- **Value leaf:** V-596, a synthetic molecular motor that keeps pulling a real load for many cycles; its source says the pumps and motors built so far produce no work because nothing is coupled to a load, and that efficiency against load is rarely measured.
- **Result leaf:** RP-1365 (open): kinetics that make a machine select its best gear under all operating conditions with a proved efficiency guarantee; in the first autonomous chemically fuelled motor, 15 of 20 gears (cycles through its states) are counterproductive, and no design rule removes them.
- **Target:** for a motor whose state graph has several cycles, a condition on the rates (or a choice of which transitions to block by design) under which, at every load up to stall, the flux runs mainly through the most efficient cycle; the efficiency guaranteed; and the largest load at which this holds.
- **Search result:** not searched (rated below mid-high).
- **My rating:** low-mid. A clean design statement about a designed object, but synthetic motor chemistry is far from coupling to loads at all, so the gear question is second-order for now.
- **Kin:** V-596, RP-1363 (optimal rates for several-cycle machines), L-121 (walker run length per fuel).

## Pairs considered and kept low (not written up)

- **RP-2101 (a rigorous theory of adsorption scaling relations from a solvable bonding model) with V-1224 (a site designed to break scaling relations):** the theorem would say which descriptors suffice and when slopes change, but the catalyst model is fitted quantum chemistry and data-driven descriptors already beat scaling for alloys, by the leaf's own source.
- **RP-2105 (a closure for lattice-gas kinetics with a proved error) with V-1230 (a provably accurate rate model for crowded surfaces):** an exact pair, but a guarantee on a simulation approximation, which testing against kinetic Monte Carlo already supplies.
- **RP-2106 with V-1229 (random alloy activity from few calculations):** a statistical bound on a fitted model.
- **RP-2333 (emulsions below the lock-in threshold split into two populations) with V-1338 (emulsions stable for years):** the formulation rule (enough trapped species) is already known as the Kabalnov criterion; the open part is a refinement.
- **RP-1764 (complete exploration of catalyst deactivation paths) with V-1099 (catalyst lifetime):** a search-completeness question already held as T-P84 and L-191.
- **RP-1850 (identifiable ageing parameters of a cheap gas sensor) with V-1026 (one factory calibration for all units):** a fitted model; drift and unit variation are physics of the film.
- **RP-1374 (error floor in motor-driven network computation):** no value leaf in the topic needs it.

## What I noticed

- Two of the five pairs (K-11 and K-12) are driven chemical systems, the same family as the strongest candidates of the last wave (time programs, ratchets, proofreading). Driven chemistry, where an energy input breaks a tie or climbs past equilibrium, is the most productive vein in the chemistry notes.
- The same-topic form again leaned toward guarantees and fitted models outside those two (sensor identifiability, motor gears, scaling relations).
- Catalysts and surfaces and stereochemistry each held a pair whose open result names exactly the missing piece in its own words; this form works best where the worker who wrote the result note had the value in mind.

## Sources for the searches

- https://pubs.rsc.org/en/content/articlehtml/2024/sc/d4sc04069d , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11024910/ , https://www.nature.com/articles/s41570-023-00558-y.pdf (programmable catalytic ratchets and limits to supra-equilibrium conversion)
- https://core.ac.uk/download/96741236.pdf , https://strathprints.strath.ac.uk/58122/1/Li_etal_CGD_2016_deracemization_of_a_racemic_compound_via_its_conglomerate_forming_salt.pdf , https://pmc.ncbi.nlm.nih.gov/articles/PMC5543398 , https://pmc.ncbi.nlm.nih.gov/articles/PMC12147123 (deracemisation of racemic-compound formers)
- https://arxiv.org/pdf/2004.01083 , https://arxiv.org/pdf/0705.0160 , https://hal-amu.archives-ouvertes.fr/hal-02114914 (fluctuation-enhanced gas sensing)
