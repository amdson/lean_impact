# Derived targets

Targets that no source in our leads states, written by the coordinating model on 26 November 2026 by taking a known problem as context and thinking one or two steps on. They are kept apart from `stage1/categories.csv`, which holds only what sources state.

- `targets_part1.md`: electricity grid operation (A), chip design tools (B), storage and databases (C), quantum simulation (D). 24 targets.
- `second_track.md`: capabilities that do not work yet, in designed systems (added 27 November 2026; a different test from parts 1 and 2).
- `second_track_part2.md`: the same track, reached by moving result types already on our lists to new applications.
- `targets_part2.md`: networks (E), compilers and numerical libraries (F), logistics (G), finance, markets and trials (H), robotics and control (I). 16 targets.

Every target was checked by one web search, read from the result summary and not from the papers. Nothing is verified. In every case the demand is argued by me and not stated by a user.

## Result of the searches

| Outcome | Count | Which |
|---|---|---|
| Open, and no close result found | 13 | A1, A6, B3, B4, C2, C3, C4, D4, E1, E3, F1, G1, H3 |
| Open, with a record of attempts by others | 8 | A2, A5, B1, B5, C6, D6, F2, I1 |
| Partly covered; a narrower piece is open | 11 | A3, A4, B2, B6, C1, C5, D1, D3, D5, F3, I2 |
| Done, or blocked by a hardness result | 4 | E2, E4, F4, H2 |
| Search off target; unchecked | 4 | D2, G2, G3, H1 |

## My ranking of the open ones

Ordered by how clear the benefit is and how well-posed the mathematics is. The first five have both.

1. **A5. Exact merging of identical generators with ramp limits.** A 2026 counterexample breaks the two known formulations and its authors call the problem open. Fleets of identical units are common, and the object is purely mathematical.
2. **I1. A complexity proof for the interior-point method in every production solver.** Open since the 1990s, stated plainly in the literature, and it would certify solvers that are already deployed.
3. **A1. Tight generator descriptions that also give exact prices.** One theorem serves solve time and pricing. Open for limits on how fast output can change, and for storage.
4. **C3. A storage engine with a proved bound on write pauses.** Either a policy or a proof of the trade-off; both are useful.
5. **B3. How much overlap chip mask tiles need.** Only rules of thumb exist, and the compute at stake is large.
6. **F1. The minimum price of reproducible sums.** A lower bound would settle a question several rows in our list depend on.
7. **E3. Congestion control that provably starves no one.** The impossibility result defines exactly what must be escaped.
8. **C4. Which query features can be kept up to date cheaply.** A natural extension of a known theorem, with cloud data platforms as users.
9. **H3. Where an adaptive trial's false-positive rate is highest.** The quality-of-life case; it attacks the scaling problem of the one existing method.
10. **C2. A theory of why simple caches win.** High interest, but the first step is finding the right model, which is not a proof task.
11. **E1. A cheap proof of quality for a learned traffic allocation.**
12. **D4. What no quantum-classical method can do.** Would define a target that is currently undefined.
13. **B5. A precise definition of low-precision accumulation.** Confirmed as a real gap, but the hard part is agreement between vendors.

## What the exercise showed

- **Hit rate.** Of 36 targets with a usable search, 21 look open, 11 are partly covered, and 4 are done or blocked. So roughly three in five of what comes to mind survives one search.
- **My own knowledge filtered a lot first.** I dropped several ideas before writing them down because I knew they were done, which is why part 2 is shorter than I estimated.
- **Dead ends are informative.** E4 found that the easy case I guessed for in-vehicle timetables is itself intractable, which sharpens row R3-NRT-079.
- **The moves that produced the most.** Turning a convention or safety margin into a theorem (A2, A3, B3, F1), a slow-but-proved method next to a fast-but-unproved one (I1, A1), going around a wall (C1, E3, F2, H3), and a certificate from the tool that did the work (B1, B2, E1, G3).
- **Limits.** One search each, summaries only. Fields with a large literature that I searched shallowly (European power auctions, payment clearing, coupled-cluster theory) are marked unchecked. Demand is argued, not observed.
