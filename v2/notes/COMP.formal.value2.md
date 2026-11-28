# COMP.formal: Programming languages, logic and formal methods (value pass)

## Before reading
This subfield builds the tools that let people say precisely what a program must do and then check it by machine: type systems (rules a compiler enforces), program verifiers (tools that prove code meets a written specification, either by interactive proof assistants such as Coq/Rocq, Isabelle and Lean, or by automatic verifiers such as Dafny, Verus and Viper that hand proof obligations to a solver), static analysers, program synthesis (programs generated from examples, sketches or specifications), and testing tools. Its money lies in software failure, which one source below puts above 250 billion euros a year, and in the very large engineering hours spent on testing and maintenance. Before searching, this is what I could think of that was promised and stalled, abandoned or lab-only. Type systems: gradual typing, where typed and untyped code are mixed, which was found in around 2016 to slow programs by large factors (from memory, not checked here); types that track resource use or units without annotation burden. Verification: proofs that survive when the code changes; verifying only the critical part of a system with a guarantee that still means something; automatic verifiers whose run time and success are predictable; verified compilers for shared-memory concurrent programs with data races. Proof assistants: moving proofs between systems; automation that stays under the engineer's control. Synthesis: generating programs of realistic size (thousands of lines) from a specification; programming by example that users trust. Testing: knowing when a test suite is enough (I think there is no usable theory). The note below is built on five pages that I opened and read in part (S1 to S5) and one set of search summaries (S6).

## Sources
- S1 | https://arxiv.org/html/2510.20514 (Brugger, Denis, Müller, "Toward Practical Deductive Verification", interviews with 30 practitioners, 2026 version) | read in full: abstract, introduction, sections 3.2 and 3.3 (complexity, tool maturity), section 4.1.2 (five barriers), conclusion; sections 3.1, 3.4, 3.5 and 4.2 skimmed only | authors say five barriers: cost-benefit often fails; specification and annotation effort (for some the specification, not the proof, is the bottleneck); expertise and a different mindset; automation is both blessing and curse (opaque, little user control, slow, a solver that "saturates" so the user hides context by hand); and proof maintenance, to the point that interviewees advise verifying only "frozen" code. They say tools are mature enough to prove things and the limits are of design and usability | new leaves: 5
- S2 | https://arxiv.org/pdf/2002.07279 (Huisman, Gurov, Malkis, and others, "Formal Methods: From Academia to Industrial Practice", 2020) | read in full: abstract, introduction, first half of section 2 (industry); sections 3 to 5 (community, research support, education) not read | authors say tools are already of high quality and the gap is about people and process: requirements are left informal, formalising them may take about 30 percent of project time before any code is written, tools are research prototypes that do not fit existing toolchains, costs and benefits cannot be estimated, and success stories depend on individual academics. Not a design question for the mathematics; mostly adoption and economics | new leaves: 1 (the specification leaf)
- S3 | https://arxiv.org/pdf/2003.06458 (Ringer, Palmskog, Sergey, Gligoric, Tatlock, "QED at Large: A Survey of Engineering of Formally Verified Software") | read in full: section 1 (introduction and challenges at scale), the "future" paragraphs for automation, reuse and proof evolution, section 8 (conclusion and five opportunities); chapters 4 to 7 not read | authors say proof engineering is far behind software engineering in maintenance, which discourages experts from changing verified systems; results in one proof assistant cannot be reused in another; large verification projects are done by small expert teams; the kernel of a proof assistant had 23 critical bugs in Coq history (only one judged likely to be hit by chance). The seL4 kernel proof took around 20 person-years and 480,000 lines of proof. Design and tooling questions | new leaves: 2
- S4 | https://arxiv.org/html/2508.00013v1 (a thesis-style comparative review of program synthesis paradigms, 2025) | read in full: abstract, sections 2.5.2 and 2.6 (limits of example-based synthesis), 3.7 (sketch-based), 4.5 (limits of large-language-model synthesis), 5.6 (neuro-symbolic open challenges); historical sections skimmed. The review is a student-style synthesis and cites many older papers without checking them, so treat its claims as a literature summary | authors say synthesis fails on: ambiguity (examples under-specify), exponential growth of search with program size, brittle and opaque tools that give no diagnostics, needing an expert to write a good sketch; language-model output has no correctness guarantee ("near-miss" bugs) and models cannot work across a whole codebase. Mixed design and search-space questions | new leaves: 2
- S5 | https://arxiv.org/html/2509.22908 (Bursuc and others including Tegmark, "A benchmark for vericoding") | read in full: abstract, introduction, related work, manual-inspection paragraph, conclusion; benchmark construction and per-language experiment sections not read | authors say formal verification stays niche because it needs far more human labour than programming; off-the-shelf language models produce verified code for 82 percent of Dafny tasks, 44 percent of Verus (Rust) tasks and 27 percent of Lean tasks; tasks are mostly under 100 lines; about 9 percent of the successful outputs met specifications that were too weak and 15 percent had poorly translated specifications | new leaves: 2
- S6 | search summaries only (weak-memory verification: arXiv 2108.06944, 2305.17605, 2605.10631, 0902.2137; vericoding and invariant papers: 2605.30914, 2409.13082) | read in full: no (search summary) | summaries say compositional verification of weak-memory programs is hard because current techniques handle closed programs, reachability is undecidable under weaker memory models, liveness under weak memory has barely been studied, and the CompCert compiler's guarantee does not extend simply to racy shared-memory programs | new leaves: 1
- Two leaves (gradual typing, effort prediction) are my own with no source.

