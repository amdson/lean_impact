# CHEM.nano: Nanoscience and molecular engineering (result pass)

## Before reading
Theory in nanoscience comes in a few families. (1) Models of programmed self-assembly: tiles that stick by matching glue (the abstract tile assembly model and its relatives), with theorems on which shapes can be built, with how many tile types, how fast, and with what error. (2) Molecular computation: chemical reaction networks and strand-displacement circuits, with theorems on what they compute, how fast, and how they behave whatever the rate constants. (3) Design rules for what to build from: how many component types are needed, when a target is the unique lowest-energy state, how to route a DNA scaffold strand through a shape. (4) Limits on molecular machines from non-equilibrium thermodynamics (precision, speed and fuel cost). (5) Growth and coarsening of nanoparticles (population balance, Ostwald ripening), where the rigorous theory is thin. (6) Mathematics of two-dimensional materials (twisted bilayer graphene, bipartite-lattice magnetism). (7) Defect-tolerant layout theory for unreliable nano-switches and nanotubes. Existing result leaves already cover: tile counts for n-by-n squares (RP-314, RP-173, RP-242, RP-076), intrinsic universality of tile assembly (RP-077), reaction networks computing and compiling to DNA (RP-078), deficiency-zero theorem (RP-335), coupled-chain assembly (T-P06). I do not repeat those.

## Sources
S1 to S8 are web-search summaries only (page reads were blocked when they were made). After page access opened, I read the abstract pages S9 to S12 and corrected four leaves; no page was read in full. Details marked "from memory" were not checked.
- S1 | search: temperature-1 tile assembly, surveys | read in full: no | summary of the temperature-1 universality question, pumpability conjecture, 2024 paper on temperature-1 squares | new leaves: 2
- S2 | search: reaction networks and leaks in strand displacement | read in full: no | leakless designs (Phillips and Yin 2015), modular verification, leak as a theory object, impossibility results in Johnson's 2020 thesis | new leaves: 3
- S3 | search: patchy particle design rules | read in full: no | Hormoz and Brenner local rules, satisfiability-based inverse design (Romano, Russo, Sulc), proofreading for colloids | new leaves: 3
- S4 | search: magic-angle twisted bilayer graphene mathematics | read in full: no | Becker, Embree, Wittsten, Zworski; Watson and Luskin | new leaves: 2
- S5 | search: thermodynamic binding networks, tile displacement | read in full: no | TBN model, Turing simulation costs, tile displacement systems universal, cooperation needed for universality | new leaves: 3
- S6 | search: molecular motor efficiency bounds | read in full: no | efficiency bound from the thermodynamic uncertainty relation, catenane motor precision | new leaves: 2
- S7 | search: nanoparticle size focusing | read in full: no | LaMer burst nucleation qualitative, Lifshitz-Slyozov-Wagner theory predicts narrower than observed | new leaves: 2
- S8 | search: DNA origami scaffold routing complexity | read in full: no | Eulerian circuits with turning costs, reporter strand theorem, RNA wireframe routing NP-hard | new leaves: 2
- S9 | https://arxiv.org/abs/2408.06241 (Furcy and Summers 2024) | read in full: abstract only | temperature-1 squares with order log N plus log of one over delta tile types | new leaves: 0 (corrects a leaf)
- S10 | https://arxiv.org/abs/1706.09937 (Alistarh et al. 2017) | read in full: abstract only | robust detection under leak reactions | new leaves: 0 (corrects a leaf)
- S11 | https://arxiv.org/abs/1309.4662 (Ellis-Monaghan et al. 2014) | read in full: abstract only | scaffold routing hardness | new leaves: 0 (corrects a leaf)
- S12 | https://arxiv.org/abs/2104.06499 (Watson and Luskin 2021) | read in full: abstract only | first magic angle existence proof | new leaves: 0 (corrects a leaf)

## Result leaves
### R: Temperature-1 universality: it is not known whether tile assembly in which a single matching glue suffices to attach a tile (no cooperation between two glues) can carry out arbitrary computation; for deterministic planar systems the conjecture is that it cannot.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: open
- detail: Called the field's most notorious open problem. Temperature 2 (cooperative binding) is universal (Winfree 1998). Meunier, Patitz, Summers, Theyssier, Winslow and Woods (2014) proved temperature-1 assembly is not intrinsically universal; a pumping lemma (Meunier, Regnault, Woods) settled the pumpability conjecture in part. Universality itself is open.
- type: model-power separation
- used: not used outside the field
- mark: in source
- source: S1

