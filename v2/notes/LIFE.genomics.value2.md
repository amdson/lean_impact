# LIFE.genomics: Genetics and genomics (value pass)

## Before reading
This subfield designs the algorithms that turn raw DNA sequencing output into knowledge: putting millions of short or long fragments of DNA back together into a genome (assembly), finding where one person's DNA differs from a reference (variant calling), drawing the family tree of genes or species (phylogenetics), linking DNA differences to disease and predicting disease risk from them (association studies and polygenic scores), reading DNA from the electrical or optical signal of a sequencing machine (base-calling), and the statistics of how DNA varies across populations. Money and welfare: genome-guided diagnosis of rare disease and cancer, crop and livestock breeding, tracking pathogens by their family tree, and risk prediction for common diseases. From memory, the stalled or toy-scale capabilities are: a complete, error-free assembly of any genome including repeats and many-copy chromosome sets; complete assembly of the many species in a soil or gut sample; a reference that holds the whole variation of a species instead of one individual; evolutionary trees for hundreds of thousands of species with a guarantee; risk scores that work as well in every ancestry; base-calling that reads repeated letters exactly; calling large DNA rearrangements reliably.

## Sources
- S1 | https://arxiv.org/pdf/2308.07877 (Li and Durbin 2023, Genome assembly in the telomere-to-telomere era) | read in full: the whole "Challenges in de novo sequence assembly" section (theoretical, practical, beyond-diploid) and the Conclusions and Outlook; the algorithm sections skimmed | the authors say mainstream assemblers "heavily rely on hand tuned heuristics that do not have a solid theoretical foundation"; removing reads contained in longer reads is "the Achilles' heel" and "an open and critical problem"; the most recent gains came from better data and "algorithm improvement alone may not reliably resolve all assembly gaps"; experimental coverage biases cause over 25 percent of assembly gaps in one study; polyploid, cancer and metagenome assembly have no satisfactory solution. Mixed: a design question for the first three, experiment for the coverage gaps | new leaves: 4
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12722059/fullTextXML (Bao and Weigel 2025, Complexity welcome: pangenome graphs for comprehensive population genomics, Quantitative Plant Biology) | read in full: the Conclusion and perspectives section in full; the introduction and tool sections skimmed (about 85 000 characters of text fetched) | graph construction tools are "sensitive to input order" and discard sequences that diverge from the reference, or else need resources impractical for hundreds of genomes; a common mapping tool downsamples to 64 haplotypes; benchmarks exist for only a few people; the biallelic (two-versions-only) model blocks population genetic theory for structural variants; no tool to view or analyse functional data on graphs. Design questions mostly, benchmark data a second cause | new leaves: 3
- S3 | https://arxiv.org/pdf/1904.02600 (Molloy and Warnow 2019, Large-scale species tree estimation) | read in full: abstract and introduction, the sections on maximum likelihood on multi-locus data (4.1) and the divide-and-conquer sections skimmed, and the Future Directions section in full | most problems are NP-hard (no efficient exact method is known); the common concatenated likelihood method "can be positively misleading" when different genes have different histories; summary methods scale but need accurate gene trees; divide-and-conquer tree-merging methods "are in their very early stages". A mathematics and algorithm question | new leaves: 2
- S4 | https://arxiv.org/pdf/2605.23164 (Kleman, Lin, Gignoux and Zaidi 2026, Tread lightly interpreting group differences in genetic risk) | read in full: introduction, the section on promises and limitations, the passage on causes of poor transfer and ancestry calibration, and the conclusion; the figures and the group-difference debate sections skimmed | polygenic score accuracy "degrades with the genetic distance from the training population"; arrays and imputation panels tag causal variants unequally; residual population structure inflates differences; standard scores assume effects add up; the usual ancestry calibration rests on unjustified assumptions and can erase real differences (skin pigmentation is the example). Statistics and design, plus data diversity (experiment and cost) | new leaves: 1
- S5 | search summaries only (nanopore assembly bottlenecks arXiv 1711.08774; Genome Biology 2018 nanopore basecalling review; 2023 basecaller benchmark; 2021 methylation-calling comparison) | read in full: no (search summary) | exact lengths of repeated-letter stretches are hard to read from nanopore signal, so deletions dominate errors; some error is in the raw signal and some in the translation to letters; no standard benchmark for base-callers | new leaves: 1
- S6 | search summaries only (pangenome review search results; maximum likelihood tree search sources; polygenic portability reviews) | read in full: no (search summary) | consistent with S2, S3, S4 | new leaves: 0

