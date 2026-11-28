# CHEM.soft.polymer-recycling-and-degradation: Polymer recycling and degradation (result pass)

## Before reading
This topic yields four kinds of result. (1) Equilibrium and kinetic laws for taking chains apart: the ceiling-temperature window, equilibrium step-growth with a condensate (glycolysis and hydrolysis of polyesters), the ring-chain equilibrium that turns dilute polymer into cyclic oligomers, end-initiated versus random unzipping. (2) Erosion and degradation models for solid plastic: surface versus bulk erosion, autocatalytic hydrolysis, enzymes working on a semi-crystalline particle where crystals block the reaction. (3) Mathematics of shrinking size distributions: depolymerisation and fragmentation equations and the inverse problems of reading rates and initial sizes from measured moments. (4) Design windows and open estimators: which monomers can be recycled to monomer, how to compute the polymerisation free energy before synthesis, how few weak links a polyolefin needs. Existing leaves already hold ceiling temperature, random scission and constant-rate erosion; I avoid those. Unaided, I listed: Carothers with a condensate, Jacobson-Stockmayer ring-chain theory, Simha-Wall unzipping, the surface-versus-bulk erosion criterion, autocatalytic polyester hydrolysis, enzyme kinetics on a surface, a cycle-count arithmetic for loss per recycling loop. Searching then added the depolymerisation and fragmentation inverse problems, the semi-crystalline enzymatic model and the design targets for recycling catalysts.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8518041/fullTextXML | read in full: no (introduction, sections 2.1 and 2.2 on principles and depolymerisation energetics, and section 6 conclusions and outlook; the catalyst sections for PLA and PET skipped) | Payne and Jones 2021 review of chemical recycling of PLA and PET | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10941197/fullTextXML | read in full: no (the thermodynamics passage before section 7, section 7 on lactones, polyhydroxyalkanoates and other designed polymers, and section 8 outlook; the sections on individual commercial polymers skipped) | Clark and Shaver 2024 Chemical Reviews on depolymerisation within a circular plastics system | new leaves: 3
- S3 | https://arxiv.org/html/2407.04312 | read in full: yes for the text (formulas lost in extraction, so theorem statements are taken from the prose and the cited theorem labels) | Doumic 2024 review of moment methods for inverse problems of depolymerisation and fragmentation equations | new leaves: 5
- S4 | https://arxiv.org/html/2602.10087 | read in full: no (abstract, introduction, section VI summary and the start of the results discussion; the numerical algorithm and parameter-fitting sections skimmed) | Schindler, Garate, Leibler 2026 theory of enzymatic degradation of semi-crystalline polymer particles | new leaves: 3

## Result leaves
### R: Depolymerisation observability: if a population of polymers shortens one unit at a time (constant-rate Becker-Doring depolymerisation), the initial size distribution can be recovered from the time course of the total polymer mass or the mean weight; in the first-order (pure transport) approximation the inversion is well-posed on the part of the distribution reached by the transport and mildly ill-posed of finite degree when the observed moment is inverted, giving an error of optimal order for noisy data
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Doumic and Moireau (reviewed in S3, observability inequality (11), for compactly supported initial data); a Kalman-type sequential estimator was tested on protein-fibril experiments. Requires a lower bound on the support condition in the first-order case.
- type: observability and stability estimate
- used: estimation of fibril size distributions; not used for plastics
- mark: in source
- source: S3

### R: Second-order (advection-diffusion) approximation of depolymerisation is observable but severely ill-posed: unique recovery of the initial size distribution from the final-time solution holds through a log-convexity inequality combined with a Carleman estimate, with only a logarithmic rate, and a Tikhonov regularisation has proved error estimates
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Theorem 2 of S3 (Theorem 4.5 of Doumic-Moireau). Open: refine the Carleman estimate to say exactly how the information content from the diffusion correction vanishes for small times and stops improving for large times (S3 calls this a very interesting open problem).
- type: observability with logarithmic stability
- used: not used outside the field
- mark: in source
- source: S3

### R: Open: quantify how the observability of the initial distribution in depolymerisation depends on the observation time, in the second-order model, in sharp constants
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: open
- detail: S3 notes that the estimator works at times much shorter than the first-order theory allows, suggesting information from the diffusive correction; the sharp dependence is unproved.
- type: open sharp estimate
- used: not used outside the field
- mark: in source
- source: S3

