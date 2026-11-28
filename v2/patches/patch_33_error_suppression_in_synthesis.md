# Patch 33 (seeded wide patch): errors driven down by design, asked of synthesis

Written 28 November 2026 by patch worker H (Opus), in the form of patch 5 (form S).

**Seed:** one result type, "a designed mechanism under which the error falls exponentially in a redundancy parameter, at a stated price". Three instances held in the tree:
1. RP-196 (`MATH.info.result.md`): von Neumann's theorem, a circuit of noisy gates made reliable at logarithmic overhead.
2. RP-1116 and RP-1362: kinetic proofreading. With n energy-consuming discard stages, the error can fall to about the equilibrium error to the power n plus one, at a cost in speed and fuel (Hopfield 1974, Ninio 1975). RP-1982 (open) asks for the general trade-off for any chemical network that computes, copies or proofreads.
3. Population protocols (`COMP.theory.result.md`): approximate majority among randomly meeting molecules converges in logarithmic parallel time to the initial majority, with a failure probability that falls fast in the initial margin.

The question asked of each chemistry value: where does a synthesis or a chemical process lose because an error compounds with steps or is fixed by an energy difference, and would one of these three mechanisms, carried over, remove it?

**What was read in full:** the three seed leaves above (csv rows for RP-196, RP-1116, RP-1362; note sections for RP-1982 and the two `COMP.theory` leaves); value sections, with obstacles and sources, for ten leaves: the self-running resolution plant (V-1123) and the slurry enantiomer instrument (stereochemistry), deracemisation of any racemate (V-1125), the continuous line with steps of different speeds and automated multistep synthesis with error control (V-1091, flow chemistry), the self-correcting multistep synthesis (V-1172, kinetics), backup routes that fail independently (planning), the crystallisation recipe for a chosen form (thermodynamics), catalyst recovery with stated loss (green chemistry), drift self-correction and failure-tolerant arrays (sensors), colour-addressed photoswitches (photochemistry). **Not read:** the asymmetric catalysis value leaves beyond titles; any paper in full.

**Method:** two web searches and two arXiv listing queries, summaries only. Nothing verified by one search. Worth statements are guesses.

## Candidates, in my order

### H-4. A synthetic catalyst that proofreads: selectivity beyond the limit set by the energy gap between competing transition states, paid for in fuel

- **Where it came from:** RP-1116 (proofreading squares or cubes a selectivity by spending energy) asked of the asymmetric catalysis and route values. Every selective catalyst in synthesis today works at "equilibrium selectivity": the ratio of the two products is set by the free-energy difference between the two competing transition states, about a factor of ten per 5.7 kilojoules per mole at room temperature (textbook, from memory). Hard substrates are hard because that gap is small and no ligand found so far widens it. Living cells reach error rates far below their binding-energy gaps by proofreading. No synthetic catalyst for small molecules does.
- **Capability:** mirror-image selectivity or site selectivity of 99.9 percent or better on substrates where the best catalyst gives 90 percent, by adding a fuel-driven discard loop to a catalyst that is only moderately selective, instead of searching for a better ligand. The same idea applies to selective labelling or modification of one site among many similar sites in a complex molecule.
- **Model:** designed: a catalytic cycle drawn from known elementary steps (reversible binding of substrate, an irreversible activation that consumes a fuel molecule, a step that can either release or commit the activated complex). The kinetic scheme is chosen; the rate constants for a real metal and ligand are fitted, which is the weak point.
- **Failure:** inside the model. Hopfield's scheme needs the discrimination to be applied twice, independently, with an irreversible step between; a chemist building a catalyst does not have a design rule saying which real elementary steps can play the roles, what the minimum fuel per product is, and what selectivity gain a given scheme can reach before the speed loss makes it useless.
- **Target:** (a) a characterisation of which catalytic cycles made of reversible binding, fuel-driven activation and commitment steps amplify a transition-state selectivity, with the best gain per unit of fuel and per unit of rate loss (the RP-1982 trade-off, specialised to catalytic cycles with two competing substrates or faces); (b) a minimal motif that reaches gain equal to the square of the intrinsic selectivity with a stated fuel stoichiometry; (c) a mapping of the motif onto classes of known elementary organometallic or organocatalytic steps, saying which classes can realise it. Part (a) is mathematics on Markov chains of the Hopfield type; (b) and (c) are the new object.
- **Search result:** one search. Fuel-driven cyclic reaction networks for enantiopure products are reviewed (a 2023 review on dissipative systems; I did not read it), and fuel-driven deracemisation exists. A 2023 preprint says kinetic proofreading had not been demonstrated in a synthetic system before its DNA strand-displacement version. I found no proofreading catalyst for small-molecule synthesis and no design theory for one. Openness needs a dated check.
- **Worth:** speculative and, I think, large. It would replace ligand screening by a fixed add-on mechanism for the hardest selectivity problems, and it is a new object: a catalytic cycle shape with a proved gain. It matches the owner's model case (assembly with a proved error rate) one step over, at the scale of a single bond.
- **Weak point:** fuel-driven steps in real catalysts produce side products and may reduce turnover so much that the method is uneconomic; and whether real elementary steps can provide two independent discriminations of the same face is chemistry, not theory. The mathematics of part (a) is close to known proofreading theory, so the novelty lies in (b) and (c).
- **Kin:** RP-1116, RP-1362, RP-1982, L-118 (a designed copier with a proved error rate per position), V-1119 and V-1120 (ligand design for badly handled substrates; catalysts better than the training data).

