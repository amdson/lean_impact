# Patch 35 (two-note patch): photochemistry values against optimisation results

Written 28 November 2026 by patch worker H (Opus), in the form of patch 1 (form T).

**Notes read in full:** `CHEM.physical.photochemistry.value2.md` (11 value leaves, five sources, impressions) and `MATH.optim.result.md` (29 result leaves, link hints, impressions; the worker who wrote it had no search budget, so every leaf there is from memory). The two fields are far apart: excited-state chemistry and mathematical programming. A thread earlier workers flagged guided the reading: designed laser control of reactions failed, while designed control of nuclear and electron spins (NMR, EPR) is routine. Why, and what follows?

**Method:** three web searches, summaries only, no page opened. Nothing is verified by one search. Worth statements are guesses.

## The association that organised the patch

The photochemistry note says why laser control of reactions stalled: in a molecule of four or more atoms in solution the energy spreads within picoseconds, the models are too crude to design a field from, and closed-loop learning works but transfers nothing (S1 of that note, Brif, Chakrabarti and Rabitz 2010). The optimisation note holds the opposite situation: results that hold *because the problem has a known structure* (relaxation exactness, benign landscapes, certificates). NMR control works because the spin Hamiltonian is known to many digits and the system is slow. So the lesson is not "control harder" but "control a system you designed": choose the molecules so that the thing being controlled has a small, known, slow model, and then design the light. Each candidate below is one way of doing that.

## Candidates, in my order

### H-11. Writing chemistry with light: how many designed photoswitch species can be set independently by colour and timing together, and the light programme that does it

- **Where it came from:** V-1168 (a set of light-triggered species, each switched only by its own colour, with a guarantee on crosstalk) read with the association above and with the relaxation and robust-optimisation leaves of the optimisation note. Absorption bands are broad, so colour alone gives two or three channels (the value note). But each switch is a two-state system with known, designed kinetics: a switching rate proportional to light intensity at each colour, and a thermal return rate fixed by the molecule. A family of such systems driven by a common light programme is the chemical counterpart of an ensemble of spins with different frequencies, for which ensemble control theory says when each member can be steered separately (from memory: Li and Khaneja, about 2006). The difference that makes this new: the switches are not oscillators but driven decays, and their response is nonnegative and saturating.
- **Capability:** a pot, gel or printing resin in which k different light-gated steps (photoswitchable catalysts, photocaged reagents, photo-crosslinkers) are run in any chosen order and combination by light alone, with no addition of reagents: a programmable one-pot multistep synthesis, or multi-material printing with k materials from one resin. Today two or three channels are used, found by trial.
- **Model:** designed: the switches are chosen (absorption spectra, quantum yields, thermal return rates), and their two-state rate equations are well established. Light programmes (colours, intensities, timing) are chosen.
- **Failure:** inside the model. With overlapping spectra every pulse moves every species a little; the crosstalk compounds over a programme. Nobody knows the largest k reachable with c colours and given kinetic spread at crosstalk below epsilon, nor how to compute the programme.
- **Target:** (a) for k two-state species with given action spectra and thermal rates, driven by c colours with bounded intensity, a characterisation of the reachable set of joint states (which combinations of "on" and "off" can be produced and held), and the largest k for which every one of the 2^k patterns is reachable within crosstalk epsilon, as a function of c, spectral overlap and the spread of rates (I expect a conditioning statement of Vandermonde type in the rates); (b) a construction of the light programme for any pattern (an optimal-control or linear-programming formulation that is exact for this structure, which is where the optimisation results come in); (c) a design rule for choosing the switch set that maximises k. Part (a) is the new theorem; (c) turns it into a molecule specification.
- **Search result:** one search. For *reading* (imaging), the Paris group's methods (OPIOM, OPTIMAL, HIGHLIGHT, LIGHTNING, 2015 to 2022) separate three to four reversibly switchable fluorescent proteins by modulation frequency, harmonics and intensity, and say adding kinetic dimensions "considerably increases" the number distinguishable. A 2016 paper controls photoswitches orthogonally by wavelength in one solution and notes wavelength selectivity was previously confined to irreversible processes because bands overlap. I found no result on *writing*: the reachable joint states and the number of independently settable species under a common programme.
- **Worth:** speculative, and I think substantial: it would turn light into a programmable reagent dispenser for multistep chemistry and multi-material fabrication, with the molecules specified by a theorem rather than by trial. It is a designed system obeying a known model, the owner's preferred setting.
- **Weak point:** photodegradation (fatigue) and side reactions of switches are chemistry; the number of reliably independent channels may stay small (four to six), which bounds the capability; and the reading literature may already contain the mathematics in a form that transfers.
- **Kin:** V-1168, L-120 (switches and motors that move in step), patch 15 A2 (staged assembly with no robot), V-1209 and patch 32 H-3 (the NMR counterpart).

### H-12. Molecules built to be controllable: spin-selective radical-pair chemistry as a reagent steered by designed microwave programmes, with the molecular structure chosen for the widest controllable range

