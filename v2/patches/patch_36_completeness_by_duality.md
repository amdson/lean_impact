# Patch 36 (seeded wide patch): completeness certificates, asked of chemistry's exhaustive searches

Written 28 November 2026 by patch worker H (Opus), in the form of patch 5 (form S).

**Seed:** one result type, "a certificate that a list is complete, or that nothing below a level exists". Instances held in the tree: Smale's alpha test and the Krawczyk test certify that a true solution lies near an approximate one (`MATH.pure.result.md`); interval arithmetic gives rigorous enclosures (`MATH.numerical.result.md`); SAT solvers settle finite questions with checked proof certificates (`MATH.pure`); sum-of-squares certificates prove global optimality (`MATH.optim.result.md`); and from control, the barrier certificate (a function whose zero level separates safe from unsafe states, used in L-139). The question asked of chemistry: where does a capability fail because a search can never say "there is nothing else", and is there a dual object, cheaper than exhaustive search, whose existence proves it?

**What was read in full:** the three seed leaves from `MATH.pure` and `MATH.numerical` named above; value sections, with obstacles and sources, for eight leaves: flow-battery molecules with every breakdown route found slow (V-1152, electrochemistry), a transition-state search that finds all saddle points or certifies failure (V-1097, organometallic catalysis), a structure generator returning all and only molecules consistent with spectra (NMR), every crystal form of a molecule (V-1047, crystallography), a certified list of structures from total scattering, every magnetic structure consistent with neutron data, a planner certifying no shorter route (planning), and the stopping rule for reaction exploration (kinetics, read in patch 32). **Not read:** the papers behind these; the machine-learned potential notes beyond titles.

**Method:** one web search and two arXiv listing queries, summaries only. Nothing verified by one search. Worth statements are guesses.

## The association that organised the patch

The kinetics value note quotes its source as saying completeness of a reaction-network exploration "is formally impossible", and the catalysis note quotes another saying a universally successful transition-state search "will most likely never exist". Both are statements about *enumeration*. But many questions chemists actually need answered are not "list every path" but "is there any path below this energy?". That question has a dual: the lowest barrier out of a basin (the mountain-pass energy) equals the largest value, over all surfaces enclosing the basin, of the lowest energy on the surface (standard minimax, from memory). So a single enclosing surface on which the energy is everywhere high is a proof that *no* escape route below that height exists, with no enumeration at all. It is the chemical twin of a barrier certificate in control.

## Candidates, in my order

### H-14. A proof that a molecule has no fast way to fall apart: barrier certificates that bound every decomposition route from below, without listing routes

- **Where it came from:** V-1152 (flow-battery molecules for which every breakdown route has been enumerated and found slow) read with the barrier-certificate idea above. Lifetime of organic charge carriers is the main weakness of organic flow batteries (value note); routes are found today when a cell fades after months.
- **Capability:** molecules certified, within a stated energy model, to have no reaction path out of their basin below a stated barrier, hence a stated lower bound on lifetime under stated conditions, for battery carriers, catalysts, drug substances and energetic materials alike. A "stability proof" would replace months of cycling as the first screen.
- **Model:** the energy surface is fitted (density functional theory or a machine-learned stand-in), which is the main weakness; the certificate itself is exact for the model. The kinetics note records that a 5 kilojoule per mole barrier error changes a rate by a factor between 0.13 and 7.5 at room temperature, so the model error must be part of the statement.
- **Failure:** inside the model, the failure is the one both sources name: no search can say it found every route, so stability claims are only as good as the exploration.
- **Target:** (a) a certificate form: a function S on configuration space (including bimolecular encounters with water, ions and electrode species, within a bounded region) whose zero surface encloses the molecule's basin, together with a rigorous lower bound E* on the energy over that surface, computed by interval branch-and-bound or sum-of-squares relaxation on the energy model; (b) an algorithm that builds S from an exploration (the enclosing surface can be grown from the explored region) and shrinks the gap between E* and the lowest saddle found; (c) a scaling statement: how the cost of verifying E* grows with the number of atoms and of encounter partners, and which reductions (frozen spectator atoms with a proved bound on their relaxation energy) keep it tractable. The result is a new object: a stability certificate that is checkable by someone who does not trust the search.
- **Search result:** one search. Mehta, Hauenstein and Wales certify stationary points of energy landscapes with Smale's alpha theory, rigorously with exact arithmetic (2013 to 2014); a 2026 arXiv paper builds a certified lower bound on a Lennard-Jones cluster quantity and notes that a semidefinite relaxation left a gap larger than the margin needed. I found no certificate of a barrier lower bound, no use of the enclosing-surface dual in chemistry, and no "no path below E" proof.
- **Worth:** speculative and potentially large: it turns "formally impossible" completeness into a checkable negative statement for the question that matters. The guess is that even a weak bound (no route below 80 kilojoules per mole in a bounded encounter set) would screen out unstable candidates before synthesis.
- **Weak point:** dimension: rigorous lower bounds over a surface of hundreds of dimensions are hard, and relaxations may leave gaps of several kilojoules per mole, larger than the margin (the 2026 cluster paper says exactly this for its case); the energy model is fitted, so the certificate inherits its error; the set of encounter partners must be stated, and a route through an unlisted impurity escapes the proof.
- **Kin:** V-1152, V-195 (map the whole reaction network), V-1178 (stopping rule for reaction exploration), L-139 (barrier certificates in control), L-049 (verified enclosures).