### H-5. Error classes made removable by construction: a tag logic for multistep small-molecule synthesis under which final purity does not fall with the number of steps

- **Where it came from:** the value notes quote the compounding directly (V-1091: 5 percent error per step leaves under 40 percent perfect product after 20 steps; V-1172: twenty steps at 90 percent yield give about 12 percent). Von Neumann's theorem works by making every fault an event the next stage can outvote. Polymer synthesizers already do a version of this without a theory: a chain that fails to couple is *capped* so it can never grow again, and only full-length chains carry the end tag that the final purification captures, so most failures become removable truncations rather than near-identical deletions. Burke's iterative coupling machine uses the same logic with a cage that binds silica (from memory).
- **Capability:** long automated small-molecule routes (twenty steps and more) whose product purity is set by the few error types that cannot be removed, not by the step count; yield still falls, but the machine never has to separate the product from dozens of near-identical cousins.
- **Model:** designed: each step is a set of operations (couple, unmask, cap, capture, release) each with a stated list of failure modes and rates; the tags and masks carried by each species are chosen.
- **Failure:** inside the model. Some error types are removable by a tag logic (a missed coupling, if capped; a double addition, if the tag counts); some are invisible to any tag (a wrong stereocentre, a wrong regiochemistry, an isomerised block), because the faulty species carries exactly the same tags as the product. Nobody has stated which is which in general, nor the best scheme.
- **Target:** (a) a classification theorem: for a stated operation set and failure list, which error classes can be mapped by some tag-and-capture scheme into species that a stated purification removes, and a proof that the rest cannot be (they are indistinguishable to every tag); (b) a construction with the fewest tag types that achieves final impurity at most the sum of the non-removable error rates per step times the number of steps, with the removable classes contributing a constant independent of steps; (c) the extension in which the capture itself fails with stated probability, giving the number of capture stages needed for a target purity. Part (a) says, for example, that stereochemical errors need a different mechanism (H-4 or crystallisation) and cannot be fixed by tags at all.
- **Search result:** one search. Capping, capture with cleavable purification linkers and catch-and-release are standard in oligonucleotide and peptide synthesis, with the error classes named in practice (deletions from incomplete capping, additions from premature unmasking). I found no general theory and nothing for small molecules beyond the iterative-coupling cages.
- **Worth:** speculative. A design rule for the self-correcting synthesis machine that the Chemputer source names as missing ("errors propagate, compounding").
- **Weak point:** the classification may be judged easy once stated, and the binding obstacle for small-molecule machines remains clean couplings (patch 32 H-1). It is also close in spirit to patch 18 E3 (inspect and repair), though here the correction is by construction, not by sensing.
- **Kin:** patch 32 H-1, patch 18 E3 (L-158), V-1091, V-1172, RP-196.

### H-6. Deracemisation read as approximate majority: a driven network with a proved time to one-handedness and a proved chance of ending on the wrong hand

