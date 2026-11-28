# Patch 29 (seeded wide): structures and mechanisms with exactly one final state

Written 28 November 2026 by the coordinating model.

**Seed:** RP-1552. A cable-and-strut structure in generic position is "universally rigid" exactly when it is "super stable" (its stress matrix is positive semidefinite of the highest possible rank and the member directions do not lie on a conic at infinity). Universally rigid means: any placement of the joints, in any dimension, that keeps every cable no longer and every strut no shorter than designed is the designed shape.

**What was read:** as patch 28, plus the result leaf titles on tensegrity, origami and linkages (about 35) and the value sections named there. One web search; summaries only. Nothing is verified. Worth statements are my guesses.

## Candidates, in my order

### U1. A fold-out structure that cannot end in the wrong shape: cables reeled to length force the one design shape

- **Where it came from:** RP-1552 read next to RP-1558 (open: a structure that deploys by a simple motion and then holds its shape) and V-868 (deployment guaranteed to complete).
- **Capability:** booms, antennas and shelters that are packed slack and deployed by winding cables to marked lengths. No latch sequence, no bistable hinge that can snap the wrong way: the length constraints admit one shape only.
- **Model:** designed: joints, rigid struts, cables with upper length limits.
- **Failure:** inside the model, in three places. (1) Universal rigidity fixes the end state but says nothing about the way there: the set of shapes allowed at intermediate cable lengths may be disconnected, so winding can stall in a pocket. (2) A structure can be universally rigid without being first-order rigid, and then a length error of size e moves joints by about the square root of e, not e. (3) Struts may collide.
- **Target:** a construction that, for a given set of joint positions, outputs a super stable and first-order rigid cable-strut structure, a packed state, and a winding schedule such that the allowed set stays connected throughout (no pocket) and struts never meet; with a constant bounding shape error by length error. The planar ancestor is the carpenter's rule theorem (every planar chain opens without self-crossing, proved through a stress argument); in space, chains can lock, so the theorem must restrict the class.
- **Search result:** deployable cable-strut bridges, towers and domes exist and are driven by cable lengths; one 2021 dome design is reported "globally stable in its deployment trajectory"; a bridge study finds "large deployment steps lead to instable configurations". No result mentions universal rigidity, uniqueness of the end state or connectedness along the path.
- **Worth:** speculative; a stuck deployment loses the spacecraft function (V-868).
- **Weak point:** the best-known failure (Galileo's antenna) was friction, outside the model. Cables tangling is also outside it.
- **Kin:** V-868, V-865, RP-1558, L-011, L-067, L-088.

### U2. One-motor spatial mechanisms designed by machine with no collision over the whole cycle

- **Where it came from:** RP-1669 (open: a procedure giving a one-degree-of-freedom closed spatial linkage for a wanted foot path, free of self-collision over the full cycle) next to V-697 (a machine that designs a linkage with no branch defects, jamming or collisions). Both are in the tree with no link between them.
- **Capability:** replace several motors and their control by one motor and a designed linkage, for legs, pick-and-place and deployables.
- **Model:** designed (rigid links, revolute joints).
- **Failure:** inside the model: the algebraic construction (factorising a motion polynomial) gives the links but not their physical shape, and bodies collide.
- **Target:** RP-1669 as stated, with a bound on the number of links.
- **Search result:** not searched separately; the leaf's source states it open.
- **Worth:** speculative.
- **Weak point:** the linkages produced are overconstrained and jam under manufacturing error (V-700).
- **Kin:** V-697, V-700, L-011.

## Considered and not written up

- **Overconstrained mechanisms made tolerant by the fewest compliant joints (V-700):** replacing joints to remove excess constraints is standard design practice ("exact constraint"), from memory.
- **Assembly sequences in which every stage is universally rigid:** T-P10 already covers staged stability.
- **Woven gridshells from the weaving-rigidity leaf:** inverse design exists, from memory.
- **Smooth global attitude control around the topological obstruction:** hybrid controllers with proofs exist.

## What I noticed

- The mechanical single-topic notes are well stocked with open result leaves that already name their capability; U2 is a link that needed no new idea, only reading both leaves. A pass that simply pairs open result leaves with value leaves in the same topic would add many such links cheaply.

## Sources for the search

- https://arxiv.org/pdf/2106.08424 , https://infoscience.epfl.ch/record/165825 , https://core.ac.uk/download/147974695.pdf
