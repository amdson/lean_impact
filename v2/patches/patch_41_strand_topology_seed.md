# Patch 41 (seeded wide): the topology of strands as a design variable

Written 28 November 2026 by patch worker J (Opus), in the form of patch 5.

**Seed:** knot, link and braid theory, which the tree holds only as mathematics and almost never uses in chemistry (a search of the csv files found no value leaf about knotted or interlocked molecules and one link that mentions rotaxanes). Leaves read: unknot recognition in quasi-polynomial time (RP-318), hardness of the Jones polynomial, the planar-chain unfolding theorem (RP-168, Carpenter's rule), and from the porous note the finiteness of periodic isotopy types of entangled nets (RP-2127: only finitely many ways copies of a net can be threaded through each other for a given quotient graph). Two classical facts I use from memory: every knot or link is the closure of a braid (Alexander), and two braids close to the same link exactly when related by Markov moves. The question asked of each value: where would a chain's topology, which no thermal motion can change without breaking a bond, be the decisive design variable?

**What was read in full:** the leaves above and nine value sections: the computable definition of an entanglement (V-1347), the cartilage-like hydrogel (V-1335), recyclable cross-linked materials (V-1357), synthetic polymers that fold to one shape, single-strand DNA and RNA nanostructures folding as they are made in cells (V-799), the carbon nanotube fibre, the molecular assembler on a track, the rotaxane muscle layers, and the polymer-synthesis note's "not covered" line, which lists polymer topology (cyclic, brush, knotted) as a gap. **Not read:** any paper beyond search summaries and one abstract.

**Method:** three web searches and one page (an abstract on drops.dagstuhl.de). Nothing is verified. Worth statements are guesses.

## Candidates, in my order

### J-15. Thermosets whose cross-links are topological: networks of interlocked rings that cannot creep while every ring is closed and fall apart when one bond per ring is cut

- **Where it came from:** V-1357 (recyclable cross-linked foams, rubbers and composite matrices that do not creep in use but come apart on a trigger; the source names the trade-off: dynamic bonds that open for recycling let the network flow in use) read against the seed. A network held together by catenation (rings threaded through rings, an "olympic gel") or by rings on threads keeps its topology at any temperature short of bond scission: no exchange reaction exists that lets it flow, because changing which rings are linked requires breaking a ring. Yet cleaving a single designed bond in each ring dissolves the whole network into separate chains. The use-versus-recycle time-scale separation that the leaf asks to be proved becomes a topological statement rather than a ratio of rate constants. The same networks touch V-1335 (fatigue-resistant gels: slide-ring gels, where rings slide along threads, are known to be tough, from memory).
- **Capability:** recyclable rubbers, foams and composite matrices (a class now landfilled or burnt) that hold their shape for decades; soft tough gels whose fracture resistance comes from rings that redistribute load.
- **Model:** designed: the link graph (which rings thread which), ring size, the location of the cleavable bond. Elasticity of such networks is statistical mechanics of a designed topology.
- **Failure:** inside the model, the gap is a design theory: which link graphs give a solid (nonzero long-time modulus) rather than a liquid of loosely linked clusters, what modulus and creep floor a given link graph has, and what fraction of links can be missing before the network becomes a liquid. A 1997 theory says olympic-gel elasticity is set by the topological state and that the modulus at small strain is very weak, with topological constraints acting like cross-links only at larger strain; that is the obstacle a design must beat. Synthesis of large catenane networks is the laboratory side.
- **Target:** for networks of rings with a stated link graph and ring size, (a) a theorem giving the equilibrium modulus and a lower bound on creep resistance from the graph (for example from its rigidity or connectivity in a topological sense, by a percolation-type threshold on links per ring), (b) a construction of link graphs with modulus comparable to a chemical network at the same density, and (c) a proof that cleaving one bond per ring reduces the network to molecules below a stated size. My formulation; no source names it.
- **Search result:** one search. Olympic-gel elasticity theory exists (arXiv cond-mat/9705285, 1997); slide-ring polycatenane networks have been made and compared with covalent networks (2025 Chemical Science; "interlocking rings unlock new material properties", Washington University, undated news page); I found nothing on recyclability or creep of topological networks, and no design rule from link graph to modulus.
- **Worth:** speculative; by my guess the most original candidate in this patch, because it removes the trade-off the source names by construction rather than by tuning a rate.
- **Weak point:** the small-strain softness of olympic gels may be intrinsic; making catenane networks at kilogram scale is chemistry not mathematics; slide-ring materials can creep by ring sliding, so the no-creep claim holds only for fully catenated designs.
- **Kin:** V-1357, V-1335, V-1347, L-074 (lattices whose damage goes where designed).

### J-16. A compiler from a knot or link to a template-directed synthesis: braid word, helicate template and closure pattern, with a proof that only the target topology can form

- **Where it came from:** the seed (every link is a closed braid) read against the record of molecular knots: the eight-crossing 8_19 knot was made from an iron(II) circular triple helicate in which the metal ions fix each crossing and the ligand ends set the braid connections (Danon and co-workers, Science 2017); a nine-crossing composite knot and a link came from a hexameric helicate (Nature Chemistry 2018). Each was a separate campaign.
- **Capability:** molecules, polymers and two-dimensional woven sheets of chosen knot or link type on demand, as a materials toolbox (topological stereochemistry, interlocked polymers, woven frameworks), the way DNA origami made shapes a design input.
- **Model:** designed: a template supplies a fixed braid (a circular helicate with n strands and k turns is a braid of known word); the designer chooses which strand ends are joined; the closure determines the topology exactly.
- **Failure:** inside the model: no general method maps a target knot to a template and closure pattern; the search found that computational sampling of helical templates finds "privileged" knot types and gives a designability score but that "no simple design strategy" existed for further topologies; wrong closures give topological isomers.
- **Target:** for a template family (circular helicates with n strands and k crossings each, with stated end positions), (a) the exact set of knots and links reachable by some closure pattern, (b) for any target, the smallest template that reaches it and the closure pattern, and (c) a uniqueness certificate that among all closures compatible with the ligand design only the target topology forms (a combinatorial statement about which end pairings the ligand lengths permit). Extension to periodic weaves via the finiteness theorem for isotopy types (RP-2127).
- **Search result:** one search. Braid and tangle theory are reviewed for molecular knots (Fielden, Leigh and Woltering 2017); a 2018 Nature Communications study samples helical templates by Monte Carlo, recovers known molecular knots and proposes new ones (10_124 and a 15-crossing knot) with a designability score. No general compiler with reachability and uniqueness theorems was found.
- **Worth:** speculative; the value of arbitrary molecular knots as materials is itself unproved, which is the main weakness.
- **Weak point:** the bottleneck after design is synthesis yield of large helicates; the mathematics of closed braids is classical, so part of the work may be routine once the template family is fixed.
- **Kin:** RP-318, RP-2127, V-1347.

### J-17. An entanglement defined by topology that provably gives the plateau stiffness

- **Where it came from:** V-1347 (a computable definition of an entanglement from chain shapes that predicts the plateau stiffness and its loss under strong flow; "a fundamental understanding ... remains elusive", with knotted and linked rings proposed as a vehicle).
- **Capability:** flow laws for any polymer melt computed from the molecule, with entanglement count as an output instead of a fitted input.
- **Model:** the chain model is designed at the level of a coarse-grained polymer; the stress is statistical mechanics, partly fitted.
- **Failure:** primitive-path algorithms give counts without proof that they match stress.
- **Target:** a topological or geometric invariant of many-chain configurations (pairwise linking of closed or virtually closed chains, minimal-path length) with a theorem relating its density to the plateau modulus in a stated model, and its change under strain.
- **Search result:** no search run (budget kept for J-15 and J-16).
- **Worth:** low as a target for this project: it is a derivation about a material that already works, not a new object.
- **Kin:** J-15, RP-318.

## Considered and not written up

- **Knot-free folding order for single-strand DNA and RNA origami made in cells (V-799):** the clearest topological target in the notes, but done: a DNA 31 (2025) paper gives an efficient strand-routing method that guarantees no "polymerase trap" for any three-dimensional RNA wireframe and implements it in the DNAforge tool, and the ROAD software (Nature Chemistry 2021) checks folding paths for topological barriers. The leaf V-799 should note this.
- **Carbon nanotube fibre strength from architecture:** twist and entanglement of bundles matter, but the source names unresolved physics (shear transfer conflicting with graphite lubricity).
- **Molecular assembler on a track and rotaxane muscles:** topological (rotaxanes) but the obstacles named are chemistry of reading heads and surface assembly.
- **Polymers folding to one designed shape:** a design theory of unique folds is a real target, but it is the protein design problem on a fitted model; the topology seed adds nothing specific.
- **Interpenetration count of framework nets:** a packing question on entangled nets (RP in the porous note); kin to J-16's periodic extension, too small alone.

## What I noticed

- Topology is nearly absent from the tree's chemistry, yet it gives the one kind of guarantee that holds in a fitted world: a linked ring stays linked at any temperature below bond scission. J-15 uses that to turn a rate trade-off into a topological statement, which is the kind of model-independent fact the owner's test favours.
- The best-looking topological target (knot-free co-transcriptional folding) turned out to be solved in 2025, a reminder that molecular programming moves fast.

## Sources for the searches

- https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.DNA.31.6 (abstract read), https://www.nature.com/articles/s41557-021-00679-1 , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6539498/ (co-transcriptional folding design)
- https://ui.adsabs.harvard.edu/abs/2017Sci...355..159D/abstract , https://www.nature.com/articles/s41557-018-0124-6 , https://pmc.ncbi.nlm.nih.gov/articles/PMC6076300 , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5582600/ (molecular knots)
- https://arxiv.org/pdf/cond-mat/9705285 , https://pubs.rsc.org/en/content/articlepdf/2025/sc/d5sc05459a , https://artsci.washu.edu/node/24710 (olympic gels and polycatenane networks)
