# Patch 70 (seeded wide): measurement theorems from analytical chemistry carried to sensing and testing outside chemistry

Written 28 November 2026 by patch worker R (Opus), form (S), in the form of patch 5.

**Seed:** measurement results in today's analytical-chemistry result notes, read in full:
- substring-composition reconstruction (the length threshold, the algebraic classification of confusable strings, the count of confusable strings, the open typical-case question, random-string algorithms, prefix-suffix codes, the open robust version) and the turnpike problem (RP-1866) and the Fourier limit with sparse super-resolution, from `CHEM.analytical.mass-spectrometry.result.md`;
- homometric point sets (RP-2021), Matheron's covariogram problem and "perfect diffraction does not fix entropy", from `CHEM.analytical.crystallography-and-diffraction.result.md`;
- Rayleigh's curse and its removal by spatial-mode demultiplexing for two incoherent sources, and the open many-source robust version (RP-2036), from `CHEM.analytical.microscopy-and-single-molecule-methods.result.md`;
- the relaxation-optimal two-spin transfer (Khaneja and colleagues, efficiency equal to the square root of one plus xi squared, minus xi) and its open many-spin version, from `CHEM.analytical.nuclear-magnetic-resonance-spectroscopy.result.md`;
- the receptor-array leaves (information capacity of identical receptors, the open staggered-affinity capacity, information-optimal arrays with each receptor active half the time and pairs uncorrelated, the partition construction, log-normal sensitivities, one-bit compressed sensing), from `CHEM.analytical.chemical-sensors.result.md`.

**Values:** I listed about 110 value titles in the multi-robot, sensors and MEMS, optics, communications, astronomy, particle, biomedical, device and computer-architecture notes, and read in full: the robot group that maps and positions without satellite navigation (V-899), the MEMS gyroscope leaves on field calibration and nonlinear coupling, the swarm leaf for imprecise machines, the coherent-receiver and free-space-link leaves of the optics note, the radio-telescope calibration leaf and the exoplanet-imaging leaf of the astronomy note, the joint-transmission and clock-agreement leaves of the communications note, and the power-map recovery leaf of the packaging note. Living systems were excluded as instructed (no biomedical candidates).

**Method:** two web searches and one free arXiv query; no page opened beyond search summaries. Nothing is verified by one search. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### R-10. Navigation from identical passive reflectors: layouts whose unlabeled ranges fix the position everywhere in a region, with a noise margin

- **Where it came from:** the turnpike and homometry leaves. A diffraction pattern gives the multiset of differences between atom positions without saying which pair gave which difference; homometric sets are different arrangements with the same multiset, and the theory says when they exist and how to avoid them (periodic sets can be homometric only if they share a lattice; a factorisation description classifies the one-dimensional cases). A vehicle that measures ranges to identical, unpowered reflectors (radar corner reflectors, retroreflectors for a laser rangefinder, acoustic reflectors) gets the same kind of data: a set of distances with no labels. V-899 says localisation without satellite navigation "remains a significant challenge" and that practice falls back on fixed beacons, which must then be powered and coded.
- **Capability:** cheap, unpowered navigation infrastructure for mines, tunnels, warehouses, farms, ports, building sites and the lunar surface: identical reflectors placed by a computed layout, read by any vehicle with a rangefinder, giving its position everywhere in the covered region with a stated accuracy, without radio beacons, codes or a map-matching heuristic.
- **Model:** designed: reflector positions, the visibility model (line of sight within a range), the rangefinder noise. Everything is geometric.
- **Failure:** inside the model. With unlabeled ranges, two different positions can give the same set of distances (the search found an explicit impossibility for three identical landmarks), and a random layout gives ambiguity somewhere; the literature analyses random (Poisson) landmark fields statistically (three ranges suffice "with probability" in two dimensions) rather than designing layouts.
- **Target:** (a) a construction of reflector layouts (in the plane and on terrain) such that for every position in a region, the unlabeled multiset of ranges to visible reflectors determines the position, with a margin: any two positions at least d apart give multisets differing by at least epsilon in a matching distance; (b) the fewest reflectors per unit area for a given margin and visibility radius, with a lower bound; (c) a decoder whose run time does not grow exponentially with the number of visible reflectors (the turnpike problem has no algorithm polynomial in the number of points in general, so the layout should be chosen to make decoding easy, as Golomb rulers do in one dimension); (d) robustness to a stated number of missing or spurious returns.
- **Search result:** one search. Localisation from indistinguishable landmarks has been analysed for random landmark fields (Hu, Dhillon and Buehrer, 2025: three ranges suffice in two dimensions for a Poisson field, two do not), an impossibility for three identical ground vehicles has been shown, and a patent describes uncoded markers. I found no layout design for unique decoding with a margin.
- **Worth:** speculative. A guess: passive reflectors cost little and need no power or maintenance, so a provably decodable layout would make precise navigation infrastructure nearly free wherever satellite navigation fails.
- **Weak point:** multipath and occlusion in real tunnels add spurious and missing returns, which item (d) must absorb; and coded passive markers (patterned reflectors, visual tags) are an existing alternative when a camera is available.
- **Kin:** RP-1866, RP-2021, V-899, L-082 (certified error bound for vehicles ranging to each other), L-256 and L-257 (Golomb and Sidon label sets).

### R-11. Optical metrology for chip manufacturing beyond the Rayleigh limit by sorting light into modes, with a guarantee for many features and misaligned optics

