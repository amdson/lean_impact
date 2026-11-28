# Patch 17 (seeded wide patch): protection built into the hardware, against the quantum and condensed-matter values

Written 28 November 2026 by patch worker D, in the form of patch 5.

**Seed:** one result type: "the device protects the information by its own structure, with no outside machinery watching each part". Leaves: self-correcting quantum memory (RP-650: bounded in two dimensions, held open in three); biased-noise codes, where the hardware suppresses one kind of error exponentially; the no-go for oscillator-only codes; the surface-code threshold; and from `COMP.theory`, cellular automata that compute reliably under faults.

**What was read in full:** those leaves in `PHYS.condensed.result.md` and `PHYS.quantum.result.md`; the titles of all result leaves in my six result notes; the titles of all value leaves in `PHYS.quantum.value2.md` and `PHYS.condensed.value2.md`; then in full the value sections for: topological qubits built and recognised (V-347); simulators not tuned device by device (V-348); control that finds its own settings for thousands of qubits (V-354); the computer-designed topological qubit; the test for a topological device; spin qubits in silicon with no per-device tuning (V-331). Not read: the remaining value sections, and `MATH.mathphys.result.md` beyond its titles.

**Method:** four searches, summaries only, no page opened. Nothing is verified. Worth statements are guesses. "From memory" marks my own unchecked recollection.

**One correction to the tree:** RP-650 says a self-correcting memory in three dimensions is open. A preprint of May 2026 (arXiv 2605.10943, "A passive self-correcting quantum memory in three dimensions") claims the first proved one. It is not peer reviewed; I saw only news summaries. The status should become "partial, claimed".

## Candidates, in my order

### C1. A superconducting circuit whose protection grows with its size even when every component is off its nominal value

