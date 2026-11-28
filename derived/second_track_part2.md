# Second track, part 2: re-homing clean result types

Written 27 November 2026 by the coordinating model, at the user's request to apply the reasoning that produced the self-assembly idea to more fields.

## The principle, as I understand it

The user took a result type that is cleanly posed but had little impact where I had placed it (a certified optimal structure, placed in drug crystal prediction) and asked where else that same type of result would be the decisive missing piece. The answer was a technology that has been attempted and has not worked well enough (self-assembly for hardware).

So the procedure is:

1. Start from a **result type** already on our lists that is well posed.
2. Ignore its home application.
3. Look for a capability, in any field, that has been attempted and has not worked, in a system designed to obey a specified model, where practitioners name that type of result as what is missing.
4. Apply the four tests of `second_track.md`.

Seven candidates were checked by one web search each, read from the result summary. Nothing is verified. Worth statements are my guesses.

## Result types and where they were re-homed

| Result type | Home application on our lists | Re-homed to | Id |
|---|---|---|---|
| A local rule that guarantees a global property | Stable settings for solar inverters (R3-ETO-017); backup routing (R3-NRT-104) | A power grid with no conventional generators | R1 |
| Existence of a valid, non-folding map of a solid | Brick-cell meshing (R2-CTL-105, R2-CTL-106) | Simulation directly on the design model, with no mesh | R2 |
| Local rules with proved safety and progress | Warehouse robots that never gridlock (R3-ETO-033) | Dense autonomous air traffic | R3 |
| Geometry operations that never produce an inconsistent shape | Shape operations and snap rounding (ALG-043, R2-CTL-103, R2-CTL-104) | Lossless exchange of design models between tools | R4 |
| Prices from a tight formulation | Electricity unit commitment (R2-OPS-054, derived A1) | Markets for bundles of goods with one clear price each | R5 |
| Reproducible arithmetic at low cost | Correct rounding; reproducible sums (NUM-039, derived F1) | Checking an AI computation by running it again elsewhere | R6 |
| A certified unique motion | none; from the certified-structure type | Fold-out structures that cannot jam | R7 |

## The candidates, in my order

### R1. A power grid that runs on inverters alone, with stability proved device by device

- **Capability:** Solar, wind and batteries connect through power electronics whose behaviour is set by software. Grids today keep a minimum share of conventional spinning generators because nobody can show that a grid of inverters alone stays stable.
- **Tests:** The control law is designed, and the network obeys circuit laws, so the model is close to a specification. Failure is attributed to interactions between devices from different makers, which is a design question.
- **Target:** A condition each device can check from its own terminals that guarantees stability of any network built from such devices, and that practical controllers actually satisfy.
- **Search result:** Active in 2025 and 2026. The classical condition (passivity) gives exactly this guarantee but is violated by the standard controller at low frequencies. Recent preprints relax it with frequency-dependent multipliers; one says existing multipliers are built by hand or chosen heuristically and proposes a systematic search.
- **Worth:** Very large. It bears on how far renewable generation can go without keeping fossil plants running for stability.
- **Caveat:** Several groups are on it now, so it may close without us.

### R2. Simulation directly on the design model

- **Capability:** Engineering simulation needs a mesh built from the design model, and building it is commonly put at most of the labour of an analysis. A method proposed in 2005 (isogeometric analysis) promised to simulate on the design geometry itself and has not reached general three-dimensional use.
- **Tests:** Both the design model and the simulation basis are mathematical objects. The named obstacle is constructing a valid map of the solid's interior from its surfaces.
- **Target:** For a stated class of solids, an algorithm that always returns a map of the interior with no folds, or a proof of when none exists. This is the same mathematics as our brick-meshing rows, with a larger prize.
- **Search result:** A 2025 conference session states that generating analysis-suitable models is still a fundamental problem. The method works in two dimensions and is much harder in three. Alternatives that avoid the map have their own accuracy and cost problems.
- **Worth:** Large. Meshing is a cost in every industry that simulates.

### R3. Dense autonomous air traffic with proved separation and progress

