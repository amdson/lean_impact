# CHEM.materials.battery-and-energy-materials: Battery and energy materials (value pass)

## Before reading
This topic covers the materials inside batteries and other energy-storage devices: the electrodes that take up and release ions, the electrolytes (liquid, gel or solid) that carry ions between them, the thin protective layers (interphases) that form where electrolyte meets electrode, and the molecules dissolved in flow batteries. What is designed is the host structure for the ions, the electrolyte recipe, the molecule, the architecture of the electrode and the cell. A battery's life is mostly decided at interfaces that nobody designs directly: they form on their own when the cell first charges. Stalled or laboratory-only capabilities I thought of before reading: (1) lithium-metal and solid-state cells (held leaves V-577 and V-026 already cover the interface and contact problems); (2) magnesium and other two-charge-ion batteries, abandoned by industry for want of any good cathode; (3) lithium-sulfur cells, promised since the 1960s and still plagued by dissolving intermediates; (4) organic molecules for flow batteries that last decades; (5) predicting, from an electrolyte recipe, the protective layer that will form; (6) design rules for fast-ion-conducting solids, still found by chance; (7) electrode microstructures built for fast charging; (8) hydrogen storage materials, whose targets were never met; (9) cell designs whose lifetime is predicted rather than measured. The owner's steer favours designed chemistry where a missing idea sits inside the design, so I look first at the flow-battery molecule (a designed molecule with an enumerable set of decomposition routes), the interphase prediction, and the two-charge cathode.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13439778/fullTextXML (Li and co-authors, "A data-driven elucidation of the challenges in designing stable quinone derivatives for aqueous organic redox flow batteries", Science and Technology of Advanced Materials 2026, open access) | read in full: no (read the whole introduction, the methods overview and the whole conclusion; skipped the numerical results sections and figures) | the authors say quinone molecules (the leading organic candidates for water-based flow batteries) "still exhibit insufficient stability" for commercial use, decomposing by Michael addition, gem-diol formation, anthrone formation, tautomerisation, disproportionation and dimerisation; a prior large screen "found that very few molecules simultaneously achieve a high reduction potential and thermodynamic protection against these degradation pathways"; their own library of 1,956 enumerated molecules shows that the stability trends with redox potential run in opposite directions for different pathways ("inherent trade-offs"), that "no universally beneficial functional group was identified", and that stability and solubility are essentially uncorrelated; they use thermodynamics only and say kinetics, reversibility and solvent effects remain for future work. A design-space question, with the kinetics missing | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11415563/fullTextXML (Fan, Li, Zhang, Zhao, Pan and Yang, "Defect Engineering: Can it Mitigate Strong Coulomb Effect of Mg2+ in Cathode Materials for Rechargeable Magnesium Batteries?", Nano-Micro Letters 2024, review, open access) | read in full: no (read the abstract, the whole introduction and the whole summary and outlook; skipped the defect-type sections) | the authors say magnesium batteries "still have a long way to their maturity" because of the irreversibility of the magnesium anode, low-efficiency electrolytes and "lacking high-performance Mg2+ host cathode materials"; the root cause is the strong polarising power of the two-charge ion (3.85 against 1.73 electrons per square angstrom for lithium, with similar ion radius), so most classical hosts (Chevrel phase, spinel, layered, olivine) show sluggish diffusion; known workarounds (small particles, heating, organic cathodes) each cost energy density, cost or capacity; "the understanding of the positive effect of defects on Mg2+ diffusion still remains at a relatively superficial level"; the cathode exploitation "through experimental trial-and-error method is very costly". Physics of the ion plus a missing design rule for hosts | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13721909/fullTextXML (review "Engineering practical lithium-sulfur batteries: from materials and cell design to advanced diagnostics, standardization, and commercial deployment", RSC Advances 2026, open access) | read in full: no (read the abstract, the introduction, the future perspective and the conclusion; skipped the cathode, electrolyte and diagnostics chapters) | the authors say the "primary challenge" is the polysulfide shuttle (soluble intermediates travelling between electrodes), together with the insulating sulfur and lithium sulfide, volume expansion and dendrite growth on the lithium-metal anode; practical cells need sulfur loading above 5 milligrams per square centimetre and electrolyte-to-sulfur ratio below 3 microlitres per milligram, which "often lead to severe polysulfide migration and inadequate ion transport"; "many laboratory-scale studies use impractical testing conditions, such as low sulfur loading, excess electrolyte, and oversized lithium anodes"; industrial pouch cells of 350 to 500 watt-hours per kilogram are reported (companies named: Lyten, Sion Power, Theion, Zeta Energy); publications rose from about 1000 (2015) to over 7000 (2025). The authors frame the remaining problems as materials engineering and manufacturing; the review is optimistic in tone | new leaves: 1
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13725577/fullTextXML (Zhou, Chen, Tempel, Yang and co-authors, "A Descriptor for Non-Arrhenius Ion Transport Enables Design of Sulfide Superionic Conductors", Angewandte Chemie 2026, open access) | read in full: no (read the introduction opening and the whole conclusion; skipped the screening and methods) | the authors say more than 40 percent of the sulfide solid electrolytes in their curated database "exhibit notable deviations from linear Arrhenius behavior outside the near-ambient regime", that this is "insufficiently resolved in the current literature", and that single activation-energy labels discard information; the paper proposes a descriptor (Meyer-Neldel deviation) linked to ion-size mismatch, electronegativity difference and configurational entropy and screens 171 compounds. Data-driven (fitted) | new leaves: 1
- S5 | https://arxiv.org/pdf/2608.09791 (Li, Ding, Hannah, Zhang, Hu and Xu, SES AI, "Predictive Simulation of Interphases on Li Metal Surface", August 2026; a company preprint, not peer reviewed as far as I can tell) | read in full: no (read the abstract, the whole introduction and the conclusion; skipped methods and results) | the authors say interphases are "the least understood components in advanced batteries"; "there has never been a reliable way to predict what an interphase could arise from a new electrolyte system"; interphase engineering "has always been following a trial-and-error Edisonian approach"; they simulated four electrolytes with a universal polarisable force field plus a universal machine-learned force field and reproduced the observed trend that fluorinated solvents give a lithium-fluoride-rich layer and carbonates a more organic one; they state it "opens a route", not that it works for new recipes. A design/computation framing; model fitted | new leaves: 1
- S6 | search summary only: a web search on whether interphase formation can be predicted from first principles, whose summaries mention arXiv 2402.04095 (a high-throughput first-principles study of lithium against a sulfide electrolyte), arXiv 2006.12764 (cryo-electron microscopy of lithium against a solid electrolyte, saying thermodynamics predicts an interphase but the observed thin one needs kinetic factors) and a first-principles kinetic Monte Carlo study | read in full: no (search summary) | the summaries say thermodynamic prediction misses the observed structure when kinetics matter | new leaves: 0

