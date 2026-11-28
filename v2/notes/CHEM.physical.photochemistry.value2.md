# CHEM.physical.photochemistry: Photochemistry (value pass)

## Before reading
Photochemistry studies what molecules do after absorbing light: reacting, switching shape, giving off light, or passing energy on. What the field builds and runs: light-driven synthesis (photocatalysis), reactors and light sources, molecular switches and motors, shaped ultrafast laser pulses aimed at steering a reaction, and the computer models of excited states behind all of these. Already held for this unit (V-201): simulation of light-driven reactions in large molecules and solution through electronic-state crossings, with controlled error. This pass looks for designed things around it: (a) laser fields that steer a reaction to a chosen product (coherent control, a programme that began in the late 1980s); (b) photoreactors whose yield is the same at gram and tonne scale; (c) molecular switches and motors with set colour, speed and efficiency; (d) several light-triggered species that can be addressed separately by colour; (e) measurement protocols so that photochemical rates transfer between laboratories. Stalled or lab-only items I could think of before searching: coherent control (bond-selective chemistry with lasers; works in gas-phase demonstrations, hardly in solution); scale-up of photochemical synthesis (light is absorbed in the first millimetres); red or near-infrared driven molecular motors (most need ultraviolet light); light-driven motors without a thermal reset step; orthogonal colour control; upconversion (turning red light into blue) with oxygen present; molecular solar-thermal storage (not pursued here). Where the money or welfare lies: cheaper clean synthesis using light, medicines switched on only where light shines, and responsive materials. I am not ranking by market size.

## Sources
- S1 | https://arxiv.org/pdf/0912.5121 (Brif, Chakrabarti, Rabitz, "Control of quantum phenomena: past, present and future", New J. Phys. 2010, perspective) | read in full: no (read the introduction, the opening history of section 2, all of section 6 on the role of theory designs in the laboratory, section 8.1 and 8.2 on future directions, and section 9; skipped most of sections 3 to 5 and 7) | The authors say early attempts to break one bond with a tuned laser failed because the energy spreads through the molecule within picoseconds; theory-designed fields "are not directly applicable" to molecules of four or more atoms because models are too crude and the laser wavelength is far larger than the molecule, so the field acts on the whole molecule; calibrating the pulse shaper to reproduce a computed field is hard; adaptive feedback (a learning algorithm tuning the pulse against the measured yield) works from random starts and is used overwhelmingly, but gives no understanding. A qualitative breakthrough would need black-box input-output maps from field to outcome built from a modest number of simulations, which "we do not know how to effectively determine" for molecules. Blame: model accuracy and exponential growth of the quantum problem (physics and computation), plus a method gap. | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8796205/fullTextXML (Buglioni, Noel et al., "Technological Innovations in Photochemistry for Organic Synthesis: Flow Chemistry, High-Throughput Experimentation, Scale-up, and Photoelectrochemistry", Chem. Rev. 2022) | read in full: no (read the introduction, the opening of section 3 on reactor design and scale-up, the paragraph on sunlight and upconversion, and the Outlook; the several hundred pages of reactor and reaction examples were skipped) | The authors say photochemical transformations are "often perceived as very complex with regard to reaction kinetics", scale-up is "a daunting challenge" because photons are costly and light intensity falls through the medium (Beer-Lambert), numbering up flow reactors gives uneven flow, enlarging channels gives uneven irradiation, extra by-products and slower kinetics, and re-optimisation is needed after each change; upconversion loses yield to oxygen; sunlight is polychromatic, intermittent and diffuse; photoelectrocatalysis still uses unoptimised home-built setups. Their remedy is reactor design and data collection. Design and engineering. | new leaves: 3
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8591629/fullTextXML (Chem. Soc. Rev. 2021, "Molecular photoswitches in aqueous environments") | read in full: no (read the introduction opening and the whole Conclusion; the survey of switch families was skipped) | The authors say photoswitches are inherently oily; water changes the half-life of the switched form (push-pull azobenzenes), spoils reversibility (diarylethenes and donor-acceptor Stenhouse adducts), lowers quantum yield (some indigos), narrows band separation (diazocines) and hydrolyses some switches; solubilising groups alter where the molecule goes in cells; the balance of properties must be kept "fine". Design and experiment. | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8612399/fullTextXML (Pooler, Feringa et al., "Designing light-driven rotary molecular motors", Chem. Sci. 2021, perspective) | read in full: no (read the abstract, the introduction opening and the whole Conclusions and outlook; the motor-family sections were skipped) | The authors say most motors need ultraviolet light that harms cells and polymers; why quantum efficiency rises with certain geometry changes "remains a challenge" and one motor has reached 85 percent; speeding the photochemical step is "less well understood"; photon-only motors cannot easily keep one direction without thermal ratcheting; getting motors to work in unison for bulk motion is not solved; making gram amounts of one handedness is hard. Design and chemistry together. | new leaves: 3
- S5 | WebSearch summary only (coherent control in the condensed phase): hits included a 2007 femtosecond-control review (Nuernberger et al.), a 2021 review and a 2026 review | read in full: no (search summary) | The summary says control often fails to carry to condensed phases because of growing molecular complexity, decoherence, dense electronic states and pulse distortion; optimised pulses are too complex to interpret; one theory paper argues decoherence can simplify control. | new leaves: 0

