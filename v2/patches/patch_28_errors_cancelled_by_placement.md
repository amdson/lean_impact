# Patch 28 (seeded wide): errors cancelled by choosing where each measured part goes

Written 28 November 2026 by the coordinating model.

**Seed:** vector balancing (discrepancy theory): given vectors, choose signs or an ordering so that their sum is far smaller than a random choice gives. The seed is not a leaf in the tree; it came to mind from the Halbach magnet leaf (RP-1099) read next to the portable scanner value leaf. A result leaf is written for it.

**What was read:** result leaf titles of twelve notes in the control, mechanical, aerospace, power, energy, plasma, medical-device and markets territory (about 330 titles, not the detail lines); value leaf titles of ten value notes; in full, the value sections on overconstrained mechanisms, the mobility test and fold-out deployment under tolerance. Three web searches and three arXiv queries; summaries only, no page opened. Nothing is verified. Worth statements are my guesses. Formulas marked "my estimate" are mine and unchecked.

## Candidates, in my order

### M1. Precision magnets from scattered blocks: a placement algorithm with a proved field error

- **Where it came from:** RP-1099 (a ring of blocks whose magnetisation turns at twice the angle gives a uniform field inside and none outside) next to V-479 (a head scanner that works in an ordinary room with a light permanent magnet).
- **Capability:** a light permanent magnet whose field is uniform to tens of parts per million as built, from ordinary blocks whose strength and direction scatter by about one percent, with no long shimming by hand.
- **Model:** designed and linear. The field error at K check points is r = sum over slots i of A_i e_p(i), where e_j is the measured error of block j (three numbers), A_i is the known influence of slot i, and p is the placement.
- **Failure:** inside the model. A random placement leaves r of size sigma times the square root of N. Uniformity as built is thousands of parts per million; scanners need about ten.
- **Target:** a polynomial-time placement rule with a proved bound on r far below the random one, and the limit. Counting placements suggests the best achievable r is about sigma sqrt(N) times (N!) to the power minus 1/d, where d is the number of field patterns to cancel (my estimate); for a thousand blocks and twenty patterns that is below any measurement error. For the sign version of this problem the best known fast algorithms reach exp(-c log(N)^2 / d), far above the counting limit, and there is evidence the gap cannot be closed. So the honest target is: carry the fast-algorithm bound from signs to placements with a structured A, and choose the slot layout so the bound is best.
- **Search result:** portable-scanner magnets are designed by genetic algorithms and mixed-integer shim placement; one summary says the ring "requires external shimming" to reach scanner uniformity. The search found no placement of measured blocks with a bound. From memory: synchrotron undulators have sorted measured blocks by simulated annealing since the 1990s.
- **Worth:** speculative. Useful only if as-built uniformity, not field strength, is what limits these scanners; sources also name low field strength, which is physics.
- **Weak point:** annealing probably gets much of the gain already (see M2's search). The theorem would mainly say how far from the limit practice is.
- **Kin:** V-479, RP-1099, L-088.

### M2. The same question for any structure built from measured parts (struts, mirror segments, shims)

- **Capability:** a large truss or segmented mirror whose shape error is far below its parts' tolerance, by placement alone.
- **Model and failure:** as M1, with A the map from strut length errors to node positions (the matrix of L-088).
- **Target:** as M1, plus the choice of how many spare parts to make: with M parts for N slots, how the residual falls with M minus N.
- **Search result:** mostly done as practice. NASA work from 1989 (Greene and Haftka) measures member lengths, chooses placements by an exchange heuristic and reports surface error and member force down "by two orders of magnitude" on 102- and 660-member trusses; a companion paper notes the problem is a quadratic assignment problem and uses simulated annealing. No bound or limit was found.
- **Worth:** low to speculative. Heuristics already deliver most of the benefit, which is one of the owner's marks against.
- **Kin:** L-088 (this is its measured-parts version), V-410.

### M3. Selective assembly on a moving line: how much buffer buys how much precision

- **Capability:** a production line that measures each part as it arrives and must place it within the next k arrivals (a buffer of k), with a proved product precision.
- **Model:** as M1, online.
- **Target:** the residual as a function of buffer size k: with k = 1 (place at once) online balancing theory gives a residual growing like a power of log N at best; with k = N it is the offline problem. The curve between is the object, with a rule on it.
- **Search result:** online vector balancing is an active field (papers in 2019 to 2026 on random and worst-case arrivals, signs only). I found nothing with a buffer or with placements. Not searched: the manufacturing literature on selective assembly, which arXiv does not cover.
- **Worth:** speculative.
- **Kin:** RP-1099, L-090.

## Considered and not written up

- **Lossless convexification carried to machines with a minimum output (electrolysers, generators, radiation beams with a minimum dose rate):** the averaging argument that removes the non-convexity is old (Shapley-Folkman bounds for generator scheduling, 1983, from memory); start-up costs break it.
- **Constant-rate mode scheduling carried to satellite power, heat, data and momentum budgets:** the sizing question becomes a linear program; routine.
- **Stress-matrix formation control for satellite swarms from ranges only:** exists (affine formation control, from memory).
- **Matched analog components and phased-array element placement:** same mathematics as M1; left to the electronics worker.

## What I noticed

- The seed's counting limit is so far below any heuristic that the real limit in practice is measurement error. That suggests the better question is the layout question (which slot arrangement makes cancellation easy), which nobody seems to pose.
- arXiv queries are useless for engineering practice; both decisive facts came from the web searches.

## Sources for the searches

- https://pubmed.ncbi.nlm.nih.gov/29749974/ , https://arxiv.org/pdf/2403.07761 , https://cds.ismrm.org/protected/24MProceedings/PDFfiles/2827_Tyj2KfROj.html (magnet design)
- https://ntrs.nasa.gov/citations/19890006823 , https://core.ac.uk/works/24870067 , https://ntrs.nasa.gov/citations/19900007535 (member placement in trusses)
- https://arxiv.org/abs/1912.03350 , https://arxiv.org/abs/2606.17991 , https://arxiv.org/abs/2610.00103 (online vector balancing)
