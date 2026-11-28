# Second track: capabilities that do not work yet

Written 27 November 2026 by the coordinating model. The first track asked what share of an existing cost mathematics can move, which scores zero for anything that does not yet work. This track asks a different question, for systems that are **designed to obey a specified model**, so that an exact result about the model carries over to the thing built.

## The four tests

1. The capability does not work yet, or works only at toy scale or at prohibitive cost.
2. The system is engineered to match a discrete or specified model. The model is a specification, not a fit to data.
3. Practitioners attribute the failure to design (competing structures, accumulated error, overhead), not to physics outside the model.
4. A statement of what the capability would be worth if it worked. Always speculative.

Each candidate below was written from memory, then checked by one web search read from the result summary. Nothing is verified. Seven searches were run; two candidates are unsearched.

## Candidates that pass, in my order

### S1. Computing on encrypted data at low overhead

- **Capability:** A cloud server computes on data it cannot read (fully homomorphic encryption). It works, at a slowdown the search result puts at 2 to 6 orders of magnitude against ordinary computation.
- **Test 2:** Passes fully. The scheme is a mathematical construction; nothing is fitted.
- **Test 3:** Passes. The cost comes from the noise-refresh step (bootstrapping), which the sources name as the dominant bottleneck. That is a property of the construction.
- **Worth:** Large. It would remove the need to trust a cloud provider with medical, financial or personal data, and would allow joint computation on data that cannot be shared.
- **Target:** A scheme or refresh procedure with provably lower amortised cost per operation at a stated security level, or a lower bound showing what overhead is unavoidable for the known family of constructions.
- **Checkability:** Correctness and cost are exact. Security is relative to a hardness assumption, as for all cryptography.
- **Record of attempts:** Long and active since 2009, by strong researchers. This is the most crowded candidate here.
- **Related, unsearched:** proofs that a computation was done correctly (prover overhead is also many orders of magnitude), and program obfuscation, which exists in theory since 2020 at astronomically impractical cost.

### S2. Algorithmic self-assembly with a proved error rate at scale

- **Capability:** Molecular tiles that assemble themselves into a programmed pattern, as a route to building structures below the reach of lithography. The largest demonstration I found is a 2019 system with 355 tile types and under 1 error in 3,000 tiles.
- **Test 2:** Mostly passes. Binding rules are chosen by the designer, and the standard kinetic model is simple and widely used. It is still a model of chemistry.
- **Test 3:** Passes in part. Errors come from wrong tiles attaching, growth on flat faces, and unwanted starts. All three are inside the model, so they can be designed against; the search confirms face errors are a main source and are not handled by the basic redundancy scheme.
- **Worth:** Speculative. If error rates fell fast enough with modest redundancy, patterns of billions of elements become conceivable. Uses would be templates for circuits and photonic materials.
- **Target:** A tile-set construction whose error rate falls exponentially in a redundancy parameter, covering all three error types, with tile count growing more slowly than the square of that parameter; or a lower bound on the cost of reliability.
- **Search result:** The original scheme multiplies tile count by the square of the redundancy. A later variant is proved to give exponential error reduction in a reversible model. One paper studies how the cost of reliability varies between schemes. Nothing recent turned up, so the open part is the optimal trade-off and a combined treatment.
- **Record of attempts:** Real but small: a handful of groups, mostly 2003 to 2019.

### S3. Reliable computing from unreliable parts

- **Capability:** Circuits that compute correctly although each gate fails with some probability or some fraction of devices is defective. This is what hardware built by self-assembly would need, and it would also allow chips to run at very low voltage, where energy per operation falls several-fold and errors appear.
- **Test 2:** Passes. Gate-level fault models are specifications.
- **Test 3:** Passes in part. The theory dates from von Neumann and gives overhead that grows with the logarithm of circuit size; the search found that the best practical schemes are still his original majority-voting one. Industry's response has been to keep devices reliable with margins.
- **Worth:** Moderate to large. Energy per operation is the binding constraint in data centres, and defect tolerance decides whether bottom-up fabrication is usable at all.
- **Target:** An explicit construction with small constants for realistic failure rates (one in a thousand to one in a million per gate), with a proved bound on output error and overhead well under the classical schemes; in particular for memory and for arithmetic, where structure can be used.
- **Search result:** Theory only; nothing on low-voltage practice. A 2025 paper reports constant-overhead fault tolerance for quantum circuits, and it is not clear how much of that transfers back to classical circuits with useful constants.
- **Record of attempts:** Long in theory, thin in practice.

