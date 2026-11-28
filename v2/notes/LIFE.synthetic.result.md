# LIFE.synthetic: Synthetic biology and bioengineering (result pass)

## Before reading
Theory in synthetic biology sits in a few separate pockets. (1) Control theory applied to gene circuits: feedback that makes an output return to a set point whatever the parameters (robust perfect adaptation), insulation against load, noise limits. (2) Constraint-based metabolism: a cell's metabolism as a linear system of fluxes, with elementary flux modes (the smallest self-contained pathways), minimal cut sets (smallest sets of reactions to delete) and growth-rate optimisation under resource budgets. (3) Theory of self-sustaining chemistry: autocatalytic sets, error thresholds for copying, replicators in compartments. (4) Information theory of DNA as a storage medium: capacity of a pool of short unordered noisy strands, codes for deletions, codes for primers. (5) Transport and patterning: optimal branching networks (Murray's law, branched transport) and the limits on what a cell can read from a chemical gradient. (6) Bioprocess dynamics: chemostat stability, observers that need no kinetic model, optimal feeding, switched systems. Most of this exists as scattered results in different literatures. Already held in the tree and not repeated: deficiency-zero theorem and reaction-network computing (RP-335, RP-078, RP-386 to RP-391), trace reconstruction (RP-186, RP-187), the DNA storage channel in outline (RP-189) and constrained DNA codes (RP-188), storage codes (RP-205). I give the DNA channel results in more detail than RP-189 because the monograph read here states exact formulas, their conditions and four named open conjectures.

## Sources
- S1 | https://arxiv.org/pdf/2211.05552 (Shomorony and Heckel, "Information-Theoretic Foundations of DNA Data Storage", 2022 monograph) | read in full: partly. Read: abstract, contents, introduction opening, every theorem and conjecture statement in chapters 3 to 5, and chapter 7 (extensions and open problems) in full. Proofs not read | capacity formulas for the DNA channel and the open conjectures | new leaves: 7
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12014531/fullTextXML (Klamt and coauthors, review of minimal cut sets in metabolic networks, Briefings in Bioinformatics 2025) | read in full: partly. Read: abstract, introduction, definitions, the sections on the dual relationship between elementary modes and cut sets, the complexity paragraph, the growth-coupling application section, and the discussion and conclusion. Skimmed the software and biomedical sections | minimal cut sets, hitting-set duality, complexity, growth-coupled strain design | new leaves: 3
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5931626/fullTextXML (Araujo and Liotta 2018, topological requirements for robust perfect adaptation, Nature Communications) | read in full: partly. Read: introduction, the overview of the method, and the discussion. Not read: proofs in methods and supplementary notes | classification of networks that adapt perfectly | new leaves: 1
- S4 | https://arxiv.org/pdf/2303.01809 (Hordijk 2023, formal definition of RAF sets and the RAF algorithm) | read in full: yes | definitions, polynomial algorithm, maximal RAF uniqueness | new leaves: 1
- S5 | https://arxiv.org/pdf/1205.0584 (Hordijk, Steel and Kauffman 2012, structure of autocatalytic sets) | read in full: partly. Read: introduction, section 2, the start of section 3 and Theorem 1. Not read: proofs, later sections | subsets of autocatalytic sets, catalysis threshold | new leaves: 2
- S6 | https://arxiv.org/pdf/1711.08291 (Briat, Gupta, Khammash 2017, variance reduction for antithetic integral control) | read in full: partly. Read: abstract and introduction. Not read: moment-closure derivations | stochastic integral feedback controller, variance cost | new leaves: 1
- S7 | https://arxiv.org/abs/2007.10592 (Guruswami and Hastad, explicit two-deletion codes) | read in full: no (abstract page only). The remarks about 2026 improvements come from a search summary (search: two-deletion codes and DNA coding surveys) and were not checked | new leaves: 1
- S8 | search summaries: retroactivity and resource competition in gene circuits; vascular network design with Murray's law | read in full: no (search summary) | the 2016 review "Control theory meets synthetic biology" and a 2025 generative arteriolar tree paper were named but not opened (publisher sites are blocked) | new leaves: 2

Overturned by a page: I believed that robust perfect adaptation needs a negative feedback loop. S3 shows a second route (the balancer module: parallel input-to-output paths that cancel) which does not rely on feedback, and the search summary says a 2023 follow-up stresses this. I also believed that autocatalytic sets appear at a sharp threshold as one giant component; S5 says that assumption is stronger than the evidence needs (maximal RAF sets are often much smaller than the whole reaction set).

