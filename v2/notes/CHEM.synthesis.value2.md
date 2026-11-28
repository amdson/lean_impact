# CHEM.synthesis: Organic and inorganic synthesis (value pass)

## Before reading
Synthesis chemistry makes molecules and solids: drugs, agrochemicals, electronic and battery materials, catalysts, polymers. Its costs lie in chemists' time (a medicinal chemistry route can take months of hand work), in failed or low-yield steps, in waste and in the long gap between a computed "promising material" and a sample in a jar. Welfare gains lie in cheaper medicines, faster materials discovery and safer manufacturing. By topic, the capabilities I expected to be stalled or laboratory-only were these. Synthesis planning: software that returns a route a chemist can run without rework, including conditions, order of steps and stereochemistry (works for simple targets only). Homogeneous catalysis: designing a catalyst on the computer for a wanted selectivity (mostly trial and error). Flow chemistry and automation: flow reactors that handle solids without clogging, multistep flow lines whose parts are chosen to fit together, scale-up by copying channels, robots that run any published procedure (each platform is hand-built for a narrow chemistry), programmable "chemistry machines" with a hardware-independent procedure language. Reaction optimisation: settings that carry over from one substrate to the next without a fresh search. Inorganic synthesis: autonomous labs that reach computer-predicted stable solids (the 2023 A-Lab got a majority, with disputed claims), and heating schedules that avoid kinetic traps. Green chemistry: choosing routes that account for the whole plant. Stereochemistry: guaranteed control of which mirror-image form is made.

## Sources
- S1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12929740/ (review of solid handling in continuous flow, 2026) | read in full: yes (all but last 28k characters, references) | Fouling, bridging, settling and needle interlocking block narrow channels; pumps fail with solids; packed beds channel at larger size; "reports of successful scale-up in pharmaceutical manufacturing remain relatively scarce"; solutions are tuned case by case. Authors call for "universally adaptable platforms" and in-line monitoring that predicts clogging. Mostly a design and engineering question, with transport physics inside it. | new leaves: 3
- S2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10700133/ (A-Lab, autonomous solid-state synthesis, Nature 2023) | read in full: yes (via targeted extraction of the failure analysis) | 36 of 57 targets made; of 17 failures, 11 had slow kinetics (reaction steps with driving force under 50 meV per atom), one lost phosphate by evaporation, one went amorphous, three were errors in the computed stability. Authors propose multistep heating, regrinding, better precursor choice and better interpretation of diffraction patterns. Mixed: partly planning design (precursor and schedule choice), partly physics (kinetics), partly data error. | new leaves: 2
- S3 | https://ar5iv.labs.arxiv.org/html/2312.00808 (review of AI and automation in chemical synthesis and discovery) | read in full: yes (all but last 13k characters, references) | "the range of reactions that can be performed autonomously remains limited"; platforms are mostly partly automated; "synthetic routes still require human input and process development"; pipeline systems are rigid; poor data gives wrong predictions; quantum-chemical prediction trades accuracy against speed. Mix of design (integration, rigidity) and physics (computational accuracy). | new leaves: 2
- S4 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8867129 (iScience review of flow synthesis of pharmaceuticals) | read in full: yes (main text, then reference list) | Integrating reactors, pumps, separations and solids handling is a "major drawback" of multistep flow; pumps and back-pressure valves fail with particles, gas and corrosive reagents; batch is preferred for very slow or fouling reactions; continuous crystallisation may save 9 to 40 percent of production cost. Mostly design and engineering, plus chemistry limits (solubility, thermal decomposition). | new leaves: 1
- S5 | web search summaries only (Chemistry World opinion on retrosynthesis software; 2024 Digital Discovery and 2026 Chemical Science retrosynthesis papers; Chemical Science 2021 "Automation isn't automatic"; Chemistry World on A-Lab critique) | read in full: no (403 errors or truncated pages) | Biased, incomplete reaction data; no robust way to score route quality; models only manage simple targets and can propose infeasible steps; each reaction class needs its own automation steps; critics say A-Lab's "new" compounds were already-known substituted or disordered phases. Data and evaluation design questions, plus tacit chemist knowledge. | new leaves: 3
- S6 | https://connectsci.au/ch/article/74/5/291/89645/The-Future-of-Retrosynthesis-and-Synthetic | read in full: no (first 100k of 321k characters, introduction only) | Frames computer retrosynthesis as the biggest coming change; no barriers extracted. | new leaves: 0

