# Patch 4: the new assembly-theory results (CHEM.nano result note) against the value tree

Written 28 November 2026 by the coordinating model.

**What was read, in full:** the 28 result leaves of `v2/notes/CHEM.nano.result.md` (written today by a worker from search summaries, four abstracts and memory; many attributions are marked unchecked there). No value note was loaded; values were matched from the tree by id. Three searches, summaries only. Nothing is verified; worth statements are guesses.

## Candidates, in my order

### X1. Building anything from a handful of bond types by mixing in stages, with a yield that does not collapse as stages are added (L-085)

- **Where it came from:** the staged-assembly theorem (RP-370): with a constant number of glue types, any shape can be built if parts are mixed in separate stages from separate containers. This removes the main practical limit on programmed assembly, the need for thousands of distinct, non-interfering bond types. The theorem assumes every stage goes to completion with no error.
- **Capability:** a liquid-handling robot and a small fixed kit of orthogonal bonds (a few DNA sequences, a few protein interfaces, a few click chemistries) build arbitrarily large addressable structures.
- **Model:** designed (which parts go in which container at which stage; which bonds exist).
- **Failure:** inside the model. Each stage has yield below one, wrong partial products carry forward, and with few glue types they can bind where they should not. The fractal DNA arrays built this way (four stages, from memory) lost most of their yield at the largest size.
- **Target:** a staged scheme with constant glue types in which stage errors are corrected or filtered, with a proved final yield as a function of per-stage error, and the trade-off between number of containers, stages and redundancy.
- **Search result:** the original paper itself lists as open "whether a staged assembly can be robust against such errors". Later theory tightens stage and container counts in the error-free model. Doty gives one hierarchical square construction with strong tolerance of spurious growth. A physics paper (Holmes-Cerfon and Wyart) reports good yield for five generations of hierarchy in simulation. No robust staged construction with a yield theorem turned up.
- **Worth:** speculative, large in the owner's sense: it is the same kind of object as L-001 (proved error rate) for the route experiments actually use.
- **Kin:** L-001, L-004, L-077, V-051, V-189.

### X2. Programmed assembly from parts that need only one bond to attach (L-086)

- **Where it came from:** RP-368 and RP-369. All known programmable assembly relies on a part attaching only when two bonds match at once. That cooperative step is the main source of laboratory errors and is hard to engineer in proteins and colloids at all. Whether single-bond attachment can compute is called the field's most notorious open problem; a 2024 paper builds squares with single bonds and a proved success probability at logarithmic part count.
- **Capability:** algorithmic assembly in materials where cooperative binding cannot be engineered.
- **Target:** computation, not only squares, by single-bond assembly with a stated error probability and part count; or a proof that it is impossible in two dimensions, which would tell experimenters to stop.
- **Search result:** the laboratory motivation is stated in the theory papers themselves (erroneous single-bond attachment ruins cooperative designs). Universality is proved for variants: three dimensions, a synchronous model, tiles with shaped edges. The plain two-dimensional case is open.
- **Worth:** speculative. Weak point: it is a famous open problem with a long record of attempts, so it is not neglected, and the probabilistic model's realism for real kinetics is unchecked.
- **Kin:** L-001, V-009.

### X3. The fewest moves to sort thousands of trapped atoms into a perfect array (L-087)

- **Where it came from:** RP-384. Neutral-atom quantum computers load atoms at random and must shuffle them into a defect-free grid before atoms are lost; every move and every millisecond costs atoms.
- **Model:** designed (which beams move which rows and columns together).
- **Target:** a lower bound on the number of parallel moves under the real hardware constraints, and a schedule that meets it, with the expected number of lost atoms.
- **Search result:** a crowded engineering literature. Algorithms report fitted exponents of about 0.47 to 0.71 for moves against array size; one paper states moves scale with the side length; a 2026 paper poses the minimum-move problem directly. No proved lower bound turned up.
- **Worth:** small to moderate. Heuristics already assemble arrays of several thousand atoms (from memory), so the test "heuristics get most of the benefit" probably applies.
- **Kin:** V-354; the warehouse-robot results in the new ECON.operations note.

## Considered and not written up

- **Leak-robust compilation of reaction networks (RP-389) with V-011 and V-034:** the owner graded the neighbouring L-003 "too biophysics experiment bottlenecked".
- **Pathway-free computation (RP-373):** correctness as an equilibrium property would remove kinetic traps by construction, but the known encodings are very large; same family as L-077.
- **Patchy-particle uniqueness certificate (RP-378), local rules (RP-377):** already L-004 and L-030.
- **Motor efficiency bound and the walker that would meet it (RP-392, RP-393):** the walker statement is the worker's own, unchecked; worth pairing with the molecular-motor value leaf from today's LIFE.biophysics note once that is imported.
- **Nanoparticle size focusing (RP-395):** growth laws are fitted.
- **Crossbar and nanotube leaves (RP-382, RP-383):** same ground as L-037, L-041, L-079.

## What I noticed

- X1 is the best candidate of today's four patches by the owner's stated taste, and it came from a result leaf of the kind the first result pass did not collect: theory from inside an engineering subfield, not from a mathematics department.
- The note's status lines rest on abstracts and memory. X1's "open" is supported by the search; the others less so.

## Sources for the searches

- https://arxiv.org/pdf/0803.0316 , https://arxiv.org/pdf/1510.03919v2 , https://www.cs.ucdavis.edu/~doty/papers/phsa-journal.pdf , https://pdf.arxiv.org/pdf/1505.07501v1 (staged and hierarchical assembly)
- https://arxiv.org/pdf/2408.06241 , https://arxiv.org/pdf/1406.6889 , https://arxiv.org/pdf/1507.06365 , https://arxiv.org/pdf/1903.05774 (single-bond assembly)
- https://arxiv.org/pdf/2511.16303 , https://quantum-journal.org/papers/q-2026-07-29-2177/pdf/ , https://www.arxiv.org/pdf/2209.08038 , https://ar5iv.labs.arxiv.org/html/2210.10364 (atom rearrangement)
