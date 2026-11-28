# Patch 50 (random wide): fourteen leaves drawn at random from nanoscience, soft matter, materials, electronics, mechanics, fabrication, optics, quantum and condensed matter

Written 28 November 2026 by patch worker L (Opus), in the form of patch 3.

**Draw:** all 1,338 leaf headings (value and result) in the notes `CHEM.nano.*`, `CHEM.soft.*`, `CHEM.materials.*`, `ENG.electronics.*`, `ENG.mechanical.*`, `COMP.graphics.*`, `PHYS.optics.*`, `PHYS.quantum.*` and `PHYS.condensed.*`, in sorted file order, sampled with Python `random.seed(50)` then `random.sample(leaves, 14)`. The fourteen, each section read in full:

1. Reversible and adiabatic logic (V-281, `ENG.electronics.value2.md`)
2. A computable test of whether a predicted 2D crystal can be grown (`CHEM.nano.two-dimensional-materials.value2.md`)
3. Open: an enzyme-free copier that separates its copies, with proved accuracy and dissipation (RP-2379), with the kinetic proofreading leaf after it (RP-2380)
4. Linear-time decoders for good quantum low-density parity-check codes (`PHYS.quantum.result.md`)
5. Tile displacement systems are Turing universal (`CHEM.nano.result.md`)
6. The parallel-prefix adder trade-off between depth, size and fan-out (`ENG.electronics.result.md`), with the area-time bounds leaf after it
7. Ferroelectric liquid crystal screens made again
8. Whether a predicted metastable crystal survives on the shelf, with a lower bound on its escape barrier (`CHEM.materials.crystal-structure-prediction.value2.md`)
9. Robot arms that machine metal as accurately as rigid machine tools (`ENG.mechanical.value2.md`)
10. The physical Landau-de Gennes energy can lack a minimiser (`CHEM.soft.liquid-crystals.result.md`)
11. Inline measurement of particle size and shape distributions out of a reactor (`CHEM.nano.nanoparticle-synthesis.value2.md`)
12. Superconducting tape at a tenth of today's cost (V-327)
13. Mechanosynthesis of extended three-dimensional covalent structures (V-587)
14. Predicting where a spun fibre or blown film ruptures (`CHEM.soft.polymer-physics-and-rheology.value2.md`)

**Method:** one web search and two arXiv queries; no page opened. Nothing is verified. Worth statements are guesses.

**Yield:** two candidates, both mid-low, as expected for this form. Nothing high.

## Candidates, in my order

### L-9. A superconducting tape whose conductor pattern is a network designed so that random defects cannot cut its current, while it keeps the low alternating-current loss of a finely split tape

- **Where it came from:** V-327 (tape cost is set by manufacturing yield and inconsistent critical current; the math line asks for "a layered tape architecture that tolerates defects") read with the defect-tolerance results in the draw's neighbourhood (designed redundancy for defective components, max-flow). A coated tape is a thin superconducting film a few millimetres wide; a single bad spot forces current into the copper around it, and the whole length is rated by its worst stretch. Splitting the film into parallel filaments (striation) lowers losses in changing fields but removes the paths current could use to get around a defect. Bridges between filaments restore those paths and bring back some loss. That is a network design problem: the critical current of a defective tape is the minimum cut of a network with random weak links.
- **Capability:** long tape whose rated current is close to the defect-free value at the defect density a line actually produces, so less tape is rejected or derated, and whose loss in changing fields is low enough for magnets and cables that ramp.
- **Model:** designed: filament width and count, bridge positions and widths, stabiliser thickness; defects modelled as random spots of stated density and size.
- **Failure:** inside the model: with no bridges the tape is as weak as its worst filament stretch; with full bridging it loses the benefit of striation.
- **Target:** a bridging pattern (possibly sparse and irregular, in the manner of an expander graph between filaments) for which (a) the expected minimum cut, and its lower tail, stays within a factor 1 − ε of the defect-free current at defect density ρ, and (b) the coupling loss is within a constant of a fully split tape; with a lower bound showing the trade-off between the two that no pattern can beat.
- **Search result:** striated and "multiply connected" tapes with bridges have been studied since about 2005 (arXiv listings on interfilament resistance, coupling currents versus filament number, and losses in multiply connected films), by measurement and simulation. I found no design with a guarantee against random defects and no stated trade-off bound.
- **Worth:** speculative; the source says scale alone lowers cost only about 3.6 times per hundredfold volume, so yield matters, but I do not know how much of the yield loss a pattern could recover.
- **Weak point:** the source names process control as the main cause; a pattern does not fix a bad film, and the owner may read this as engineering of a product that already works.
- **Kin:** V-327, L-041 (nanotube layouts that survive wrong tubes), L-072 (lattices certified to keep stiffness with broken struts).