### R: At temperature 1, in the probabilistic tile model (attaching tiles drawn uniformly at random with replacement), for every N and every error probability delta there is a tile set of size order log N plus log of one over delta that builds an N-by-N square with probability at least one minus delta; a framework ("sequential non-determinism") reduces the correctness probability of such systems to a finite product of attachment probabilities.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Furcy and Summers (2024, arXiv 2408.06241; abstract read), improving on the earlier probabilistic temperature-1 bound of Chandran, Gopalkrishnan, Reif (2012). Three-dimensional temperature-1 results (Cook, Fu, Schweller 2011, from memory) show a gain from the third dimension. Whether this gives a way around the cooperation barrier for computation is open.
- type: construction with proved tile count
- used: not used outside the field
- mark: in source
- source: S9

### R: Staged assembly: with a constant number of glue types, any shape of n pixels can be built if tiles are added in separate stages from separate bins, with the number of bins and stages traded against the number of glues.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Demaine, Demaine, Fekete, Ishaque, Rafalin, Schweller, Souvaine (2008); later work gives optimal bin and stage trade-offs. Precise counts from memory.
- type: construction trading mixing steps for glue types
- used: not used outside the field
- mark: own
- source: prior

### R: Time to build: in the one-tile-at-a-time kinetic model an n-by-n square takes expected time linear in n and this is optimal; when whole pieces may join in parallel (hierarchical model) time sublinear in n is possible, with matching lower bounds.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Adleman, Cheng, Goel, Huang (2001) for the linear bound; Chen and Doty (2012) for hierarchical (parallel) assembly. Exponents from memory, not checked.
- type: running-time bound for assembly
- used: not used outside the field
- mark: own
- source: prior

### R: Error-correcting tile sets: replacing each tile by a k-by-k block of tiles with redundant glues lowers the per-tile error rate to roughly its k-th power at a cost of k-squared in size; an open question is the best size cost for a stated final-error target including errors that nucleate wrong growth.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Winfree and Bekbolatov (2003), Chen and Goel (2004), Soloveichik, Cook, Winfree (2008). Optimality of the scale factor and combined errors are not settled to my knowledge.
- type: threshold below which random defects are tolerated
- used: not used outside the field
- mark: own
- source: prior

### R: Thermodynamic binding networks: in a model where only the count of bonds and the count of separate complexes matter (no pathway), Turing machine computation can be encoded in the lowest-energy configuration, but the encodings need many more monomer types than tile assembly; a geometric refinement restricts bonds by shape.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Doty, Rogers, Soloveichik, Thachuk, Woods (2017) define the model; Chalk, Hendricks, Patitz, Sharp (2018) give the simulation and its cost. An efficient encoding is open.
- type: equilibrium (pathway-free) computation
- used: not used outside the field
- mark: in source
- source: S5

### R: Tile displacement systems (tiles that can replace each other at a growing edge) are Turing universal and can simulate arbitrary two-dimensional block cellular automata (2023).
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: 2023 arXiv result as found in a search summary; authors not recorded.
- type: universality of a dynamic assembly model
- used: not used outside the field
- mark: in source
- source: S5

### R: Scaffold routing for DNA origami: choosing the path of the long scaffold strand through a target is an Eulerian circuit problem with turning costs; it is intractable when the graph has degree 8 but polynomial for some classes of 4-regular graphs; and every connected graph can be given a single strand that passes along each edge twice (every wireframe shape has a routing).
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: proven
- detail: Ellis-Monaghan, McDowell, Moffatt, Pangborn (2014, abstract read): NP-hard by reduction from 3-satisfiability, convertible to a travelling salesman problem, intractable already at maximum degree 8, polynomial for 4-regular plane graphs when the circuit must follow faces; Ellingham and Ellis-Monaghan (2017) for the reporter strand theorem; a 2025 paper shows a related minimisation for RNA wireframes is NP-complete in general. Benson et al. (2015) built meshes by this route.
- type: existence plus algorithm plus hardness
- used: automated wireframe origami design software
- mark: in source
- source: S11

### R: Designing a nucleic acid strand so that a stated secondary structure is its unique minimum-energy fold is computationally hard in simple energy models, and easy in restricted classes; no general certificate of uniqueness for a multi-strand design with competing complexes is known.
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- status: partial
- detail: Bonnet, Rzazewski, Sikora (2018-2020) proved hardness of RNA structure design in a stacking-pair model (from memory). Design tools (NUPACK) are heuristic with no guarantee. A guarantee for a whole origami or tile set is open.
- type: design guarantee versus hardness
- used: heuristic design tools
- mark: own
- source: prior

