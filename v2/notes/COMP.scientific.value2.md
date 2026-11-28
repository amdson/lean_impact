# COMP.scientific: Scientific, numerical and symbolic software (value pass)

## Before reading
This subfield builds the software that turns mathematical models into numbers and formulas: simulation codes for weather, climate, engineering and physics; the linear algebra, differentiation and probability libraries underneath them; computer algebra systems; and the workflows that move scientific data and results between people. Its money lies mostly in avoided cost and avoided wrong decisions: supercomputer time (a large share of national laboratory and weather-centre budgets), engineer time spent hand-coupling and hand-tuning codes, and the cost of results that cannot be repeated or trusted. Stalled or laboratory-only capabilities I can think of, by topic. Differentiable and probabilistic programming: differentiating through any simulator including implicit solvers and parallel code without expert hand-written rules; automatic inference on large scientific simulators; probabilistic programs that are expressive, exact and fast at once. Reproducibility: climate and weather runs that give the same answer on any machine and compiler; parallel sums with a fixed answer at no speed cost; computational notebooks and workflows that still run in five years. Simulation frameworks: coupling separately written physics codes (fluid, structure, chemistry, radiation) at supercomputer scale with a guaranteed stable and accurate coupled scheme; plug-in model exchange. Verified numerics: interval and verified computing that is not uselessly loose on long-time dynamics; automatic choice of lowest safe precision for each variable in a large program (mixed precision) so that GPUs and low-precision chips can be used with a guaranteed accuracy; computer algebra whose answers are proved correct. Scientific data: formats and workflows whose meaning (units, conventions, provenance) is checked, not by convention.

## Sources
- S1 | https://gmd.copernicus.org/articles/13/139/2020/gmd-13-139-2020.html | read in full: yes | Climate runs differ across machines because compilers reorder arithmetic, precision differs, random seeds and processor decompositions differ, and chaos amplifies the differences; authors accept only statistical agreement (200-year runs). Mostly a design question about arithmetic order and software, not physics. | new leaves: 2
- S2 | https://ar5iv.labs.arxiv.org/html/2308.07333 | read in full: mostly (first 100,000 of 134,000 characters) | Of about 10,400 installable biomedical notebooks, 87.6 percent raised errors, mostly missing or undocumented dependencies, unpinned versions, absolute file paths and out-of-date Python. Software and documentation design, not experiment. | new leaves: 1
- S3 | https://ar5iv.arxiv.org/html/1811.05031 | read in full: yes | Automatic differentiation is not fully automatic: reverse mode memory is dynamic with no optimal checkpoint placement, differentiating through numerical solvers needs expert-written special rules, higher order derivatives are prohibitively expensive, source transformation cannot handle some language features, PDEs need heavy coding. Design and algorithm questions. | new leaves: 2
- S4 | https://arxiv.org/html/2606.08339v1 | read in full: yes | Automatic precision tuning is a search that is too expensive for large codes, must be redone per application, is not exhaustive, needs instrumented code and runs on C/C++ only; some variables must stay in high precision and iterative solvers may need more iterations in low precision. Design (no guarantee, no compositional rule), not hardware. | new leaves: 2
- S5 | https://arxiv.org/abs/1907.03382 | read in full: no (abstract only) | Probabilistic programming has not reached science because rewriting complex simulators in it is impractical, inference is expensive, and few implementations scale. | new leaves: 1
- S6 | search summary only (osti.gov/servlets/purl/1545215, Exascale Computing Project coupling lessons) | read in full: no (PDF unreadable by the fetch tool) | Coupling parallel applications is non-trivial, one poorly scaling module spoils the whole run, need tools that separate concerns of accuracy, correctness and performance. | new leaves: 1
- S7 | search summaries (Rump, Kashiwagi interval work; arXiv 2201.00513 abstract read) | read in full: no | Naive interval versions overestimate through dependency and the wrapping effect; ODE integration over long times is hampered; iterations can diverge when the spectral radius of |A| exceeds 1. Design (arithmetic) question. | new leaves: 1
- S8 | search summaries (Maple advisor notes, Isabelle/Maple certification work) | read in full: no | Symbolic integration returns wrong answers across branch cuts; algorithms are unverified so outputs cannot be trusted in safety-critical use. | new leaves: 1

## Value leaves
### V: A weather or climate model that gives the identical answer on any computer, compiler and processor count, without a large slowdown
- topic: COMP.scientific.reproducibility-and-floating-point-deter
- wants: national weather and climate centres, climate-model intercomparison projects, anyone who must debug or audit a model after a hardware or software change
- state: works at cost
- worth: speculative: model upgrades and ports currently cost months of expert checking per machine at each centre; a portable exact answer also lets error bugs be found by simple comparison.
- model: designed
- obstacles: compilers reorder arithmetic, parallel sums change order, library and chip differences (design questions, S1); chaotic growth turns round-off into different weather (physics, but only makes the need sharper); keeping full control of operation order slows code dramatically (design cost, GMD 2019 preprint via search summary).
- practice: one centre's model tests bitwise repeatability on a fixed machine and stack; across machines groups fall back on statistical tests over 200-year runs (S1).
- math: a summation and reduction scheme that is order-independent and exact, or provably as fast as ordinary reductions, with a proved bound on cost.
- mark: in source
- source: S1