## Value leaves
### V: A water-soluble organic molecule for flow batteries with no accessible decomposition route at its working voltage, so that it lasts decades
- topic: CHEM.materials.battery-and-energy-materials
- wants: makers and operators of long-duration energy storage (flow batteries)
- state: stalled
- worth: speculative: S1 says flow batteries need electrolytes that "operate durably for decades" and that the leading organic molecules are not stable enough; a stable molecule would remove the dependence on vanadium
- model: designed
- obstacles: S1: six decomposition pathways pull in opposite directions as the redox potential changes ("inherent trade-offs"), no functional group is universally helpful, and "very few molecules" meet potential and thermodynamic protection together; only thermodynamics was computed, so kinetic accessibility of each route (which decides whether it matters) is missing. Whether a molecule exists that avoids every pathway at a chosen potential is a design and mathematics question over an enumerable set; laboratory work is needed to check
- practice: substituting reactive positions (decay as low as 0.45 percent per day in one symmetric cell, S1), alkaline anthraquinones with capacity fade below 0.01 percent per cycle over 1000 cycles (S1); synthesis and cycling of one molecule at a time
- math: enumeration of the degradation reaction network of a molecular family with a certificate that no molecule in the family meets potential and stability constraints simultaneously, or a construction that does; kinetic barrier bounds for each route; none seen
- mark: in source
- source: S1

