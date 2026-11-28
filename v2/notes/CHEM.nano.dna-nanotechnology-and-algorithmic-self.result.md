# CHEM.nano.dna-nanotechnology-and-algorithmic-self: DNA nanotechnology and algorithmic self-assembly (result pass)

## Before reading
The theory of programmed assembly from DNA pieces has four main families of result. (1) Simulation and classification: "intrinsic universality", which asks whether one fixed set of tiles can imitate every other tile system, and which is used to rank assembly models by power. (2) Resource bounds: how many tile types, how big a seed, how many stages or how much time a target shape or pattern needs, usually with matching lower bounds from information theory. (3) Computational complexity of the design-and-check tasks (verifying that a system builds only the target, folding and routing problems). (4) Bridges to real DNA: thermodynamic models, error-correcting block constructions, and the newer slat models used in DNA origami. I already hold leaves on temperature-1 universality, staged assembly, time, proofreading, thermodynamic binding networks, tile displacement, scaffold routing and sequence design (RP-368 to RP-377, T-P14), so below I look for what is not in those. From memory I expected: intrinsic universality of the standard model, non-universality of the non-cooperative and two-handed models, the single-polygon universal tile, signal-passing tiles, the equivalence of tile assembly with cellular automata, and the open question of tight tile counts at temperature 1.

## Sources
- S1 | https://arxiv.org/pdf/1309.1265 (Woods, "Intrinsic universality and the computational power of self-assembly", MCU 2013) | read in full: yes | survey of what is known about simulation between assembly models, with a figure of which classes can simulate which, and a future-work list | new leaves: 8
- S2 | https://arxiv.org/pdf/2611.32980 (Wylie, "A strongly subquadratic algorithm for unique assembly verification in the abstract Tile Assembly Model", 24 Nov 2026) | read in full: yes for abstract, introduction, definitions, contributions and theorem statements (about 3500 words, proofs are not in the document; it says the results were found with an AI system and points to public verification code that I did not open) | complexity of checking that a tile system builds exactly one target | new leaves: 3
- S3 | https://arxiv.org/pdf/2211.03877 (Alseth and Patitz, "The Need for Seed", SODA 2023) | read in full: no (abstract and introduction only, about 2 pages of a long paper; I did not read the proofs or a conclusion section) | when a many-tile starting seed can be replaced by a single tile | new leaves: 3
- S4 | https://arxiv.org/pdf/2405.06205 (Drake, Hader, Patitz, "Simulation of the abstract Tile Assembly Model using crisscross slats", 2024) | read in full: no (abstract, introduction, statement of results and table, definitions of simulation; not the constructions) | slats (long DNA origami bars) as an alternative to tiles | new leaves: 2
- S5 | https://export.arxiv.org/api/query (abstracts only of arXiv 2405.18630, 2402.16284, 2305.01877, 2406.19595, 1709.07922) | read in full: no (abstract only; the full texts were not opened) | recent tile-assembly results | new leaves: 6
- S6 | reference lists of S2 and S3 (titles of other papers) | read in full: no (titles and venues only) | pointers to results on verification, staged assembly, high-temperature assembly | new leaves: 3

## Result leaves
### R: Slat systems can simulate tile systems: for every system in the abstract Tile Assembly Model at temperature 2 there is a system of crisscross slats (long bars in two layers, each bar with c redundant binding regions, c chosen freely) that simulates it exactly, including its growth order, at scale 5c by 5c using at most 13c slats of length at most 5c per simulated tile; for simpler classes (zig-zag growth only: 2c by 2c scale, 4c slats of length 3c) the scale is smaller.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Drake, Hader and Patitz 2024 (S4, Table 1). Five classes of tile system (zig-zag, standard, standard with across-the-gap cooperation, directed temperature 2, all systems) with scales 2c, 3c, 3c, 4c, 5c. Not known whether the scale factors are optimal.
- type: simulation between models, with scale cost
- used: not used outside the field; motivates designs of origami slat experiments
- mark: in source
- source: S4