## Result leaves
### R: Every network that adapts perfectly to a persistent input (output returns to a fixed value for all rate constants) is built from two kinds of module: an "opposer" module (integral feedback carried by special nodes in loops) or a "balancer" module (parallel paths from input to output whose contributions cancel), joined in series or parallel. The condition is a determinant of the network's Jacobian (the matrix of rates of change) that must vanish for every input.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Araujo and Liotta 2018 prove this for networks of any size with no assumption on kinetics beyond the structural classes. Three-node searches found only two motifs; the theorem finds modules that need five or seven nodes. Proofs not read by me; the statement concerns zero of the steady-state determinant, so stability of the resulting circuit is a separate question I did not check.
- type: classification of all networks with a robustness property
- used: not used in design; used to interpret natural networks
- mark: in source
- source: S3

### R: The antithetic integral controller (two species that annihilate each other, one made at a rate set by the reference and one at a rate set by the output) gives the mean of the regulated species exact perfect adaptation in stochastic reaction networks. Under stated conditions the closed loop is ergodic (settles to one stationary distribution) independently of the controller's parameters. It raises the output variance above the open-loop level, and adding negative feedback can lower the variance at the price of a slower settling time.
- topic: LIFE.synthetic.genetic-circuit-design
- status: partial
- detail: Briat, Gupta, Khammash (2016, 2017). The variance and speed trade-off is shown by an approximate moment-closure calculation and simulations on three networks, not by an exact bound. Missing: a proved lower bound on the stationary variance achievable by any controller built from mass-action reactions that gives perfect mean adaptation.
- type: controller with a proved guarantee plus an unproved trade-off
- used: built in bacteria and mammalian cells in the lab (Khammash group, from memory); not a product
- mark: in source
- source: S6

### R: Fundamental limits on noise suppression by feedback in molecular circuits: for a chemical feedback loop where the controller is itself made of molecules, the variance of the regulated species cannot be pushed below a bound set by how fast the loop can respond and how many controller molecules it uses, however the feedback law is chosen (within the class of models studied).
- topic: LIFE.synthetic.genetic-circuit-design
- status: partial
- detail: Lestas, Vinnicombe and Paulsson 2010, from memory, class of models not rechecked. Missing: a version that covers general reaction networks with cost in molecules and energy, and matching achievability by a buildable circuit.
- type: impossibility bound
- used: not used outside the field
- mark: own
- source: prior

### R: Retroactivity and insulation: attaching a downstream load (binding sites) to a circuit output adds a term to the upstream differential equations, so a module's behaviour depends on what it drives. An insulation device (high-gain negative feedback with a fast signalling stage) attenuates this term, with a bound that shrinks as the gain grows.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Del Vecchio, Ninfa, Sontag 2008 (from memory; also named in the search summary S8). Missing: the guarantee holds for the stated model class; no proof for full cell context including shared machinery.
- type: design rule with a bound
- used: demonstrated in cells; not routine
- mark: own
- source: S8

### R: Resource competition couples genes that are meant to be independent: when genes share a limited pool of ribosomes or RNA polymerase, raising expression of one lowers the others. Models give a constraint line (an "isocost line") linking the expression of any two genes. No design method is known that provably decouples the outputs of independent modules from each other's load for a stated range of loads.
- topic: LIFE.synthetic.genetic-circuit-design
- status: open
- detail: Models by Gyorgy, Del Vecchio and coauthors (from memory); S8 names a 2025 controller that uses feedback and feedforward through recombinase-flipped promoters to reduce the coupling, shown by simulation and experiment, with no guarantee. Missing: a theorem of the form "for any load in this range every module output stays within this fraction of its isolated value", plus a circuit that achieves it.
- type: open guarantee
- used: not used outside the field
- mark: own
- source: S8

### R: Minimal cut sets of a metabolic network are exactly the minimal hitting sets of the target elementary modes, and the target modes are the minimal hitting sets of the cut sets. Enumerating all of them is therefore equivalent to dualising a monotone Boolean function. Finding the smallest cut set is NP-hard, and enumerating elementary modes or cut sets is computationally hard.
- topic: LIFE.synthetic.metabolic-engineering-and-fermentation
- status: proven
- detail: Haus and coauthors 2008 (duality), Acuna and coauthors 2009 (hardness). The Fredman-Khachiyan algorithm dualises in time quasi-polynomial in input plus output; whether dualisation is polynomial in input plus output is a famous open problem. In practice a mixed-integer linear programme using the dual system finds the smallest cut sets in genome-scale models.
- type: duality plus complexity
- used: used in strain design software (CellNetAnalyzer, CNApy)
- mark: in source
- source: S2

