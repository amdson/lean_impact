# Patch 47 (seeded wide): a defect as a carrier of information

Written 28 November 2026 by patch worker L (Opus), in the form of patch 5.

**Seed:** in an ordered medium, a defect is fixed by topology, not by energy. A disclination in a liquid crystal, a skyrmion in a magnet or a fluxon (one quantum of magnetic flux) in a superconducting line carries a charge that can be neither created nor destroyed alone. So a defect is a bit that cannot fade away gradually; and on a closed surface the total defect charge is fixed by the shape's topology. The seed asks where "a quantity conserved by topology" could do the job of a design: store, move or place something with no controller. Leaves read in full: RP-324 (defects classified by homotopy groups; total charge on a closed surface fixed by the Euler characteristic), RP-2373 (knots and links of disclination lines classified through the Pontryagin-Thom construction; missing: a boundary condition that provably stabilises a given knot), RP-635 (chiral skyrmions exist; missing: a lower bound on the energy barrier against collapse), and the self-correcting quantum memory leaf of `PHYS.condensed.result.md` (no three-dimensional local code is known to be self-correcting). I also read the liquid crystal result leaves on reachable sets of active defects, on defect cores, on smectic focal conics and on Pancharatnam-Berry optics.

**Values read in full (ten, from six subfields):** defect layouts in liquid crystals that trap, route or sort particles and light (V-054); circuits grown on DNA templates (V-188); racetrack memory with skyrmions (V-329) and with domain walls read through shift-error codes (V-931); cascadable all-optical logic and all-optical memory (`PHYS.optics.value2.md`); patterned polarisation in the ferroelectric nematic fluid and the blue-phase display (`CHEM.soft.liquid-crystals.value2.md`); reversible and adiabatic logic (V-281); reconfigurable three-dimensional photonic circuits.

**Method:** one web search and six arXiv queries (titles and abstracts only; no page opened). Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### L-1. Ballistic reversible logic carried by fluxons, with a theorem on how much dissipation is needed to keep timing errors from growing with depth

- **Where it came from:** V-281 (computers that recover most of the switching energy) read against the seed. A fluxon in a long Josephson junction (a superconducting transmission line) is a topological soliton: it moves at nearly constant speed by inertia and cannot spread out or fade. That is exactly what the abandoned billiard-ball computer lacked: in Fredkin's model, a small error in a ball's position grows at every collision. The search found that a group at the Laboratory for Physical Sciences (Osborn, Wustmann, 2017 to 2024) already builds "reversible fluxon logic": unpowered gates in which an arriving fluxon scatters into an output fluxon or antifluxon, keeping over 97 percent of its energy in simulation.
- **Capability:** logic whose energy per operation is far below the irreversible limit that conventional chips approach, in a technology (superconducting circuits) whose circuit model is accurate.
- **Model:** designed. Long junctions and gate interfaces are lumped circuits described by the sine-Gordon equation with small damping; parameters are set by layout.
- **Failure:** inside the model. Each gate loses a few percent of a fluxon's energy, so the fluxon slows; fluxons leave gates with small timing spread from fabrication variation and noise. A two-input gate needs its inputs to arrive together. In a deep circuit these timing errors add up, and the published design restores synchrony with a clocked "store and launch" gate, which spends energy. Nobody has stated how much energy restoration must cost. This is the real question of ballistic computing: correcting an error erases information about it, which by Landauer's principle costs energy, so error correction cannot be free, but the minimum rate is not known for this kind of error.
- **Target:** for a ballistic gate model with a stated per-gate energy loss and timing spread, (a) a lower bound on the energy dissipated per gate, averaged over a circuit of depth N, that any scheme needs to keep timing errors bounded independently of N; (b) a gate set (including a cheap re-timing element, perhaps a potential well that captures and releases a fluxon) that attains the bound within a constant factor; (c) a universal reversible gate set realisable as fluxon scattering with a stated tolerance window. The shape is von Neumann's question (reliable from unreliable) asked of timing rather than of logic values.
- **Search result:** the gates exist in simulation and partly in experiment (2024 preprint on detecting low-energy fluxons). I found no analysis of timing-error accumulation over depth and no bound on the cost of re-timing. A dated check of the group's latest papers is needed.
- **Worth:** speculative. If ballistic logic needs only a small, depth-independent energy for re-timing, superconducting reversible computing becomes an architecture; if the bound says re-timing costs as much as ordinary switching, the line of work should stop. Either answer is useful.
- **Weak point:** superconducting logic needs cryogenic cooling, whose cost is outside the model; and the value leaf's own source names tools and resonators, not timing, as the obstacle for adiabatic (clocked) reversible logic.
- **Kin:** V-281, L-043 (reversible-logic compiler), L-002 (circuits from unreliable parts), L-104 (molecular-scale circuits that generate their own timing).

### L-2. Valence from topology: coated particles whose number and arrangement of bonding sites is forced by the Euler characteristic