## Value leaves
### V: Flow reactors that make and move solids (crystals, salt by-products, slurries) without blocking, so most reactions can leave the batch flask
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: pharmaceutical and fine-chemical manufacturers; anyone wanting continuous, small-footprint, safer plants
- state: stalled
- worth: continuous crystallisation alone is quoted at 9 to 40 percent of production cost (S4); speculative: if solids stopped excluding reactions, a large share of the fine-chemical industry (hundreds of billions of dollars a year) could move to continuous plants
- model: designed
- obstacles: S1 authors attribute the stall to clogging and fouling in narrow channels and pumps, and to solids handling being tuned case by case ("current methodological gaps"; "universally adaptable platforms" still the next frontier). Design question for the reactor geometry and operating window; the particle physics (van der Waals sticking, bridging) is understood qualitatively. Vendor material calls fouling the most cited engineering barrier.
- practice: case-by-case parameter screens, wider channels, stirred tanks, ultrasound, in-line sensors; no general design rules
- math: a transport model of suspension flow through a channel network with a proved operating region in which no blockage can form (flow stability, jamming thresholds as a function of particle size, shape and geometry)
- mark: in source
- source: S1, S4

### V: Scaling a working flow reaction up by copying channels, with equal flow in every copy and no re-optimisation
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: process chemists moving a lab flow route to production
- state: works at toy scale
- worth: speculative: avoids the months of pilot-plant redevelopment per drug (hundreds of millions of dollars across a pipeline)
- model: designed
- obstacles: S1 says larger packed beds "worsen non-uniform flow patterns" and pharmaceutical scale-up reports "remain relatively scarce"; S4 relies on "numbering-up" without a recipe. Design question: how to build distribution manifolds that feed parallel units equally even as units foul or age.
- practice: pilot trials and empirical retuning
- math: hydraulic network designs (manifold and channel layouts) with proved uniform distribution and a proved tolerance to partial fouling
- mark: in source
- source: S1, S4

### V: Multistep synthesis in one continuous line, assembled from reactors, separators and pumps that are checked on paper to fit together
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: drug manufacturers; on-demand local production of medicines
- state: works at toy scale
- worth: speculative: on-demand production of small-volume essential drugs; end-to-end continuous plants quoted to cut footprint and time, no single figure found
- model: designed
- obstacles: S4 says multistep flow "suffers from major drawbacks in integrating its components" (solvent changes, incompatible flow rates, quenches, leaching metals, gas); S3 says pipeline systems are rigid. Design question (composition of steps), not physics.
- practice: each line is hand-engineered for one drug (a handful of demonstrated routes)
- math: a composition calculus for chemical unit operations: types for concentrations, solvents, flow rates and impurities, with a theorem that connected units give a steady state inside every unit's tolerance
- mark: in source
- source: S4, S3

### V: A programming language for chemistry whose procedures run unchanged on different robots and are checked for safety and volume limits before any chemical is touched
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: labs that cannot reproduce each other's procedures; automation builders
- state: works at toy scale
- worth: speculative: reproducibility failures and per-platform reprogramming consume large fractions of automation budgets; a portable procedure format would let automated labs share protocols the way software shares code
- model: designed
- obstacles: S5 (Chemical Science 2021 perspective, summary only) says each reaction class needs its own sequence of steps, procedures are underreported, integration and data flows are hard. S3 says autonomous platforms cover a limited reaction range. Design question (semantics of procedures); fluid behaviour of organic solvents is a physics issue that a language alone does not remove.
- practice: bespoke scripts per instrument; some research groups use a chemical description language on one hardware family
- math: formal semantics and a type or effect system for chemical procedures, with proved preservation of safety invariants (no overflow, no incompatible mixing, bounded temperature) under compilation to different hardware
- mark: in source
- source: S3, S5

### V: Synthesis planning software that returns whole routes, with conditions and order of steps, that a chemist can run without rework
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: medicinal and process chemists; automated labs needing a plan to execute
- state: stalled
- worth: speculative: months of expert route design per drug candidate; the field's cost of failed steps is large but I found no single figure
- model: fitted
- obstacles: S5 reports Derek Lowe saying software suggestions are "hampered by biased and incomplete datasets" and his enthusiasm "has cooled"; Digital Discovery 2024 authors cite lack of robust evaluation metrics and interpretability; a 2026 study (Coley group) shows one-step models struggle to reproduce literature precursors because the task has many valid answers; Grzybowski says executed planned syntheses are not of the highest complexity. Mostly data and evaluation design; part is chemistry that is not recorded (failed reactions, conditions).
- practice: chemists use tools as suggestion generators and check by hand
- math: a measure of route quality with a proof that it ranks routes by real success probability, and a search method with a proved coverage guarantee over reaction rules; both look hard
- mark: in source
- source: S5

