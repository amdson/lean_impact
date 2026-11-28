# Patch 16 (seeded wide patch): "the wanted structure is the lowest state, but the material does not get there", across soft matter and living chemistry

Written 28 November 2026 by patch worker D, in the form of patch 5.

**Seed:** one result type, taken from three leaves. (1) Directed self-assembly with a guarantee (RP-410, open, the note's own formulation): the perfect pattern is the lowest-energy state, and nothing is proved about the defective states that are merely long-lived. (2) Thermodynamic binding networks (RP-373): designs in which the target is correct as an equilibrium property, with no statement about how long equilibrium takes. (3) Cascades of imperfect separators (the last leaf of `CHEM.soft.result.md`): any purity can be reached from poor stages at bounded cost. The shared question: when the target is the best state by design, what guarantees arrival, and what repairs a wrong arrival?

**What was read in full:** the result leaves named above and the neighbouring block-copolymer and reaction-network leaves; the titles of all result and value leaves in my territory; then in full the value sections for: directed self-assembly in both notes (V-032, V-048); multi-step assembly of finite structures (V-051); many-part crystals by pathway design (V-189); protein building blocks with a low error rate (V-522); cell-free mixtures that regenerate their cofactors; the self-reproducing synthetic cell (V-550). Patches 4 and 5 in full. Not read: the other value sections; patches 2 and 3 only through their links in `links.md`.

**Method:** four searches, summaries only, no page opened. Nothing is verified. Worth statements are guesses. "From memory" marks my own unchecked recollection.

## Candidates, in my order

### B1. A man-made chaperone: one fuel-driven repair rule, ignorant of the target, under which any designed assembly reaches its target and kinetic traps cannot persist

- **Where it came from:** three value leaves from three notes name the same obstacle in almost the same words: "kinetic traps and crosstalk" (V-051), "strong designed bonds cause kinetic traps" and "limited understanding of trapped multicomponent assemblies" (V-189), "competing misfolded structures" (V-522). Every link so far attacks this by designing the parts or the pathway (L-001, L-077, L-085, L-086). Cells do something else: a general-purpose machine (a chaperone) spends fuel to pull apart whatever is wrongly formed, without knowing what the right structure is. The separator leaf says the same in another field: poor stages plus recycling reach any purity.
- **Capability:** assembly of large structures from many part types at high yield with strong bonds and at speed, because errors are removed after the fact instead of being avoided by growing slowly near the melting point. The same repair kit would serve every target built from the same kind of parts.
- **Model:** designed. Parts with stated bonds (the tile model or the bond-counting model of RP-373), plus one added reaction: a fuel-burning step that removes a part, at a rate that depends only on what can be sensed locally, for example how many of that part's own bonds are unmatched.
- **Failure:** inside the model. Without repair there is a proved trade-off: growth speed falls as the square of the error rate (Winfree's kinetic tile model, from memory), and passive redundancy (the proofreading tile sets of L-001) buys accuracy with size. A repair rule faces its own problem: a correct but unfinished structure also has unmatched bonds, so a careless rule eats good intermediates as fast as bad ones.
- **Target:** a local removal rule and a class of designs for which (a) the finished target is the only structure the rule leaves alone, (b) from any starting mixture the yield of the target tends to one in time polynomial in its size, (c) the fuel spent per part placed is bounded, and (d) the speed at a given error rate beats the passive trade-off. Or a proof that no rule which sees only one part's bonds can do this, with the least extra information that suffices.
- **Search result:** the search found experiments in which fuel takes DNA tile tubes apart and lets them re-form (RNA fuel, redox fuel, 2020 to 2023) and a general remark that breaking local bonds lets particles leave traps. It found no theory of a target-independent repair rule and no yield statement. I did not search the protein-chaperone modelling literature ("iterative annealing"), where a related model may exist. From memory: fuel-driven error correction is analysed for copying single chains (kinetic proofreading) and a 2016 paper gives design principles for non-equilibrium assembly; neither is a construction of this kind.
- **Worth:** speculative, and in my view the largest in this patch: it would change how every bottom-up assembly is run, not one design. A guess.
- **Weak point:** the rule may turn out to be the same as lowering bond strength, which experiments already do by slow cooling; part (d) of the target is what separates a new object from a restatement. Building the sensing step in real molecules is a second, separate difficulty.
- **Kin:** L-001, L-077, L-085, V-189, V-051, V-522, RP-373.

### B2. Guide patterns for block-copolymer lines under which no long-lived defect exists

- **Where it came from:** RP-410 against V-032 and V-048, which have no link yet. The polymer forms lines by itself at a spacing of ten to twenty nanometres; a sparse guide pattern printed by lithography tells the lines where to sit. The values say the method "never met" the required defect rate.
- **Capability:** the finest chip layers patterned by a spin-coated film and a coarse guide, or used to repair the random defects of extreme-ultraviolet lithography.
- **Model:** the note marks one value "designed" and the other "fitted". The guide geometry is designed; the polymer free-energy model is a standard field theory with a few measured parameters. This is weaker than a tile set.
- **Failure:** inside the model, and the search made it specific. The perfect pattern is the lowest state. Defects are pairs of line-ends (dislocations) that must meet to cancel. Close pairs cancel over a barrier of about one unit of thermal energy. Pairs several lines apart face "multiple consecutive barriers", ten times larger, and the path depends on where the pair sits relative to the guide stripes: sliding along the stripes is free, crossing them is not.
- **Target:** for a guide of given stripe width, strength and multiplication factor (how many polymer lines per printed line), a proof that every defect pair has a cancelling path whose highest barrier is below a stated bound, so that the defect density after a stated anneal time is below 0.01 per square centimetre; and the largest multiplication factor and placement error for which this holds. The proof would be computer-assisted, as the note suggests.
- **Search result:** barrier calculations for particular defects exist (2014 to 2017, string method and field theory); recent work says the patterns "often represent metastable states"; the industry target of 0.01 per square centimetre is stated. The search found no guide-design rule that excludes long-lived defects and nothing on the multiplication factor.
- **Worth:** the note gives patterning as a large share of a roughly 500 billion dollar industry; the saving is a guess.
- **Weak point:** the owner's tests bite twice. The model is partly fitted, and the method stalled partly because "competing technology improved", which is outside the model. Also a guarantee about a process that nearly works, not a new object.
- **Kin:** V-032, V-048, RP-410, L-001.

### B3. Structures that stop growing at a chosen size, from the fewest part types

- **Where it came from:** V-522 says protein assemblies of "a few dozen to a few hundred subunits exist" and larger ones fail. A shell or tube closes on itself at a size set by the angle between parts, and thermal wobble of that angle lets neighbouring sizes form.
- **Target:** for parts with a stated angular tolerance, the least number of part types that gives a closed structure of N parts with the wrong sizes suppressed below e, as a function of N and the tolerance; and a design that meets it for shells, not only tubes.
- **Search result:** largely an existing line of work. A 2023 to 2024 paper (Videbaek and others, "Economical routes to size-specific assembly of self-closing structures") reports an "economical limit": the minimum number of components for full selectivity at any size, from experiment and theory, for tubes. A review covers the single-type mechanisms. I did not open the paper, so I do not know how general or how rigorous the limit is.
- **Worth:** moderate. **Weak point:** probably extension of known work.
- **Kin:** L-004, L-030, V-522.

### B4. A minimal self-reproducing chemical system with a proof that copying, growth and division stay in step

- **Where it came from:** V-550 asks for "a model of a minimal reproducing chemical system with a proof that growth, division and information copying close up".
- **Target:** a reaction network inside a growing compartment for which, whatever the rate constants in a stated range, the contents double exactly once per division (so composition neither dilutes away nor piles up), and a faster-copying parasite cannot take over.
- **Search result:** half done. Necessary and sufficient conditions for steady growth of any conservative reaction network in a membrane, "independent of reaction kinetics, membrane characteristics or nutrient flux", were published in 2015 (I read only the summary). Synchrony of division with copying is reported from simulations of particular models, not as a theorem. The parasite part was set aside by patch 5 as laboratory work.
- **Worth:** speculative. **Weak point:** the note's own source blames the experiments (replication coupled to protein synthesis in one mix); the owner marks that down.
- **Kin:** V-550, RP-388.

## Considered and not written up

- **Cell-free mixtures that hold their own energy level:** the structural theory of holding a concentration fixed whatever the amounts (RP-388) and of integral feedback built from molecules exists and has been proved necessary in its class (from memory); the rest is enzyme cost.
- **Purifying carbon nanotubes to the purity logic needs by a cascade of poor separations:** cascade theory is from 1951 and is used; the stop is measuring purity at that level, not the cascade.
- **Liquid-crystal defect layouts that route particles; foams and gels with a stiffness rule:** no failure inside a designed model that I could state; small worth.
- **Swimmers and the scallop theorem:** steering many micro-swimmers with one global field has controllability results already (from memory).
- **Sequence-exact polymers:** moved to patch 15 (A1).

## What I noticed

- B1 came from reading three value sections side by side: the same obstacle in three notes, and a class of answer (repair instead of prevention) that none of the eleven assembly links uses.
- The seed gave a ranking by itself: where the "arrival" problem is in a fully designed model (B1) the candidate is bold; where the model is partly fitted (B2) or the stop is experimental (B4) it is not.
- B3 and half of B4 are mostly done. I have said so plainly; they are written up so the coordinator can decide.

## Sources for the searches

- https://pmc.ncbi.nlm.nih.gov/articles/PMC8662731 , https://chemrxiv.org/engage/chemrxiv/article-details/6282a99f44bdd5a43565a443 , https://arxiv.org/pdf/1108.4542 (fuel-driven disassembly, kinetic traps)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4655562 , https://www.osti.gov/servlets/purl/1487452 , https://link.aps.org/accepted/10.1103/PhysRevLett.113.168301 , https://meetings-archive.aps.org/mar/2017/b6/5/ (defect barriers in directed self-assembly)
- https://arxiv.org/pdf/2311.01383 , https://arxiv.org/pdf/2007.01927 (size-limited assembly)
- https://arxiv.org/pdf/1411.6772 , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6789472/ , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4284459/ (protocell growth)