### R: Provable error behaviour of slat assembly: in a slat model with coordination number c (each slat attaches through c redundant regions), the probability that a wrong slat set persists, or that growth starts without the seed, falls off at a stated rate in c, and there is a design of slats for any tile system with a proved bound on overall yield in terms of c and the number of slats.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: open
- detail: S4 says only that error resistance is expected because several mismatched slats must meet in just the right way, citing simulation; no proved bound is stated in the pages I read. Missing: a stochastic model of slats with an error theorem comparable to proofreading tile sets.
- type: error bound for a designed assembly system
- used: not used
- mark: own
- source: S4

### R: Open: intrinsic universality of other assembly models. It is not known whether the hexagonal tile model, the polygon tile model, the active-molecule model (Nubots, where assemblies can move relative to each other), the signal-passing tile model, or the slat model has a single tile set that simulates every system of its own kind.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: open
- detail: Listed as open in Woods 2013 (S1 Figure 1 and future work). Status after 2013 not checked; some of these may have been settled since, which I did not verify.
- type: classification of models by simulation
- used: not used outside the field
- mark: in source
- source: S1

### R: The non-cooperative (temperature 1) tile model cannot simulate arbitrary tile systems: there is a very simple cooperative system that no non-cooperative system can simulate, even in three dimensions where non-cooperative systems are Turing universal.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Meunier, Patitz, Summers, Theyssier, Winslow and Woods 2013 (S1). Shows that being able to compute (universality) is strictly weaker than being able to imitate any assembly process. It is a separation between models, not a statement about what temperature-1 systems build.
- type: separation between models
- used: not used outside the field
- mark: in source
- source: S1

### R: The two-handed (hierarchical) model, in which whole assemblies can join, is not intrinsically universal across all temperatures, yet for each temperature c at least 2 there is a tile set universal for temperature c, and for each base c the classes of temperature c, c squared, c cubed and so on form an infinite hierarchy of strictly increasing simulation power.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Demaine, Patitz, Rogers, Schweller, Summers and Woods, ICALP 2013 (S1). Formalises that more long-range interactions are strictly more powerful.
- type: infinite strict hierarchy
- used: not used outside the field
- mark: in source
- source: S1

### R: A single rotatable, flippable polygon can simulate any tile assembly system or Turing machine when started from a suitable seed of copies of itself; with translation only (no rotation) and a seed of at most three pieces this is impossible; and any aperiodic set of square or hexagonal tiles compiles into one regular polygon whose tilings are aperiodic, with tiny gaps.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Demaine, Demaine, Fekete, Patitz, Schweller, Winslow and Woods 2012 (S1 "The One"). The construction hides information in geometric fit, which no physical realisation has attempted.
- type: universal construction with one component type
- used: not used outside the field
- mark: in source
- source: S1

### R: Signal-passing and cellular-automaton bridges: in the two-handed model one fixed three-dimensional tile set, with a constant number of layers, simulates any two-dimensional signal-passing tile system (tiles carrying single-use DNA strand-displacement wires); and there is one cellular automaton that simulates every tile assembly system and one tile set that simulates every nondeterministic cellular automaton from a finite starting pattern.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Hendricks, Padilla, Patitz and Rogers 2013; Hendricks and Patitz 2013 (S1). A later paper (title in S5/S6 only) gives universal shape replication with signal-passing tiles.
- type: translation between a growth model and a synchronous computation model
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: no two-dimensional temperature-1 system simulates the "zig-zag" systems (systems that grow back and forth in rows and implement Turing machines the usual way). If true it would show that no deterministic two-dimensional non-cooperative system computes in the usual way.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: open
- detail: Posed by Woods 2013 (S1). The known separation proof also covers three dimensions where the zig-zag simulation does exist, so a new idea is needed to use planarity. Related to RP-368, which asks the computation question directly.
- type: separation by simulation in the plane
- used: not used
- mark: in source
- source: S1

