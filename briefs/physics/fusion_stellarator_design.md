# Magnetic confinement fusion: stellarator design

Area: physics. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

A stellarator holds a hot plasma in a twisted magnetic field made entirely by external coils, so the machine is defined by its shape. The shape is chosen by computation before anything is built:

- **The equilibrium:** the three-dimensional magnetic field in which plasma pressure and magnetic force balance.
- **The confinement quality:** whether particles following that field stay in. Fields with a hidden symmetry ("quasi-symmetry") confine well.
- **The coils:** a set of buildable coils that produce the field to the needed accuracy.
- **Turbulent heat loss:** how fast heat leaks out, from kinetic simulations.

The users are public laboratories (Princeton, the Max Planck institute that runs the W7-X device) and start-ups (Type One Energy, Proxima Fusion, Thea Energy, Renaissance Fusion), using open codes such as DESC, SIMSOPT and VMEC.

## Scale

Private fusion companies have raised roughly ten billion dollars in total, a growing share for stellarators. A single device costs from hundreds of millions to billions of dollars. One US stellarator (NCSX) was cancelled in 2008 after the cost of building coils to the required tolerances roughly tripled.

## What limits it

- **Coil complexity and tolerance.** The coil shapes are hard to make, and nobody knows in advance how precisely they must be made.
- **Turbulence.** Predicting heat loss needs simulations too expensive to sit inside a design loop.
- **The equilibrium itself.** Whether smooth three-dimensional equilibria with well-formed nested field surfaces exist at all, away from symmetric cases, is an open mathematical question (posed by Grad in the 1960s). Codes assume they do.

## Empirical practice

Numerical optimisation over shapes with weighted penalty terms, started from many initial guesses. Tolerances are estimated by random perturbation studies. Results are local optima; no design is known to be best.

## If it were ten times better

Simpler coils, or looser tolerances, cut the cost and risk of each device directly. Turbulence prediction inside the design loop would let designers optimise for the quantity that sets reactor size.

## Where mathematics enters

- Existence and structure of three-dimensional equilibria. **Exact, as a theorem about a stated equation.**
- Whether exactly quasi-symmetric fields exist beyond a formal expansion, and how close one can get. **Exact.**
- Sensitivity of confinement to coil errors: a bound would be a tolerance specification. **Through a model.**
- Coil design is an inverse problem with many solutions; bounds on the simplest coil set for a given field. **Through a model.**

## What mathematics can move, in principle

- **Ceiling.** Coils and their support are perhaps a fifth to a third of device cost, and looser tolerances or simpler shapes would remove part of that. Heat loss sets reactor size, and better shapes found by optimisation have already reduced predicted turbulence in published designs.
- **How much needs mathematics.** Little needs a proof. An existence theorem for equilibria would change nothing in practice, because the codes already produce usable fields. Tolerance studies by random perturbation give most of what a bound would. Gains come from numerical optimisation judged by simulation.
- **What it is worth.** A cost cut of perhaps 10% on devices that are a decade or more from producing power, for one branch of fusion.
- **Verdict: drop.** Small share, long delay, and the proof-specific part is close to zero.

## What I am unsure of

Whether the constraint on fusion is design at all, or materials, tritium supply and engineering. A better stellarator shape helps only stellarator builders. Benefit is far off and uncertain compared with the other briefs.