## Value leaves
### V: Shaped light fields that steer a chosen bond-breaking or branching step in a molecule of ten or more atoms in solution, designed from a model without a closed-loop search on the real sample
- topic: CHEM.physical.photochemistry
- wants: synthetic chemists who want bond-selective chemistry; groups making photochemical products otherwise unreachable
- state: stalled
- worth: speculative: a laser as a bond-selective reagent was the original dream of the programme; no one has delivered it outside small molecules in gas
- model: designed
- obstacles: S1 attributes it to energy spreading through the molecule, models that are too crude for polyatomic molecules, laser light acting on the whole molecule, calibration of the shaping hardware, and the exponential cost of simulating the quantum problem (largely physics and computation). S5 adds condensed-phase decoherence and dense states. Adaptive feedback works but does not give understanding or transfer to another molecule (S1).
- practice: adaptive feedback, a learning algorithm tunes the pulse against the measured yield; works for many systems from random starts (S1)
- math: see next leaf; also a controllability and robustness result for incoherent environments that says when a given product is reachable
- mark: in source
- source: S1

### V: A cheap black-box map from the control field to the reaction outcome for a real molecule, learned from a polynomial number of quantum simulations
- topic: CHEM.physical.photochemistry
- wants: designers of laser control; also of any design problem with many inputs and an expensive simulator
- state: stalled
- worth: speculative: S1 calls it the qualitative breakthrough for open-loop control of complex quantum systems
- model: designed
- obstacles: S1 says "at the present time, we do not know how to effectively determine these input-output maps for complex quantum systems"; a high-dimensional model representation (only low-order interactions between inputs) has been proposed; neural networks need much data and extrapolate poorly. Design and mathematics question.
- practice: none beyond adaptive feedback
- math: sparse low-order representations of the response of a molecule to a shaped field with a proof that few simulations suffice, for stated molecular classes; stated open in S1
- mark: in source
- source: S1

### V: A learning-control procedure for photochemical yield that is proven to find the optimum in a stated number of experiments under realistic limits on the field (bandwidth, energy)
- topic: CHEM.physical.photochemistry
- wants: laboratories running adaptive feedback control
- state: works at toy scale
- worth: speculative: turns a trial-and-error search into a bounded one
- model: designed
- obstacles: S1 says landscape theory shows few traps when the field is unconstrained, and that the effect of field constraints on accessible regions is an "open issue that deserves significant attention", as are robustness to noise and thermal limits on yield. Mathematics question.
- practice: genetic algorithms on a pulse shaper, with a run of thousands of shots
- math: control landscape results with constraints: absence of local optima, flatness near the optimum (robustness), and a bound on the yield range as temperature rises
- mark: in source
- source: S1

### V: Photochemical reactors, with light source and shape set by calculation, that give the same yield and product mix at gram and tonne scale
- topic: CHEM.physical.photochemistry
- wants: fine-chemical and pharmaceutical process developers
- state: stalled
- worth: speculative: S2 gives lack of scalability as a main reason photochemistry is rare in industry
- model: designed
- obstacles: S2 says light attenuates through the solution, so bigger channels receive uneven light with by-products and slower rates; parallel small reactors need equal flow and cost more; every size change needs re-optimisation. The authors blame engineering design and the split between chemistry and engineering. Design question (the equations are known: radiative transfer plus reaction), with an engineering load.
- practice: capillary flow reactors scaled by running longer or in parallel; gram scale is routine
- math: optimal reactor geometry and lamp layout under the radiative-transfer equation with kinetics, giving equal photon dose to every volume element at any size; none seen in S2
- mark: in source
- source: S2

### V: Photochemical rate laws that carry over between lamps and reactors, from a standard small set of measurements
- topic: CHEM.physical.photochemistry
- wants: all groups publishing or scaling photochemical reactions
- state: works at toy scale
- worth: speculative: S2 says photochemistry is perceived as complex in its kinetics; a transferable rate law would let published conditions be reused
- model: fitted
- obstacles: this is my own proposal. Results depend on lamp spectrum, geometry, absorption by catalyst and product, and oxygen; a measurement protocol (how many actinometry and absorbance measurements fix the law) is not standard. Design question for the measurement scheme.
- practice: each group reports lamp type and power, and optimises again
- math: identifiability of a photokinetic model from a set of measurements at several light intensities and path lengths
- mark: own
- source: S2

### V: Photoswitches whose colour, thermal half-life, quantum yield and solubility are all set to a specification in water at once
- topic: CHEM.physical.photochemistry
- wants: photopharmacology and chemical-biology groups
- state: works at toy scale
- worth: speculative: a medicine that is active only where light is shone needs all four properties together
- model: fitted
- obstacles: S3 shows water changes each property differently by switch family and that adding solubilising groups changes where molecules go in cells; the best published results balance them by trial. Prediction of the thermal half-life needs barrier accuracy near 1 kilocalorie per mole (from memory, not in S3). Design and prediction question, with synthesis effort.
- practice: synthesise a family and measure each; adjust groups
- math: none seen
- mark: in source
- source: S3