### R: Local rules for short-range self-assembly: the number of distinct component types needed to assemble a structure is bounded below by the number of distinct local environments in it, adding more types than that can raise the yield, and the yield-maximising choice gives all favourable bonds one strength and all unfavourable bonds another.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: Hormoz and Brenner (2011), with analytic arguments in a model of lattice-gas type; extension to arbitrary shapes and kinetics is not proven.
- type: design rule, lower bound on component count
- used: guiding heuristics for DNA-brick design
- mark: in source
- source: S3

### R: Inverse design of patchy particles: any finite target can be posed as a satisfiability problem over patch-patch interactions, and solutions exist that assemble polyhedral shells in simulation; a proof that the designed interactions make the target the unique lowest-free-energy state, with no competing cluster, is missing.
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: partial
- detail: Romano, Russo, Kroc, Sulc (2020); Pinto, Sulc, Sciortino, Russo (2023). Competing structures are excluded only when found by simulation. A decision procedure for uniqueness of the ground state of a patchy design is open.
- type: inverse design with certificate gap
- used: simulation-led design of colloidal shells
- mark: in source
- source: S3

### R: Crystallisation theorem in three dimensions: for pair potentials of Lennard-Jones type the lowest-energy arrangement of many particles is a lattice (face-centred cubic) is unproven; it is proven in two dimensions (hexagonal) for some potentials, and for hard spheres (Hales, Kepler conjecture, proof checked in a formal proof assistant).
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- status: open
- detail: Theil (2006) proved crystallisation in two dimensions for a class of potentials (Flatley and Theil extended it). The three-dimensional case, and the design of an isotropic potential whose unique ground state is a chosen open crystal such as diamond, are open.
- type: ground-state theorem
- used: not used outside the field
- mark: own
- source: prior

### R: Flat-band magic angles in the chiral model of twisted bilayer graphene: the set of magic angle parameters is discrete and described by the spectrum of a compact operator; at least one real magic value (between about 0.57 and 0.61 in model units) exists, shown with computer assistance; bands squeeze exponentially as the twist decreases.
- topic: CHEM.nano.two-dimensional-materials
- status: partial
- detail: Becker, Embree, Wittsten, Zworski (2020-22) for spectral characterisation and exponential squeezing; Watson and Luskin (2021, abstract read): the proof projects the model onto an 80-by-80 matrix and checks two degree-18 polynomials with rigorous round-off bounds, giving a zero of the Fermi velocity between 0.57 and 0.61 (Tarnopolsky, Kruchkov, Vishwanath estimate 0.586). Open: a closed description of all magic angles and whether infinitely many are real; the full Bistritzer-MacDonald model is covered mostly by numerics.
- type: spectral characterisation with computer-assisted proof
- used: guides twist-angle choice in devices
- mark: in source
- source: S12

### R: Lieb's theorem on bipartite lattices: for the repulsive Hubbard model at half filling on a bipartite lattice with A and B sublattices, the ground state has total spin |A minus B| divided by 2; this fixes the magnetism of designed graphene fragments and nanoribbons by counting atoms.
- topic: CHEM.nano.two-dimensional-materials
- status: proven
- detail: Lieb (1989). Used implicitly in atom-by-atom designed carbon nanostructures. Beyond bipartite lattices no counting rule is known.
- type: counting rule for a global property
- used: design of magnetic graphene nanostructures
- mark: own
- source: prior

### R: Logic from carbon nanotubes that tolerates misplaced and wrong-type tubes: layout rules (etched regions placed so that any position of a straight tube gives the same logic function) make a circuit correct for every tube placement, and removing metallic tubes needs only a stated purity.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: partial
- detail: Patil, Lin, Mitra, Wong (2009), imperfection-immune layouts; proved for the layout part. A complete yield theorem at a billion transistors from stated purity is not known to me.
- type: layout rule that gives correctness for every defect pattern
- used: Stanford carbon nanotube computer (2013)
- mark: own
- source: prior

### R: Random defects in crossbars: in an n-by-n crossbar with each switch independently broken with probability p, the largest defect-free square sub-crossbar has side only about the logarithm of n, so working circuits must be configured around defects (as in the Teramac machine), and finding the largest defect-free block is NP-hard (maximum biclique).
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: proven
- detail: Largest biclique in a random bipartite graph is logarithmic (standard random graph result); hardness of biclique (Peeters 2003). A proved overhead bound for defect-aware mapping of an arbitrary circuit onto a crossbar at constant defect density is partly open.
- type: threshold and hardness for defect tolerance
- used: defect-aware configuration of programmable fabrics
- mark: own
- source: prior

