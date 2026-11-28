# Crystal structure prediction

Area: chemistry. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

Given a molecule or a chemical composition, which arrangements of it in a repeating lattice are stable, and which is the most stable. The same substance can crystallise in several forms (polymorphs) with different solubility, stability and mechanical behaviour.

- **The search:** generate candidate packings across lattice types and molecular orientations.
- **The ranking:** compute each candidate's energy and order them. The forms that matter often differ by less than 1 kilojoule per mole.

The users are pharmaceutical companies and their contractors (the Cambridge Crystallographic Data Centre, XtalPi, Schrödinger), and materials discovery groups searching for new inorganic compounds (battery materials, superconductors, hard coatings).

## Scale

A drug is approved and patented in a specific crystal form. In 1998 an HIV drug (ritonavir) was withdrawn and reformulated after a more stable, less soluble form appeared in production, at a cost reported in the hundreds of millions of dollars. For inorganic materials, prediction is the first step of computational discovery; databases of several million predicted structures now exist, most never made.

## What limits it

- **The search has no stopping rule.** One cannot tell whether a more stable form was missed. The number of candidate packings grows very fast with the size and flexibility of the molecule.
- **The ranking is at the edge of achievable accuracy.** Energy differences between forms are smaller than the error of affordable methods, and temperature effects reorder them.

## Empirical practice

Random or evolutionary search until results stop changing, then ranking by increasingly expensive energy methods. Periodic blind tests organised by the crystallographic data centre measure success; recent ones find the experimental form among the candidates in most cases, with ranking still unreliable. Companies run large experimental screens alongside.

## If it were ten times better

A search with a guarantee, stating that no lower-energy packing exists for a given energy model, would turn a polymorph risk assessment from an opinion into a result. For inorganic materials it would say which predicted compounds are truly stable against all alternatives.

## Where mathematics enters

- Global optimisation of atomic positions on a lattice with a certificate of optimality. A 2023 paper did this for simple ionic compounds by integer programming, which shows the question is well posed. **Exact for the stated energy model.**
- Bounds on the number of distinct local minima, or on how many candidates must be examined. **Exact for the model.**
- Classification results that cut the search space by symmetry. **Exact.**

## What mathematics can move, in principle

- **Ceiling.** A search guarantee holds only for the energy model, and the model's error is larger than the energy differences between forms. So a certified global minimum of the model is not a certified most-stable crystal.
- **How much needs mathematics.** The search guarantee does, but the ranking, which is the weaker half, does not.
- **What it is worth.** Rare formulation failures in pharmaceuticals, with experiment still deciding. Small.
- **Verdict: drop.**

## What I am unsure of

Value. The pharmaceutical use is real but the losses are rare events, and experiment remains the deciding step. The guarantee holds only for the energy model, and the model is the weaker half. I rate this the lowest of the three chemistry briefs on impact and the highest on how cleanly the mathematics is posed.
