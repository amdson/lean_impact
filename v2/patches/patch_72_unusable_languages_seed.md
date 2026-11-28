# Patch 72: media with an unusable programming language (seed, no searches)

Written on 28 November 2026 by the coordinator at the owner's request to put ideas into the link set straight away. The seed is the owner's phrase: programming languages too poor for people to use effectively. Each candidate is a medium that can evidently do a great deal, where designs are still made by specialists by trial, and the target is either a sound layer above the medium or the reachable set of its instructions.

**No search was run for any candidate.** All are from memory. None is rated. Some are likely to be partly published.

## U-1. Glass parts with a prescribed internal stress field, set by a heating, quenching and ion-exchange programme

- Today: Tempering and ion exchange give one or two standard stress profiles; a chosen field (for controlled fracture, bending strength where needed, or built-in lensing) is not designable.
- Why the language is unusable: The only instructions are furnace temperature, bath composition and time, all acting on the whole part; the map from programme to stress field is known forward but nobody inverts it.
- Target: The set of residual stress fields reachable by a temperature and ion-exchange programme in a stated viscoelastic and diffusion model, the programme reaching each, and a description of the fields no programme reaches.

## U-2. Droplet microfluidic chips designed by composing standard operations, working first time

- Today: Each merge, split, sort and store unit works alone; chained units interact through shared pressure and need hand tuning for every new chip.
- Why the language is unusable: Every channel is coupled to every other through the flow network, so a unit's behaviour depends on what is downstream.
- Target: A set of droplet operations with interface conditions (pressure and timing windows at each port) such that any series-parallel composition meeting the conditions works for all flow rates in a stated range, and a compiler from a protocol to such a chip with a size bound.

## U-3. Etch profiles specified as shapes and compiled to a recipe

- Today: Recipes for deep or shaped features are found by weeks of trial per feature; a new profile means a new search.
- Why the language is unusable: The instructions are gas mix, power and time steps, each changing rate and direction of etching everywhere at once.
- Target: For a stated surface-evolution model with a finite set of step types (each a direction-dependent rate law), the set of profiles reachable by step sequences, a shortest-sequence algorithm, and the profiles no sequence reaches.

## U-4. Shaped light pulses that choose which bond breaks

- Today: Bond-selective chemistry by shaped pulses works in a few small molecules in the gas phase and has stalled in solution.
- Why the language is unusable: The pulse is a rich instruction but energy spreads through the molecule faster than it can be steered, and there is no theory of what is reachable once that spreading is included.
- Target: For a molecule model with a stated energy-redistribution rate, the reachable set of product ratios under pulses of bounded energy and bandwidth, a pulse family attaining its boundary, and a criterion on molecular structure for the set to be large.

## U-5. Knitted parts with a specified three-dimensional shape and stiffness, compiled from the specification to machine stitches

- Today: Industrial knitting machines can make almost any stitch pattern, but shaped technical parts are programmed by specialists by trial.
- Why the language is unusable: A stitch's shape depends on its neighbours and on yarn tension; no stitch-level rule predicts the relaxed shape.
- Target: A stitch calculus: a finite stitch set with proved relaxed geometry and stiffness for every admissible neighbourhood in a yarn model, a theorem on which surfaces and stiffness fields are reachable, and a compiler from target to stitch program with an error bound.

## U-6. Many small objects moved independently by one sound or light field

- Today: Acoustic and holographic tweezers move a few tens of particles; moving thousands along arbitrary paths without collisions or lost particles is not available.
- Why the language is unusable: One field acts on every particle; traps interfere with each other and the number of independent motions is limited by the source count in an unknown way.
- Target: For N sources and a stated field model, the largest number of particles that can follow independent paths with a guaranteed trap stiffness, a schedule achieving a constant fraction of it, and a rearrangement algorithm with proved step count and no trap merging.

## U-7. Crystallisation recipes that give the same crystal form and size distribution at any vessel size

- Today: Each scale-up of a drug crystallisation is redeveloped, because mixing and cooling change with vessel size.
- Why the language is unusable: The recipe is written in vessel-dependent quantities (stir speed, jacket temperature), not in quantities that fix the outcome.
- Target: A recipe class written in supersaturation-feedback terms with a theorem that the final form and size distribution depend only on the recipe, for every vessel whose mixing time is below a stated bound, with the residual error stated.

## U-8. Man-made chain molecules that fold to a designed shape from a small alphabet of units

- Today: Foldamers with non-biological backbones give helices and a few sheets; arbitrary designed folds are not available, and each new backbone restarts from nothing.
- Why the language is unusable: There is no sequence-to-shape code: local preferences are known but their composition into a unique global fold is not.
- Target: For a backbone model with a finite alphabet and stated local angle preferences, an alphabet and a compiler from a target curve to a sequence whose target fold is the unique minimum with a stated margin, with the smallest alphabet for which this holds for all curves in a class.

## U-9. Self-assembling modules designed separately that still work when mixed in one pot

- Today: Each multi-part assembly is designed as a whole; adding a second structure to the pot means redesigning both.
- Why the language is unusable: Every bond type interacts weakly with every other, and the damage grows with the number of types present.
- Target: An orthogonality budget: a rule for assigning interaction sequences or shapes from a shared code such that any set of modules each obeying its budget assembles with yield loss bounded by the sum of budgets, and the largest number of modules the code supports.

## U-10. Magnetic resonance and quantum control experiments built from library blocks with a guaranteed total error