### V: A statistical test that decides, with known error rates, whether a ported or changed climate model is still "the same model"
- topic: COMP.scientific.reproducibility-and-floating-point-deter
- wants: climate centres, model developers, regulators using climate projections
- state: works at toy scale
- worth: speculative: avoids the 200-year (very costly) runs recommended in S1, and gives a pass/fail rule for each platform change.
- model: fitted
- obstacles: how much run-to-run spread is "ordinary" depends on chaotic internal variability, which is fitted from ensembles (design of the test, S1).
- practice: long runs plus judgment; ensemble-based consistency tests in a few centres.
- math: a hypothesis test for chaotic systems with proved error rate from short ensembles.
- mark: own
- source: S1

### V: Differentiating any scientific simulator automatically, including code that calls implicit solvers, with no expert-written rules and bounded memory
- topic: COMP.scientific.differentiable-and-probabilistic-program
- wants: groups doing design optimization, data assimilation (fitting a weather model to observations), inverse problems, and gradient-based sampling for statistical models
- state: works at toy scale
- worth: speculative: gradient-based design and calibration of simulators is among the largest unrealized uses of existing simulation budgets; today each solver needs hand-built derivative rules.
- model: designed
- obstacles: reverse mode memory is dynamic and checkpoint placement has no general optimum; solver differentiation needs a hand-made "super node" taking expertise and time; higher-order derivatives are prohibitively expensive; some language features defeat source transformation (S3, authors' own list; all design and algorithm questions).
- practice: expert-written adjoint code for a few major models (weather); machine-learning frameworks cover only simple array programs.
- math: provably optimal or near-optimal checkpoint schedules for general programs; a compositional rule giving correct derivatives through convergent iterative solvers with error bounds.
- mark: in source
- source: S3

### V: Cheap, reliable second derivatives (curvature) through simulators, so that efficient samplers and optimizers using geometry become routine
- topic: COMP.scientific.differentiable-and-probabilistic-program
- wants: statisticians and scientists fitting models by sampling or Newton methods
- state: stalled
- worth: speculative: Riemannian sampling methods would sample hard models much faster, but are "rarely used" because curvature is too costly (S3).
- model: designed
- obstacles: authors (S3, citing Betancourt) say higher-order derivatives are prohibitively expensive and nested AD is inefficient and sometimes numerically unstable; algorithm design question.
- practice: practitioners avoid methods needing curvature; use first-order samplers and approximations.
- math: an algorithm computing Hessian-vector products or curvature through solvers in a cost of a small multiple of the program with proved stability.
- mark: in source
- source: S3

### V: Probabilistic inference on the million-line scientific simulators physicists already use (particle physics, epidemiology), without rewriting them
- topic: COMP.scientific.differentiable-and-probabilistic-program
- wants: physics collaborations, epidemiology and climate modellers wanting posterior distributions over simulator inputs
- state: works at toy scale
- worth: speculative: turns existing simulator investment into calibrated uncertainty; today done by approximate summary statistics.
- model: designed
- obstacles: rewriting simulators is impractical; inference is expensive; scalable implementations are few (S5, authors); #P-hardness of exact inference and expressive/exact/efficient trade-off (search summary of Holtzen). Design and algorithm questions.
- practice: one demonstration on 1,024 CPU nodes (S5); otherwise approximate Bayesian computation with hand-chosen summaries.
- math: inference algorithms with proved convergence for traces of programs with unbounded control flow; exact methods for restricted but useful program classes.
- mark: in source
- source: S5

### V: Automatic mixed-precision: a compiler that picks the lowest safe number format for each variable in a large simulation, with a guarantee on final accuracy
- topic: COMP.scientific.verified-numerics-and-interval-methods
- wants: supercomputer centres, GPU and low-precision chip users, weather and climate groups
- state: works at toy scale
- worth: speculative: low-precision arithmetic is several times faster and less energy-hungry per operation than 64-bit; much of that is unused because nobody can certify the accuracy loss.
- model: designed
- obstacles: search is infeasible on large codes, must be redone per application, not exhaustive, needs instrumented code, tools handle only C/C++; sound static tools are slow and loose while fast dynamic tools are unsound (S4 and OOPSLA 2025 summary; design questions).
- practice: expert chooses precision by hand and tests outputs; benchmark searches of about 3 to 13 hours on small kernels (S4).
- math: compositional error-propagation theory for iterative solvers (including iteration-count growth) giving sound precision assignments without search.
- mark: in source
- source: S4

### V: Interval and verified computing that gives tight guaranteed enclosures for long-time dynamics (orbits, reactor and fluid models) instead of blowing up
- topic: COMP.scientific.verified-numerics-and-interval-methods
- wants: space agencies (orbit and collision safety), control engineers, proof-by-computer mathematicians
- state: stalled
- worth: speculative: guaranteed trajectory bounds would replace large safety margins in orbit and nonlinear control design.
- model: designed
- obstacles: dependency problem and wrapping effect cause overestimation; iterations may diverge when the spectral radius of |A| is above 1 (S7, Rump and Kashiwagi, design questions about the arithmetic); replacing floats by intervals in existing code overestimates (search summary).
- practice: Monte Carlo and wide safety margins; verified solvers used for short horizons and by specialists.
- math: representations (affine, Taylor-model, factorized sets) with proved non-growth of overestimation along a class of dynamics.
- mark: in source
- source: S7

### V: A computer algebra system whose every answer comes with a machine-checked proof (integrals, limits, solutions of equations)
- topic: COMP.scientific.verified-numerics-and-interval-methods
- wants: engineers, students, scientists relying on Maple, Mathematica or SymPy; developers of safety-critical systems
- state: stalled
- worth: speculative: wrong silent answers (branch cuts, substitution) reach engineering calculations; proofs would remove the need to cross-check numerically by hand.
- model: designed
- obstacles: algorithms are unverified so outputs cannot be trusted in safety-critical use; evaluation and substitution do not commute (S8, authors of Isabelle certification work, via search summary); developers keep introducing new bugs while fixing old ones (Maple advisor notes).
- practice: users differentiate an integral and compare, or evaluate numerically; cross-system testing (2022 TACAS) and agentic bug hunts in SymPy.
- math: certificate-producing algorithms (checkable witnesses for integrals, definite-integral branch-cut conditions) plus a verified checker.
- mark: in source
- source: S8

### V: Coupling independently written physics codes (fluid, structure, chemistry, radiation) at supercomputer scale with a stability and accuracy guarantee for the coupled scheme
- topic: COMP.scientific.simulation-frameworks-and-coupling
- wants: fusion, combustion, aerospace, subsurface and energy programmes; the US Exascale Computing Project
- state: works at cost
- worth: speculative: multiphysics is the main use of the largest machines; every coupled study is a bespoke months-long effort and codes rerun with tiny time steps for safety.
- model: designed
- obstacles: running multiple parallel applications together is non-trivial; one poorly scaling module spoils total performance; the community wants tools separating accuracy, correctness and performance concerns (S6, search summary of Choi et al. and Alya; design questions).
- practice: hand-built couplers per project, time-step choices by trial.
- math: stability and convergence theorems for partitioned coupling of black-box solvers with load-balance guarantees.
- mark: in source
- source: S6

### V: Scientific notebooks and workflows that rerun and give the same result years later with no manual repair
- topic: COMP.scientific.scientific-data-and-workflows
- wants: journals, funders, research teams, drug and clinical research groups
- state: works at toy scale
- worth: speculative: about 88 percent of installable biomedical notebooks failed to run (S2), so published analyses are largely unreusable; the repeated-effort cost across science is large.
- model: designed
- obstacles: missing or undocumented dependencies, unpinned versions, absolute paths, end-of-life Python, out-of-order cells and unseeded randomness (S2 authors; all design questions about the environment description).
- practice: manual repair, Docker images, peer-review checks proposed; only 879 of about 10,400 reproduced identically.
- math: a build specification language with a proved property that a resolved environment is complete and minimal and a checker that detects hidden state; weak math lever, mainly engineering.
- mark: in source
- source: S2

### V: Scientific data files whose units, conventions and coordinate frames are checked automatically when two programs exchange them
- topic: COMP.scientific.scientific-data-and-workflows
- wants: Earth-system, astronomy and engineering groups combining datasets
- state: works at cost
- worth: speculative: unit and convention mismatches have lost missions and wasted analysis time; checking would remove a class of silent errors.
- model: designed
- obstacles: metadata is by convention and free text (own judgment; design question).
- practice: community conventions (for example climate metadata standards) and manual review.
- math: type systems with dimensional and frame types that remain decidable across file formats.
- mark: own
- source: prior

## Impressions
The strongest objects are those where authors in the field name a design cause that a mathematical result could remove: precision tuning with a compositional error rule (S4), differentiation through solvers and checkpointing (S3), order-independent exact reductions (S1), tight verified enclosures (S7). Several of these are existing research with real, if modest, state: the capability does not exist at scale and the authors blame design. The reproducibility leaves (notebooks) are huge in extent but mostly engineering; mathematics looks weak there. For reproducible climate runs, a mathematical result helps only the arithmetic part; chaos is physics and means statistical equivalence is the ceiling for long runs, which is why the test leaf is marked fitted. Surprise: symbolic computation's lack of proofs looks tractable via certificates but has low dollar value compared with simulation.

## Not covered
Software for specific domains (finite element libraries, linear solvers), quantum chemistry codes, and data-format standards in detail. Four pages read fully were GMD 2020, the notebook study (first 100,000 characters), the automatic differentiation review and the 2026 precision tuning paper. Several PDFs could not be read by the fetch tool (Etalumis, the coupling lessons paper, the Maple-Isabelle paper, the GMD 2019 preprint), so those leaves rely on abstracts and search summaries. Cost figures are not sourced and are marked speculative.