- **Where it came from:** RP-324 directly. On a closed surface, an ordered coating must carry total defect charge equal to the Euler characteristic (2 for a sphere). For a coating with p-fold orientational order, the cheapest defects carry charge 1/p, so a sphere carries 2p of them: four for a nematic (two-fold), eight for four-fold order, twelve for six-fold order. Defects are chemically distinct sites, so linkers can be attached there. Four, eight and twelve sites in symmetric positions are the valences of the diamond, body-centred cubic and face-centred cubic lattices. Nelson proposed the four-site case in 2002 ("toward a tetravalent chemistry of colloids").
- **Capability:** particles that bond like atoms, with valence set by geometry rather than by patch-by-patch fabrication, so that open lattices (above all the diamond lattice, whose photonic band gap is large) assemble from one particle type.
- **Model:** designed: core shape and genus, shell thickness profile, anchoring condition, order type of the coating. The coating's elastic constants are measured, which is the weak point.
- **Failure:** inside the model. The search found that the four defects do not reliably sit at tetrahedron corners: simulations put them near a great circle in some regimes, shells of uneven thickness pull defects to the thin side, and defects recombine in pairs into two larger defects. So the topological count is guaranteed and the arrangement is not.
- **Target:** for a given order type, a shell geometry (thickness profile, core shape, anchoring) for which the symmetric 2p-defect arrangement is the unique energy minimiser with a stated energy margin over every competitor, robust to thickness variation of stated size; then the generalisation to cores of other genus (a torus has total charge zero, so no forced sites; shapes with handles give fewer), giving a table of which valences and angles are reachable by shape alone.
- **Search result:** the four-site idea, experiments on nematic shells (Lopez-Leon, Fernandez-Nieves and others, from memory) and a 2015 paper on spherical nematics with three-fold valence exist. I found no report of defect-functionalised particles assembling into a lattice, and no robustness theorem for the arrangement.
- **Worth:** speculative. The diamond photonic crystal is already a target in the tree (L-162, L-202, V-815); this route is distinct because valence comes from topology, so it is the same for every particle, which is the property patchy-particle fabrication lacks.
- **Weak point:** the step from a defect to a chemical bond (selective functionalisation at a 10-nanometre core) is laboratory chemistry; and the idea is 24 years old, so the remaining work may be judged incremental.
- **Kin:** RP-324, V-815, L-162, L-202, L-004, L-030.

### L-3. Wiring rules from the algebra of defects: networks of disclination lines with junctions, routed by surface patterns, as templates for wires and waveguides

- **Where it came from:** V-054 and V-188 read against RP-324 and RP-2373. In an ordinary nematic, line defects carry a charge in a two-element group, so lines cannot branch. In a cholesteric or biaxial liquid crystal the group is the eight-element quaternion group, which is not commutative: three lines can meet at a junction only when their charges multiply correctly, and two lines can cross only in certain ways. The algebra therefore says which wiring diagrams are possible at all. Particles and molecules collect in defect cores, so a defect network is a template.
- **Capability:** three-dimensional networks of lines about 10 nanometres thick, routed over micrometres by patterned surfaces and rewritable by field, used to collect metal particles into wires (V-188 is stalled on wire continuity) or to guide light.
- **Model:** designed (surface anchoring patterns, cell shape) with a continuum energy whose constants are measured.
- **Failure:** inside the model: without a design rule, the line network that forms is one of many metastable states.
- **Target:** given a target network (curves and junctions), decide whether it is topologically allowed by the quaternion rules, and construct boundary patterns for which it is the energy minimiser; a count of the extra defects forced by an unallowed network.
- **Search result:** partly done for single lines. A 2025 preprint (Tsubery and coauthors, arXiv 2504.05870) solves the forward and inverse problems for disclination paths between two patterned plates; a 2023 paper reports tunable three-dimensional line architectures; colloids have been templated along arrays of cholesteric lines (2013). I found nothing on networks with junctions or on using the non-commutative algebra as a design rule.
- **Worth:** speculative and modest. Continuity of a particle-filled line as a conductor is a materials question outside the model.
- **Weak point:** the single-line inverse problem is already solved, so this may be extension work; I rate it below L-1 and L-2.
- **Kin:** V-054, V-188, L-170 (routing active defects), RP-2373.

## Considered and not written up

- **A memory whose retention is proved from topology (skyrmions, liquid crystal multistable cells):** the bit flips only by creating a defect, so the barrier has a lower bound. Real, but barrier calculations for skyrmion collapse exist numerically (2019 to 2026 preprints), and the value leaf blames pinning and materials. A guarantee on a physical effect.
- **Racetrack memory clocked by geometry** (the 1970s magnetic bubble memory worked this way): the obstacles named are physics and materials.
- **Mechanical signal lines in which the bit is a domain wall in a chain of bistable cells:** demonstrated (stable propagation of mechanical signals using stored elastic energy, 2016, from memory); folded into L-092 as kin.
- **Blue phases as self-assembled three-dimensional photonic crystals:** the refractive index contrast is too small for a complete band gap; physics.
- **A self-correcting classical memory in a passive molecular film:** same object as the fault-tolerant cellular automaton links; nothing new.

## What I noticed

- The seed gave three different uses of one fact: a defect that cannot fade is a signal (L-1), a count fixed by shape is a valence (L-2), and a non-commutative charge is a wiring rule (L-3).
- The best candidate is in a field (superconducting electronics) with no value note of its own; it came from V-281, which is about adiabatic logic.
- Two of three ideas are partly in print (four-site particles since 2002; single-line inverse design since 2025). The missing pieces are robustness and junctions, which are smaller than the headline.

## Sources for the searches

- https://arxiv.org/pdf/cond-mat/0206552 , https://www.arxiv.org/pdf/2001.10470 , https://arxiv.org/pdf/1502.03742 , https://arxiv.org/pdf/0712.4012 , https://arxiv.org/pdf/cond-mat/0407596 (tetravalent nematic shells; defect arrangement; three-fold valence)
- https://arxiv.org/abs/2504.05870 (inverse design of disclination paths); arXiv listing "Tunable three-dimensional architecture of nematic disclination lines" (2023); "Colloidal templating at a cholesteric-oil interface" (2013)
- arXiv abstracts of "Reversible Fluxon Logic: topological particles allow ballistic gates along 1D paths" (2017, Phys. Rev. B 2020), "Reversible fluxon logic with optimized CNOT gate components" (2020), "Detection of low-energy fluxons from engineered long Josephson junctions" (2024)
- arXiv listings on skyrmion collapse barriers (2019 to 2026)