- **Where it came from:** the population-protocol leaf (approximate majority) asked of V-1125 (deracemisation of almost any racemate) and V-1123 (the self-running resolution plant, whose controller was tuned by hand over the first 1,500 minutes and whose failure is irreversible). Chiral amplification (Frank's 1953 model, Soai's autocatalysis, Viedma ripening of crystals, all from memory) is a majority process: whichever hand is ahead wins. Population-protocol theory has exact results on how fast a three-state majority converges and how the chance of error falls with the initial margin.
- **Capability:** continuous deracemisation or resolution that runs for weeks without supervision and knows in advance its yield, its time to completion and its chance of failure, starting from a small seed of the wanted hand.
- **Model:** designed for the driving (temperature cycles, light, fuel, seed), fitted for crystal growth and dissolution rates.
- **Failure:** inside the model for the controller: the source plant's failures came from thresholds and ramps chosen by hand. Outside the model for the chemistry: solid solutions cap purity, which no control lifts (the source says so).
- **Target:** a reduction of a driven racemising system (crystal ripening with solution racemisation, or a fuel-driven cycle) to an approximate-majority dynamics with stated parameters, giving convergence time and the probability of ending on the wrong hand as functions of seed fraction, cycle amplitude and noise; and a control law with a proved bound on the probability of irreversible failure.
- **Search result:** two arXiv listing queries ("approximate majority" with chiral; homochirality with majority): nothing linking the two literatures. Models of Viedma ripening exist (from memory); I did not search them.
- **Worth:** modest. A guarantee for a process that works at toy scale, and the chemistry, not the controller, limits which compounds qualify.
- **Weak point:** owner's tests: "limited by laboratory experiments" and "a guarantee on something that partly works" both apply.
- **Kin:** V-1123, V-1125, RP-1982.

## Considered and not written up

- **Inspection policy for automated multistep synthesis with an unreliable sensor (V-1091):** the same object as patch 18 E3 for a chemistry machine; I folded the "by construction" alternative into H-5.
- **Backup routes that fail independently:** the failure probabilities are fitted and correlated, and the source names better feasibility models as the need.
- **Sensor arrays that tolerate failed elements:** patch 22 J2 holds the code-designed nose.
- **Crystallisation recipe for one form:** patch 19 F4 holds the designed tie-break; nucleation models are fitted.
- **Catalyst recovery with stated loss:** a footprint calculation, not a missing idea.
- **Continuous line with steps of very different speeds:** a buffer-and-pump stability statement for a designed network; real but routine queueing theory, recorded in patch 34 as a pair.

## What I noticed

- The proofreading seed produced the boldest chemistry candidate of my run so far (H-4). It came from asking what biology does that synthesis never does: spend energy to buy accuracy. The equilibrium limit on selectivity is so universally accepted in synthesis that it is never stated as a limit.
- The von Neumann seed, applied to synthesis, splits errors into those a tag can see and those it cannot. That split is exactly where H-4 and H-5 meet: stereochemical errors are invisible to tags and must be fought by proofreading.
- The population-protocol seed fit the chemistry neatly but gave the weakest candidate, because the limit is the chemistry of which compounds racemise and crystallise as needed.

## Sources for the searches

- https://iris.uniroma1.it/retrieve/d3ceeb65-6206-4a25-a74c-a0f0f35f85de/Margarita_Dissipative_2023.pdf , https://www.biorxiv.org/content/10.1101/2023.08.25.554917.full.pdf , https://arxiv.org/pdf/1312.2286 , https://arxiv.org/pdf/2111.01189 , https://pmc.ncbi.nlm.nih.gov/articles/PMC11912321/ (proofreading in synthetic systems; fuel-driven enantiopure networks)
- https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8889851 , https://americanpeptidesociety.org/catch-and-release-peptide-purification/ , https://pubs.rsc.org/en/content/articlehtml/2014/ra/c3ra46986g , https://pmc.ncbi.nlm.nih.gov/articles/PMC6428204 (capping, capture and catch-and-release)
- arXiv listing queries: `all:"approximate majority" AND all:chiral` (no hits); `all:homochirality AND all:majority` (one unrelated 2025 heuristic origin-of-life model)