### R: Open: a tile set U such that, for any seed assembly chosen by an adversary, U at temperature 2 simulates some tile system from a non-trivial class, and every member of the class arises this way (a "factor simulation" notion borrowed from cellular automata).
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: open
- detail: Posed by Woods 2013 (S1). The aim is a fixed tile set robust to a corrupted or arbitrary seed; related to seedless nucleation errors in experiments.
- type: simulation robust to arbitrary input
- used: not used
- mark: in source
- source: S1

### R: Replacing a many-tile seed by a single tile: a system with a multi-tile seed can be turned into one with a single-tile seed that faithfully reproduces its dynamics at scale factor 3 (each tile becomes a 3 by 3 block), scale factor 3 is optimal, and there are multi-tile-seed systems for which no single-tile-seed system at scale 1 or 2 even produces the same set of final shapes.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Alseth and Patitz, SODA 2023 (S3). The resulting tile count is proportional to the size of the old tile set plus seed times scale; a second transformation reaches tile count proportional to the Kolmogorov complexity of the system, based on the 2012 universal construction.
- type: transformation with optimal scale factor
- used: not used outside the field
- mark: in source
- source: S3

### R: Undecidability of blocking: it is uncomputable to decide whether the simple way of building a multi-tile seed from one tile (hard-coding tiles that grow into the seed) is safe, that is, whether growth from the seed could be blocked by already-placed tiles in some growth order.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Alseth and Patitz 2023 (S3 abstract). Notable as an uncomputability statement about a designed system's geometry, not just about what it computes.
- type: undecidability of a design property
- used: not used
- mark: in source
- source: S3

### R: A single tile system that simultaneously and in parallel simulates every tile assembly system exists, and a link is shown between this system and the existence of universal systems in other models.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Alseth and Patitz 2023 (S3 abstract); I did not read the construction.
- type: universal construction
- used: not used
- mark: in source
- source: S3

### R: Unique assembly verification, upper bound: deciding whether a two-dimensional abstract tile system at any constant temperature builds one given shape and nothing else, was known only in time of order n squared plus n times t (n final tiles, t tile types) from 2002; for temperature 1 it takes n log t. A 2026 preprint claims time of order n to the 1.975 for any constant temperature in two dimensions (a strongly subquadratic bound, n^(71/36) up to logarithms, or n^1.975 when t is order n) and a logarithmic-factor gain in three dimensions.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Wylie 24 Nov 2026 (S2). The preprint says its results were discovered with an AI system, gives no proofs in the document, and points to public generated details and verification code; unrefereed. Missing: proofs read and checked by humans; whether near-linear time is possible; the exponent is far from any lower bound.
- type: algorithm with proved running time (claimed)
- used: not used outside the field
- mark: in source
- source: S2

### R: Unique assembly verification in barely three dimensions (assemblies two tiles high): P-complete, hard for the complement of the Orthogonal Vectors problem (so no strongly subquadratic algorithm unless the Orthogonal Vectors Conjecture fails), and under Circuit-SETH (a strong assumption on circuit satisfiability) no algorithm in time n to the 2 minus epsilon; every three-dimensional verification instance reduces to a two-layer one at temperature 2 with a single-tile seed.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Wylie 2026 (S2): theorems 2 to 4 are stated; the last (slab simulation) is explicitly listed as a claim with no formal definition of simulation. Same provenance caveat as above. This gives a conditional separation between two and three dimensions.
- type: conditional lower bound, completeness
- used: not used
- mark: in source
- source: S2

### R: Verification of staged assembly systems (tiles added in separate bins and stages) is PSPACE-complete, and circuits can be computed covertly inside assemblies (the final shape reveals nothing about the computation).
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Caballero, Gomez, Schweller and Wylie, ESA 2021, and Cantu, Luchsinger, Schweller and Wylie, Algorithmica 2019 (titles in the reference list of S2 only; I did not read them). Covers the cost of certifying a staged protocol.
- type: complexity of certification
- used: not used
- mark: own
- source: S6