### V: Predicting, from an electrolyte recipe alone, the protective layer that will form on lithium metal and whether it protects
- topic: CHEM.materials.battery-and-energy-materials
- wants: battery electrolyte developers; startups; solid-state and liquid lithium-metal programmes
- state: works at toy scale
- worth: speculative: S5 says electrolyte development "is essentially the design of interphases" and calls interphase prediction the missing foundation for AI-driven electrolyte discovery
- model: fitted
- obstacles: S5: nothing reliable predicts the interphase of a new recipe; the simulation reproduces a known trend for four electrolytes but not lifetimes or new chemistries; real layers form over many cycles while simulations cover short times (a physics and cost issue, partly a design question about coarse-grained models); S6 (summary only) says thermodynamics alone misses structures set by kinetics. Held leaf V-577 is about the cell that results; this leaf is the missing prediction step
- practice: trial-and-error electrolyte screening; cryo-electron microscopy and photoelectron spectroscopy after the fact
- math: an error-controlled coarse-grained reaction network from molecular simulation to interphase composition over cycling time; none seen
- mark: in source
- source: S5, S6

### V: A host structure through which two-charge ions (magnesium, calcium, zinc) move as fast as lithium does in a layered cathode, found by a design rule
- topic: CHEM.materials.battery-and-energy-materials
- wants: groups developing post-lithium batteries from abundant elements
- state: stalled
- worth: speculative: magnesium metal offers 3833 milliamp-hours per cubic centimetre and little dendrite growth (S2); no market figure is claimed here
- model: designed
- obstacles: S2 attributes it to physics: the ion's polarising power (3.85 against 1.73 electrons per square angstrom for lithium) binds it to host anions; workarounds each lose energy density (nanoparticles), economy (heating) or capacity (organics). The route out is a design question (a host lattice that screens the charge, an anion-redox or soft framework) and the authors say present understanding of even the main workaround, defects, is "superficial". Overlaps nothing held
- practice: trial-and-error with Chevrel phases, spinels, layered oxides, vanadium oxides, quinone polymers; high-throughput calculations proposed (S2)
- math: a design rule for which host topologies lower the migration barrier of a divalent ion, with a lower bound on the barrier for whole structure families; none seen
- mark: in source
- source: S2

### V: A lithium-sulfur cell that cycles long at practical sulfur loading and lean electrolyte, by a conversion path that bypasses soluble polysulfides
- topic: CHEM.materials.battery-and-energy-materials
- wants: aviation and electric-vehicle battery makers; the four companies named in S3
- state: works at toy scale
- worth: speculative: S3 states a theoretical 2600 watt-hours per kilogram against about 400 for lithium-ion; pouch cells of 350 to 500 are reported
- model: fitted
- obstacles: S3: polysulfide shuttle is "the primary challenge"; at the loadings and electrolyte amounts needed it "often" becomes severe; lithium-metal anode stability under lean electrolyte is also unresolved; the authors say laboratory papers use impractical test conditions, so reported progress may be overstated. The chemistry of the conversion path is a design question in principle (confining sulfur as short chains or choosing a solid-state route), but the literature S3 describes is empirical host-material screening, so the design rule is not stated
- practice: sulfur hosts of porous carbon and catalytic heterostructures; fluorinated and high-concentration electrolytes; industrial pouch prototypes
- math: none seen
- mark: in source
- source: S3

### V: A fast ion-conducting solid designed from a rule that predicts conductivity across temperature, not just at room temperature
- topic: CHEM.materials.battery-and-energy-materials
- wants: solid-state battery developers
- state: works at cost
- worth: speculative: weak leaf; S4 says conductivity near 12 milliSiemens per centimetre exists in one family, but that more than 40 percent of sulfides behave non-Arrhenius outside room temperature, so a single number misleads design
- model: fitted
- obstacles: S4: a descriptor has been proposed but is fitted to a database in one chemical family; fast-ion conduction in new families was historically found by chance (my memory, not in the pages read). Mostly data and fitted models; a design question if one wants a rule with proof
- practice: impedance spectroscopy over temperature, screening of compositions
- math: a theorem relating lattice and mobile-ion geometry to the curvature of the Arrhenius plot; none seen
- mark: in source
- source: S4