### R: Growth-coupled production design: choose a small set of reaction or gene deletions (plus possibly additions or regulation) so that every steady state with high growth also makes the product. Genome-scale computations (von Kamp and Klamt 2017) found that this is feasible for almost all metabolites in five production organisms, but often only with an impractically large number of deletions. No theorem says how many interventions are needed as a function of network structure.
- topic: LIFE.synthetic.metabolic-engineering-and-fermentation
- status: open
- detail: Feasibility itself is easy in principle (delete everything outside one pathway that makes both growth and product); the real quantity is the smallest intervention set, which is NP-hard in general. Missing: structural bounds or algorithms with approximation guarantees for the smallest set; extension to dynamic and regulatory interventions. The 2017 paper itself I know only from S2 and a search summary.
- type: optimisation with hardness; computed answer without theory
- used: experimentally validated designs in Pseudomonas putida and others (S2)
- mark: in source
- source: S2

### R: In a constraint-based model with k independent capacity constraints (for example a total enzyme budget), an optimal-growth state can be taken as a combination of at most k elementary flux modes; with one budget, the optimum is a single elementary mode. This explains switches between pathways as conditions change.
- topic: LIFE.synthetic.metabolic-engineering-and-fermentation
- status: proven
- detail: Wortel, Peters, Heinrich, Teusink, Bruggeman 2014 and Planque, de Groot and coauthors 2018, from memory, not rechecked. Missing: the same statement with kinetics (enzyme saturation) instead of linear capacity, and with regulation costs.
- type: structure theorem for optimal states
- used: used in microbial growth theory
- mark: own
- source: prior

### R: Metabolic control analysis theorems: the flux control coefficients of all enzymes in a pathway sum to one (summation theorem), and coefficients and elasticities satisfy connectivity relations. So no step in general controls the flux alone, and the effect of changing one enzyme level is computed from local rate laws.
- topic: LIFE.synthetic.metabolic-engineering-and-fermentation
- status: proven
- detail: Kacser and Burns 1973, Heinrich and Rapoport 1974. Missing: a version giving guaranteed gain from a bounded number of enzyme changes in a branched network with unknown kinetics.
- type: sum rule
- used: guides overexpression targets informally
- mark: own
- source: prior

### R: The maximum-minimum driving force of a pathway (the largest value of the smallest thermodynamic driving force over its steps, by choosing metabolite concentrations within bounds) is a linear programme, because the driving forces are linear in log concentrations. Enzyme cost for a given flux is a convex optimisation in the log concentrations.
- topic: LIFE.synthetic.metabolic-engineering-and-fermentation
- status: proven
- detail: Noor, Bar-Even, Milo and coauthors 2014 and 2016, from memory. Missing: whole-network versions with regulation and proof that the predicted concentrations match cells.
- type: convex formulation
- used: used to rank designed pathways
- mark: own
- source: prior

### R: Optimal timing of enzyme expression: for simple pathway and growth models with a fixed enzyme budget, the programme that maximises product at a fixed time is bang-bang (all budget to one enzyme, then switching) possibly with a middle singular stretch, from Pontryagin's maximum principle.
- topic: LIFE.synthetic.metabolic-engineering-and-fermentation
- status: partial
- detail: Klipp and coauthors 2002; Giordano, Cuny, Hess, Bruggeman and coauthors 2016 (from memory). Missing: a general theorem for branched networks with realistic kinetics and a regulator design that follows the optimal switch without knowing the parameters.
- type: optimal control structure
- used: motivates two-stage fermentations; not used as a theorem
- mark: own
- source: prior

### R: Detecting autocatalytic sets (RAF sets: every reaction is catalysed by a molecule made inside the set, and every reactant can be built from a given food set using only the set's reactions) is polynomial time. Any chemical reaction system has a unique maximal RAF set containing every other one, found by repeatedly deleting reactions whose reactants or catalysts are unreachable. Worst-case time O(number of molecules times reactions cubed).
- topic: LIFE.synthetic.cell-free-systems
- status: proven
- detail: Steel 2000; Hordijk and Steel 2004; formal statement in Hordijk 2023. The constructive variant (CAF, reactions can be ordered so each is enabled by earlier ones) is also polynomial.
- type: polynomial algorithm with uniqueness
- used: used to analyse origin-of-life models and metabolic networks; not used to design a lab system
- mark: in source
- source: S4