### R: Any shape can be built with a constant number of tile types if the temperature is allowed to be large: trading the temperature for the information otherwise carried by the tile set.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Chalk, Luchsinger, Schweller and Wylie, ESA 2018 ("Self-assembly of any shape with constant tile types using high temperature"; title and venue from S2/S3 reference lists only). The temperature needed grows with the shape; whether the physical meaning (many simultaneous bonds) is realisable is not addressed.
- type: trade-off between temperature and tile count
- used: not used
- mark: own
- source: S6

### R: Strict self-assembly of discrete self-similar fractals (Sierpinski-carpet-like shapes, the shape itself with nothing extra) is possible in the abstract Tile Assembly Model for a broad class of such fractals, and there is a polynomial-time test of whether a given subset of the plane generates a fractal that some tile system produces; a Tree Pump Theorem (a lemma like the window movie lemma that constrains the set of productions rather than the system) is proved on the way.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: 2024 arXiv 2406.19595 (S5, abstract only). The abstract calls this the answer to a long-standing open question. It seems to sit awkwardly beside an earlier result that hierarchical growth is necessary to assemble some fractals (title of 1807.04831: "Hierarchical growth is necessary and (sometimes) sufficient to self-assemble discrete self-similar fractals"); my belief that Sierpinski-triangle-type fractals cannot be strictly built one tile at a time is not contradicted by the 2024 abstract, which treats carpet-like fractals, but I did not check the full texts.
- type: constructive existence plus decision procedure
- used: not used
- mark: in source
- source: S5

### R: Tight tile-type counts for colour patterns: the number of tile types needed to paint a 2-coloured pattern on the surface of a square assembly is characterised exactly for a family of patterns, and for an infinite series of patterns there is an exponential gap between systems restricted to one plane and systems allowed two planes.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Drake, Patitz, Summers and Tracy, Natural Computing 2025, arXiv 2402.16284 (S5 abstract only). Missing: the same for patterns with many colours or arbitrary patterns.
- type: matching upper and lower bounds on tile count
- used: not used
- mark: in source
- source: S5

### R: Non-cooperative systems and efficient paths: in two-dimensional temperature-1 systems built from n tile types one can make paths of length about n log n, but only with a form of non-determinism (different terminal shapes that all contain the path); it is proved that this non-determinism is strictly necessary, and this implies that building an n-wide square with 2n minus 1 tile types is asymptotically optimal for directed non-cooperative systems; what is open is the non-directed case.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: arXiv 2405.18630 (S5 abstract only; the title speaks of a linear bound on the size of the finite terminal assembly of a directed non-cooperative system). I did not read the argument and the abstract's wording of the two claims is compressed, so the exact statement should be checked before use. Related to RP-368.
- type: lower bound for a restricted model
- used: not used
- mark: in source
- source: S5

### R: Intrinsic simulation hierarchy across dimension, diffusion and directedness: for the models formed by choosing two or three dimensions, free or restricted diffusion of tiles, and directed or non-directed systems, it is known which are intrinsically universal, and direct simulations show that in some cases one model is strictly more powerful than another and in others pairs of models have mutually exclusive capabilities. In particular the class of directed aTAM systems is not intrinsically universal.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Hader, Koch, Patitz and Sharp, SODA 2020; and the 2023 cross-model paper arXiv 2305.01877 (S5 abstract only).
- type: classification of models by simulation
- used: not used
- mark: in source
- source: S5