- **Where it came from:** Rayleigh's curse (direct imaging loses all information about the separation of two incoherent points as they approach) and its removal by sorting the light into transverse modes, read against measurement in fabrication; the open leaf (RP-2036) states exactly what a tool would need: many sources, extended objects, unknown point spread, misalignment, and robustness to centroid and pixel errors.
- **Capability:** fast optical measurement of feature separations, overlay errors and small defects below the diffraction limit, at the throughput of optical tools rather than electron microscopes.
- **Model:** designed: the illumination, the mode sorter and the estimator. The object (a patterned wafer) is known in design, so the estimation is of small deviations from a known pattern, which is the regime where mode sorting gains most.
- **Failure:** inside the model as stated by the open leaf; plus a reason it may not carry: the gain is proved for incoherent sources, while wafer metrology uses coherent or partly coherent illumination, where scattered fields add with phase. Fluorescent or incoherent illumination of the wafer would be needed, or a new theory for the coherent case.
- **Target:** the quantum and classical Fisher information for estimating a small set of geometric parameters (separations, overlay offsets) of a known pattern under partly coherent illumination, a mode-sorting measurement that attains it, and a robustness bound for misalignment of the sorter.
- **Search result:** one search. Mode-sorting superresolution is under active study for astronomy, microscopy and spectroscopy, with noise-suppression schemes (2024) and multi-plane light converter demonstrations (2025); nothing found for semiconductor metrology.
- **Worth:** speculative and uncertain; whether the coherent case keeps any gain is the first question.
- **Weak point:** coherent illumination; incumbent tools (scatterometry fits a model to spectra) already measure sub-wavelength dimensions of periodic targets well, so the gain would be for non-periodic features and defects.
- **Kin:** RP-2036, L-115 and L-116 (imaging designed for provable recovery).

### R-12. A position scale read by a single integrating sensor: codes whose window counts alone give absolute position, from the substring-composition theorems

- **Where it came from:** substring-composition reconstruction: a string is determined up to reversal by the multiset of the compositions (counts of each symbol) of all its contiguous pieces when its length plus one is a prime or twice a prime, and confusable strings are classified by factoring a 0-1 polynomial. An absolute position encoder today reads the pattern under a window with an array of detectors and decodes an order-sensitive code (a de Bruijn-type sequence, from memory). A single integrating detector (a capacitive, magnetic or photodiode element under a window) reads only how many marks are under it, which is a composition.
- **Capability:** absolute linear and rotary encoders, and position scales for cheap actuators and robots, read by one or two analog elements instead of a detector array.
- **Model:** designed: the code on the scale and the window lengths available.
- **Target:** codes on a cyclic or linear track such that the counts under windows of a few chosen lengths at the current position determine the position, the longest such code for given window lengths, and an error-correcting version (the open robust-composition leaf supplies the decoding questions).
- **Search result:** no web search spent; I name the existing encoder practice from memory. The window-count version is a known combinatorial object in a related form (sequences with distinct window weights), so the novelty is in doubt.
- **Worth:** low; a cost reduction for an existing product, and incremental.
- **Kin:** RP-1866 and the substring-composition leaves, L-252 (marker code for retention time).

## Considered and not written up

- **Relaxation-optimal transfer for quantum state transfer along chains of lossy couplers:** a free arXiv query found "relaxation-optimised transfer of spin order in Ising spin chains" (2005) from the same group, and adiabatic transfer through lossy intermediates is standard; not a missing idea.
- **Staggered-sensitivity arrays for wide dynamic range in image and MEMS sensors:** noise-optimal exposure bracketing and split-pixel sensors already solve the camera case (from memory).
- **Maximum likelihood on the busy and idle intervals of a receptor, carried to single-photon detectors with dead time:** dead-time-aware estimators for high-flux single-photon imaging exist (from memory, about 2019).
- **"Perfect diffraction does not fix entropy" for testing disordered metamaterials:** a true impossibility, but its consequence (use higher-order correlations) is known from speckle and bispectrum methods.
- **Sparse super-resolution of close resonance frequencies in MEMS gyroscopes:** standard spectral estimation (Prony-type methods) already does this.
- **Information-optimal threshold-receptor arrays carried to tactile skins or structural monitoring:** no failure inside a designed model that the design rule would remove.
- **Mode sorting for exoplanet imaging:** done (from memory, quantum-limited coronagraph proposals of 2024).

## What I noticed

- The measurement seeds travel best where the data come **without labels** (unlabeled ranges, unlabeled differences); that is the common structure of the turnpike problem, diffraction and mass spectra, and it reappears in navigation by identical markers.
- Most other carries hit work that is already done in signal processing, astronomy or imaging, which have their own versions of these theorems.
- The yield is low: one candidate I would rate mid-high, two low.

## Sources for the searches

- https://arxiv.org/html/2501.18758v1 , https://arxiv.org/pdf/2308.06658 , https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9541409 (localisation from indistinguishable landmarks)
- https://arxiv.org/pdf/1511.00552 , https://arxiv.org/pdf/2407.01995 , https://arxiv.org/pdf/2509.17115 , https://arxiv.org/pdf/2409.01190 (spatial-mode demultiplexing superresolution)
- arXiv query interface: "relaxation-optimized" (titles only; 2004 broadband transfer, 2005 Ising spin chains)
