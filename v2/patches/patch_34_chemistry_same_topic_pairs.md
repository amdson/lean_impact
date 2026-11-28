# Patch 34: open result leaves paired with value leaves of the same chemistry topic

Written 28 November 2026 by patch worker H (Opus), in the form of patch 30 (form P).

**Form:** for seven single-topic chemistry units that have both a result note and a value note (mass spectrometry, chromatography and separations, flow chemistry and automated synthesis, thermodynamics and phase equilibria, inorganic and solid-state synthesis, crystallography and diffraction, electrochemistry), I listed every result leaf that is not proven (about 70) and every value leaf (about 85) from the csv files, and paired those where the open result is what the capability lacks. For each pair kept I read both leaf sections in full in the notes, and ran one search for each pair rated mid or higher.

**What was read:** csv statements of all listed leaves; full note sections for the eight leaves of the four pairs written up, and for the three lower pairs listed at the end. **Not read:** the papers behind the leaves. Electrochemistry gave no pair worth keeping: its open results are physics of interfaces (constant-potential simulation, already linked as L-045; nucleation; transport), and its designed-model values (a voltage waveform that reads several species, an impedance scheme that fixes one model) have no result leaf in the unit.

**Method:** two web searches, summaries only. Each result is "open" on the word of the worker who wrote the leaf plus one search. Nothing is verified. Ratings are mine.

## Pairs written up, in my order

### H-7. Isolation-window schedules for mixed-spectrum proteomics designed as a code, with a proof that the mixtures can be separated again

- **Value leaf:** V-1058 (fragmentation of many peptides at once with a selection scheme designed as a code). **Result leaf:** RP-1875 (open: window schedules with a proved decodability guarantee for at most m peptides per window under a stated noise model).
- **Story:** in data-independent acquisition the mass spectrometer fragments every peptide in a mass window together, so each spectrum is a sum of several peptides' fragments. That gives reproducible quantities but defeats sequencing of unknown peptides. The windows are fixed sliding intervals "chosen for convenience" (value note). The instrument is fully designed: which windows, in which order, in how many cycles. The failure is inside the model: the sum cannot be split when the window pattern does not separate the peptides. The admissible tests are constrained (each window is a contiguous mass interval), which is what makes this a new code-design problem rather than textbook group testing or coin weighing.
- **Target:** a family of interval-window schedules over several cycles, with a theorem that any spectrum mixture of at most m precursors per window is uniquely and stably demixed under a stated noise model and shared-fragment structure, with the fewest scans per cycle; and a lower bound for interval tests (how much the contiguity costs against unconstrained pooling).
- **Search result:** one search. Overlapping-window schemes with computational demultiplexing exist (Amodei et al. 2019: about a factor of two in precursor selectivity at no loss of scan speed); a 2023 review describes the "presence matrix" linking scans to sub-windows, which is the design matrix; a 2013 conference poster frames decoding as a regularised linear inversion; a 2024 to 2026 arXiv paper builds a de novo sequencer that disentangles multiplexed spectra. No proof of decodability and no code-design theory found.
- **Worth:** speculative. Joins quantification and discovery in one run. Model designed, the theorem carries straight to the instrument.
- **Weak point:** ion statistics may limit separability more than design; and the field may be content with learned decoders (heuristics getting most of the benefit).
- **My rating:** mid-high.

### H-8. Obstacle arrays that sort viruses and vesicles despite diffusion: the geometry that attains the best resolution, and a proof of the limit

- **Value leaf:** V-1044 (continuous separation of nanometre-scale particles by designed obstacle arrays, with sizes and sharpness predicted exactly). **Result leaves:** RP-2004 (open: a transport model with finite Peclet number, crowding and size spread, with provable resolution and throughput bounds and the geometry that attains them), with RP-2002 (diffusion raises the critical size by a factor of 2.1 to 3.4 in one array).
- **Story:** a tilted array of posts displaces particles above a critical size sideways and lets smaller ones zigzag through; at micrometre scale the critical size follows geometry and the devices sort blood cells. Below a few hundred nanometres Brownian motion lets particles hop between flow lanes and the sharp cut becomes a smear. The device is designed (post shape, gap, row shift, flow speed, possibly a time-varying drive); diffusion is well modelled, so the failure is inside the model. Nobody has a bound on the best resolution achievable at a given particle size and throughput, nor the array that reaches it; the source says the understanding was "only heuristic".
- **Target:** for particles of stated size distribution in a periodic post array at Peclet number Pe, a lower bound on the width of the transition between bumped and zigzag particles over all geometries in a stated class, and a geometry (possibly with periodic forcing, which turns the array into a ratchet) attaining it within a constant; extension to crowding.
- **Search result:** no search run (budget kept for the two pairs above); the leaf's source and RP-2002 give the state as of 2007 to 2020, and nanometre-gap arrays separating 20 to 110 nanometre particles were reported around 2016 (from memory). A dated check is needed.
- **Worth:** speculative. Label-free continuous sorting of exosomes and viruses is wanted in diagnostics and gene-therapy manufacturing (from memory, no figure).
- **Weak point:** fabrication of nanometre gaps at scale may be the real limit; and periodic forcing designs may already exist in the Brownian-ratchet literature.
- **My rating:** mid.

### H-9. Statistical overlap theory for designed retention: how far prediction lets a separation beat chance, and the arrangement that does it

