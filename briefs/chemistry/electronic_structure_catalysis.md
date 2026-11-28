# Electronic structure for catalysts and materials

Area: chemistry. Written 27 November 2026 from memory, drawing on our quantum simulation study (`leads/run4/QMS-01.md` to `QMS-04.md`). Figures are approximate.

## What is computed, and by whom

The energy of a molecule or a surface with molecules on it, as a function of where the atoms are. From energies follow reaction rates, which catalyst is faster, which material is stable, and what voltage a battery material gives.

- **The workhorse** is density functional theory, which replaces the many-electron problem by a one-electron problem plus an approximate correction term (the functional).
- **The reference methods** (coupled cluster and others) are far more accurate and far more expensive, and fail for some metals.
- **Machine-learned force models** are trained on the above and run a million times faster.

The users are chemical and materials companies (BASF, Johnson Matthey, Toyota, Samsung), national laboratories, the materials databases, and now the firms training large force models (Microsoft, Meta, Google DeepMind, Orbital, CuspAI).

## Scale

These calculations use a fifth or more of the time on some national supercomputers. The decisions they inform are large: ammonia synthesis alone uses about 1% to 2% of world energy, and battery and catalyst markets are each in the tens to hundreds of billions of dollars a year.

## What limits it

Accuracy, not speed. Predicting a reaction rate at room temperature to within a factor of ten needs energies good to about 1 kilocalorie per mole. Standard functionals are off by several times that for reaction barriers, and by more for transition metals, which is where catalysis happens. So computation ranks candidates but rarely replaces the experiment. Learned force models inherit the error of their training data.

## Empirical practice

Functionals are chosen by benchmark against reference data for similar systems. Results are trusted for trends, not absolute numbers. Experiments decide.

## If it were ten times better

Reliable accuracy of 1 kilocalorie per mole for transition-metal chemistry would let catalysts and battery materials be screened by computation and only the best few made. That is the stated goal of quantum-computing chemistry as well, so a classical route would also change that field's case.

## Where mathematics enters

- The exact functional is known to exist and to satisfy a list of exact conditions. Whether a functional form satisfies them is provable. **Exact.** This is row PHY-018, which you asked to keep.
- Error bounds for reference methods in a finite basis. **Exact for the model Hamiltonian.**
- Lower-cost algorithms for the reference methods with controlled error (exploiting locality). **Exact.**
- Guaranteed convergence of the self-consistent iteration (row PHY-019). **Exact.**

## What mathematics can move, in principle

- **Ceiling.** Evaluating the exact functional is intractable in the worst case, so no cheap universal functional exists. Accuracy for the molecules that matter is nonetheless improvable, and the value of reaching 1 kilocalorie per mole for transition metals is large. Computation would still be a screen: synthesis, stability and scale-up decide what gets made.
- **How much needs mathematics.** The accuracy gain is coming from functionals and force models fitted to reference data and judged by benchmark. Proofs of exact conditions are a small input to that. The part that is mathematical is new algorithms for the reference methods with controlled error, and those too are accepted on benchmarks.
- **What it is worth.** Large if accuracy arrives; the proof-specific share of that is small.
- **Verdict: shrinks.** Keep row PHY-018 as you asked, and treat the area as a source of new algorithms validated by benchmark, not of theorems.

## What I am unsure of

Whether satisfying more exact conditions makes a functional more accurate; the record is mixed. The link from any theorem here to a better catalyst is long. This area also has the most accumulated effort of the nine briefs.