## Value leaves
### V: Verified software whose proofs repair themselves when the code changes, so that verification can be applied to code under active development
- topic: COMP.formal.program-verification-and-static-analysis
- wants: teams maintaining verified operating-system kernels, compilers, file systems and cloud components; any firm that would verify code that is still changing
- state: stalled
- worth: speculative: the seL4 kernel proofs cost around 20 person-years and 480,000 lines (S3); if proofs cannot follow the code, verification is confined to frozen code and the economic reach of formal methods stays small
- model: designed
- obstacles: S1 (30 interviews) puts proof maintenance among five main barriers, to the point of a "consensus" to verify frozen code; they say no mature solution exists. S3 says only a few repair techniques exist (for example Coq tools that fix proofs after a change of data type) and that proof engineering lags software engineering in maintenance, which discourages experts from touching a verified system. Both attribute it to tool and method design. This is not a physics or cost-of-experiment matter.
- practice: engineers keep code frozen, add refinement layers, or redo proofs by hand; a few research tools repair proofs after specific kinds of change; language models can repair some failed proofs (S6 summary, not checked)
- math: a theory of which program edits preserve which proofs, and a repair procedure that provably returns a proof of the new statement whenever the change is of a described kind
- mark: in source
- source: S1, S3

### V: Verification of only the critical component of a system, with a guarantee that still holds when the unverified rest of the system is arbitrary
- topic: COMP.formal.program-verification-and-static-analysis
- wants: firms that cannot afford to verify millions of lines but depend on a small safety-critical core; operating-system and device-driver vendors
- state: stalled
- worth: speculative: S1 notes that users are advised to verify only critical parts and that the cost-benefit test is the main barrier, so a guarantee that survives partial verification would change that test for many projects
- model: designed
- obstacles: S1 states the tension directly: users should focus verification on critical components, yet existing techniques generally give strong guarantees only if the entire system is verified, and the authors list this as a research challenge. Design and logic question, not physics.
- practice: hardware or software isolation (memory protection, separate processes) is used to argue informally that the unverified part cannot interfere; this works but is informal
- math: a program logic or type discipline with a theorem that the verified component's properties are preserved against any unverified context that obeys a stated interface (a "robust safety" or full-abstraction style result at realistic scale)
- mark: in source
- source: S1

### V: Automatic program verifiers whose run time and success are predictable, so that a small edit to a program or its specification never makes a proof time out
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- wants: engineers using Dafny, Verus, Viper and similar tools; any company that would put verification into continuous integration
- state: works at cost
- worth: speculative: S1 reports that 16 of 29 participants raised performance and instability as a concern, with a patience limit of ten to thirty seconds; the benefit is that verification becomes a routine step like compiling
- model: designed
- obstacles: S1: the solver "saturates" if given too much context, so engineers hide facts by hand and restructure code "to be friendlier to the verifier", which defeats the automation; nonlinear arithmetic is a repeated cause of slowness; users want control as well as automation and say the community has not addressed this. Design question for the solver and the verification-condition generator; not physics.
- practice: experts reduce the proof context, extract lemmas, split proofs into isolated queries; this is manual and takes expertise
- math: a verification-condition encoding and instantiation strategy with a bounded and explainable cost, and a decision procedure or complete heuristic for the fragments (quantifiers with triggers, nonlinear arithmetic) that now cause blow-up
- mark: in source
- source: S1

### V: Writing the formal specification of what a program should do as cheaply and reliably as writing the program, with a check that the specification says what the user meant
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- wants: any team that verifies software; regulators who accept proofs only against trusted specifications
- state: works at toy scale
- worth: speculative: S2 says formalising requirements may take about 30 percent of project time before any code exists, and S1 found that for some teams the specification, not the proof, is the bottleneck
- model: designed
- obstacles: S1: transcribing intent into a formal statement is "the bottleneck", the right strength is hard to choose, and a proved program still needs the specification to be reviewed, which people find harder than reading code. S5 found that among language-model verified outputs about 9 percent met specifications that were too weak and 15 percent were mistranslated, so a passing proof does not show the specification is right. S2 says requirements are often left informal. Partly a design question (what a specification language and a specification test should look like) and partly a human one.
- practice: manual review, checking specifications against documentation or sample tests, and writing the code twice in different styles
- math: none seen for the human part; for the checking part, a way to measure how much of the intended behaviour a specification pins down (a coverage or mutation notion with a theorem about it)
- mark: in source
- source: S1, S2, S5