- Today: Pulse blocks are each robust alone, but a long sequence of them can fail because their errors add in phase; experts fix this by hand with phase cycles.
- Why the language is unusable: Errors of pulse blocks are rotations that compose coherently, so a block's quality number says little about a sequence.
- Target: An error type for pulse blocks (a bound on the error generator in a stated basis) and a composition theorem giving the total error of any sequence, plus a rule for inserting the fewest compensating elements so the total grows as the square root of length or slower.

## U-11. DNA strand circuits built from modules with no unplanned reactions between modules, by construction

- Today: Large strand-displacement circuits fail from leak and cross-talk between parts that were each tested alone.
- Why the language is unusable: Sequence design is done globally by heuristic search; there is no rule a module can satisfy locally that rules out interference with modules not yet designed.
- Target: A typing rule on domain-level designs and a sequence code such that any composition of well-typed modules has leak rate bounded by a stated function of code distance, independent of circuit size, with the code size available at each length.

## U-12. Analogue circuits assembled from blocks that keep their specification when connected

- Today: Analogue blocks are redesigned for each context because loading, headroom and noise interact.
- Why the language is unusable: A block's behaviour depends on the impedances and bias it sees; there is no interface description under which composition is predictable.
- Target: An interface type for analogue blocks (impedance ranges, bias window, noise and distortion budgets) with a composition theorem giving the type of a connected circuit, tight within a stated factor, and a decision procedure for whether a target specification is reachable from a block library.

## U-13. Graded materials designed cell by cell from a library, with no surprises where different cells meet

- Today: Unit cells are characterised in an infinite periodic array; in a graded design neighbours differ and the predicted property is wrong at every junction.
- Why the language is unusable: The property of a cell is defined only with identical neighbours.
- Target: A cell library with interface compatibility conditions such that the effective property of any arrangement obeying them is within a stated bound of the cell-wise prediction, and the range of properties such a library can span.

## U-14. Welded structures that come out straight, by ordering and sizing the welds

- Today: Weld distortion is corrected after the fact by straightening, or avoided by heavy fixtures and trial sequences.
- Why the language is unusable: Each weld shrinks and bends the whole structure, and the effect depends on what was welded before.
- Target: For an inherent-strain model of each weld, the weld order and bead split minimising worst-case final distortion over a stated scatter in shrinkage, with a bound, and a characterisation of joint layouts for which distortion can be cancelled exactly.

## U-15. Fired ceramic and sintered metal parts that come out to shape with no trial firings

- Today: Printed and pressed parts shrink and sag unevenly in the furnace; the unfired shape is corrected by repeated trials.
- Why the language is unusable: The furnace schedule is one global instruction, and shrinkage depends on local density and gravity load.
- Target: For a stated sintering model, an inverse map from target shape to unfired shape and density field with a proved error bound, the target shapes for which no unfired shape exists, and the schedule minimising sensitivity to density scatter.

## U-16. Plastic parts whose fibre or crystal orientation field is specified and then produced by the flow

- Today: Orientation in moulded and extruded parts is a by-product of the flow; it is predicted but not designed.
- Why the language is unusable: The only instructions are gate positions, flow rates and temperatures, which set the whole flow field at once.
- Target: For a stated orientation-evolution model, the set of orientation fields reachable by gate placement and a filling schedule, the design reaching each, and a bound on how far a reachable field can be from a wanted one.

## U-17. Metal plating that fills deep, narrow features without voids by a current programme, with fewer additives

- Today: Void-free filling relies on additive mixtures found by trial and tuned for each feature size.
- Why the language is unusable: Deposition is fastest where the feature closes first; additives and current waveform both act everywhere.
- Target: For a stated transport and additive-kinetics model, a condition on feature shape and a current waveform under which the deposition front never closes over a void, with the largest aspect ratio fillable by waveform alone and the additive property needed beyond it.

## U-18. Part feeders that orient any three-dimensional part with no sensors, designed automatically from the part's shape

- Today: Vibratory bowl feeders are built by craftsmen by trial for each part; a new part costs weeks.
- Why the language is unusable: The part tumbles under simple pushes and drops; the sequence of passive features that brings every starting pose to one final pose is found by hand.
- Target: A complete algorithm that, from a polyhedral part, outputs a sequence of passive track features bringing every stable starting pose to one pose, or proves that the part's symmetries or stable-pose graph make it impossible, with a bound on the sequence length. The planar case is known.

## U-19. Volumetric printing of any shape by projecting light from many directions

- Today: Tomographic printing gives blurred or over-cured regions for shapes with enclosed voids or fine detail, because light dose cannot be negative.
- Why the language is unusable: The instruction set is non-negative projections only; which dose fields they can produce to within the resin's threshold margin is not characterised.
- Target: A characterisation of the target shapes printable by non-negative projections (optionally with a second inhibiting wavelength) at a stated contrast margin, an algorithm returning projections or a certificate of impossibility, and the gain from each added wavelength.

## U-20. Soft machines with many actuators sequenced from one pressure line

- Today: Soft robots need one valve and tube per actuator; passive sequencing by built-in delays works for a handful.
- Why the language is unusable: One input must address many actuators; passive fluidic elements are imprecise and their timing errors accumulate.
- Target: The class of actuation sequences realisable by a passive network of flow resistors, chambers and snap-through valves driven by one pressure waveform, a compiler from a sequence to a network with the fewest elements, and a timing margin that holds under a stated scatter in element values.