### R: Fragmentation inverse problem, uniqueness: for the self-similar asymptotic profile of a fragmentation equation with homogeneous rate, the Mellin transform gives an explicit formula for the breakage kernel and rate exponent, and there is at most one triple of (rate exponent, kernel, normalisation) producing a given profile for a wide class of kernels; in practice it is severely ill-posed and failed numerically because it needs the tail of the distribution and an inverse Mellin transform
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Theorems 1 and 2 of Doumic, Escobedo, Tournus (reviewed in S3). Missing: a stable version using only finite size samples.
- type: identifiability theorem
- used: breakage of protein polymers; the same equation governs random chain breakage in plastics
- mark: in source
- source: S3

### R: Fragmentation kernel from short-time data: starting from a single-size (Dirac) population, the breakage kernel at small times is given by an explicit formula in the observed size distribution, with an error estimate in the bounded Lipschitz norm (Theorems 4.4 and 4.6 of Doumic, Escobedo, Tournus); the constant is not explicit and stability to observation noise is not treated
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: Missing: explicit constants and stability to noise; a numerical study of the formula.
- type: estimator with error estimate
- used: not used outside the field
- mark: in source
- source: S3

### R: Semi-crystalline plastic particle under enzymatic depolymerisation: the amorphous matrix erodes from the surface while recalcitrant spherulites grow inside and at the surface; modelling both as spheres with changing radii makes this a geometric problem solved on a double Voronoi tessellation, and it predicts final monomer yield and degradation kinetics of PET bottle and textile flakes from fitted parameters; the initial crystallinity alone does not determine yield, because the same volume split into many small or few large spherulites gives a different time at which they form a compact barrier
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: Schindler, Garate and Leibler 2026 (S4). Textile PET fits well, bottle PET acceptably; the model clarifies how nucleating agents, additives and rapid crystal growth defeat pretreatment by quenching. Missing: analytic predictions and a proof of the geometric algorithm's guarantees.
- type: geometric competition model
- used: design of enzymatic recycling pretreatment
- mark: in source
- source: S4

### R: Open: an analytic replacement for the Avrami law (exponential law for the transformed volume fraction when nuclei overlap) valid when growth is confined to a degrading, shrinking particle
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: open
- detail: S4 states that the finite size of the degrading particle breaks the assumptions of the derivation of the simple Avrami function and chooses to solve the model equations numerically instead. Missing: a closed form (or bound) in terms of nucleation density, growth rate, erosion rate and particle size.
- type: kinetic law for a confined phase change
- used: not used outside the field
- mark: in source
- source: S4

### R: Kinetic trapping above the ceiling temperature: a chain with no reactive end (end-capped, even by a proton) is stable far above its ceiling temperature because unzipping starts at an active chain end, so thermodynamic and kinetic windows must be designed together; a monomer such as 1,3-dioxolane with ceiling temperature near 13 degrees C can nevertheless give stable high-molecular-weight polymer that unzips to monomer on demand with an acid
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: S1 states the end-capping stabilisation; S2 reports poly(1,3-dioxolane) at molar mass of 220 kg per mole (later above 2000) with tensile strength 40 MPa and monomer recovery above 90 percent with acid at 140 to 150 degrees C, selective in mixed waste. Missing: a theorem relating trigger density, chain length and conversion (see the Simha-Wall leaf).
- type: thermodynamic-kinetic design window
- used: designed recyclable polymers in laboratory
- mark: in source
- source: S1, S2

### R: Open: an additive estimator of the polymerisation free energy (hence ceiling temperature) from monomer and repeat-unit structure, with error bars good enough to rank candidate recyclable polymers; currently ring strain from quantum chemistry plus empirical substituent effects such as the gem-dimethyl effect
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: open
- detail: S2 gives examples (gem-dimethyl substitution making polyhydroxyalkanoates depolymerisable; gamma-butyrolactone and valerolactone families with ceiling temperatures that depend on ring size and substituents) but no calculation procedure; S1 says the position of equilibrium depends on the monomer structure and conditions only, catalysts cannot change it.
- type: predictor needed
- used: not used outside the field
- mark: in source
- source: S1, S2