- **Value leaf:** V-1040 (a thousand components separated with peak capacity near a thousand, stalled). **Result leaf:** RP-2010 (open: the expected fraction resolved when retention is predicted with error sigma and can be adjusted in k tunable dimensions).
- **Story:** the classical Davis-Giddings theory places peaks at random, and so needs a peak capacity of about 20,000 to resolve 95 percent of 1,000 components. If retention can be predicted and steered by temperature, gradient, solvent and column, peaks need not collide by chance. The question is how prediction error limits the gain. The method (which conditions to run) is designed; retention prediction is fitted, which is the weak point.
- **Target:** the resolved fraction as a function of sigma, k and peak capacity, with matching upper and lower bounds; and the arrangement or choice of conditions that attains it (a packing problem on predicted retention vectors with uncertainty). A related statement: the fewest separate runs under different conditions such that every pair of components is resolved in at least one run, a separating-family design.
- **Search result:** one search. Statistical overlap theory and its dependence on peak-spacing statistics (random against ordered spacing) are well described in trade articles; I found no designed-placement extension and no bound tied to prediction error.
- **Worth:** speculative. The gain would be in metabolomics and environmental analysis where co-elution is the limit.
- **Weak point:** retention is a property of each compound and can be moved only in a few correlated directions, so the design freedom may be small; mass spectrometry already resolves most co-elutions (heuristics and other instruments taking the benefit).
- **My rating:** mid-low.

### H-10. Liquids designed to split into a chosen set of coexisting phases, with a certificate that no unwanted phase is more stable

- **Value leaf:** none in the unit fits; a new capability, programmable multiphase liquids: a mixture of N designed species (for example DNA-based or polymer components with an engineered interaction matrix) that separates into K chosen compartments with chosen compositions, for compartmentalised chemistry, sorting or storage. **Result leaves:** RP-1988 (open: a certificate that a designed interaction matrix makes the target phases globally stable; the design method uses a regularisation heuristic that "proves nothing"), with RP-1987 (designs with more coexisting phases than species exist; random compositions are infeasible when K exceeds N).
- **Story:** the interaction matrix is designed, the model (Flory-Huggins mean field, then a lattice gas) is a stated model, and the failure is inside it: an off-target phase can have lower free energy at the designed point, leaving the targets only metastable. That is the phase-equilibrium form of the owner's model case (a designed assembly that must form one product and nothing else).
- **Target:** a convex or branch-and-bound certificate, computed inside the design loop, that no composition in the N-dimensional simplex has a tangent-plane distance below zero; and a characterisation of the composition sets with K greater than N that are realisable at all.
- **Search result:** no search (budget); the source is 2023 to 2025 design work on many-component mixtures, read by the result worker.
- **Worth:** speculative. Kin of L-004, L-030 and L-169 (certificates that a designed system forms its target), applied to liquids.
- **Weak point:** close to existing links in kind (certificates of a designed target), and the real components (DNA liquids) have interactions that are only approximately pairwise.
- **My rating:** mid.

## Pairs considered and kept low (not written up)

- **RP-2032 (indexing as a closest vector problem) with V-1051 (indexing sparse serial-crystallography patterns with a proved condition):** a natural pair; the target (number of peaks and noise level for unique, found indexing) is a guarantee on a step that works for most patterns.
- **RP-2033 with V-1053 (globally best structure refinement with a certificate):** the obvious pair; a certificate on something that works, with fitted scattering models.
- **RP-822 (no-wait scheduling is hard) with V-1088 (a continuous line with steps of very different speeds):** the value asks for buffer sizes and pump rates with stability, which is fluid-queue theory rather than no-wait scheduling; routine once posed.
- **RP-1757 and RP-821 (a safe opening-to-particle ratio; a blocking guarantee) with V-205 (flow reactors that carry solids):** clogging is granular physics with fitted parameters.
- **RP-1777 (precursor selection on the reaction convex hull) with V-1139 and V-211:** partial rules already in use by autonomous labs, model fitted to computed energies.
- **RP-1865 (string reconstruction from incomplete substring compositions) with V-1059 (sequencing a peptide in no database):** the real obstacle is bonds that do not break, which is physics; recorded here because the pair is exact in form.
- **RP-1878 with V-1061 (single-particle nanomechanical mass sensing):** an estimation bound for a working instrument.

## What I noticed

- The chemistry units are rich in open results that are guarantees for measurement steps that already work (indexing, refinement, peak purity tests). The pairs that survive are the ones where the instrument or device is designed and the theorem would change the design: window schedules, post arrays, interaction matrices.
- Two of the four written-up pairs are code or packing designs under a physical constraint (contiguous mass windows; retention movable in few directions). The constraint is what makes them new.
- The form is cheap and fast but, as patch 30 found, its yield leans to guarantees; I kept seven pairs low for that reason.

## Sources for the searches

- https://mallicklab.stanford.edu/pdfs/2019-Amodei-improving_precursor_selectivity_dataindependent_acquisition.pdf , https://pmc.ncbi.nlm.nih.gov/articles/PMC6445824 , https://pmc.ncbi.nlm.nih.gov/articles/PMC10847697 , https://brendanx-uw1.gs.washington.edu/labkey/files/home/software/Skyline/2013-ASMS-Overlapped-DIA.pdf , https://arxiv.org/html/2411.15684v5 (overlapping windows and demultiplexing)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC2638764 , https://chromatographyonline.com/view/simple-use-statistical-overlap-theory-chromatography , https://chromatographyonline.com/view/perfect-method-iv-controlling-peak-spacing (statistical overlap theory and peak spacing)