- **Capability:** Many drones or air taxis sharing low airspace without central control. Regulators require very low collision probabilities that testing cannot demonstrate.
- **Tests:** The rules are designed; vehicle dynamics are well modelled. Here a proof is the product, as in chip verification.
- **Target:** A decentralised rule set with a proof that no two vehicles come within a set distance and every vehicle reaches its destination, at a stated density and under stated bounds on sensing and wind.
- **Search result:** Demonstrations are empirical (one with 100 drones). Papers mention formal methods giving collision-free guarantees in theory, and I found nothing showing they scale to high density. That gap is my reading, not a quoted statement.
- **Worth:** Large if the industry materialises; that is the uncertain part.

### R4. Design models that survive transfer between tools

- **Capability:** Moving a design between two design systems without it breaking. It has been attempted through neutral file formats for decades and still needs manual repair.
- **Tests:** Geometry engines are software. The search confirms the root cause: exact connectivity data is stored next to rounded coordinates, bridged by tolerances that differ between systems.
- **Target:** A representation and a set of operations with a proved invariant: a valid model stays valid under every operation and under conversion at any stated tolerance.
- **Search result:** The cause was described in 1997 and is unchanged. Sources on cost are vendors.
- **Worth:** Unclear. Real for supply chains in aerospace and cars, but I have no figure I trust. Adoption needs the three or four engine vendors.

### R5. Markets for bundles with simple prices

- **Capability:** Markets where participants bid on combinations (a battery that must run for three hours or not at all), cleared with one public price per good. Wanted for local energy markets.
- **Tests:** Market rules are designed. Bidder behaviour is not, which weakens the second test.
- **Search result:** It is proved that such prices need not exist. Work continues on the closest achievable thing: relaxed conditions, two price lists, prices plus side payments.
- **Target:** The mechanism with the smallest provable departure from simple prices for the bid types that occur in practice.
- **Worth:** Moderate. Blocked by a wall, so the target is the best way around it.

### R6. Checking an AI computation by running it again (probably closing)

- **Search result:** Two 2026 papers claim bit-exact verification of inference across different graphics processors without a performance cost. I would not pursue this without reading them.

### R7. Fold-out structures that cannot jam

- **Search result:** Designs with a single motion and thick panels exist. I found no guarantee against branching at the flat state.
- **Worth:** Small. Space structures and some architecture.

## Not searched

- **Medical AI that keeps learning after approval,** with a proved bound on error rate across updates. Re-homes the adaptive-trial certificate (STA-016). The model of the data is not designed, so it may fail the second test.
- **Neural networks certified for aircraft.** The network is an exact object, but the field is crowded and progress is measured.

## What I take from this

- **The procedure works better than starting from a field.** Five of seven have a named obstacle of the right type, against two of nine briefs surviving the first track.
- **It raises the stakes of rows we already have.** R2 and R4 are the same mathematics as the meshing and geometry rows on the shortlist. If those are pursued, these are the applications to argue from.
- **R1 is the strongest single candidate so far** on value and on how well the target is posed, with the caveat that it is being worked on now.
- **A proof is the product in R1 and R3.** Neither can be established by testing, which is the property that made chip verification survive the first track.

## Sources for the searches

- https://arxiv.org/html/2602.09150v1 , https://arxiv.org/html/2503.05403v6 , https://arxiv.org/pdf/2609.26510 , https://arxiv.org/pdf/2610.02904 (inverter stability certificates)
- https://congressarchive.cimne.com/iga2025/proposals/82019d93719e11efa6b7000c29ddfc0c.pdf , https://arxiv.org/pdf/1903.03362 , https://arxiv.org/pdf/1811.12599 (simulation on design models)
- https://arxiv.org/pdf/2312.11207 , https://arxiv.org/pdf/2512.12632 (drone traffic)
- https://arxiv.org/pdf/1611.01765 , https://tpeters.engr.uconn.edu/psff-nice97.pdf (design model exchange)
- https://arxiv.org/pdf/2510.27306 , https://arxiv.org/pdf/2209.07386 , https://arxiv.org/pdf/2607.06316 (bundle markets)
- https://arxiv.org/html/2606.00279v2 , https://arxiv.org/html/2510.16028v1 (re-execution of AI computation)
- https://www.nature.com/articles/s41467-024-46667-0.pdf , https://arxiv.org/pdf/2310.03155 (fold-out structures)
