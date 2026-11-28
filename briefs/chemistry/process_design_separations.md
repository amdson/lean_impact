# Chemical process design and separations

Area: chemistry. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

A chemical plant is a network of reactors, separation columns, heat exchangers and recycle streams. Before it is built, engineers compute:

- **Phase behaviour:** which mixtures separate into which phases at a given temperature and pressure, from a thermodynamic model fitted to measurements.
- **The flowsheet:** which units, in what order, with which recycles. This is a choice among a combinatorial number of structures.
- **Operating conditions:** temperatures, pressures and flows that minimise cost within safety and purity limits.
- **Heat integration:** which hot streams heat which cold streams.

The users are operating companies (BASF, Dow, ExxonMobil, Shell, Sinopec), engineering contractors, and the simulator vendors (AspenTech, AVEVA, Siemens gPROMS).

## Scale

The chemical industry sells roughly five trillion dollars of product a year. Separations, mostly distillation, are commonly estimated at 10% to 15% of total energy use in industrial countries. A world-scale plant costs one to ten billion dollars and runs for decades, so a design choice is paid for over its whole life.

## What limits it

- **The design problem is a non-convex optimisation with discrete choices.** Solvers that guarantee the best answer work on small flowsheets only. Real designs come from experience plus local optimisation.
- **Phase-equilibrium calculation can return a false answer.** The standard methods find a local solution, which may be a state that does not exist physically.
- **Simulators fail to converge** on flowsheets with recycles, and much engineering time goes into getting them to run.

## Empirical practice

Engineers start from known designs, vary them by judgement, and simulate. Pilot plants check the result. Nobody knows how far a built plant is from the best design for its task.

## If it were ten times better

Finding designs with a known gap to the best would cut energy and capital for new plants by amounts that plausibly reach several percent. On this base that is very large, though it arrives only as plants are built or revamped. It also matters for new processes (carbon capture, hydrogen, recycling of plastics), where there is no experience to start from.

## Where mathematics enters

- Tight convex relaxations of the common model equations (mixing, phase equilibrium, column stages), giving certified bounds on any design. **Exact for the stated model.**
- Minimum energy to separate a given mixture into given products with any arrangement of columns. Known for ideal mixtures; open for real ones. **Exact for the stated model.**
- Guaranteed phase-stability tests that are fast. **Exact for the stated model.**
- Convergence guarantees for flowsheet solvers. **Exact.**

## What mathematics can move, in principle

- **Ceiling.** Distillation runs at about a tenth of its thermodynamic efficiency, but escaping that takes different separation technology, not better design. Within existing technology, heat integration already has proved targets (pinch analysis, 1970s), so that part is taken. What remains is the choice of structure and conditions, where studies of alternative column arrangements report savings of 20% to 30% for some separations.
- **How much needs mathematics.** The search for better structures does. The certificate of the gap adds less: local optimisation plus experience already finds good designs, and engineers act on a better design whether or not it is proved best.
- **What it is worth.** New chemical plant investment is a few hundred billion dollars a year. A few percent on new plants is single-digit billions a year at most, arriving over decades because plants are replaced slowly.
- **Verdict: shrinks to moderate.** Worth a few candidates aimed at new structures for specific large separations; not at general optimality certificates.

## What I am unsure of

All of these are exact only relative to a thermodynamic model that is itself fitted. The industry is conservative and slow to adopt, and plants last decades. Our existing row R2-ENG-014 (blending) is the nearest thing already on the list.