### V: Machine-generated code together with its machine-checked proof for programs of thousands of lines, not just single functions under 100 lines
- topic: COMP.formal.program-synthesis
- wants: any software firm; makers of avionics, medical and automotive code; users of code written by language models
- state: works at toy scale
- worth: speculative: S5's authors argue that software that is verified at the compiler stage would remove a large share of the bug cost (S2 estimates software failure cost at over 250 billion euros a year, a figure S2 cites from other papers)
- model: designed
- obstacles: S5: tasks in the benchmark are typically under 100 lines, success is 82 percent in Dafny but 27 percent in Lean, and extending to realistic repository-level tasks is listed as a future challenge. S4 says current models cannot work across a whole codebase. Design question (how to decompose a specification so proofs compose); the authors expect model improvement, so this may be partly solved by scaling rather than by new mathematics. Treat the 82 percent figure as a measurement on a benchmark that the authors built, with weak specifications in some tasks.
- practice: language models generate code and a verifier checks it; works for short functions in Dafny; larger projects are done by human expert teams over years
- math: a compositional decomposition theorem (a specification of a large module splits into specifications of parts such that proved parts plug together), usable by a search procedure
- mark: in source
- source: S5, S4

### V: Programming by example that users can trust, where the tool asks the right clarifying question and gives a program that provably agrees with the user's intent on all inputs in a stated class
- topic: COMP.formal.program-synthesis
- wants: spreadsheet and data-wrangling users who are not programmers; analysts cleaning data
- state: works at toy scale
- worth: speculative: the market is the large population of spreadsheet users; no figure given by S4
- model: designed
- obstacles: S4 says examples under-specify the task so several programs fit, search grows exponentially, and the program is "a hypothesis, not a theorem"; a user study it reports found that users completed tasks faster with the example-based tool but rated manual scripting as more helpful because they could not trust the generalisation. Design question (how to disambiguate and how to certify). I read this only through a secondary review; I did not open the cited user study.
- practice: ranking functions prefer the simplest program; some tools show the user a distinguishing input; commercial spreadsheet "flash fill" works for simple string tasks
- math: a class of programs with a certificate that two programs consistent with the examples differ only on inputs the user would flag, plus an optimal question-asking strategy
- mark: in source
- source: S4

### V: Synthesis of large programs from sketches or specifications, where the search cost grows gently with program size and the tool says why it failed
- topic: COMP.formal.program-synthesis
- wants: compiler writers, network-device programmers, makers of numerical kernels
- state: stalled
- worth: speculative: no figure; the benefit is that the engineer writes a sketch and the machine fills the details
- model: designed
- obstacles: S4 says the search space grows exponentially in program size and number of holes, small increases in complexity cause large increases in time, tools give no diagnostics when they fail, and a good sketch needs an expert (the authors say adoption "has been hampered" by these). A separate generated-code knowledge base risks becoming impossible to maintain. Design and complexity question. Secondary source only.
- practice: used for narrow domain-specific cases (bit-twiddling code, packet-processing, data-wrangling); not for general programs
- math: decomposition theorems for synthesis (divide and conquer with a guarantee) and bounds on search that depend on structure rather than size
- mark: in source
- source: S4

### V: A verified compiler that is correct for shared-memory concurrent programs including those with data races and weak-memory behaviour
- topic: COMP.formal.type-systems-and-program-semantics
- wants: makers of operating systems, databases, game engines and runtime systems that use threads
- state: stalled
- worth: speculative: no figure; the benefit is that proofs about source code carry over to the machine code for the multi-threaded software that is the norm today
- model: designed
- obstacles: search summaries (S6, not opened) say the CompCert guarantee does not extend simply to racy shared-memory programs because compiler transformations add behaviours the source does not have, the proposed remedy is to restrict to race-free programs, reachability under weak memory models is undecidable and liveness under weak memory has barely been studied. I have not read these papers; I know from general knowledge that research verified compilers for concurrency exist (for example CompCertTSO) so the capability is "partial", not absent. Design and semantic question; the hardware memory model is a written specification, so physics does not enter.
- practice: programmers use locks and a compiler that is trusted but not verified; test and stress tools find bugs
- math: a semantics for racy programs that is both implementable by hardware and strong enough to justify optimisations, with a compiler-correctness theorem against it
- mark: in source
- source: S6