- **Where it came from:** the association above, taken literally. Electron spins on a radical pair formed by light have a Hamiltonian known from spectroscopy (Zeeman and hyperfine terms) and stay coherent for up to microseconds; the pair recombines to one product from its singlet state and goes on to another from its triplet state. So the product ratio is set by spin dynamics that can be driven by designed microwave or radio-frequency fields, open loop, exactly as in NMR. This is the working case of designed spin control asked to do what laser control failed to do.
- **Capability:** a light-driven reaction whose product ratio is switched by an applied microwave programme, with no change of reagents, for photochemical steps that pass through radical pairs (many photocatalytic reactions do, from memory).
- **Model:** designed for the field; for the molecule, the hyperfine couplings and recombination rates are measured properties that can be chosen by design of the radicals.
- **Failure:** inside the model for the control: the range of product ratios reachable by any bounded field depends on the hyperfine structure and lifetimes, and it is usually small in practice (magnetic field effects on yields are typically a few percent, from memory). Nobody asks the co-design question: which radical-pair structure makes the controllable range wide.
- **Target:** for a radical pair with hyperfine couplings H and singlet and triplet recombination rates, the exact reachable interval of singlet yield under fields of bounded amplitude (a reachable-set theorem), and the molecular parameters that maximise its width; a minimal-structure design (how few magnetic nuclei, what lifetime ratio) for which the product ratio can be switched between stated values.
- **Search result:** one search. Optimal control of radical-pair yields is an active theory topic: Pontryagin-based control giving bang-bang fields (arXiv 2508.01806, 2025), arbitrary-waveform control at low field (arXiv 2306.08613, 2023), GRAPE-driven cryptochrome models whose enhancement exceeds natural driving (arXiv 2206.07355), and older microwave-pulse theory and experiment. All take the molecule as given; I found nothing on choosing the molecule for controllability or on steering a synthetic product ratio.
- **Worth:** speculative and probably modest: the effects may stay too small for synthesis. Its value is as the clearest test of the "control what you designed" lesson.
- **Weak point:** effect size, and the control half is being done; the co-design half may be judged incremental.
- **Kin:** V-1159 (shaped light that steers a bond), V-1161 (learning control with a proof), patch 17 (designed quantum hardware).

### H-13. A motor that turns on light alone: the fewest photochemical states and steps that give one direction with no thermal step, and the speed limit

- **Where it came from:** V-1166 (a rotary motor whose direction is fixed by light alone), read with the optimisation note's certificate leaves: the question is a small combinatorial one over Markov networks of conformers whose transitions are all photochemical, and an exhaustive search with a certificate could settle the minimum.
- **Capability:** molecular motors whose speed is limited by the photon rate rather than by a slow thermal step (orders of magnitude faster, per the value note's source).
- **Model:** designed: the conformer network and which photoreactions connect which states; quantum yields measured.
- **Failure:** inside the model: the source says unidirectionality "is not so simple to control without thermal ratcheting".
- **Target:** a theorem giving necessary and sufficient conditions on the photochemical branching ratios of a network of n conformers for a net cycle current under constant light of one or two colours, the minimum n, and the maximal current per absorbed photon.
- **Search result:** one search. Photon-only motors already exist in the laboratory: a system with three consecutive different photoreactions giving directional stepwise rotation, and a 2022 prototype completing a full revolution with two photons; a 2025 single-molecule study checked microscopic reversibility for light-driven motors. So the design is partly done empirically; I found no general minimal-network theorem.
- **Worth:** modest. Kin to patch 15 A4 (walker run length against fuel).
- **Weak point:** largely done in practice; the theorem may be textbook stochastic thermodynamics once written.
- **Kin:** V-1166, L-121, RP-1362.

## Considered and not written up

- **Constrained control landscapes (V-1161) with the benign-landscape results:** the landscape theorem would be a guarantee for adaptive feedback, which already works from random starts; and for a molecule in solution the model is unknown.
- **A field-to-outcome map from few simulations (V-1160) with exact low-rank recovery:** the obstacle the source names is the cost and accuracy of the underlying quantum simulation, which is physics.
- **Photoreactors with equal photon dose at every scale (V-1162) with branch-and-bound design:** a reactor design optimisation under radiative transfer; patch 22 J3 already holds reactors that transfer by construction, and numbering-up gives most of the benefit at gram scale.
- **Transferable photochemical rate laws:** identifiability of a fitted model, the form of patch 22 J1.
- **Upconversion in air; red-light motors; switches set to a specification in water:** chemistry and materials, as the note itself says.

## What I noticed

- The two-note form worked here because the value note carried a historical failure (coherent control) with its causes stated by a good source, and the result note supplied the contrast class (problems that are easy because their structure is known). The pairing produced a single reusable lesson, "design the controlled system, then the control", which yielded H-11 and H-12.
- H-11 is the strongest of the patch and is a capability in no tree leaf in this exact form: *writing* states into many species with a common light programme, where the existing literature solves *reading* them.
- `MATH.optim.result.md` was written with no searches, so its leaves are from memory and its link hints point to engineering design; none of its leaves is directly the target of a candidate here. The candidates use its kinds of results (exact relaxations, certificates), not its leaves.

## Sources for the searches

- https://pubs.rsc.org/en/content/articlehtml/2015/sc/c4sc03955f , https://www.nature.com/articles/s41467-022-29172-0.pdf , https://link.springer.com/article/10.1038/ncomms12054 , https://csl.sony.fr/wp-content/uploads/2022/08/ChemPhysChem-2022-Pellissier‐Tanon-Resonances-at-Fundamental-and-Harmonic-Frequencies-for-Selective-Imaging-of.pdf , https://hal.sorbonne-universite.fr/hal-01140378/document (kinetic discrimination of switches; orthogonal photoswitch control)
- https://arxiv.org/abs/2508.01806 , https://arxiv.org/html/2306.08613v2 , https://arxiv.org/pdf/2206.07355 , https://arxiv.org/pdf/physics/0602016 , https://www.osti.gov/etdeweb/biblio/5027954 (control of radical-pair spin dynamics)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9616945 , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6773862/ , https://orbi.uliege.be/bitstream/2268/346447/1/MS_Ledent_20250626.pdf , https://pmc.ncbi.nlm.nih.gov/articles/PMC10207102 (photon-only motors; microscopic reversibility)