### R: Equilibrium step-growth with a condensate (polyester or polyamide in contact with water or glycol): with equilibrium constant K and condensate concentration c_w, the number-average degree of polymerisation at equilibrium is about the square root of K over c_w for high K, so hydrolysis or glycolysis to short oligomers needs the condensate in excess, and chain length can be set exactly by the concentration of a chain stopper; Carothers's equation with stoichiometric ratio r gives the degree of polymerisation (1 plus r) over (1 plus r minus 2 r p) at conversion p
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Flory 1940s and Carothers 1936, standard theory. The inverse use (the amount of glycol that returns PET to a target oligomer length) is the design rule for glycolysis; not found in S1 to S4.
- type: equilibrium law
- used: PET glycolysis and methanolysis, polyamide recycling
- mark: own
- source: prior

### R: Ring-chain equilibrium (Jacobson-Stockmayer theory): for flexible chains the equilibrium constant of an n-membered ring scales as n to the power minus 5 over 2, so there is a critical monomer concentration below which cyclic oligomers dominate and above which linear polymer forms; depolymerisation of polycarbonate, polybutylene terephthalate and nylon through back-biting to cyclic oligomers is therefore favoured at dilution
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Jacobson and Stockmayer 1950 for Gaussian chains; corrections for stiffness and small rings are fitted. Missing: a bound for rings of the sizes relevant to designed recyclable systems.
- type: scaling law with critical concentration
- used: cyclic oligomer routes to recycled engineering plastics
- mark: own
- source: prior

### R: Unzipping statistics (Simha-Wall): a chain of N units with random initiation at rate k_i per bond and unzipping at rate k_u after initiation loses mass according to moment equations that close exactly, so the monomer yield against time and the molar-mass drop depend only on the kinetic chain length k_u over k_i and N; the minimum trigger density that reaches a target conversion before the chain's mass is exhausted follows from them
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: Simha and Wall 1952 and the Ziff-McGrady solutions of depolymerisation with random scission; I state the design reading (trigger density versus yield) from memory, not from S1 to S4. Missing: a version with unzipping that stops at defects (comonomer units that block the zip), which is what controls yield in real copolymers.
- type: moment-closed kinetics
- used: pyrolysis and thermal degradation modelling
- mark: own
- source: prior

### R: Open: a minimal trigger density for a polyolefin-like backbone, with weak links (esters, acetals) placed along the chain, such that the plastic keeps required crystallinity and strength but is cut to oligomers of a chosen length, as a function of chain statistics and melting point
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: open
- detail: S2 and the earlier value pass (S4 there) report polyolefin-like multiblock polymers cut back by ester links with melting points up to 128 degrees C; no theorem links link density, crystallinity and cut length. Missing: a joint model of random link placement (cut-length distribution) and crystal exclusion of links.
- type: design bound
- used: laboratory
- mark: own
- source: S2

### R: Surface versus bulk erosion criterion: a degradable plate of thickness L erodes from the surface inward if L exceeds a critical thickness of order the square root of the diffusion coefficient of the cleaved fragments divided by the hydrolysis rate constant (so degradation outruns escape of fragments), and by bulk erosion (throughout the volume, with sudden loss of integrity) if L is smaller
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: Burkersroda, Schedl and Goepferich 2002, derived from a reaction-diffusion balance; the constant is not exact. Missing: a proved dimensionless classification for finite particles and for autocatalysis.
- type: dimensionless criterion
- used: drug-release and compostable-article design
- mark: own
- source: prior

### R: Autocatalytic hydrolysis of polyesters: the acid end groups released by hydrolysis catalyse further hydrolysis, so in a thick article the interior degrades faster than the surface (acid cannot escape) and a hollow shell remains; the reaction-diffusion model gives the interior-to-surface rate ratio from the thickness and the acid diffusivity
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: Siepmann and Goepferich's reaction-diffusion models of poly(lactic-co-glycolic acid); predictions are fitted to data. Missing: an a priori lifetime prediction from structure and environment.
- type: reaction-diffusion with autocatalysis
- used: drug-delivery polymers and compostable packaging
- mark: own
- source: prior

### R: Enzyme kinetics on a solid substrate does not follow Michaelis-Menten: the rate saturates as enzyme loading on the surface rises ("inverse" form with substrate excess over enzyme), and crystalline domains stop the enzyme moving along the surface; a kinetic law with the proved scaling of rate against enzyme loading, crystallinity and particle size for processive enzymes on a semi-crystalline surface is not established
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: open
- detail: S4 gives the geometry (enzymes adsorb on the particle surface and erode it; crystallites block) but takes the erosion rate as a fitted constant. Missing: derivation of the rate constant and its dependence on temperature relative to the glass transition.
- type: heterogeneous kinetics
- used: enzymatic PET recycling
- mark: in source
- source: S4

