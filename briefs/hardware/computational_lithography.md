# Computational lithography

Area: hardware. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

Chip features are smaller than the wavelength of the light that prints them, so a mask that looked like the intended pattern would print a blur. The mask shapes are therefore computed: find the mask that, passed through a model of the optics and the light-sensitive coating, prints the intended pattern.

- **The forward model:** from mask to printed shape. It covers diffraction through the lens, three-dimensional effects of the mask, and the chemistry of the coating.
- **The inverse problem:** choose mask shapes, and sometimes the illumination pattern, so that the print matches the target across variations in focus and dose.
- **The checks:** confirm that the mask can be manufactured and that no location prints wrongly.

The users are the foundries and memory makers (TSMC, Samsung, Intel, SK Hynix, Micron) with tools from Synopsys, Siemens and ASML, and Nvidia's graphics-processor library for this workload.

## Scale

Computing the masks for one leading-edge chip layer set takes on the order of a hundred hours or more on thousands of processor cores, and foundries run data centres for it. A mask set costs tens of millions of dollars. A leading-edge factory costs over twenty billion dollars, so anything that raises yield or shortens the time to a working process is valuable in proportion.

## What limits it

- **Size.** A chip has billions of features, so the problem is cut into tiles solved separately, which creates mismatches at tile edges and inconsistent results for identical patterns (our row R2-CHP-001).
- **The inverse problem is non-convex.** Solutions are local optima reached from a starting guess; the best achievable print quality for a pattern is unknown.
- **Randomness at the smallest scales.** With extreme-ultraviolet light, few photons arrive per feature, and rare random failures (a missing contact among billions) now limit yield. Predicting events with probability near one in a trillion is beyond direct simulation.

## Empirical practice

Models are calibrated against measured test wafers. Mask solutions are validated by simulation and then by printing. Hotspots are found by inspection and fixed by rule changes. Graphics processors have recently cut run times several-fold.

## If it were ten times better

Faster and consistent mask computation shortens the cycle between design and wafer. A way to predict rare random failures would let design rules be set with knowledge instead of margin, which translates into density.

## Where mathematics enters

- Tile decomposition with a proved bound on the error at boundaries (our derived target B3). **Exact for the optical model.**
- Bounds on the best print fidelity any mask can achieve for a pattern, from the band-limited nature of the optics. **Exact for the optical model.**
- Rare-event estimation with guaranteed error for the stochastic failure rate. **Exact for the stated random model.**
- Fast algorithms for the forward model with controlled error. **Exact.**

## What mathematics can move, in principle

- **Ceiling.** The compute bill for mask synthesis is probably hundreds of millions of dollars a year across the industry, and graphics processors have already cut it several-fold. A tile theorem saves the overlap fraction of that. Bounds on print fidelity say when to stop optimising. The valuable item, rare random failures, is limited by an uncertain physical model and is settled by measuring wafers.
- **How much needs mathematics.** The tile bound and the fidelity bound do, and both are modest. The yield question does not.
- **What it is worth.** Tens of millions of dollars a year for the tile result; unclear for the rest.
- **Verdict: shrinks to small.** Derived target B3 is the one item, and it is already on our list.

## What I am unsure of

Everything here is exact only relative to a model whose calibrated form is proprietary. The customers are few and closed, so adoption runs through three or four tool vendors. The stochastic-failure question looks the most valuable and the least well posed.
