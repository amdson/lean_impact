# Scope QMS-01

**Scope:** focused node QMS-01 — "Electronic structure for molecules and materials: codes and methods". Part of a four-scope study of the bottlenecks in simulating quantum mechanics, added 26 November 2026.

Covers: density functional theory codes (plane-wave, localised-basis, real-space, linear-scaling), self-consistent-field solvers and eigensolvers, coupled cluster and other wavefunction methods, reduced-scaling and local-correlation methods (density fitting, tensor hypercontraction, pair natural orbitals), embedding, GW and excited-state methods, basis sets and pseudopotentials. Examples of tools whose maintainers to read: Quantum ESPRESSO, VASP, CP2K, ABINIT, GPAW, DFTK, PySCF, ORCA, Psi4, NWChem, ONETEP, BigDFT, CONQUEST.

Start from what is built and run here. Ask the two questions of the brief, the wanted-objects question first. Read what maintainers and method developers say they lack: "limitations" and "future work" sections of code papers, roadmaps, issue trackers, community white papers and perspective articles. For each wanted object record the five parts of an `object` lead and whether a passed check would be `exact` or `through a model`.

Three additions for this study, each to be recorded in the lead text where the source supports it:

1. **Record of attempts.** For each wanted object or open problem, say what has been tried and where each attempt stops (a gap between bounds, a conjecture, a line of partial results), or say that the source shows no attempts. The aim is to tell problems blocked by a missing idea from work that is merely undone.
2. **What is possible in principle.** Record as `named problem` or `citation` leads any hardness result, impossibility result or proved efficient class that bounds what a future algorithm could do, with the precise class it covers.
3. **Which half is missing.** Say, in the source's words where possible, whether the missing piece is a precise definition of the target (what should be computed, to what accuracy, against what reference) or an algorithm for a target that is already precisely defined.

Record any exchange rate a source states between a metric and money, compute time or outcomes, and the size of the activity (core-hours, share of supercomputer time, number of calculations).

Choose five to eight child areas yourself for the coverage table.

**Lead ids:** L-QMS01-001 onward. Set each lead's `scope` to the child area it belongs to.

**Output path:** /Users/amdson/dev/lean_impact/leads/run4/QMS-01.md