### R: Probe-array and rearrangement algorithms: parallel algorithms that move loaded atoms in tweezer arrays into a defect-free target of N sites need only about the square root of N parallel steps in tested algorithms, but a matching lower bound and an optimal schedule for given loading rate are open.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: open
- detail: Assignment-based sorting (Hungarian algorithm for total move distance), multitweezer parallel algorithms (Tian et al. 2023), from memory; exact bounds not checked.
- type: scheduling with throughput guarantee
- used: neutral-atom quantum arrays
- mark: own
- source: prior

### R: Computing the cheapest synthesis route in a reaction network (a directed hypergraph where each reaction needs several inputs) is NP-hard in the standard flow model, though exact integer programming solves networks with thousands of reactions.
- topic: CHEM.nano.atomically-precise-manufacturing
- status: partial
- detail: Andersen, Flamm, Merkle, Stadler (generative chemistry hypergraph flows), with NP-hardness shown for the stoichiometrically exact formulation. No guarantee that a chosen route is physically executable.
- type: planning complexity
- used: computer-aided synthesis planning
- mark: own
- source: prior

### R: Stably computable functions: a stochastic chemical reaction network stably computes exactly the semilinear predicates; functions computed by networks whose output is never consumed (output-oblivious, so they can be chained) are exactly the quilt-affine functions; continuous rate-independent networks compute exactly piecewise-linear functions.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Angluin, Aspnes, Eisenstat (2006) and Chen, Doty, Soloveichik (2014) for semilinear; Chalk, Kornerup, Reeves, Soloveichik (2018) for continuous piecewise-linear; Severson, Haley, Doty (2019) for quilt-affine output-oblivious. Exact attributions from memory.
- type: classification of what is computable independent of rates
- used: reasoning about molecular circuit design
- mark: own
- source: prior

### R: Fast molecular decision: leader election and majority in a well-mixed solution of identical molecules can be done in time logarithmic in the number of molecules with a number of states that grows only like log log n; and stable leader election with a constant number of states needs time linear in n.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Doty and Soloveichik (2015) lower bound; Alistarh, Gelashvili and later work for logarithmic time with few states. Counts from memory.
- type: time versus state trade-off
- used: models of chemical consensus; distributed computing
- mark: own
- source: prior

### R: Absolute concentration robustness: a reaction network with a stated structure (two species differing by one, catalysed interconversion in both directions) holds one species at a fixed concentration, whatever the initial amounts, and complex-balanced networks have a product-form Poisson stationary distribution in the stochastic model (Anderson, Craciun, Kurtz 2010).
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Shinar and Feinberg (2010) for absolute concentration robustness; Anderson, Craciun, Kurtz (2010) for the product form. Used to design concentration-insensitive readouts.
- type: structure gives behaviour regardless of numbers
- used: analysis of biochemical circuits
- mark: own
- source: prior

### R: Leaks are unavoidable and can be bounded: any catalytic reaction X + Y gives X + Z must be accompanied by a slower leak reaction Y gives Z; questions are which computations stay correct in the presence of such leaks; and for strand-displacement implementations, leakless gate designs exist for Boolean logic and some reaction networks, while no general implementation limited to two strands per complex can exist.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: partial
- detail: Phillips and Yin (2015) leakless gates; Alistarh, Dudek, Kosowski, Soloveichik, Uznanski (2017, arXiv 1706.09937, abstract read) give a "robust detection" algorithm for logarithmic-time single-molecule detection in population protocols and prove it robust to a general leak model; Johnson (2020) thesis for impossibility. Full leak-robust compilation of arbitrary networks is open.
- type: impossibility and construction for faulty chemistry
- used: design of DNA circuits
- mark: in source
- source: S10

### R: Modular verification: DNA strand-displacement encodings of reaction networks (two- and four-domain schemes) can be proved correct reaction by reaction, using serializability, including with unlimited helper species.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Shin, Thachuk, Winfree and collaborators (2013 onward); the method covers specific encoding families only.
- type: compositional correctness proof
- used: verification of DNA circuit compilers
- mark: in source
- source: S2

### R: Large-volume limit: a stochastic chemical reaction network with N molecules scaled to concentrations converges to its rate equations with fluctuations of size one over the square root of N (Kurtz 1970), so deterministic designs are valid only when the molecule count per circuit is large; with few molecules a correct design needs the stochastic model.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Kurtz (1970-71). Proved error bounds for rare events over long times are not covered by the theorem.
- type: approximation theorem with error rate
- used: choosing deterministic or stochastic models
- mark: own
- source: prior

