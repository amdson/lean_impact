# Chip design verification

Area: hardware. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

Before a chip is manufactured, its design must be shown to do what was intended, because a fault found afterwards costs a new set of masks and months of delay. Three kinds of computation do this:

- **Simulation:** run the design on test inputs and compare with a reference. It covers a vanishing fraction of possible behaviours.
- **Equivalence checking:** prove that two versions of a design compute the same thing, for example before and after an optimisation step.
- **Property checking:** prove that a stated property holds in every reachable state, or find a counterexample.

The users are every chip designer (Intel, AMD, Nvidia, Apple, Arm, Qualcomm and several hundred others) through tools from Synopsys, Cadence and Siemens.

## Scale

Industry surveys over many years report that verification takes more than half of the effort of a chip project, and the most recent ones put the share of designs that work on first manufacture below a quarter. A leading-edge design costs several hundred million dollars; a mask set costs in the tens of millions. Design-tool sales are close to twenty billion dollars a year, on a semiconductor market above six hundred billion.

## What limits it

Proof methods do not scale. Property checking works on blocks of a few thousand state elements and fails unpredictably beyond that. So formal proof covers selected blocks (arithmetic units, control logic, protocols), and the rest is simulated. Engineers spend their time decomposing problems by hand so the tools can finish, and writing the properties in the first place.

## Empirical practice

Simulation with randomised inputs until coverage measures level off, plus emulation on programmable hardware. It works well enough that chips ship, at the cost stated above and with escapes: several widely reported processor faults in the past decade reached customers.

## If it were ten times better

Proof at ten times the design size would move whole subsystems from simulation to proof. That reduces respins and shortens schedules, and it would unblock aggressive optimisations that are now switched off because their results cannot be checked (our row R3-HW-022).

## Where mathematics enters

- New proof methods for sequential circuits: stronger ways to find the inductive invariant that makes a proof go through. **Exact.**
- Decomposition theorems: conditions under which a proof about parts gives a proof about the whole. **Exact.**
- Decision procedures for arithmetic circuits. Multiplier verification was impractical until algebraic methods appeared around 2016 to 2019, which shows a single idea can move this field. **Exact.**
- Proof certificates, so tool output can be checked independently (rows R3-TLL-097, R3-HW-021). **Exact.**

## What mathematics can move, in principle

- **Ceiling.** Semiconductor research and development is of the order of a hundred billion dollars a year, and verification is a large share of the design part of that, so the effort at stake is in the tens of billions. The general problem is intractable, so nothing removes it wholesale. Gains come one circuit class at a time, as with multipliers, each moving perhaps 1% to 5% of the effort.
- **How much needs mathematics.** All of it, and here proof is the product: simulation cannot be exhaustive, so there is no empirical route to the same assurance. The empirical route does get chips shipped, which is why the gain is counted in effort and respins saved and not in chips that could not otherwise exist.
- **What it is worth.** Roughly a few hundred million to a few billion dollars a year per circuit class made routinely provable.
- **Verdict: survives.** The best fit of the eight to what we are looking for.

## What I am unsure of

The underlying problems are intractable in the worst case, so most progress is measured on benchmarks, which is the kind of result we ranked low. The targets that fit our test are the restricted classes where a complete method is possible, as happened with multipliers. Finding the next such class is the brainstorming task.