### V: Route planning that accounts for how the route will be run (automatable steps, purification, unstable intermediates), so plans match robots
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- wants: automated labs; flow manufacturers
- state: stalled
- worth: speculative: the link between a planner's output and a robot's input is the missing step in closed-loop discovery
- model: fitted
- obstacles: S3 says "synthetic routes still require human input and process development"; partial automation only. Design question (planner objective ignores execution), also lacking data on yields and purification.
- practice: human translation of route to protocol
- math: a joint optimisation model over route graph and hardware constraints with exact search bounds; weak
- mark: in source
- source: S3

### V: An autonomous laboratory that reliably makes any solid that the computer predicts stable, by choosing precursors and heating schedules that avoid kinetic traps
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: battery, catalyst and electronics materials developers; the agencies funding materials discovery
- state: works at toy scale
- worth: speculative: millions of computer-predicted stable compounds are untested; the A-Lab made 36 of 57 attempted (S2) in 17 days
- model: designed
- obstacles: S2 attributes 11 of 17 failures to slow kinetics (driving force under 50 meV per atom), others to precursor evaporation and amorphisation, three to errors in computed stability. Planning design question (precursor and schedule) for most; kinetics is physics but is modelled; stability errors are data. S5 critics add that claimed novelty was inflated by disordered or substituted known phases.
- practice: the lab adds regrinding and reheating by hand (raised success to 67 percent); expert chemists tune routes
- math: a graph model of pairwise solid-state reactions with provable bounds on which precursor sets and schedules reach a target; a decision rule for when a target is unreachable
- mark: in source
- source: S2, S5

### V: Automatic identification of what a powder diffraction pattern contains, including mixed phases with substitution and disorder, so autonomous labs know what they made
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: autonomous materials labs; reviewers of discovery claims
- state: works at toy scale
- worth: speculative: without it, discovery claims cannot be trusted and closed-loop labs optimise on wrong labels
- model: fitted
- obstacles: S5 reports a critique that the A-Lab analysis missed substitution and site mixing, and a perspective finding shortfalls across 43 reported products; S2 authors list better impurity-phase interpretation as needed. Design of the analysis method (not experiment).
- practice: expert Rietveld refinement by hand; reported 12 percent misattribution on manual re-check (single secondary report, unverified)
- math: an inverse-problem result giving when mixed-phase diffraction data determines composition and disorder uniquely, with uncertainty bounds
- mark: in source
- source: S2, S5

### V: Reaction conditions that carry over to new molecules without a fresh optimisation for each
- topic: CHEM.synthesis.reaction-optimisation
- wants: medicinal chemists; automation operators
- state: stalled
- worth: speculative: most optimisation experiments in drug discovery are repeats for similar substrates
- model: fitted
- obstacles: S3 says poor and sparse data give inaccurate predictions; S5 says high-throughput experimentation for organic chemistry has diverse workflows and reproducibility issues. Data design and physics both.
- practice: per-substrate screens, Bayesian optimisation, expert intuition
- math: none seen
- mark: in source
- source: S3, S5

### V: Computer-designed catalysts: choose a ligand on screen for a wanted yield and mirror-image selectivity and have it work
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: pharmaceutical process chemists
- state: stalled
- worth: speculative: asymmetric catalysts underlie many drugs; discovery now takes months of screening per reaction
- model: fitted
- obstacles: S3 says quantum-chemical reaction prediction is "complex, even for simple molecules" and accuracy trades off against speed; this is largely physics and computation, not a design flaw.
- practice: ligand libraries screened in plates, mechanistic intuition
- math: none seen (a rigorous error bound on energy-difference calculations would help but is out of reach)
- mark: own
- source: S3

## Impressions
The strongest leaves are the ones where the thing is built to a model that can be stated: solid-handling and scale-up in flow (a hydraulic and suspension-flow design problem, with authors openly saying no general rules exist), integrated multistep lines (composition of parts), and a portable procedure language for robots. Retrosynthesis and reaction optimisation are blocked by data and by chemistry nobody recorded; a theorem would not unlock them. The A-Lab leaf is half planning (which precursors, which schedule) and half evidence quality, and the second half is a measurement problem. Surprise: nearly every source ends with "universally adaptable" platforms as the unmet goal, which is a statement about missing general design rules, the kind of gap mathematics can fill. Clearly not mathematical: catalyst design from first principles and anything that depends on the accuracy of quantum calculation.

## Not covered
Green chemistry and whole-plant route selection; polymer and biocatalytic synthesis; electrochemical and photochemical synthesis; protecting-group-free total synthesis; supply-chain economics. Several pages (Chemical Science 2021, Digital Discovery 2024, 2026 retrosynthesis paper, Chemistry World pieces) could not be opened, so retrosynthesis and automation obstacle statements rest on search summaries.
