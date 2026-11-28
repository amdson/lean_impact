# CHEM.physical.computational-spectroscopy: Computational spectroscopy (value pass)

## Before reading
Computational spectroscopy covers two directions. Forward: from a molecule (and its solvent and motion) compute the spectrum an instrument would record: infrared, Raman, ultraviolet, nuclear magnetic resonance (NMR) shifts and couplings, and mass-spectrometer fragment patterns. Inverse: from a recorded spectrum recover the molecule, the mixture or the motion. A third strand, closer to design, is the spectrometer itself: which pulses and which measurement sequence to use. What the field builds and runs: quantum-chemical and machine-learning spectrum predictors, structure-elucidation programs, spectral libraries, and optimised pulse sequences. Already held for this unit (V-203): spectra of large flexible molecules in solution that match experiment without fitting. This pass asks different things: (a) identification of molecules that are in no library; (b) predictors of mass-spectrometer fragmentation for any structure; (c) pulses and whole experiments designed by optimal control; (d) demixing of crowded spectra; (e) conformational ensembles of flexible molecules from NMR with a stated uncertainty. Stalled or lab-only items I could think of before searching: de novo structure from 1D NMR (intractable by counting, since the number of candidate structures is astronomically large); mass-spectrometry "dark matter" (most peaks in metabolomics stay unidentified); NMR pulse sequences designed by optimal control (they work for simple spin systems; complete experiments are still hand craft); hyperpolarised NMR for any molecule; coherent control of reactions with light (see photochemistry, where the same mathematics fails for large molecules). Where the money or welfare lies: knowing what is in a sample (medicines, natural products, metabolites, forensics, environment), and faster, more sensitive instruments. I am not ranking by market size.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5192452/fullTextXML (Wishart et al., "Current and Future Perspectives on the Structural Identification of Small Molecules in Biological Systems", Metabolites 2016) | read in full: no (read the abstract, the introduction opening and the whole Future Perspectives section; the survey of individual methods was skipped) | The authors say identification is tied to instrument sensitivity, library size and the skill of the scientist; NMR identifies 90 to 100 percent of compounds in simple fluids but only 50 to 60 percent in crowded ones; for liquid chromatography mass spectrometry only 4 to 5 percent of peaks are identified; each ten-fold gain in sensitivity roughly doubles the number of unknowns; the largest NMR libraries hold fewer than 900 compounds and the largest MS/MS libraries fewer than 20,000; about 1000 reference compounds cost more than 600,000 dollars and two years; collecting spectra may fix NMR unknowns but MS unknowns "will likely persist" and need "sophisticated computational methods that can predict or interpret MS/MS and EI-MS spectra" from known structures (more than 300,000 natural products and 60 million synthetic compounds are described). Mixed: data and cost for NMR, a method gap for MS. | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9722809/fullTextXML (de Jonge et al., "Good practices and recommendations for using and benchmarking computational metabolomics metabolite annotation tools", Metabolomics 2022) | read in full: no (read the abstract and the whole benchmarking conclusions and overall conclusions; skipped the tool-by-tool sections) | The authors say only about 10 percent of molecules are annotated on average; the most reliable methods search a database and "the reach of these methods is limited to the covered chemical space"; only a fraction of chemical space is covered so representative databases of experimental MS/MS are practically impossible; no gold standard exists for building a test set or scoring a method. Data coverage and evaluation. | new leaves: 2
- S3 | https://arxiv.org/html/2512.18531v2 (Hu et al., "Pushing the limits of one-dimensional NMR spectroscopy for automated structure elucidation using artificial intelligence", v2 June 2026) | read in full: no (read abstract, introduction, the model overview, the first results section and the whole conclusion; skipped the supplement and later results) | The authors say determining a structure of up to 40 heavy atoms from 1D proton and carbon NMR alone looked intractable (the space of candidate structures is astronomically large); their transformer gets the right molecule in the top 15 guesses for 60.4 percent of simulated spectra; zero-shot on experimental spectra it scores 0.0 percent, and after fine-tuning on only 50 experimental spectra 21.5 percent; public high-quality experimental data are sparse (only 100 matching spectra in the BMRB data bank); stereochemistry and the simulation-to-experiment gap remain open. This overturned my belief that de novo structure from 1D NMR was out of reach; the claim is for simulated spectra and a small experimental test of 25 spectra. | new leaves: 2
- S4 | https://arxiv.org/pdf/1209.0134 (Nimbalkar, Glaser et al., "The Fantastic Four: a plug 'n' play set of optimal control pulses for enhancing NMR spectroscopy", J. Magn. Reson. 2012) | read in full: no (read abstract, introduction and conclusion, plus the pulse-selection protocol; skipped the experiments) | The authors say rectangular pulses are limited by radio-frequency amplitude and by offset range at high fields, replacing a pulse in a sequence by a longer shaped one normally needs a redesign because multi-pulse sequences are "masterpieces of timing", and so they built shaped pulses of the same 1 ms duration as drop-in replacements; they work for small and medium molecules where relaxation during the pulse is negligible, at 600 MHz. Pulse-level design works; whole sequences remain hand work. | new leaves: 2
- S5 | WebSearch summary only (NMR structure elucidation by deep learning; open problems) | read in full: no (search summary) | The summary lists: two-dimensional spectra are hard to tokenise for language models; simulated versus experimental performance gap; "both generative and traditional approaches fail to reliably bridge NMR spectra with novel, chemically valid structures under practical conditions" (NMR-Solver preprint). | new leaves: 0