### R: Structure of autocatalytic sets: a RAF set can contain exponentially many irreducible RAF subsets; the number of maximal proper subRAFs never exceeds the number of reactions; and listing the maximal subRAFs, testing whether a set is the union of two proper subRAFs, and finding the reactions every subRAF must contain are polynomial. Open: whether irreducible RAFs can be counted in polynomial time, or listed in time polynomial in input plus output.
- topic: LIFE.synthetic.cell-free-systems
- status: partial
- detail: Hordijk, Steel, Kauffman 2012, Theorem 1. The page also records that catalysis needs to grow only linearly with the size of the largest molecule for RAFs to arise with high probability (proved by Mossel and Steel 2005), but the proof assumes the RAF contains the whole molecule set, which the authors say is stronger than needed. That corrects my memory of a sharp giant-component transition.
- type: decomposition theorem plus open counting question
- used: not used outside origin-of-life modelling
- mark: in source
- source: S5

### R: Eigen's error threshold: a replicating sequence of length L with per-site copying error u keeps its master sequence only if L times u stays below roughly the logarithm of the master's selective advantage. Beyond that, information is lost in a quasi-species cloud.
- topic: LIFE.synthetic.cell-free-systems
- status: proven
- detail: Eigen 1971 for the mean-field model; extended to finite populations and landscapes by many (from memory). Missing: threshold statement for designed replicators with the specific copying chemistry of a cell-free system.
- type: threshold
- used: used in virology and origin-of-life theory
- mark: own
- source: prior

### R: A designed self-copying system inside compartments that is provably immune to faster-copying parasitic variants, or at least with a proved bound on parasite takeover time, does not exist. Known partial theory: the stochastic corrector model (compartments that divide when full, selection between compartments) lets slow and fast replicators coexist for some parameters.
- topic: LIFE.synthetic.cell-free-systems
- status: open
- detail: Szathmary and Demeter 1987 for the corrector model (from memory). Missing: a proved parasite-resistance guarantee in terms of compartment size, copying fidelity and division rule; and a construction in the chemistry of an actual cell-free system.
- type: open guarantee for evolutionary stability
- used: not used outside the field
- mark: own
- source: prior

### R: Capacity of the DNA storage channel (data written on many short unordered strands, read by random sampling, no errors in the strands): C = (1 - q0)(1 - 1/beta), where q0 is the chance a strand is never read and beta is strand length divided by the log base 2 of the number of strands. If beta is at most 1 no positive rate is possible. A rate-achieving scheme is to give each strand a unique index and protect the rest.
- topic: LIFE.synthetic.dna-data-storage
- status: proven
- detail: Shomorony and Heckel (Theorem 1 of the monograph). The 1/beta term is the cost of indices. For the noisy cases: with strands passing through a binary symmetric channel (flip probability p), C = (1 - q)(1 - H(p) - 1/beta) for p < 1/4 under a side condition; for binary erasure, C = (1 - q)(1 - p - 1/beta) for erasure p < 1/2. The gap between the proved range and the full range is open.
- type: capacity formula for a new kind of channel
- used: guides strand-length and coverage choices; codes in labs are not at capacity
- mark: in source
- source: S1

### R: Conjecture 1: for any noisy shuffling-sampling channel with sampling distribution N and per-strand noise with n-draw capacity C_n, capacity equals (1 - q0)(E[C_N given N at least 1] - 1/beta), and index-based coding is optimal. Proved only for binary symmetric and binary erasure noise (with multiple draws per strand), not in general.
- topic: LIFE.synthetic.dna-data-storage
- status: open
- detail: The monograph states it as Conjecture 1 and Conjecture 2 (index-based coding is capacity-optimal) and says the proofs for the two known cases lean on knowing the capacity of the noise channel explicitly, so the general case needs new tools.
- type: capacity conjecture with partial proof
- used: not used outside the field
- mark: in source
- source: S1