## Value leaves
### V: A genome assembler that returns a complete, correct chromosome-by-chromosome genome of a person or animal from one ordinary kind of sequencing run, with no manual repair
- topic: LIFE.genomics.sequence-alignment-and-assembly
- wants: clinical genetics (rare-disease diagnosis needs repeat regions and structural changes), breeders, conservation projects; sequencing laboratories that today pay for several data types and human curators
- state: works at cost
- worth: speculative: a complete assembly per individual removes the reference-genome blind spots (centromeres, repeats); human sequencing market in the tens of billions of dollars a year, and the assembly step is one of its remaining manual costs
- model: designed
- obstacles: Li and Durbin say assemblers "heavily rely on hand tuned heuristics" without solid theory, and that without trios (parent data) they struggle to separate acrocentric chromosomes and sex chromosomes, which human curators fix by inspecting maps (S1; design question). They also say the recent gains came from better data, and "algorithm improvement alone may not reliably resolve all assembly gaps"; coverage dips of the machines cause over 25 percent of gaps in one study (S1; experiment/physics obstacle). So the design obstacle is real but not the only one
- practice: the best pipelines combine long accurate reads, ultra-long reads and chromosome-contact data, then a curator checks and fixes; works for some chromosomes of diploid mammals
- math: a theory of when a set of reads with given length, error and coverage determines the genome uniquely (including the repeat and haplotype structure), with an algorithm that provably reaches it when the data allow and says which regions are ambiguous when not
- mark: in source
- source: S1

### V: A way to build an assembly without throwing away reads that lie inside longer reads, so that no assembly gaps arise from that step
- topic: LIFE.genomics.sequence-alignment-and-assembly
- wants: assembler developers; every project that assembles with long reads
- state: stalled
- worth: speculative: closes a known source of gaps in otherwise contiguous assemblies; small in money but clean and specific
- model: designed
- obstacles: Li and Durbin call containment removal "the Achilles' heel of overlap-based assembly algorithms" and "an open and critical problem"; a rescue heuristic in one assembler "works in simple cases but is not always reliable" (S1). Design/mathematics question
- practice: heuristic rescue of contained reads in one assembler
- math: an overlap-graph formulation that keeps contained reads consistently with a proof that the genome path is recovered for reads of variable length under stated error rates
- mark: in source
- source: S1

### V: A single assembly method that combines several k-mer lengths smoothly, with a guarantee, in place of the present collection of tuned heuristics
- topic: LIFE.genomics.sequence-alignment-and-assembly
- wants: assembler developers; groups assembling hard genomes
- state: stalled
- worth: speculative: underlies the first leaf; the authors say they would like "a new assembly paradigm to combine different length scales more smoothly"
- model: designed
- obstacles: modern graph assemblers use a different word length in different parts of the graph and "resort to heuristics ... not governed by solid theory" (S1). Design question
- practice: multi-length graph assemblers tuned on benchmark genomes
- math: a graph data structure whose resolution varies by region, with a theorem that the assembly is the same whichever set of lengths is chosen, up to a stated loss
- mark: in source
- source: S1