### R: Cycle arithmetic for closed-loop and mechanical recycling: if each loop recovers a fraction y of the polymer as usable monomer, the fraction of original material surviving n loops is y to the n, so keeping 90 percent after 10 loops needs y of at least 0.9895; and in mechanical recycling with s random scissions per chain per cycle the inverse number-average mass grows linearly in cycles (one over M_n equals one over M_0 plus n s over the chain's repeat mass times degree of polymerisation), which bounds the number of reprocessing cycles before a mass threshold for toughness is lost
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Elementary arithmetic and the random-scission formula (the latter already held as a leaf); S1 reports that mechanical recycling is limited by downcycling through thermomechanical degradation, and S2 reports that mechanical recycling remains optimal for many streams. The explicit bound on cycles to a property threshold is my statement.
- type: loss accounting
- used: life-cycle models, not by chemists as a design target
- mark: own
- source: S1

### R: Open: for a mixed stream of k polymer types depolymerised by selective catalysts in sequence, a bound relating the per-catalyst selectivity to the purity of every monomer stream, and the library of building blocks (block types) needed so any mixture of products can be separated; targets proposed in the literature are at least 90 percent efficiency and selectivity under 100 degrees C in one hour with under 10 percent loss per other plastic
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: open
- detail: S1 sets these targets and states that the effect of mixed waste on catalyst activity and on product separation is poorly understood; S2 lists catalyst sensitivity to contaminants and additives as a chemical challenge. Missing: the quantitative bound and a combinatorial design.
- type: separation design
- used: not used outside the field
- mark: in source
- source: S1, S2

### R: Polyolefin depolymerisation yields vary from about 22 to 25 percent monomer from high-density polyethylene to up to 94 percent from polypropylene under pyrolysis, while for ethylene-like polymers closed-loop recycling to monomer is held back by thermodynamics (exergonic polymerisation, ceiling temperature far above the decomposition temperature of the chain)
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: S1 quotes these yields and describes polyolefins as an exergonic threshold; the review notes my assumption that neither polyolefin gives high monomer recovery was wrong for polypropylene in some reports. Missing: a thermodynamic bound on the best achievable monomer yield for each polyolefin at a stated temperature.
- type: yield bound
- used: pyrolysis recycling
- mark: in source
- source: S1

## Link hints
- Depolymerisation observability with V-056: the proof that the initial size distribution can be estimated from measured mass loss supports verification of clean depolymerisation retaining properties
- Surface-versus-bulk erosion criterion with V-059: the criterion is the first design equation for degradation lifetimes to a specified curve
- Autocatalytic hydrolysis model with V-059: lifetime curve of thick compostable parts depends on acid escape
- Ceiling-temperature window with V-630: which computer-designed recyclable polymers can be made and depolymerise cleanly starts from an estimator of polymerisation free energy
- Free-energy estimator (open) with V-836: a polymerisation planner needs reaction thermodynamics from structure
- Mixed-stream selectivity bound with V-057: compatibilizer designs for mixed plastic waste versus separating by selective depolymerisation
- Fragmentation kernel identifiability with V-089: models of separation in polymer-containing systems with controlled error
- Minimal trigger density with V-047: bounds on sequence or composition drift in one-pot reactions are the same type of moment-closed kinetics
- Semi-crystalline enzymatic model with V-095: processing history (quench rate, nucleating additives) sets the recyclability of a part
- Equilibrium step-growth with condensate with V-842: autonomous polymer synthesis needs the same chain-length-from-stoichiometry law in reverse
- Jacobson-Stockmayer ring-chain with V-630: macrocycle routes broaden the set of polymers recyclable without monomer recovery

## Impressions
The most transferable pieces are the observability and identifiability theorems for shrinking size distributions (proved for protein fibrils, not applied to plastics) and the equilibrium laws that turn a target oligomer length into a condensate dose. The open leaves are mostly estimators (free energy from structure, trigger density from chain statistics) rather than proofs; they are the places where a missing idea sits inside the design. The enzymatic geometry model shows that crystallinity as a single number is not a predictor; a closed form would be a new object.

## Not covered
Thermoset and vitrimer recycling, polyurethane and polyamide enzymatic routes, life-cycle and techno-economic analysis, sorting technology, solvent-based dissolution (STRAP, dissolution-reprecipitation), microplastic fragmentation, photo-oxidation lifetimes, and the generative-chemistry screening of recyclable polymer candidates (held in the value note, not opened here).