### R: Thermodynamic design of computation: in the thermodynamic binding network model (monomers as unstructured collections of binding sites, no geometry) Boolean AND and OR formulas and a self-assembling binary counter can be designed so that the thermodynamically favoured states, the minimum of bond energy balanced against the number of separate complexes, are exactly the desired outputs.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Winfree and collaborators, arXiv 1709.07922 (S5 abstract only). Complements RP-373, which records universality and the encoding cost. A companion paper (title only: 1709.08731, "Computing properties of stable configurations of thermodynamic binding networks") studies how hard it is to compute the stable configurations; I believe, from memory only, that this is NP-hard.
- type: equilibrium-based design with proved correct output
- used: not used outside the field
- mark: in source
- source: S5

### R: Active assembly in polylogarithmic time: in the Nubots model, where assemblies can grow and move relative to each other, algorithmic shapes and patterns (including squares) can be built in time polylogarithmic in their size, which no passive tile model can match for squares.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Woods, Chen, Goodfriend, Dabby, Winfree and Yin, ITCS 2013 (cited in S1; I read only the citation and the survey's remarks).
- type: speed-up from moving parts
- used: not used
- mark: in source
- source: S1

### R: Open: tight tile complexity of thin rectangles in three dimensions at temperature 1. Square assembly with an optimal number of tile types at temperature 1 in three dimensions has been settled, and the tile count for a thin rectangle (width k, length n) has improved lower and upper bounds, but the two do not match for all widths.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Furcy, Micka and Summers, Algorithmica 2017, and Furcy, Summers and Withers 2021 (titles in S2 reference list and S5 listing only); statement of what is unmatched is from the title ("improved lower and upper bounds"), not read.
- type: gap between upper and lower bound
- used: not used
- mark: own
- source: S6

## Link hints
- Slat simulation of tile systems with V-009: a route to programmed patterns whose assembly errors are suppressed by redundancy, if a proved error bound in the coordination number is added.
- Provable error behaviour of slat assembly with V-526: DNA machines that assemble correctly and cheaply need a yield guarantee that slats may provide.
- Slat systems with V-189: large multi-part crystals by designing the assembly pathway rather than bonds.
- Single-tile seed theorem (scale 3) with V-360: one stock mixture from which a chosen structure grows when its seed is added, because seeds carry the stored program.
- Intrinsic universality hierarchy with V-360: whether one mixture can contain every stored structure is a universality question.
- Tight tile counts for patterns with V-009: programmed patterns below lithography reach, with a minimum-parts guarantee.
- Thermodynamic design of computation with V-044: folding to a single stable target by making the target the free-energy minimum.
- Thermodynamic design of computation with V-051: assembly of prescribed finite structures with provable yield through energy-defined targets.
- Verification complexity (unique assembly verification, staged PSPACE-completeness) with V-194: compile and test a design in simulation before building, which needs verification that is fast enough.
- Verification complexity with V-051: a certificate that a design assembles only the target.
- Active assembly in polylogarithmic time with V-562: self-assembling systems with their own clocks need time-bounded active growth.
- Open intrinsic universality of slat and signal-passing models with V-557: rewritable DNA structures require well understood reconfiguration dynamics.
- Fractal strict assembly with V-522: self-similar large structures from few component types.

## Impressions
The most transferable pieces are the simulation theory (a precise way to say that one fabrication process contains another) and the verification-complexity results (what it costs to certify a designed assembly). The slat results are the nearest to an experimental bridge, and the gap there is a proved error bound, which is exactly the kind of statement the owner values. The pages read were all about idealised models; none contained a theorem about real DNA beyond the thermodynamic binding model. One page (S2) is a very fresh preprint whose proofs are not in the text, and its AI provenance should make a checker cautious; a machine-checked proof of its algorithm would be both a useful test and a target.

## Not covered
Kinetic and physical models (Winfree kinetic tile model, nucleation theory), DNA origami folding design beyond scaffold routing, DNA strand-displacement circuits (belong in molecular programming), oritatami (co-transcriptional RNA folding) and shape-replication results, hexagonal and triangular tile systems, and the Patitz survey and Doty's 2012 survey, which I could not open (publisher sites are blocked).