## Value leaves
### V: Identification of a molecule that is in no library, from its NMR and mass spectra, on real instrument data, with a stated confidence
- topic: CHEM.physical.computational-spectroscopy
- wants: natural-product chemists; metabolomics, forensic and environmental laboratories
- state: works at toy scale
- worth: speculative: S1 says "dark matter" hides most of the molecules seen in untargeted studies, and each tenfold gain in instrument sensitivity doubles the unidentified count
- model: fitted
- obstacles: S3 gets 60.4 percent of simulated cases within 15 guesses but 0.0 percent zero-shot on real spectra, and 21.5 percent after tuning on 50 real spectra; stereochemistry open. S1 and S2 attribute the rest to library coverage and missing prediction methods. A model question (a faithful spectrum simulator including solvent, conformers and instrument noise) plus data scarcity.
- practice: expert interpretation with library matching; fragment-based search programs
- math: a calibration result for set-valued predictions (guesses with coverage guarantee) under shift from simulated to real data; none seen
- mark: in source
- source: S3

### V: A fragmentation-pattern predictor (MS/MS and electron-impact) for any structure, including classes unseen in training, replacing the need to buy reference compounds
- topic: CHEM.physical.computational-spectroscopy
- wants: metabolomics and natural-product laboratories
- state: works at toy scale
- worth: speculative: S1 estimates acquiring spectra for 20,000 reference compounds would cost millions of dollars and decades; predicting spectra for known structures is the alternative
- model: fitted
- obstacles: S1 says solving the unknown-unknowns problem for MS "will require greater intellectual effort than brute-force" collection and calls for predictors; S2 says the reliable methods are database searches limited to covered chemical space and trained models are biased to certain classes and mass ranges. A method question; first-principles fragmentation simulation exists but is slow (from memory, not in these sources).
- practice: database search; trained models for covered classes
- math: none seen; a statement of which fragmentation rules are universal would help
- mark: in source
- source: S1

### V: A valid false-discovery rate for small-molecule annotation, so that each identification carries an honest probability of being wrong
- topic: CHEM.physical.computational-spectroscopy
- wants: metabolomics and environmental screening laboratories
- state: stalled
- worth: speculative: S2 gives about 10 percent annotation rate and no standard for judging tools; a stated error rate lets results be combined across studies
- model: fitted
- obstacles: S2 says no gold standard for test sets or metrics exists and performance depends on mass range and chemical class. In protein mass spectrometry a decoy-based error rate (searching against shuffled sequences) is standard from memory; for small molecules no one knows what a decoy is. Design question.
- practice: scores and thresholds chosen by tool authors; benchmarks on stratified test sets recommended by S2
- math: a decoy construction for molecules with a proof that decoy hits estimate false hits; or a conformal-prediction coverage guarantee for annotation
- mark: own
- source: S2

### V: Optimal-control radio-frequency pulses that work on large, fast-relaxing molecules and at the highest magnetic fields
- topic: CHEM.physical.computational-spectroscopy
- wants: NMR users working on proteins and other large molecules
- state: works at toy scale
- worth: speculative: pulses that cover the whole spectral range at 1.2 GHz would restore experiments that fail today; the 2012 set of drop-in pulses worked for small and medium molecules
- model: designed
- obstacles: S4 says amplitude is limited in practice and cannot grow with the bandwidth needed at higher fields; its 1 ms pulses suit molecules where relaxation during the pulse is negligible. For large molecules relaxation during a long pulse spoils it. A design question (a trade-off between pulse length, bandwidth and relaxation) with a mathematical form.
- practice: the drop-in pulses, and the usual practice of several experiments over split spectral regions
- math: speed-limit bounds for pulses with bounded amplitude on spins with relaxation and spread of offsets; a statement of the best fidelity achievable at a given length
- mark: in source
- source: S4