### V: Assembly of chromosome-set-rich genomes (polyploid crops and cancer genomes with a changing number of copies) from ordinary data
- topic: LIFE.genomics.sequence-alignment-and-assembly
- wants: potato, wheat, sugarcane and strawberry breeders; cancer genomics
- state: works at toy scale
- worth: speculative: polyploid crops include several staple foods, and breeding gain depends on knowing which version of each gene a plant carries; cancer genome structure guides therapy
- model: designed
- obstacles: the authors state "we do not have a satisfactory solution for polyploid genomes"; two potato assemblies used single-cell data or genetic maps, "not methods that can be deployed at scale"; cancer genomes with changing ploidy are "even harder"; they believe the needed information is present in common data types in principle (S1; algorithm design)
- practice: phasing with special extra data sets, custom per species
- math: a statement of when copies of a chromosome that differ in few places can be separated from long reads, with a phasing algorithm that is optimal in that regime
- mark: in source
- source: S1

### V: Complete assembly of every genome in a mixed sample from soil, gut or sea water
- topic: LIFE.genomics.sequence-alignment-and-assembly
- wants: microbiome medicine, agriculture, environmental monitoring, discovery of enzymes and antibiotics
- state: works at toy scale
- worth: speculative: microbiome-based diagnostics and drug discovery; the capability is mostly limited today by the many species at very different abundances
- model: designed
- obstacles: dedicated tools close up to a few hundred bacterial genomes but still miss species seen by other methods, and "there is still a long way to go" (S1; mixed: design, plus depth of sequencing which is cost)
- practice: bin and assemble, then check by 16S or k-mer profiles
- math: coverage and repeat conditions under which each member genome is recoverable, as a function of abundance and shared sequence
- mark: in source
- source: S1

### V: A reference that holds the variation of a whole species (a pangenome graph) which can be built from hundreds of genomes, whatever the order of input, without discarding divergent sequences
- topic: LIFE.genomics.sequence-alignment-and-assembly
- wants: human medicine (reference bias hides variants in people far from the single reference), crop breeders, population geneticists
- state: works at cost
- worth: speculative: a search summary of a 2025 review (not read in full) says graph references raise sensitivity for complex structural variants by 10 to 40 percent in clinical settings; the human reference serves billions of tests
- model: designed
- obstacles: the iterative builder "is sensitive to input order" and drops sequences diverging from the reference; the all-against-all builder is "impractical" for hundreds of genomes; the common mapper downsamples to 64 haplotypes (S2; design and algorithm questions)
- practice: build graphs from tens of genomes, choose the input order by hand, downsample haplotypes at mapping
- math: a graph-construction method that produces a canonical graph (independent of input order) with a stated quality measure, and mapping whose cost grows slowly with the number of haplotypes
- mark: in source
- source: S2

### V: Association testing and population-genetic models that handle structural variants with many alleles, not two
- topic: LIFE.genomics.population-and-statistical-genetics
- wants: researchers linking structural variation to disease and crop traits
- state: stalled
- worth: speculative: pangenome studies show extra variation captures heritability missed by single-letter models; much of the missing signal is expected to sit in structural variants
- model: fitted
- obstacles: the field keeps the two-version (biallelic) assumption, which "restricts the development of population genetic theory", and the assumption causes confounding when a locus has many alleles (S2; mathematics question)
- practice: structural variants are coded as present or absent and tested like single letters
- math: a population-genetic model with nested and multi-allelic variants (insertions inside insertions, repeat-length alleles) with test statistics whose error rate is controlled
- mark: in source
- source: S2

### V: Evolutionary trees for hundreds of thousands of species from many genes that carry a statistical guarantee when different genes have different histories
- topic: LIFE.genomics.phylogenetics
- wants: biodiversity and conservation science (tree-of-life projects), pathogen tracking, comparative genomics in medicine and agriculture
- state: works at cost
- worth: speculative: the tree underlies every comparative claim from drug target transfer between species to outbreak origin
- model: designed
- obstacles: most formulations are NP-hard; the standard concatenation-plus-likelihood method "can be positively misleading" when genes disagree; fast summary methods need accurate gene trees; the divide-and-conquer tree-merging methods that let accurate methods scale "are in their very early stages" (S3; mathematics and algorithm design, not physics)
- practice: users run heuristics (RAxML and its relatives, ASTRAL) for weeks on a cluster and compare several methods
- math: a divide-and-conquer scheme with a proof that the merged tree is as accurate as the whole-data method, with running time polynomial in the number of species
- mark: in source
- source: S3

