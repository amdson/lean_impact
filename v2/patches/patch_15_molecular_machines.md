# Patch 15 (seeded wide patch): machines that run on fuel, against assembly, polymers and motors

Written 28 November 2026 by patch worker D, in the form of patch 5.

**Seed:** three result leaves about small machines driven by chemical fuel. (1) The universal bound on motor efficiency and precision (RP-392): steadier motion costs more fuel. (2) The designed walker whose best possible run length is bounded but which nobody has constructed (RP-393, the note's own formulation). (3) The exact solution of chain growth one unit at a time (RP-396): a chain grown in one pot is a first-order Markov chain, and the heat it gives off equals the driving force plus the randomness of its sequence. Read together they say: precise molecular action can be bought with fuel at a known price, and the missing things are the constructions that pay that price and no more.

**What was read in full:** the "Result leaves" of `CHEM.nano.result.md` from the reaction-network leaves to the end of the motor leaves, and the first two leaves of `CHEM.soft.result.md`. The titles of all result leaves in the six result notes of my territory. The titles of all value leaves in the nine value notes; then in full the sections for: motors and walkers that do not stall (V-040); molecular robots that sort cargo; motors that pull against a load and are linked into systems (V-525); DNA machines by the gram (V-526); motors that move in step (V-530); sequence-exact polymers (V-046); sequence drift in one pot (V-047); multi-step assembly of prescribed finite structures (V-051); many-part crystals by pathway design (V-189). Patches 4 and 5 in full. Not read: the other sections of the value notes.

**Method:** four searches, summaries only, no page opened. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### A1. A man-made copier: a designed set of molecules that reads a template of any length, makes a separate copy, lets go, and has a proved error rate per position

- **Where it came from:** the chain-growth leaf says a chain grown in one pot can only be a Markov chain: the chemistry of the last unit decides the next, so one pot cannot write an arbitrary sequence. Every sequence-exact polymer made today is made one step at a time by a machine (solid-phase synthesis), or by borrowed enzymes. The value leaf V-046 names "scalable synthesis" as the obstacle. Cells solve it with a copier: a template, and a machine that reads it. The question is whether a copier can be designed from parts whose behaviour follows a written model, with no enzyme.
- **Capability:** information-bearing polymers (and anything that can be hung on them) produced in bulk by copying a few master templates, with each template reused many times. This is the missing half of programmed matter: tile assembly builds shapes, a copier multiplies the programs.
- **Model:** designed. The candidate chemistry is DNA strand displacement, in which the reactions are chosen by writing sequences and the rate model is standard; the copier is a reaction network over a template of length L.
- **Failure:** inside the model, and it is a matter of principle, not of laboratory skill. A good copy sticks to its template more strongly the longer and more accurate it is, so the template is never freed ("product inhibition"). A copy that has let go keeps no bonds to the template, so its accuracy has to be paid for entirely in fuel; the minimum price is known. No mechanism is known that pays it for a long template.
- **Target:** a reaction network built only from stated primitive reactions that, for a template of any length L, (a) releases a full-length copy and returns the template unchanged, (b) has error per position below a stated e, with a proved bound, (c) uses fuel per position within a constant of the thermodynamic minimum for that e, and (d) finishes in time polynomial in L. Or a proof that the stated primitives cannot do it, which would say which new primitive is needed.
- **Search result:** the theory of what copying must cost exists and is recent (Ouldridge, ten Wolde, Poulton and others, 2017 to 2022): accuracy on a released copy must be paid in fuel; edge effects dominate for short copies; "product inhibition prevents reliable template copying" in the simple models, and a "minimal mechanism" for repeated copying of length-controlled chains is proposed in a coarse model. In the laboratory, enzyme-free copying has been shown for two-unit products (dimers) with weak product inhibition (reported as Nature Chemistry 2025 in a conference abstract; not confirmed by me). I found no construction for arbitrary length with a proved error rate.
- **Worth:** speculative, and I think large in the owner's sense: a new object, bottom-up, in a designed chemistry, where the stop is a missing mechanism. A guess.
- **Weak point:** one research group is working directly toward this, so it is not neglected, and the step from dimers to long chains may turn out to be laboratory work once the mechanism is on paper. Speed of strand displacement (hours) limits bulk use even if it works.
- **Kin:** L-001 (proved error rate for tiles), L-003 (DNA logic, graded "too biophysics experiment bottlenecked": the same risk applies here), V-046, RP-396.

### A2. Staged assembly with no robot: a chemical sequencer in one pot that releases each stage's parts only when the stage before has finished

- **Where it came from:** patch 4's best candidate (L-085) keeps a robot and many containers. The motor leaves say timing precision can be bought with fuel. So: can the stage order be run by chemistry in a single pot? A theory model for exactly this exists and has not travelled: "step-wise assembly", where sets of parts are added to one pot one after another and a constant number of part types suffices (Reif 1999; Manuch and others about 2012; from memory, unchecked).
- **Capability:** large addressable structures from a small kit of bonds, made by mixing everything once and waiting. No liquid handling, so the process can run in a droplet, a gel or a cell-sized compartment, in parallel in millions of compartments.
- **Model:** designed (parts, their protecting groups, and a timer network that removes the protection in order).
- **Failure:** inside the model. In one pot there are no separate containers, so the same bond type cannot be reused safely by two sub-assemblies growing at the same time; earlier-stage parts that are left over meet later-stage parts; and timers have jitter, so a stage can start before the last one is complete.
- **Target:** (a) how many bond types one-pot timed release needs to build any shape of n units, against the constant that containers allow: a separation or an equivalence; (b) a sequencer in which finishing a stage is itself the trigger for the next (the last part to attach releases the key), with a proved final yield given leftover parts and timing error.
- **Search result:** the laboratory pieces exist: strand-displacement timer circuits (2017) and a circuit that releases DNA outputs in a programmed order, proposed by its authors for "multistage assembly of a target nanostructure" (Schulman group, 2020). The search found "no results on a formal theory of staged assembly without mixing" and no completion-triggered scheme with a yield statement.
- **Worth:** speculative. It removes the one piece of top-down equipment from the most practical assembly route. A guess.
- **Weak point:** close kin of L-085, which the owner has not yet graded, and the owner called seeded assembly "very similar to prior ideas"; this may read the same way. The bond-count question (a) could have a quick negative answer.
- **Kin:** L-085, L-078, V-051, RP-370, T-P14.

### A3. A molecular clock that ticks as steadily as its fuel allows, so that many machines in solution can be run in step

- **Where it came from:** V-530 and V-525 quote a review (Aprahamian) that says man-made machines in solution stay "toys" until they are synchronised, and lists "molecular clocks" as undone. The seed gives the price list: the number of ticks a chemical clock stays in phase is bounded by the fuel burnt per tick and by the number of states in its cycle.
- **Capability:** a shared time signal inside a solution: pumps that push together, assembly steps that happen in order (A2), computation in clocked steps.
- **Model:** designed (a reaction network of N species; the clock is its cycle).
- **Failure:** inside the model. With finite numbers of molecules every chemical oscillator loses phase; real ones are far from the limit.
- **Target:** for each N, a reaction network using only two-molecule reactions whose number of in-phase ticks meets the bound for N states and for its fuel use; and a coupling rule under which a population of such clocks, or of machines driven by one clock, stays locked with a proved bound on slip.
- **Search result:** the bounds are established or conjectured with strong evidence (Barato and Seifert 2017; "universal minimal cost of coherent biochemical oscillations", 2021): fuel per tick at least about 4 pi squared times the number of in-phase ticks (in units of thermal energy). Reviews say models of real oscillators never come "within an order of magnitude of the bound", and the natural clock protein is many orders below. Uniform rates and more steps per cycle approach the bound in idealised single-cycle models. The search returned nothing on a designed chemical clock built to meet the bound or on clocking man-made machines.
- **Worth:** speculative, moderate. A component, not a capability by itself.
- **Weak point:** the optimal idealised cycle (a ring with uniform one-way rates) is already known; the open part is doing it with realistic two-molecule reactions and many copies, which may be modest mathematics. Synthetic machine chemistry, not theory, may be the real limit.
- **Kin:** V-530, V-525, RP-392, A2.

### A4. A walker that stays on its track: run length that grows exponentially with fuel spent per step

- **Where it came from:** RP-393 paired with V-040, as patch 4 suggested.
- **Target:** a two-legged walker design, as a reaction network on a track, in which a step is taken only after the front leg is checked as bound, with a proved bound "probability of falling off per step is at most e" at a fuel cost of order log(1/e) per step and without destroying the track; and the matching lower bound.
- **Search result:** no theory of a processivity limit for DNA walkers turned up, and no use of the precision-cost bounds. Experiments: walkers that leave the track intact manage a few to a few tens of steps; rolling particles that burn the track reach about 200 steps and 3 micrometres (2025).
- **Worth:** small to moderate. The value leaf itself rates the worth "small" for the sorting robots.
- **Weak point:** leg coordination is understood qualitatively from natural motors; this may be laboratory work.
- **Kin:** V-040, RP-393.

## Considered and not written up

- **Design rule for pumps and ratchets (V-525):** which reaction networks give directed motion is already known in the field (the direction is set by a ratio of rate constants around the cycle, "kinetic asymmetry"; from memory). What is missing is chemistry that sets those rates.
- **Feed schedules for sequence control in one pot (V-047, RP-396):** every chain sees the same feed history, so a programmed feed writes the same blurred pattern on all chains; the blur grows as the square root of chain length and no schedule removes it. A clear "no" for exact sequences, which is what pointed to A1.
- **Cargo-sorting robots with proved correctness:** random-walk sorting has been shown and analysed (from memory); worth small.
- **DNA machines by the gram (V-526):** the note's own correction says the review blames stability, loading and cost, not assembly error.
- **Leak-robust reaction networks (RP-389), fast molecular decision (leader election):** patch 4 set RP-389 aside on the owner's grade of L-003; I did not find a new use for leader election that seeded growth does not already cover.

## What I noticed

- The seed worked as a "price list". Each candidate is the same sentence: a bound says what precision costs, and the construction that meets it is missing. The copier (A1) is the case where the missing construction is a whole new kind of object.
- The feed-schedule "no" and the copier "yes" came from the same leaf (RP-396): the theorem that one pot gives only Markov chains is exactly why a template is needed.
- All four candidates sit in DNA chemistry, where the owner's earlier grade "too biophysics experiment bottlenecked" (L-003) is a standing risk. A1 is the one I would defend against it, because the search found the obstacle stated as a matter of principle in the theory papers.

## Sources for the searches

- https://ar5iv.labs.arxiv.org/html/2005.11255 , https://ar5iv.labs.arxiv.org/html/2111.04164 , https://amolf.nl/publications/minimal-mechanism-for-cyclic-templating-of-length-controlled-copolymers-under-isothermal-conditions , https://www.biorxiv.org/content/10.1101/2023.08.23.554302.full.pdf , https://cordis.europa.eu/project/id/851910/reporting (copying)
- https://schulmanlab.jhu.edu/wp-content/uploads/2020/05/Programming-the-Sequential-Release-of-DNA.pdf , https://pubs.rsc.org/en/content/articlepdf/2017/sc/c7sc00646b , https://pmc.ncbi.nlm.nih.gov/articles/PMC8390752 (timed release)
- https://arxiv.org/pdf/1701.05848 , https://arxiv.org/pdf/2112.01607 , https://ar5iv.labs.arxiv.org/html/1901.00548 , https://pmc.ncbi.nlm.nih.gov/articles/PMC6544898 (clock precision)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7301628 , https://pmc.ncbi.nlm.nih.gov/articles/PMC3470906 , https://ideas.repec.org/a/nat/natcom/v16y2025i1d10.1038_s41467-025-56036-0.html (walkers)
