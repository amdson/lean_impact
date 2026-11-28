# CHEM.nano.programmable-colloids-and-patchy-particl: Programmable colloids and patchy particles (value pass)

## Before reading
This topic builds with particles from tens of nanometres to a few micrometres across whose bonds are programmed: spheres coated with DNA strands, particles with a few sticky patches (so that each particle has a fixed number of neighbours, as an atom has a valence), and DNA origami shapes used as patchy particles. The aim is a material or machine put together by mixing and cooling, with every particle landing in its planned place. The money is speculative but large in one place: three-dimensional photonic crystals (materials that steer light as a semiconductor steers electrons) for optical chips and sensors, which are very hard to make by lithography at visible wavelengths. Others are programmable carriers of chosen size and metamaterials. Already held in the tree for this topic or its neighbours: complete-bandgap photonic crystal (V-037), large crystals from many part types (V-189), shape-changing matter (V-191), stored structures retrieved by a seed (V-360, V-623), single-crystal protocols (V-624), error-correcting assembly (V-625), fewest part types (V-626), fuel-driven steady states (V-627), diamond with proved polymorph selection (V-050) and finite structures with proved yield (V-051). So I aimed at what those leaves leave out. Before reading I could think of these stalled or laboratory-only capabilities: (a) micrometre DNA-coated colloids that crystallise over a usable temperature window (I recalled a narrow window); (b) design tools that give the particle, the recipe and the cooling protocol together, since equilibrium design alone often fails by kinetic trapping; (c) designs that tolerate the imprecision of real particle synthesis; (d) three-dimensional aperiodic crystals (icosahedral quasicrystals), a long-standing unmet goal; (e) diamond photonic crystals at visible wavelengths, which I believed unrealised; (f) patchy particles with exact valence made by the gram; (g) self-replicating colloidal structures, a 2010s idea that I believe stalled after a first demonstration; (h) computation carried out by colloidal assembly; (i) reaching structures that cannot nucleate directly by passing through a different crystal first.

## Sources
- S1 | https://arxiv.org/pdf/2409.08988 (Assembly of Complex Colloidal Systems Using DNA, review, 2024) | read in full: no (read abstract and introduction, sections on dynamic pathways with binding, nucleation, growth and protocol optimisation, the whole Outlook, and the Conclusions; skipped sections on effective interactions and supracrystalline architectures except headings) | authors say: it "remains difficult to assemble bulk crystalline materials with high yields or macroscopic dimensions" because the kinetic pathways are less understood than the equilibrium and "self-assembly is prone to kinetic trapping"; micrometre particles lag the nanometre ones; the working temperature window for micrometre DNA-coated crystals is about "one tenth of one degree Celsius" because the nucleation rate changes about a million-fold over a quarter degree; many successful protocols "were largely designed by intuition"; the field "has yet to realize the full potential of programmable self-assembly ... computations ... at the colloidal scale"; design should "target dynamical pathways directly". Design and theory questions, with experiment | new leaves: 4
- S2 | https://arxiv.org/pdf/2510.08881 (Patchy Particles Design: From Floppy Modes to Sloppy Dimensions, 2025) | read in full: no (read abstract, introduction, methods start, discussion and conclusion; skipped the results figures and supplement) | authors say: existing inverse design methods mostly minimise free energy but "do not guarantee a pathway"; in synthesis "it is not possible to control all particle parameters precisely", so designs should state how much error they tolerate; rigid targets need patch size and location controlled, floppy targets only location; optimising only the stiffest parameter had a much higher failure rate. Design question | new leaves: 1
- S3 | https://arxiv.org/pdf/2407.19968 (Automating Blueprints for Colloidal Quasicrystal Assembly, 2024) | read in full: no (read abstract, introduction, conclusions, and the method outline) | authors say: the icosahedral quasicrystal, aperiodic in all directions, is "one of the most challenging targets that have yet to be experimentally realized at the colloidal scale"; earlier designs needed "meticulous human-designed building blocks" and interactions beyond experiment; their design uses 11 species and 29 colours and was tested only in coarse-grained simulation, not in the laboratory. Design question, then experiment | new leaves: 1
- S4 | https://arxiv.org/pdf/2304.06647 (Pursuing colloidal diamond, 2024) | read in full: no (read abstract, introduction and conclusions) | authors say: selecting cubic diamond (the only polymorph with a complete photonic bandgap) is "challenging" because the hexagonal form and other structures have nearly the same free energy; patchy tetrahedral particles give a complex phase diagram; they show in simulation an external field can select the cubic form and the crystal then stays after the field is off. Design question (simulation only) | new leaves: 0 (used in leaf 4)
- S5 | https://arxiv.org/pdf/2310.10884 (Diamond-lattice photonic crystals assembled from DNA origami, Science 2024) | read in full: yes except references and the supplement | what the paper reports: DNA tetrapod origami crystallise into diamond cubic crystals of periodicity 170 nm, most 5 to 10 micrometres, a few 25 micrometres (about a million to ten million tetrapods), after an 80-hour cooling ramp plus a repeat; coated with titania by atomic layer deposition they reflect where a band gap is calculated, in the near ultraviolet; the complete gap is not proven; twinning planes in a few percent of crystals; the titania absorbs in the gap region. Blunt-ended monomers made "disordered networks" and cubic and hexagonal diamond have equal free energy, so the authors broke the tie by a threefold pattern of binding sequences that favours a 60 degree twist. Overturns my belief that colloidal diamond was unrealised at this scale | new leaves: 1
- S6 | search summary only (Facile self-assembly of colloidal diamond from tetrahedral patchy particles via ring selection, PNAS 2021; Directed assembly of tetrahedral patchy particles, arXiv 2607.07877) | read in full: no (search summary) | summary says tetrahedral patchy particles have a narrow design window between competing open structures and dynamically arrested states | new leaves: 0