### V: Complete multi-pulse NMR experiments generated by computer for a stated goal (correlate these nuclei, separate this overlap) rather than built by hand
- topic: CHEM.physical.computational-spectroscopy
- wants: NMR methods developers; laboratories with hard samples
- state: works at toy scale
- worth: speculative: S4 says multi-pulse sequences are hand-crafted "masterpieces of timing", and that replacing a pulse needs redesign; a generator would make new experiments on demand
- model: designed
- obstacles: S4 only replaces single pulses one-to-one to avoid redesign. Optimal control exists for small spin systems; the search over whole sequences with delays and phase cycles for coupled spin networks of ten or more spins is a design problem. Design question; little experiment once working.
- practice: handbook experiments (HSQC, HMBC) with new variants designed by experts
- math: optimal control over spin systems with many couplings, with a bound on information per unit time (a Cramer-Rao type bound for experiments)
- mark: own
- source: S4

### V: Crowded spectra of mixtures (urine, environmental samples) unmixed so that every component above the detection limit is identified, with uncertainty
- topic: CHEM.physical.computational-spectroscopy
- wants: clinical, environmental and food laboratories
- state: works at cost
- worth: speculative: S1 reports 50 to 60 percent identification in crowded NMR samples against 90 to 100 percent in simple ones
- model: fitted
- obstacles: S1 attributes it to overlap of peaks and library size; fixing library size is data collection. The unmixing algorithm with recovery guarantee when some components are not in the library is a design question.
- practice: library fitting by software, then expert review
- math: sparse recovery of a mixture from a library plus an unknown remainder, with conditions under which recovery is exact; known for ideal libraries, not for libraries with shifted peaks
- mark: in source
- source: S1

### V: Conformational ensembles of a flexible molecule from NMR data, with a stated set of ensembles consistent with the data
- topic: CHEM.physical.computational-spectroscopy
- wants: structural chemists; drug chemists studying flexible molecules
- state: works at toy scale
- worth: speculative: a molecule that changes shape in solution is described by many structures; data fit many different ensembles
- model: fitted
- obstacles: this is my own proposal; the held leaf V-203 asks for the forward spectrum without fitting, this is the inverse. The problem is not well posed because many ensembles give the same averages. Design question (what additional data make the answer unique or bound the range).
- practice: reweight computed ensembles to fit data (maximum-entropy methods, from memory)
- math: identifiability and uncertainty bounds for ensembles from averaged observables
- mark: own
- source: prior

### V: Hyperpolarisation of any dissolved molecule in seconds with cheap equipment, to reach nanomolar detection by NMR
- topic: CHEM.physical.computational-spectroscopy
- wants: metabolomics and chemical-analysis laboratories
- state: works at toy scale
- worth: speculative: S1 notes dynamic nuclear polarisation and parahydrogen methods may push NMR to nanomolar levels
- model: designed
- obstacles: S1 lists the methods as developments to come; the barrier is chemistry and instruments (transfer of spin order to arbitrary molecules), mostly physics and chemistry. Weak for this search.
- practice: dissolution DNP and SABRE for selected molecules
- math: none seen
- mark: in source
- source: S1

## Impressions
This unit divides cleanly. In the forward direction (predict a spectrum from a molecule) and in the inverse direction for single molecules, the field's own diagnosis is data and coverage; mathematics helps mainly with calibration and error statements (annotation false-discovery rate, coverage guarantees for structure guesses). In instrument design the object is a pulse or an experiment, and here the optimal-control approach works well, which contrasts with the same method for lasers acting on molecules (see photochemistry): spins are simple systems and models are accurate. Pages overturned two beliefs of mine: structure from 1D NMR alone is no longer plainly intractable on simulated data (S3), though real spectra are a different matter; and S1's claim that gains in sensitivity increase the unidentified count was not what I expected. Mathematics would clearly not help with the cost of acquiring reference spectra or with hyperpolarisation chemistry.

## Not covered
Infrared and Raman prediction in condensed phase (held V-203); X-ray absorption spectra; electron paramagnetic resonance; two-dimensional electronic spectroscopy; quantum-computer spectroscopy; the arXiv papers on 2D NMR structure elucidation (DiSE, 2510.26231; NMR-Solver, 2509.00640), the MS/MS de novo generation paper (2510.23746) and the LLM mass-spectra study (2601.06289), all seen only in listings or search summaries.
