# Chip physical design and timing sign-off

Area: hardware. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

A chip design starts as a list of logic gates and connections and must become a physical layout that meets its clock speed. The computations are:

- **Placement:** where each of up to billions of cells goes.
- **Routing:** the wires between them, across more than ten metal layers, under thousands of manufacturing rules.
- **Clock distribution:** delivering the clock to every storage element at nearly the same instant.
- **Timing analysis:** checking that every signal path is fast enough, and not too fast, across all manufacturing and operating conditions.

The users are all chip designers, through tools from Synopsys and Cadence, and the open-source OpenROAD flow.

## Scale

Same base as verification: a market above six hundred billion dollars. Physical design decides the speed, power and area actually achieved. A few percent of clock speed or power is a product generation's competitive margin, and in data centres power is the operating cost.

## What limits it

- **Margins.** Because manufacturing varies, timing analysis adds safety margins on top of each other: for process, voltage, temperature, ageing, and the analysis's own pessimism. Designers commonly estimate that these give away ten percent or more of achievable speed, but nobody can say how much is needed.
- **Every step is a heuristic for an intractable problem.** Results vary from run to run, and design teams launch many runs with different settings and keep the best.
- **The steps are solved in sequence**, each guessing what later ones will do, and wrong guesses mean iteration that takes days per round.

## Empirical practice

Margins are set by foundries from measurements on test chips. Tool quality is judged on benchmark designs. Machine-learned tuning of tool settings is now common.

## If it were ten times better

Removing unnecessary margin is free performance on every chip. A statement of how far a layout is from the best possible would end blind iteration. Predictable tools would shorten schedules.

## Where mathematics enters

- A proved bound on the pessimism of the fast timing analysis (our row ALG-076), and beyond that a statistical timing method with a guaranteed failure probability under a stated variation model. **Exact for the stated model.**
- Lower bounds on wire length, congestion or delay for a given design, so that a layout's gap to optimal is known. **Exact.**
- Exact methods for small pieces that are used billions of times: cell layout (row R3-HW-031), buffer insertion, small routing problems. **Exact.**
- Clock-network constructions with proved skew under variation. **Exact for the model.**

## What mathematics can move, in principle

- **Ceiling.** Benchmarks built with known best layouts showed placement tools 30% to 50% from optimal in the early 2000s and within a few percent now, so little is left there. On margins, the pessimism of the fast analysis is already recovered on critical paths by the slow one. What remains is a few percent of speed or power.
- **How much needs mathematics.** Little. Statistical timing with formal guarantees was tried in the 2000s and lost to empirical variation tables supplied by foundries. The variation model is measured, confidential, and not something a proof can improve.
- **What it is worth.** A few percent on every chip is real money, but it is being collected by measurement and tool tuning.
- **Verdict: drop,** except for exact methods on small repeated pieces, which belong with the existing rows.

## What I am unsure of

Our filter set aside ALG-076 because designers already recover margin by running slower, accurate analysis on critical paths. The stronger candidate is the statistical one, where a guarantee would let margins be replaced and not just trimmed. The variation model comes from the foundry and is confidential, which limits what an outsider can prove to be relevant.