- **Where it came from:** four value leaves name per-device tuning and device-to-device spread as the stop (V-348 "address every imperfection individually", V-331, V-354, and the topological-qubit leaves where disorder makes impostor states). The topological route fails because the material is not a designed system. A superconducting circuit is: it is drawn, and it obeys the circuit equations for its junctions, coils and capacitors. Circuits that protect a qubit by their layout have been proposed (the "zero-pi" circuit, chains of junction rhombi, Kitaev's current mirror; from memory).
- **Capability:** a qubit whose error rate falls exponentially as the circuit is made larger, with no measurement, no decoder and no tuning of each element. Error correction on top then starts from far better parts.
- **Model:** designed (the circuit graph and nominal component values; each real value differs by a stated percentage; charge and flux noise of stated size).
- **Failure:** inside the model. The search shows the known circuit loses its protection to exactly this: it is "favorably insensitive to disorder in junction parameters but may be negatively affected by disorder in the values of the superinductances and the additional capacitances", the original proposal assumed a large coil "without disorder", and the device actually built sits in a "soft" regime that is only partly protected, where gates are feasible; in the fully protected regime they are not.
- **Target:** a family of circuits of n components such that for every assignment of component values within x percent of nominal, both kinds of qubit error are suppressed as exp(-c n), with c and x stated; together with one gate that keeps the protection. Or a bound showing that with component spread x the protection of any planar circuit saturates, which would close the route.
- **Search result:** disorder analyses for the one circuit (2014), its partial realisation, and a 2025 gate proposal. The search found "nothing on exponential protection scaling with circuit size ... or a robustness theorem". A general stability theorem for topological order under small local perturbations exists for spin models (Bravyi, Hastings, Michalakis; from memory); I do not know whether it has been carried to circuit models with component spread.
- **Worth:** speculative. The value leaves say protected qubits could cut error-correction overhead "by orders of magnitude"; that figure is theirs, for the topological route.
- **Weak point:** the needed coils may be beyond what can be fabricated at any tolerance, which would put the failure outside the model. And a qubit that is very well protected is, for the same reason, hard to operate.
- **Kin:** L-002 (reliable from unreliable parts), L-014 (photonic chips without per-chip tuning), V-347, V-348, RP-650.

### C2. A quantum computer with no wire to any single qubit: the layout is the program, a few global signals drive it, and frozen differences between qubits are tolerated by proof

- **Where it came from:** V-331 and V-354 (calibration of every qubit by hand). The cellular-automaton leaf suggests the opposite design: identical cells, one global clock. For bottom-up hardware this is the only option anyway: qubits placed by chemistry or by self-assembly cannot each have a control line.
- **Capability:** arrays of millions of qubits made by a foundry or by assembly, driven by a handful of global fields.
- **Model:** designed (a regular array of two or three kinds of qubit, global pulses, each qubit's frequency and coupling off nominal by a fixed unknown amount).
- **Failure:** inside the model. A global pulse cannot be tuned to each qubit, so frozen differences turn into gate errors everywhere at once, and they are the same at every step, not fresh random errors, which is the case the standard threshold theorems handle worst.
- **Target:** a threshold theorem for computation by global signals only, in which the frozen spread of qubit parameters is part of the noise model: below a stated spread and a stated random error rate, arbitrarily long computation; with the overhead.
- **Search result:** partly done. A threshold for one global-control scheme was derived in 2007 (Kay), "a positive number" not optimised, and a globally controlled scheme admitting error correction is from the same year. A 2025 paper treats fabrication spread in a globally driven superconducting design by optimised pulse sequences and reports fidelities above 99.9 percent "even at realistic disorder levels", numerically. I found no threshold theorem that includes the frozen spread.
- **Worth:** speculative, moderate to large if bottom-up qubit arrays ever exist. A guess.
- **Weak point:** the remaining step may be a combination of known pieces (robust pulses plus the 2007 threshold), which is undone work more than a missing idea.
- **Kin:** L-089, L-002, V-331, V-354.

### C3. A self-keeping quantum memory that survives imperfect construction and uses only two-body couplings

- **Where it came from:** RP-650 and the correction above. If the May 2026 claim holds, the open question moves from "does one exist" to "can one be built".
- **Target:** a three-dimensional arrangement with only pairwise couplings of bounded strength whose memory time grows without bound with size at a fixed temperature, and stays so when every coupling is perturbed by a small fixed amount.
- **Search result:** commentary on the 2026 preprint lists exactly these as open: the result holds where "the Hamiltonian is exact", stability under perturbation is "not established", and preparing the state is open. A regular-lattice family (layer codes, 2025 to 2026) gives only partial self-correction.
- **Worth:** speculative; the first three-dimensional result was called a possible large cut in overhead by its authors' press coverage, which I have not checked.
- **Weak point:** a famous problem with many people on it, and no hardware that realises such couplings; far from any device.
- **Kin:** RP-650, C1.

## Considered and not written up

- **Decoding the surface code by a local rule in each cell, with no central decoder:** I expected a gap; it is done. A local automaton with a proved threshold was published in 2024 to 2025 (Balasubramanian, Davydova, Lake), and 2026 papers improve the numbers (about 0.7 percent). A clear "already solved".
- **Oscillator-only codes:** the leaf is a no-go; nothing to build.
- **A test that a device is topological (two value leaves):** the device is a material, not a designed system; a certification leaf exists (the last leaf of `PHYS.condensed.result.md`).
- **Frequency assignment for fixed-frequency superconducting qubits so that none collide despite fabrication spread:** handled in practice by a sparse lattice and laser trimming of junctions (from memory); undone work.
- **Magnets by design from flat-band lattices (the proved ferromagnets leaf):** the theorem holds for an idealised model at zero temperature; mapping a real material to it is fitting.
- **Loading classical data at logarithmic cost; microwave-to-light converters; cheap superconducting tape; racetrack memory:** limits are physical or material.

## What I noticed

- Two statements in the notes were out of date within the year: the three-dimensional memory (claimed May 2026) and the local decoder (proved 2024 to 2025). Result leaves in fast fields need a search before they seed anything.
- The quantum ground is crowded. Of five ideas, one was done, one is half done (C2), one is a famous problem (C3). Only C1 looks like an unasked question in a designed model, and its weak point (coil fabrication) may put it outside the model.
- By the owner's taste I rate this patch below patches 15 and 16.

## Sources for the searches

- https://ar5iv.labs.arxiv.org/html/1402.7310 , https://arxiv.org/pdf/1910.07542 , https://arxiv.org/pdf/2503.14634 , https://arxiv.org/pdf/2608.03325 (protected circuits)
- https://arxiv.org/pdf/quant-ph/0702239 , https://www.arxiv.org/pdf/0707.1119 , https://arxiv.org/pdf/2510.25996 (global control)
- https://arxiv.org/pdf/2605.10943 , https://arxiv.org/pdf/2510.09218 , https://arxiv.org/pdf/2411.03115 , https://thequantuminsider.com/2026/05/13/researchers-claim-advance-in-3d-self-correcting-quantum-memory-could-reduce-quantum-computing-error-correction-overhead/ (self-correcting memory)
- https://arxiv.org/pdf/2412.19803v2 , https://arxiv.org/pdf/2603.02328 , https://arxiv.org/pdf/2604.21866.pdf , https://arxiv.org/pdf/1609.00510 (local decoders)