### R: Conjecture 3: if strands are shuffled and independently pass through an insertion-deletion channel, capacity is (C_indel - 1/beta)+, where C_indel is the capacity of the plain insertion-deletion channel. Achievability by indexing is known; the matching upper bound is missing. The capacity of the plain deletion channel itself has been open since the 1960s, with only upper and lower bounds.
- topic: LIFE.synthetic.dna-data-storage
- status: open
- detail: From S1 chapter 7. The authors note that a version with T independent noisy copies would probably have capacity bounds of the form alpha - beta p^T, since many known deletion-channel bounds have the form alpha - beta p.
- type: capacity conjecture
- used: not used outside the field
- mark: in source
- source: S1

### R: Conjecture 4 (short molecules): when strands are so short that there are fewer distinct strings than strands (beta below 1), information can still be stored in strand concentrations. The conjecture is that the number of bits stored grows like M^beta times L times (1 - beta)/(2 beta), matching the Poisson-channel capacity of about half log of the power, and that this is achievable.
- topic: LIFE.synthetic.dna-data-storage
- status: open
- detail: Needs the capacity of a Poisson channel whose input is integer valued and whose power limit grows with block length; Lapidoth and Moser's asymptotic capacity for the ordinary Poisson channel is the guide. Relevance: short strands are far cheaper to synthesise (the cited estimate for 150-base strands was millions of dollars per gigabyte).
- type: capacity conjecture, concentration coding
- used: not used outside the field
- mark: in source
- source: S1

### R: Torn-paper channel: if a long molecule is broken at random points into pieces of random (geometric) length, with unordered pieces and tear points unknown to the writer, capacity is e^(-1/beta), where beta is the mean piece length divided by the logarithm of the number of pieces. This is higher than the fixed-length-piece capacity (1 - 1/beta)+, and positive even when beta is at most 1, because a few pieces are much longer than average.
- topic: LIFE.synthetic.dna-data-storage
- status: proven
- detail: Theorem 2 of S1 (Shomorony and Vahid). I read the statement and the discussion around it, not the proof. This overturned my guess that random tearing would be worse than fixed pieces. Missing: noisy version with codes that decode in practice.
- type: capacity formula
- used: not used outside the field
- mark: in source
- source: S1

### R: Explicit binary codes correcting two deleted bits with size 2^n / n^(4+o(1)), matching up to lower-order terms what a greedy existence argument gives (redundancy about 4 log n). A search summary reports that the existential bound has since been lowered to about 3 log n, and that explicit codes of redundancy 3 log n are open even for two deletions; for more than two deletions explicit codes do not match existence bounds.
- topic: LIFE.synthetic.dna-data-storage
- status: partial
- detail: Guruswami and Hastad 2020 (abstract read). The later claims were not checked. The single-deletion case is settled up to the open question of whether Varshamov-Tenengolts codes are exactly optimal, which I believe is also open for general length (from memory).
- type: explicit code vs existence gap
- used: single-deletion codes appear in DNA storage; multi-deletion codes not used
- mark: in source
- source: S7

### R: Rewriting codes (write-once memory codes): a memory in which cells can only change one way can be written t times, storing about log2(t+1) bits per cell in total (capacity region known), for example 2 bits written twice into 3 cells. For DNA, editing means insertion, deletion or substitution of bases, which is not a one-way bit flip, and no capacity or code theory exists for an archive that can be edited in place without being re-synthesised.
- topic: LIFE.synthetic.dna-data-storage
- status: open
- detail: Rivest and Shamir 1982 for write-once memory; Jiang and coauthors for flash rewriting (from memory). Missing: a channel model of enzymatic or recombinase editing of a stored pool, with a capacity formula and codes.
- type: transfer of a proven theory to a new medium
- used: flash memory rewriting uses related ideas
- mark: own
- source: prior

### R: Large sets of non-interfering DNA sequences: the largest set of length-n strands whose pairwise Hamming distance (and distance to each other's reverse complements) is at least d. Constructions come from linear codes and sphere-packing style bounds; the exact asymptotic rate of the best codes is unknown even for ordinary Hamming codes (there is a gap between the Gilbert-Varshamov lower bound and the MRRW upper bound). Real interference is set by binding free energy, not Hamming distance.
- topic: LIFE.synthetic.dna-data-storage
- status: open
- detail: Gaborit and King 2005 (from memory). Missing: a theory of sequence sets with a proved bound on the worst-case spurious binding free energy, with size bounds.
- type: code design with a physical rather than combinatorial distance
- used: primer sets for random access, orthogonal barcodes
- mark: own
- source: prior