### H-15. A certified floor under all crystal packings of a molecule: proving no unseen form is more stable than the best one found

- **Where it came from:** V-1047 (every crystal form of a molecule, no form missed) with the same duality, using the bounds of packing theory: the energy of the best periodic arrangement of points can be bounded from below by linear and semidefinite programming (Cohn and Elkies for packings, Cohn and Kumar for energies, from memory), and the tree reports these methods reaching optimality proofs in 2026 (ROOT remark on the hexagonal lattice). The source says the generation stage samples candidates at random "and gives no guarantee that the true form is among them".
- **Capability:** drug development without late-appearing crystal forms: a computed statement that, in the energy model, no packing of the molecule lies more than delta below the most stable form found.
- **Model:** fitted (force field or learned potential); the certificate is exact for the model.
- **Failure:** inside the model, the incompleteness of random generation.
- **Target:** a lower bound on the lattice energy per molecule over all periodic packings of a rigid (or few-conformer) molecule with a stated pair potential, by a linear or semidefinite programme over functions on positions and orientations, tight to within delta of the best found packing for real molecules; with delta below the 1 to 2 kilojoules per mole that separates real polymorphs (from memory).
- **Search result:** no separate search; the H-14 search returned the 2026 Lennard-Jones paper whose semidefinite relaxation gap (4 to 9 energy units) exceeded the margin, which is the expected obstacle here. Lower bounds of this kind for packings of non-spherical bodies exist for density (from memory: bounds for translative packings of three-dimensional convex bodies, about 2017); I know of none for molecular lattice energies.
- **Worth:** speculative. The guarantee is about something that works partly (crystal structure prediction is routine in industry), and the energy model error is of the same size as the margins, so the owner's tests mark it down.
- **Weak point:** sharp bounds of this type are rare outside special symmetric cases; temperature and entropy reorder forms, which a lattice-energy bound ignores.
- **Kin:** V-1047, V-199, L-169 (certificate for polymer morphology), L-030 (designed single crystal).

### H-16. Counting rules that prove a saddle search has missed something: Morse and persistence bookkeeping as a certified failure detector

- **Where it came from:** V-1097 (a transition-state search that finds all relevant saddles or reports a certified failure) with the persistence-stability leaf of `MATH.pure` (titles read) and Morse theory (from memory): on a region whose boundary the energy rises across, the numbers of minima, saddles of each index and maxima satisfy alternating-sum relations fixed by the topology, and every merger of two basins as the energy rises needs an index-one saddle at that energy. A search whose found stationary points violate these relations has provably missed some.
- **Capability:** automated mechanism exploration that knows when it is incomplete, instead of handing failures to a chemist.
- **Model:** fitted energy surface; the bookkeeping is exact for it.
- **Failure:** inside the model: missed saddles are silent today; the source designs software to detect failure heuristically because it believes a complete algorithm will never exist.
- **Target:** for a bounded region of configuration space with stated boundary behaviour, a computable test from a list of found stationary points and a sampled sublevel-set connectivity (with a stated sampling density and Lipschitz constant) that proves at least a stated number of saddles are missing, and locates the energy window where one must lie; plus the converse bound on how many can be missed while all checks pass.
- **Search result:** two arXiv listing queries. Sublevel-set persistent homology has been used to describe energy landscapes (an n-alkane example, 2020), and Morse-theoretic methods appear in folding-pathway work (2008). I found no use of them as a certified missed-saddle detector.
- **Worth:** modest; a diagnostic, not a capability.
- **Weak point:** necessary-condition tests catch only some misses; high dimension makes sampled connectivity expensive.
- **Kin:** V-1097, H-14.

## Considered and not written up

- **All and only molecules consistent with spectra (NMR structure generator):** exhaustive constrained enumeration exists for small molecules and has fast modern generators (from memory); the source blames hand-coded knowledge, not the absence of a certificate.
- **Every magnetic structure consistent with neutron data; every structure consistent with a pair distribution function:** information-theoretic non-uniqueness questions already held as homometry leaves (RP-2267, RP-2020); a certificate does not create information.
- **Planner certifying no shorter route:** a guarantee relative to a narrow rule set, as the value note says itself.
- **Stopping rule for reaction exploration:** unseen-species estimation; H-14 replaces it with a statement that does not need the unseen mass.

## What I noticed

- The seed's useful move was duality: the sources' claim that completeness is impossible is about enumerating paths, not about bounding them. H-14 is the only candidate of this patch I would put in front of the owner; its weakness is dimension and the fitted energy model, both stated plainly.
- The completeness seed is weaker in chemistry than the error-suppression and universality seeds of patches 32 and 33, because chemistry's exhaustive searches run on fitted models, and the owner discounts guarantees on fitted models.
- Machine-found certificates for energy landscapes are reported in 2026 (the Lennard-Jones paper); openness of H-14 and H-15 should be re-checked.

## Sources for the searches

- https://ar5iv.labs.arxiv.org/html/1302.6265 , https://arxiv.org/pdf/1407.4762 , https://www3.nd.edu/%7Ejhauenst/preprints/mhwCertPEL.pdf , https://arxiv.org/pdf/2607.09555 , https://pubs.rsc.org/en/content/articlehtml/2020/ra/d0ra07292c (certified landscapes; certified Lennard-Jones bounds)
- arXiv listing queries: `all:"Morse theory" AND all:"transition state"` (one 2008 folding-pathway paper); `all:persistent AND all:homology AND all:"energy landscape"` (2020 n-alkane landscape persistence and unrelated hits)