Something a page overturned: I believed a diamond photonic crystal from programmed particles had not been built. S5 (Science 2024) built one, with a band gap only in the near ultraviolet and unproven as complete. The tree's leaves V-037 and V-050 should be read against this: the open item is now visible and near-infrared wavelengths, speed (80 hours), and uniformity, not existence.

## Value leaves
### V: DNA-coated micrometre particles that crystallise over a working temperature range of degrees instead of one tenth of a degree
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: makers of photonic crystals and other colloidal materials from micrometre particles (about the size of light's wavelength)
- state: works at toy scale (crystals grow but only in a sliver of temperature, in small droplets or with fine control)
- worth: speculative: turns a laboratory curiosity into a process a factory could hold; unpriced
- model: designed (an effective-interaction model plus classical nucleation theory fits the nucleation rate, S1; the fit is quantitative)
- obstacles: the nucleation rate "varies by roughly one-million-fold over a temperature change of a quarter of a degree" (S1); the cause is how fast the DNA bridges form and break, which sets the effective friction between particles (S1); authors treat this as a design question for the interaction (shorter sticky ends, high coating density above about 3000 strands per square micrometre) and for the protocol
- practice: very slow cooling ramps, seeds, temperature held to hundredths of a degree
- math: a design rule for the temperature dependence of the bond free energy and bond lifetime (for example mixtures of strong and weak linkers) that flattens the nucleation rate curve while keeping the target polymorph; a kinetic version of inverse design
- mark: in source
- source: S1

### V: A design method that returns the particle, the recipe and the cooling protocol together, with a guarantee that the target forms in a stated time
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: all groups building colloidal crystals; whoever funds scale-up
- state: stalled (the field designs interactions from equilibrium free energies; the kinetic design problem is called the "frontier of inverse statistical mechanics" in S1)
- worth: speculative: removes most trial and error from every colloidal self-assembly project; unpriced
- model: designed for the interactions; fitted for kinetic constants
- obstacles: kinetic and thermodynamic best designs "are often in conflict" (S1); standard computing of averages fails for non-equilibrium designs (S1); existing inverse design methods "do not guarantee a pathway" (S2); all design questions, partly computational
- practice: protocols "largely designed by intuition" (S1); gradient-based optimisation through the simulation (S2) is the new tool and works for small clusters of two-patch particles only
- math: an exact tradeoff curve between equilibrium selectivity and assembly time for a given target class, with an algorithm that produces designs on that curve; results for finite clusters first
- mark: in source
- source: S1, S2

### V: Designs for patchy and DNA-coated particles that state how imprecise the particles may be, so that synthesis does not need to be perfect
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: those who must make the particles (chemists producing patchy colloids, protein designers); buyers who pay for precision
- state: works at toy scale (computed for two-patch particles making triangles and squares only)
- worth: speculative: precision in patch size and position is expensive; knowing when low precision suffices cuts cost; unpriced
- model: designed
- obstacles: "it is not possible to control all particle parameters precisely" in soft-materials synthesis (S2); the landscape of parameters has a few stiff directions and many sloppy ones whose values span orders of magnitude in importance, and rigid targets are less forgiving than floppy ones (S2); design question
- practice: users guess tolerances or discover them by failing
- math: a theorem giving, for a target structure, the set of particle parameters (patch positions, sizes, strengths) under which the target still has a positive yield, with a volume or width bound
- mark: in source
- source: S2

### V: Three-dimensional diamond photonic crystals from programmed particles that work at visible or near-infrared wavelengths and form in hours, not 80 hours
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: optical chip and sensor makers; speculative
- state: works at toy scale (170 nm periodicity, near ultraviolet band gap, 5 to 25 micrometre crystals, 80 hour ramp; complete gap not proven; S5)
- worth: speculative: a complete bandgap in the visible lets light be trapped and routed on a chip; unpriced
- model: designed (band structure computed by software; assembly model fitted)
- obstacles: titania absorbs in the near ultraviolet where the gap falls and the more transparent coating has lower index and a narrower gap (S5, materials); the lattice must be larger, by "co-crystallization of multiple building blocks or the use of multiple scaffolds" (S5, design); hexagonal and cubic diamond have equal free energy so the tie must be broken by design (S5, S4, design); edges and vertices ragged and a few percent twinned (S5)
- practice: a threefold binding pattern chosen by hand; slow ramps repeated after removing supernatant
- math: a design for a larger tetrapod with the same polymorph-selection guarantee; the existing selection argument works at one size
- mark: in source
- source: S5, S4

### V: A three-dimensional aperiodic crystal (icosahedral quasicrystal) assembled from programmed particles in the laboratory
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: photonics and materials researchers; speculative
- state: stalled (only a two-dimensional twelve-fold quasicrystal and simulations; the three-dimensional target is called unmet in S3)
- worth: speculative: aperiodic photonic structures can have bandgaps that are nearly isotropic; unpriced
- model: designed (a satisfiability design of 11 species and 29 colours, tested in simulation, S3)
- obstacles: earlier proposals needed torsion-controlled bonds, two energy scales or high density (S3); the new design needs many orthogonal sequences (S3, design); never tried in the laboratory (S3, experiment); competing structures and kinetic traps (S3, design)
- practice: coarse-grained simulation plus a two-step temperature quench
- math: a proof that the colour design nucleates only the target and approximants, plus a bound on the colours needed; the satisfiability formulation gives candidates, not proofs of the whole growth
- mark: in source
- source: S3

### V: Colloidal assemblies that compute while they grow, at a size where every error can be seen
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: researchers of algorithmic assembly who now work only with DNA strands that cannot be seen one by one
- state: not attempted as far as I read (S1 says the field has not yet encoded dynamical behaviours or computations at the colloidal scale)
- worth: speculative: a visible testbed for error control; unpriced
- model: designed
- obstacles: narrow temperature windows and slow kinetics for micrometre particles (S1); the many part types needed have no designed orthogonal DNA sets at this scale (own); design questions
- practice: none
- math: tile-assembly theory for particles with only a few bonding directions and a proved error bound
- mark: in source
- source: S1

### V: Reaching a crystal that cannot nucleate directly by passing through a different crystal first, on purpose
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: speculative; makers of target polymorphs with a high nucleation barrier
- state: works at toy scale (two-step crystal-to-crystal transformations seen in two dimensions in a binary mixture of same-size particles; S1)
- worth: speculative: a route to polymorphs that thermodynamic design cannot reach; unpriced
- model: designed (simulation reproduces the two steps from competing free energies)
- obstacles: in three dimensions no demonstration; the pathway depends on both polymorphs' interfacial and bulk free energies (S1, design)
- practice: found by accident in observation
- math: a computable criterion for when a stable-target polymorph can be reached through an intermediate with a lower barrier
- mark: in source
- source: S1

### V: Patchy particles with an exact number and placement of sticky patches, made by the gram at low cost
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: every group in this topic; speculative
- state: works at toy scale (DNA patches on colloids, colloidal fusion and shape-shifting particles exist; I read only names in S2, not yields)
- worth: speculative: the usual bottleneck between simulation and experiment; unpriced
- model: designed for the target; the made particles vary
- obstacles: chemistry and experiment first (a search summary said scale-up is the core open problem, S6, not read); not a question for a mathematical result
- practice: DNA origami as precisely programmed patchy particles is the present workaround (S5), but it costs a staple set per design
- math: none seen
- mark: own
- source: S2, S6

### V: Self-replicating colloidal structures, a pattern of particles that makes copies of itself from a supply of loose particles
- topic: CHEM.nano.programmable-colloids-and-patchy-particl
- wants: speculative
- state: abandoned or stalled (my recollection: one-generation demonstrations from about 2012 and a design proposal around 2014; I did not read a source in this pass)
- worth: speculative: exponential production of identical nanostructures; unpriced
- model: designed
- obstacles: not checked; I expect the copy sticking to its parent and slow kinetics, but that is my guess, not a source's statement
- practice: none known to me
- math: a design with a proved replication cycle that avoids the copy-parent product inhibition
- mark: own
- source: prior

## Impressions
- The strongest leaves are the narrow-window one and the kinetic design one: S1 gives a number, a million-fold change per quarter of a degree, and says exactly why. These are design questions with a clear mathematical form (temperature dependence of bond lifetimes; a tradeoff curve).
- Equilibrium design has largely succeeded (tree already holds several leaves on proved polymorph selection); what stops the field is time and kinetics. The existing tree may over-weight the equilibrium side.
- The diamond crystal exists (S5). That changes the status of V-037/V-050 and should be recorded as a correction.
- The tolerance leaf (S2) is small but cheap to attack and unusual: it asks how imprecise the particle may be, which is what synthesis chemists need.
- Where a proof would not help: particle synthesis at gram scale and absorption in titania are chemistry and materials problems.

## Not covered
Active and driven colloids, magnetic colloids and the "magnetic handshake" materials, colloidal quasicrystal experiments in two dimensions, entropic valence by particle shape, colloidal gels, and the supracrystalline and self-limiting architectures sections of S1.