### R: Reconstruction of a string from the multiset of the compositions of its substrings (read out by mass spectrometry of fragments of a polymer): which lengths always allow unique reconstruction is classified only partly (lengths up to 7, lengths one less than a prime, one less than twice a prime; other lengths have ambiguous strings). The capacity of this readout and of combinatorial-assembly storage (long molecules assembled from pre-made components, as in the Catalog system, about 2 bits per molecule) is an open question.
- topic: LIFE.synthetic.dna-data-storage
- status: partial
- detail: Acharya, Das, Milenkovic, Orlitsky, Pan 2015 (the exact classification from memory; S1 only states the problem). S1 chapter 7 asks for the capacity of both settings.
- type: reconstruction problem plus capacity
- used: not used outside the field
- mark: in source
- source: S1

### R: Murray's law: a branching vessel that minimises pumping power (viscous flow) plus a metabolic cost proportional to blood volume has radius cubed of the parent equal to the sum of radius cubed of the daughters; with symmetric branching this also keeps wall shear stress constant through the tree.
- topic: LIFE.synthetic.tissue-engineering
- status: proven
- detail: Murray 1926 (elementary calculus). Used today as a rule to set radii of designed vascular networks (stereolithographic skin, microfluidic networks, from the search summary S8). Missing: a global design that also guarantees oxygen reaches every cell, see next leaf.
- type: local design rule
- used: yes, in vascular network design
- mark: own
- source: S8

### R: Branched transport (Gilbert-Steiner problem): moving mass from one source to many sinks along a network whose cost is concave in the flux (so merging flows is cheaper) has minimisers that exist, are trees (no loops), and obey junction angle laws. Computing the best network is NP-hard (it contains the Steiner tree problem). No algorithm is known that, for a given tissue volume and cell density, returns a vessel tree with a proved cost gap and a proved bound that every cell lies within the oxygen diffusion distance of a vessel.
- topic: LIFE.synthetic.tissue-engineering
- status: partial
- detail: Gilbert 1967; Xia 2003; Bernot, Caselles, Morel book (from memory). S8 reports that growth heuristics (constrained constructive optimisation) fill a tissue volume and are checked against rat muscle data, with no guarantee. Missing: approximation guarantee plus coverage guarantee plus manufacturability.
- type: existence theory plus missing algorithm with certificate
- used: heuristic versions used in vessel generation
- mark: own
- source: S8

### R: A cell reading a chemical concentration over time tau with diffusion constant D and receptor cross-section a cannot measure it with relative error below about 1/sqrt(D a c tau) (Berg-Purcell, refined by Endres and Wingreen). In patterning, this limits how many positions one gradient can distinguish: a few cell fates per gradient.
- topic: LIFE.synthetic.tissue-engineering
- status: proven
- detail: Berg and Purcell 1977; Endres and Wingreen 2008; positional information experiments by Gregor, Tkacik and coauthors (all from memory). Missing: a design rule for a programmed multicellular pattern with a stated number of distinguishable cell states given these limits.
- type: sensing limit
- used: used in developmental biology
- mark: own
- source: prior

### R: How many distinct cell states and signals are needed for cells with local rules to grow a given target shape of n cells from one cell, tolerating loss of cells? The analogue for tile assembly is a log n over log log n count for squares. For living tissue no such bound exists, and mechanics (cells push on each other) is not in the models.
- topic: LIFE.synthetic.tissue-engineering
- status: open
- detail: The tile result is RP-314. Missing: a model of cell growth, adhesion and signalling that is simple enough to prove a state count, with an error-correction guarantee.
- type: open construction with a counting bound
- used: not used outside the field
- mark: own
- source: prior

### R: Competitive exclusion in the chemostat: with one limiting nutrient and a constant dilution rate, of n competing species only the one with the lowest break-even nutrient concentration survives, and every trajectory converges to its steady state (global stability proofs for Monod growth).
- topic: LIFE.synthetic.biomanufacturing-process-control
- status: proven
- detail: Hsu 1977; Butler and Wolkowicz 1985 (from memory). Consequence: a contaminant or mutant that grows faster on the limiting nutrient takes over a continuous process. Missing: a process design with proved resistance to takeover by non-producing mutants.
- type: global stability theorem
- used: textbook basis of continuous culture
- mark: own
- source: prior