### R: Universal bound on motor efficiency: a molecular motor driven by a chemical fuel with mean speed v, diffusion constant D and opposing force f has efficiency at most one over one plus (v times thermal energy) divided by (D times f); more precise, steady, motion costs more energy.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: Pietzonka, Barato, Seifert (2016) from the thermodynamic uncertainty relation (conjectured by Barato and Seifert, proved by Gingrich, Horowitz, Perunov, England 2016). Synthetic catenane motors operate far below the limit (Albaugh et al. 2023).
- type: universal trade-off bound
- used: benchmark for synthetic motors
- mark: in source
- source: S6

### R: A designed walker on a one-dimensional track with detachment rate per step eps, step cost in fuel, and speed v: the maximum run length times speed for a given fuel cost per step has a proved upper bound that a design could meet, and a construction for a walker that reaches it is missing.
- topic: CHEM.nano.molecular-machines-and-motors
- status: open
- detail: Precision-cost trade-offs from stochastic thermodynamics give a bound on how deterministic a stepping cycle can be; no designed walker is shown to saturate the bound while staying on its track. Statement is my own formulation, unchecked.
- type: trade-off bound with a matching construction gap
- used: not used outside the field
- mark: own
- source: S6

### R: Wulff construction: the shape of fixed volume that minimises total surface energy, given a direction-dependent surface energy, exists, is unique up to translation, and is the intersection of half-spaces determined by the surface energy.
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: Wulff (1901), proved rigorously by Dinghas (1944) and Taylor (1978). Used to predict equilibrium nanocrystal shapes; kinetically grown shapes are outside it.
- type: variational shape theorem
- used: nanocrystal shape prediction
- mark: own
- source: prior

### R: Size distribution of growing nanoparticles: a rigorous guarantee that a given nucleation-and-growth scheme (burst nucleation, then diffusion-limited growth with size-dependent rates) produces a size distribution whose relative width shrinks with time is missing; classical Lifshitz-Slyozov-Wagner theory predicts distributions narrower than observed in experiment, and for generic initial data its self-similar solution is not stable.
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: LaMer picture is qualitative (S7); Niethammer and Pego (2001) on instability of LSW self-similar solutions; Becker-Doring equation limit results (Niethammer 2003). A theorem that focuses width for a named population-balance model is a clear open target.
- type: asymptotic distribution theorem
- used: recipes by experiment
- mark: in source
- source: S7

## Link hints
- Staged assembly with constant glue types with V-189: building large crystals from many parts by designing the pathway.
- Error-correcting tile sets with V-009: molecular tiles into programmed patterns below lithography reach.
- Scaffold routing for origami with V-033: low-cost mass production of DNA structures.
- Scaffold routing / RNA design hardness with V-044: folding to a proved single stable target.
- Local rules for assembly with V-050: single target crystal with proved polymorph selection.
- Patchy particle satisfiability design with V-012: particles that assemble one chosen shell.
- Stably computable functions with V-035: classifiers with a stated error bound.
- Leak and modular verification with V-034: compile any reaction network into real molecules.
- Leak bound with V-011: DNA logic circuits limited to tens of gates by spurious firing.
- Thermodynamic binding networks with V-051: multi-step assembly with provable yield.
- Imperfection-immune nanotube layouts with V-287 and V-186: nanotube logic surviving wrong tubes.
- Crossbar defect result with V-185 and V-288: computer built from flawed switches.
- Motor efficiency bound with V-040: motors following a designed cycle without stalling.
- Magic angle results with V-326: prediction from structure (loosely; flat bands to superconductivity).
- Wulff and size-distribution leaves with V-039: nanoparticle recipes with guaranteed narrow distribution.
- Cheapest-route hypergraph result with V-028: deciding which predicted materials can be made.

## Impressions
Most transferable: the classification of what rate-independent reaction networks can compute, absolute concentration robustness, and the error-correcting construction idea (redundant blocks give a power-law drop in error) which looks like threshold theorems elsewhere. Defect-tolerance results for crossbars and nanotubes are small but directly usable constructions. The weakest area is nanoparticle synthesis, where almost nothing rigorous exists and an exact theorem would be new. Patchy particle design has computer methods but no uniqueness certificate; that gap is precisely stated and machine-checkable on small cases.

## Not covered
No full text was read (four abstracts after access opened); attributions and exponents marked from memory are unchecked. Not searched: nanofabrication beyond lithography (nanoimprint, probe writing) in depth, 2D materials beyond twisted bilayer graphene, molecular machine mechanics beyond thermodynamic bounds, atomically precise manufacturing mechanosynthesis theory. Eight searches were made (limit not exceeded); two were wasted on unreachable pages.