### S4. Molecular circuits that do not leak

- **Capability:** Logic circuits made of DNA strands that react in solution, for diagnostics that compute on several molecular signals. Circuits are limited to tens of gates because gates fire spuriously (leak).
- **Test 2:** Mostly passes. Reactions are designed at the level of strand domains.
- **Test 3:** Passes. Leak is attributed to design, and redundancy schemes reduce it.
- **Worth:** Speculative; diagnostics and research tools first.
- **Target:** The optimal trade-off between leak, circuit size and speed, with a construction that meets it.
- **Search result:** Partly covered. A 2018 design argues leak can be made arbitrarily low; a later paper proves a thermodynamic penalty that can be made arbitrarily large; a 2025 paper says the cost is redundancy that slows the circuit. The open part is the trade-off with speed.

### S5. Building blocks whose only possible product is the target

- **Capability:** Particles with designed sticky patches that assemble into one chosen crystal or shell and nothing else, for photonic crystals and for containers of a fixed size.
- **Test 2:** Passes in part. Which patches bind is designed, but geometry and flexibility are physical.
- **Test 3:** Passes in part. The search found a method that poses the design as a logic problem and can exclude competing structures and some trapped states. It also found that agreement between simulation and experiment is a named pitfall, which is physics outside the model.
- **Worth:** Moderate.
- **Target:** The fewest particle types and patch types that make a given target the unique product, with a certificate that listed competitors are excluded.
- **Search result:** The method exists since 2021 and is in use; the open part is minimality and stronger exclusion guarantees.

## Candidates that fail a test

| Candidate | Fails | Why |
|---|---|---|
| Analog in-memory computing with error-correcting codes | Test 3 | The search found an active line of codes, with a 2026 paper settling two open bounds. They correct outliers. The remaining limit is small analog noise in every cell, which is physics and can only be averaged away at a cost. |
| DNA data storage codes | Test 3 | The sources say synthesis cost is the bottleneck. Codes already tolerate very noisy cheap synthesis (24% base errors in a 2026 preprint). Better codes save a constant factor in redundancy. |
| Block copolymer patterning for chips | Tests 2 and 3 | The energy model is fitted, and the failure was defect rates set by kinetics. |
| Engineered genetic circuits | Test 3 | Failures come from interaction with the host cell, outside any circuit model. |
| Protein design | Test 2 | The energy model is learned from data, and the empirical route now works. Not pursued further. |

## What I take from this

- **The pattern holds.** The candidates that pass are ones where reality is engineered to match an abstraction: cryptographic schemes, tile sets, gate-level fault models. Quantum error correction (`briefs/physics/quantum_error_correction.md`) belongs in this group.
- **Value and crowding move together.** S1 has the largest value and the most strong people already on it. S2 and S3 have few people and speculative value.
- **S2 and S3 are one story.** Self-assembled hardware needs both a way to assemble with few errors and a way to compute on what is left. That pairing is the closest match to the scenario the user raised.
- **Test 4 is a guess every time.** None of the worth statements rests on a source.

## Sources for the searches

- https://resolver.caltech.edu/CaltechAUTHORS:20110309-104203016 , https://yin.hms.harvard.edu/publications/2019.algorithms.pdf , https://arxiv.org/pdf/2405.10911 (algorithmic self-assembly)
- https://arxiv.org/html/2512.18345v2 , https://arxiv.org/pdf/2212.01713 , https://arxiv.org/html/2504.11604v1 (encrypted computation)
- https://arxiv.org/abs/2111.04355 , https://pdf.arxiv.org/pdf/2304.06390 (patchy particle design)
- https://arxiv.org/pdf/2311.02132.pdf , https://arxiv.org/pdf/2512.02760 (noisy gates)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6310779 , https://drops.dagstuhl.de/storage/00lipics/lipics-vol347-dna31/LIPIcs.DNA.31.11/LIPIcs.DNA.31.11.pdf , https://pmc.ncbi.nlm.nih.gov/articles/PMC10127273 (leakless circuits)
- https://arxiv.org/pdf/2605.08973 , https://par.nsf.gov/servlets/purl/10597902 (analog codes)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7582880/ , https://arxiv.org/pdf/2603.14527 (DNA storage)