### L-10. Which three-dimensional covalent structures can be built atom by atom from one side, with every intermediate stable and every site reachable by the tip, and a planner that is complete for that class

- **Where it came from:** V-587 (the experiment builds short carbon chains on silicon; extended 3D structures "remain a key challenge"; obstacles are next-bond reliability and "planning the order of tool and surface preparation") read with the two "certificate of reachability" leaves in the draw (the 2D-crystal growth test and the shelf-life barrier bound). The fabrication analogue is support-free printing: a part can be printed only if some order exists in which every new piece rests on what is already there and the nozzle can reach it.
- **Capability:** atomically precise 3D objects (diamond-like frameworks, embedded dopant arrays) built by a probe from one side.
- **Model:** designed: target atom positions, a tool set (tip types and the reactions they perform), an approach cone for each tool, and a stability rule for intermediates (no reconstruction of an exposed partial structure).
- **Failure:** inside the model: a target may have no valid order (an atom that must be placed under an overhang, or an intermediate with an unstable edge), and nobody can say before trying.
- **Target:** a characterisation of the targets in a lattice class (diamond, silicon) that admit a one-sided build order under stated accessibility and stability rules, the fewest tool types needed, and a planner that finds an order whenever one exists; plus an impossibility example that shows which features need a second approach direction or a sacrificial support.
- **Search result:** build sequences for diamond structures are described in a family of patents (four tip types; row-initiation and row-extension reactions repeated like a three-dimensional printer; reactions checked by density functional calculations at 4 kelvin), with no independent experiment. I found no statement of which structures are buildable, and the patents do not treat tip access as geometry.
- **Worth:** speculative. Same territory as patch 18 (L-156 to L-158); this adds the ordering question those links do not ask.
- **Weak point:** next-bond reliability is chemistry and comes first; the ordering theory may be routine once the rules are written down.
- **Kin:** V-587, L-158, L-151 and L-153 (support-free printing), L-081 (build order in which every stage stands).

## Considered and not written up

- **Energy-time-area lower bounds for adiabatic arithmetic** (V-281 with the prefix-adder and area-time leaves): the adiabatic energy per operation falls with the time allowed, and wire length grows with area, so there is a three-way trade-off for an adder or multiplier. A limit, not a new object, and scaling analyses of this kind exist (Frank, from memory).
- **Shelf-life barrier lower bound with the 2D-growth certificate:** both ask for a certified lower bound on an escape barrier; L-191 already holds the certified transition-state search.
- **Tile displacement universality with the self-separating copier:** the copier is L-118's object.
- **Inline particle distributions from cheap spectra:** a recovery bound for a fitted optical model; the designed-measurement patches (8, 22) cover the type.
- **Robot machining chatter map:** a guarantee on control that experts tune today; the owner's test marks it down.
- **Fibre rupture criterion, the missing Landau-de Gennes minimiser, ferroelectric liquid crystal screens, quantum decoders:** no pairing among the fourteen gave a capability.

## What I noticed

- Two of fourteen leaves produced something, both by bringing in a result type from outside the draw (minimum cuts with random weak links; support-free build order). Random draws in this territory are dominated by fitted models (rupture, spectra, chatter) where an exact result does not carry over.

## Sources for the searches

- arXiv listings: "Interfilament resistance at 77 K in striated HTS coated conductors" (2016), "AC losses of copper stabilized multifilament YBCO coated conductors" (2012), "Magnetization losses in multiply connected YBa2Cu3O6+x coated conductors" (2005), "AC loss and coupling currents in YBCO coated conductors with varying number of filaments" (2014)
- https://patents.justia.com/patent/10197597 , https://patents.google.com/patent/US9676677 , https://patents.justia.com/patent/10822230 (mechanosynthesis build sequences, search summary)