### V: A tree search that comes with a certificate bounding how far its likelihood is from the best possible tree
- topic: LIFE.genomics.phylogenetics
- wants: everyone who publishes a tree; epidemiologists using trees for outbreak decisions
- state: works at toy scale
- worth: speculative: it would let users know whether more computing time is worthwhile or whether the tree is already near-best
- model: designed
- obstacles: maximum likelihood tree search is NP-hard and heuristic searches "can stall" in local optima, with no known measure of distance to the optimum on big data (S3 states the NP-hardness and that the common fast tool does not find an optimal solution; the certificate idea is my own, with search-result support for local optima)
- practice: several random starts, stop when results agree (works on strong-signal data)
- math: a computable upper bound on the likelihood of any tree for a given alignment (a relaxation), tight enough to be useful
- mark: own
- source: S3

### V: Risk prediction from DNA that is as accurate for people of any ancestry, including people of mixed ancestry
- topic: LIFE.genomics.association-studies-and-polygenic-predic
- wants: preventive medicine and health systems considering risk scores for heart disease, diabetes, cancers; people of non-European ancestry who today get less accurate scores
- state: works at cost
- worth: speculative: preventive-care screening programmes in the hundreds of millions of people would use scores if they were equally valid for all; unequal accuracy is the main barrier to clinical adoption
- model: fitted
- obstacles: accuracy falls with genetic distance from the training population; arrays and imputation panels tag the causal variants unequally; hidden population structure inflates differences; standard scores assume effects add up; and the usual adjustment by ancestry rests on assumptions that are not shown to hold and can erase true differences (S4). The authors say the effect of non-additive structure on transfer "is largely unknown". Obstacles are a mixture: more diverse data is an experiment and cost issue, the estimator design and calibration is a statistics question
- practice: train on large European samples, then recalibrate by principal components of ancestry, with accuracy checked afterwards in each group
- math: an estimator for risk whose accuracy guarantee is stated as a function of ancestry distance on a continuum, with a proof of calibration without relying on the linear-in-ancestry assumption
- mark: in source
- source: S4

### V: Reading the exact length of repeated-letter stretches and chemical marks on DNA from a nanopore signal
- topic: LIFE.genomics.sequencing-technology-and-base-calling
- wants: long-read sequencing users; epigenetics research; clinical testing of repeat-expansion diseases
- state: works at cost
- worth: speculative: many inherited diseases are caused by repeat lengths; exact length reading would widen clinical use of cheap portable sequencers
- model: fitted
- obstacles: search summaries say that stretches of the same letter are hard because the signal does not show where one identical word ends, so deletions dominate errors; some error sits in the raw signal (physics) and some in the translation (design); there is no standard benchmark for base-callers (S5, search summary only, not verified)
- practice: neural-network base-callers trained on many labelled reads, improved yearly
- math: none seen
- mark: in source
- source: S5

## Impressions
- The authors of the leading assembly review say outright that new data, not new algorithms, brought most recent progress, and that algorithms alone may not close the gaps. That turns several of my assembly leaves into mixed ones: I record them but the evidence for a pure design obstacle is only partial. The cleanest design-only items are the containment problem and the lack of a theory for multi-length graphs.
- The phylogeny side is the most mathematical: NP-hardness, guarantees that fail when genes disagree, and a divide-and-conquer approach that has a proof of accuracy in some cases but is "early". That is where a result looks decisive.
- The pangenome conclusions list problems of design (order dependence, scale) and of benchmark data. I had thought graph references were already routine; the page says the best builders need hand choices and mappers downsample.
- Polygenic scores: an obstacle is partly data, so a mathematical result would not by itself fix it; the calibration question is however mathematical.

## Not covered
Variant calling and genotyping as its own topic (only touched under pangenomes and in the sister note LIFE.systems); human-curated annotation; cost of sequencing hardware; DNA data storage; rare-variant burden testing.