### V: Molecular motors and switches driven by red or near-infrared light at high quantum yield
- topic: CHEM.physical.photochemistry
- wants: chemical biology; light-responsive materials
- state: works at toy scale
- worth: speculative: ultraviolet light harms cells and polymers, which S4 gives as what stops use in biology and materials
- model: designed
- obstacles: S4 says red-shifted scaffolds exist but the link between quantum efficiency and geometry is not understood (one first-generation motor reached 85 percent), two-photon and upconversion routes are partial. Mostly excited-state chemistry (physics) with design of scaffolds.
- practice: scaffold by scaffold chemistry; two-photon sensitisers shift to near infrared
- math: none seen
- mark: in source
- source: S4

### V: A light-driven rotary motor whose direction is fixed by light alone, with no slow thermal reset step, so that its speed is limited by the photon rate
- topic: CHEM.physical.photochemistry
- wants: designers of molecular machines and information-processing molecules
- state: stalled
- worth: speculative: rotation speed of current motors is set by a thermal step; removing it would give orders of magnitude more
- model: designed
- obstacles: S4 says photon-only motors are promising but unidirectionality "is not so simple to control without thermal ratcheting steps in the ground state"; speeding up the photochemical steps is less well understood. Design question: which sequence of excited-state steps makes a ratchet with no thermal step.
- practice: motors with slow thermal helix inversion; photon-only candidates exist but are not unidirectional
- math: ratchet theory conditions for net direction from two light-driven steps with no thermally activated step; a statement of the minimum number of states and steps
- mark: in source
- source: S4

### V: Many motors in one material rotating together to give bulk motion, with gram amounts of one handedness available
- topic: CHEM.physical.photochemistry
- wants: makers of light-driven actuators and artificial muscle
- state: works at toy scale
- worth: speculative: S4 cites a gel that contracts and a film that turned a glass rod; scale and cooperative operation are the gap
- model: designed
- obstacles: S4 says synthesis of enantiopure motors in large amounts is difficult, and ordering motors in materials so they work in unison is "not trivial". Design of architectures plus synthesis effort; weak for this search.
- practice: doped gels and liquid crystals with motors at a few percent
- math: none seen
- mark: in source
- source: S4

### V: A set of light-triggered species, each switched only by its own colour, with a guarantee that crosstalk stays under a set level
- topic: CHEM.physical.photochemistry
- wants: designers of sequential or parallel light-programmed chemistry (several switches, motors, catalysts in one pot)
- state: works at toy scale
- worth: speculative: a pot in which colour A runs step 1 and colour B step 2 is a programmable chemical sequence
- model: designed
- obstacles: this is my own idea; S4 mentions orthogonal switching wavelengths as interesting for multi-motor systems and information processing. Absorption bands are broad and overlap, so how many species can be separated is a conditioning problem on the spectra, plus the real photochemistry. Design question (spectral separability) with chemistry.
- practice: two or three orthogonal photoswitches in one system by trial
- math: the number of species that can be independently addressed given band shapes and a crosstalk bound (linear algebra with positivity constraints); also an optimal choice of wavelengths and doses
- mark: own
- source: S4

### V: Red-to-blue photon upconversion that works in air at sunlight intensity
- topic: CHEM.physical.photochemistry
- wants: users of sunlight for photochemistry
- state: works at toy scale
- worth: speculative: lets low-energy light drive reactions that need blue light
- model: fitted
- obstacles: S2 says oxygen quenches the triplet states and lowers the yield, so oxygen must be removed meticulously; sunlight is polychromatic, intermittent and diffuse. Materials and chemistry question, little maths; weak for this search.
- practice: sealed samples degassed in the laboratory
- math: none seen
- mark: in source
- source: S2

## Impressions
The most distinctive leaves are about objects with an explicit mathematical shape: a response map from field to outcome learned from few simulations (stated open by its authors), landscape results with realistic constraints (stated open), a reactor geometry that equalises light dose, and the number of colour channels one can separate. The coherent-control history is the clearest stalled programme here. One page changed my picture: I had thought closed-loop learning had made coherent control a practical capability; S1 shows that loop control works but gives no design and no understanding, and that the stalled item is the design step. A second correction: the Chem. Rev. outlook presents capillary flow as a success, while its own introduction calls scale-up daunting; gram scale is solved, ton scale is not. Mathematics would clearly not help with the oxygen problem in upconversion or with enantiopure synthesis of motors.

## Not covered
Molecular solar-thermal storage; photocatalytic water splitting; photocages; photon-driven pumps; singlet fission and blue OLED lifetime; spectroscopy of excited states (see computational spectroscopy); the body of the Chem. Rev. flow review beyond scale-up.