### V: Proofs and verified libraries that move between proof assistants (Lean, Rocq, Isabelle) without being redone
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- wants: verification teams locked into one system; mathematicians and engineers who want to reuse a formalised library
- state: stalled
- worth: speculative: no figure; the benefit is avoiding duplicate multi-year library-building across systems
- model: designed
- obstacles: S3 states that results in one proof assistant cannot be readily used in another except in special cases (the survey notes knowledge-sharing work that matches concepts across HOL systems, only for similar logics) and that formalising practical languages and their semantics is a step toward an ecosystem. Design question: the logics differ (set theory vs dependent types) and the encoding of definitions is not canonical.
- practice: libraries are re-developed by hand in each system; automatic translation between similar logics exists as research
- math: translation between logics that preserves proofs, with a theorem on which fragments translate and a canonical form for definitions
- mark: in source
- source: S3

### V: Proof assistants that a working engineer with no training in logic can use, with automation that can be steered rather than a black box
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- wants: software firms; the many engineers who need verification but not the research career to apply it
- state: works at cost
- worth: speculative: S1 and S3 both name expertise as a barrier; S3 notes that nearly all large proof-assistant projects are done by small teams of highly trained researchers close to the tool's authors
- model: designed
- obstacles: S1 says verification requires "a distinct mindset" and a long learning curve, and that automation is opaque; S3 says proof assistants are inaccessible and lack documentation and development infrastructure. Language models may change this (8 of 29 interviewees in S1 expected so). Design and usability question; I would not expect a theorem to be the lever, rather interface and automation design.
- practice: hammers (tools that call automatic provers) prove about 60 percent of theorems in the Isabelle Archive of Formal Proofs, per a number in S3's discussion that I saw only in a search summary; courses teach proof assistants to students
- math: none seen; possibly a theory of explanation (what a proof-failure message should say) but that is a human-factors matter
- mark: in source
- source: S1, S3

### V: Gradual typing, mixing typed and untyped code in one program, without the large slowdown that has kept it out of production languages
- topic: COMP.formal.type-systems-and-program-semantics
- wants: users of dynamic languages (Python, JavaScript, Racket) who want to add types step by step
- state: works at cost
- worth: speculative: the population of programmers using dynamic languages is very large; no figure here
- model: designed
- obstacles: from memory only and not checked in this pass: a 2016 evaluation of Typed Racket (Takikawa and others) found that many mixes of typed and untyped modules ran slower, some by factors of ten or more, because of checks at the boundaries. I did not open a page on this. If correct it is a design question for the runtime and the type system.
- practice: Python and JavaScript offer optional types that are not enforced at run time (so no slowdown but no guarantee); sound gradual systems are used in research and small systems
- math: a gradual type system with a theorem bounding the boundary-check cost, for example by inferring where checks can be dropped
- mark: own
- source: prior

### V: A way to estimate how much proof effort a verification project will need before starting it
- topic: COMP.formal.software-engineering-and-testing
- wants: managers deciding whether to verify; funders of verification projects
- state: works at toy scale
- worth: speculative: S2 says it is "very difficult, if not impossible" to put numbers on costs and benefits of formal methods, and S1 lists failing the cost-benefit test as the first barrier
- model: fitted
- obstacles: S2 and S1 both name the lack of cost estimates. S3 has a section on user productivity and cost estimation that I did not read. This is an empirical and measurement matter, not one that a theorem would settle; weak leaf.
- practice: managers rely on past project sizes (the seL4 figure of 20 person-years is the usual anchor)
- math: none seen
- mark: own
- source: S2, S1

## Impressions
- The three surveys (S1, S2, S3) agree that the tools can prove things and the limit is the human cost around them: maintenance, specifications, steering the automation, and expertise. That means the strongest leaves are about proof change (repair) and partial verification, which are design questions with mathematics behind them, and not about adding another guarantee to a working tool.
- Surprise against my prior belief: I expected proof effort to be the main complaint. S1 says specification writing is an earlier point of failure and proof maintenance is a larger barrier than most of the literature admits.
- Where a theorem would look decisive: partial verification with a guarantee against arbitrary unverified context (leaf 2), and repair of proofs under classes of program edits (leaf 1). Where it would not: cost estimation, accessibility, and gradual typing's slowdown may be engineering.
- The vericoding results (S5) say the capability is moving fast through model progress; a mathematical result is least likely to be decisive there, and the benchmark's weak specs show the specification problem remains.

## Not covered
Static analysis in industrial practice (Infer, Astrée) beyond what S2 mentions; refinement types and dependent types in everyday languages; testing theory (when a test suite is enough), property-based testing and fuzzing; termination and liveness proofs; model checking of protocols; probabilistic programming semantics. I did not read the chapters of S3 on automation, organisation and reuse in full, nor the cost-estimation section.