### R: Asymptotic observers for bioreactors: concentrations of biomass and substrate can be estimated with a guaranteed convergence rate using only the mass balances, without knowing the growth rate law. Adaptive controllers built on them keep substrate at a set point with a stability proof.
- topic: LIFE.synthetic.biomanufacturing-process-control
- status: proven
- detail: Bastin and Dochain 1990 (book). Missing: extension to cases with a changing metabolic state (several products, overflow) with proved bounds, and with measurements as sparse as in a pharmaceutical process.
- type: estimator without a kinetic model
- used: used in some industrial bioprocesses
- mark: own
- source: prior

### R: A process in which mutant producers lose function over generations (cheaters) can have its product yield bounded over a stated run length by a designed coupling of production to growth. Such a design with a theorem covering all single-gene mutants does not exist.
- topic: LIFE.synthetic.biomanufacturing-process-control
- status: open
- detail: Related ideas: growth-coupling (see the cut-set leaf), toxin-antidote addiction, population-level feedback. Missing: a model of mutation, selection and production with a proved bound on production loss for a stated number of generations.
- type: open guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Switched-system stability: a system that is stable in each of several environments (substrate high, oxygen low, pH off) can be unstable when it switches between them, unless a common Lyapunov function exists or each stay lasts longer than a computable dwell time. A cell circulating through a large tank passes through such environments in seconds to minutes.
- topic: LIFE.synthetic.biomanufacturing-process-control
- status: proven
- detail: Hespanha and Morse 1999 (average dwell time), from memory; nothing in the page set links this to strain design. Missing: a certificate that a strain's production stays within bounds under the switching sequences a given reactor produces.
- type: transfer of control theory
- used: used in control engineering; not used in strain design
- mark: own
- source: prior

## Link hints
- Opposer and balancer modules with V-545: a design handbook for circuits that must work first time in a new cell could use the two modules as the checked building blocks for adaptation.
- Antithetic integral controller with V-554: real-time steering of a culture to a set point with perfect mean adaptation, noise cost known.
- Resource-competition guarantee (open leaf) with V-546: a before-building test for burden needs the decoupling theorem.
- Resource competition leaf with V-556: parts that "provably do not interfere" in the cell-wide resource sense.
- DNA code sets (Hamming plus reverse complement) with V-556 and V-033: orthogonal primer and barcode pools.
- Minimal cut sets and monotone dualisation with V-547: strains designed on a computer with fewer rounds of building.
- Growth-coupling intervention bound with V-548: strains whose production is tied to growth also resist some mutants.
- Switched-system dwell time with V-548: survive oxygen and nutrient swings in a 100,000-litre tank.
- RAF algorithm and RAF structure with V-550 and V-549: specifying a self-reproducing cell or self-regenerating mixture before building it.
- Replicator-in-compartment guarantee with V-558: faithful copying not taken over by fast copiers.
- DNA channel capacity and Conjecture 1 with V-551: random-access reading with low-accuracy reads depends on the same capacity formulas.
- Rewriting codes with V-557: edit, rewrite and search a DNA archive in place.
- Branched transport and Murray's law with V-552: engineered organs with a full vessel tree.
- Cell-fate counting limit with V-553: tissue that builds itself to a target shape.
- Asymptotic observers with V-554: batch steering with no kinetic model.
- Chemostat exclusion with V-559 and V-548: continuous recovery processes and takeover risk.
- Short-molecule conjecture with V-033 and V-565: cheap storage and information-bearing polymers copied from masters.

## Impressions
The most transferable pieces are the structural theorems that need no kinetics: the opposer and balancer classification, the dualisation of cut sets and elementary modes, the RAF algorithm, and the capacity formulas for DNA pools. Each states what can be certified without knowing rate constants, which is exactly what biology lacks. The weakest region is guarantees under cellular context (shared resources, mutation, scale-up), where there are models but no statements of the form "for every load in this range". The DNA capacity monograph is unusually clear about what is open. Nearly everything here is partial: formulas hold under side conditions, and the gap between the proved region and the practical region is itself a good target. I read more than half of S1, S2 and S3 properly but no proofs.

## Not covered
Gene-regulation models fitted to data; protein engineering (belongs to LIFE.biophysics and LIFE.molecular); xenobiology and genetic code expansion; biosafety and containment (excluded as security-like); CRISPR guide design algorithms; metabolic kinetic model identifiability (placed in LIFE.systems).