### V: An electrode built from a computed microstructure that charges in about ten minutes at high loading without lithium plating
- topic: CHEM.materials.battery-and-energy-materials
- wants: electric-vehicle battery makers; designers of fast-charge cells
- state: works at toy scale
- worth: speculative: not read in a source; weak leaf for this pass
- model: designed
- obstacles: not read in any source here. From memory: ion transport through the pore network of a thick electrode limits fast charging; topology-optimised or graded electrodes have been proposed and some made by printing; manufacturing at roll-to-roll scale is the practical obstacle, so most of this is cost and manufacturing, with a design part (what structure maximises transport at given porosity)
- practice: calendering, graded porosity, laser-patterned channels
- math: optimal pore-network topology for ion transport under mechanical and percolation constraints (topology optimisation with a global bound); none seen
- mark: own
- source: prior

### V: A hydrogen storage material that meets the vehicle targets at moderate temperature and pressure
- topic: CHEM.materials.battery-and-energy-materials
- wants: fuel-cell vehicle and hydrogen-distribution developers
- state: abandoned
- worth: speculative: hydrogen storage on board vehicles is a stated need; no figure given
- model: designed
- obstacles: not read in a source here. From memory, researchers blame thermodynamics and kinetics: the binding energy that gives room-temperature release (about 0.2 to 0.6 electron-volt per hydrogen molecule) is hard to combine with high gravimetric and volumetric capacity, and hydrides that hold enough hydrogen need high temperatures. I saw only titles in an arXiv listing: at least six first-principles papers from 2022 to 2026 propose decorated two-dimensional sheets, fullerenes and nanotubes as ideal binders; none that I saw reports a measured storage test. If the limit is physics this is not a design target; if a bound shows that no framework can meet the targets, that would itself be a result
- practice: compressed gas tanks and liquid hydrogen; metal hydrides for stationary uses
- math: a proved trade-off bound between binding energy window, capacity and kinetics for classes of host material; none seen
- mark: own
- source: prior

### V: A cell design whose lifetime and failure mode are predicted from its design and first-cycle data, with an error bound
- topic: CHEM.materials.battery-and-energy-materials
- wants: battery makers and customers; recyclers and warranty providers
- state: works at cost
- worth: speculative: S3 says reported laboratory results are not comparable because of differing cell configurations, so a standard predicted-lifetime measure would also fix the reporting problem
- model: fitted
- obstacles: not a missing idea here; S3 says the problem is standardisation and realistic pouch-cell testing (coordination and experiments); lifetime is also governed by interphase growth (S5), which is not predictable. Weak leaf
- practice: cycling for months; empirical ageing models fitted per chemistry
- math: none seen
- mark: in source
- source: S3, S5

## Impressions
The best leaf in this unit by the owner's taste is the flow-battery molecule. It is a designed molecule with an enumerable set of decomposition reactions (the source itself listed six pathways and 35 reaction templates), the source's finding is that the pathways pull against one another, and no one has said whether a molecule exists that avoids all of them at a given voltage. That is a clean question of existence over a combinatorial family, not a guarantee added to something that works, and the missing piece (kinetic accessibility of each route) is a design item, not a laboratory one. The interphase prediction leaf is the next most interesting but it comes from a single unreviewed company preprint and its evidence is four simulated electrolytes. The magnesium-cathode leaf is real and long stalled, but its authors blame physics of the ion; the design rule would have to find a loophole. I found no source that states an idea gap for lithium-sulfur: its review treats it as engineering, and this review also admits the laboratory numbers use unrealistic conditions. The hydrogen leaf and the electrode leaf rest on memory, not on a page I read.

## Not covered
Sodium-ion and zinc batteries, silicon anodes, disordered rock-salt and high-nickel cathodes (percolation-based design), supercapacitors, fuel cells and electrolysers (partly under catalysts), thermal storage, photovoltaics (under electronic materials), battery recycling, fast-charging control protocols (skipped as a control-system target the owner does not favour), and cell-level safety. The held solid-state leaves V-577 and V-026 were not reopened. I did not read the results sections of any page.
