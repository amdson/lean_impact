# PHYS.condensed: Condensed matter and statistical physics (value pass)

## Before reading
This subfield studies what happens when huge numbers of atoms, electrons and spins act together. What it builds or designs: superconducting wires and magnets (MRI, fusion, particle accelerators, power cables), magnetic memory and logic (spintronics), semiconductor devices, candidate qubits made from exotic quantum matter (topological qubits), and above all simulations of interacting electrons and spins. The money lies in: cheap superconductors (grid losses, fusion, medical imaging, maglev), memory that keeps data without power (a multi-billion-dollar memory market), a quantum computer that needs little error correction, and the ability to design materials by computer instead of by trial and error. Stalled, abandoned or laboratory-only capabilities, topic by topic. Superconductivity: room-temperature superconductor (no accepted ambient-pressure material; hydrides need about 150 GPa; several retracted claims, LK-99); predicting a superconductor's transition temperature from its crystal structure; cheap high-temperature superconducting tape and fusion magnets that survive a sudden loss of superconductivity (quench). Magnetism and spintronics: racetrack memory (domain walls or skyrmions) abandoned by industry; magnetic memory as a replacement for fast cache and main memory (works only in niche embedded roles); spin-wave and spin-based logic; antiferromagnet memory; neuromorphic spintronic chips; magnetic bits designed with proved retention and write error. Semiconductor physics: predicting defect and dopant behaviour in new wide-gap materials (diamond, gallium oxide) so they can be doped both ways; spin qubits in silicon that work identically device to device. Topological and strongly correlated matter: the topological qubit (promised 2018, no qubit shown; a flagship paper retracted); the phase diagram of the doped Hubbard model (the standard model of high-temperature superconductors), blocked by the fermion sign problem; quantum spin liquids; anyon braiding in quantum Hall systems. Statistical mechanics: sampling hard disordered systems (spin glasses, optimisation by annealing) with guaranteed speed; predicting phase behaviour of complex mixtures; non-equilibrium and active matter design. What the field gave up on: racetrack memory, a generic cure of the sign problem (NP-hard in general), predicting Tc quantitatively. What only works when an expert tunes it: superconducting tape manufacture, magnetic tunnel junction stacks, device-by-device calibration of semiconductor spin qubits.

## Sources
- S1 | https://www.quantamagazine.org/major-quantum-computing-strategy-suffers-serious-setbacks-20210929/ | read in full: yes | Disorder in nanowire devices produces zero-bias peaks that mimic Majorana states (Andreev bound states, Yu-Shiba-Rusinov states); no agreed test (Frolov: five signatures, none shows all; Marcus: proof is open-ended); retraction of the 2018 Nature paper; Aaronson: whether it beats other approaches is "anyone's guess". Mostly physics/experiment, but the device-disorder part is a design question | new leaves: 2
- S2 | https://ar5iv.labs.arxiv.org/html/1410.8535 (Topological Origin of the Fermion Sign Problem) | read in full: yes | Negative-weight paths cancel positive ones; error grows exponentially with volume and inverse temperature; NP-hard in general; the sign is a topological invariant so no local change of representation removes it; fixed-node methods are biased unless the guess is exact; sign-free only with symmetry (Kramers pairing, half filling, attractive interaction). This is a design-of-algorithm question | new leaves: 2
- S3 | https://gizmodo.com/how-close-are-we-to-superconductors-that-are-actually-practical-2000814055 | read in full: yes | Liu (Penn State): a high transition temperature alone is not enough, no known material has current, field tolerance, strength and manufacturability together; Julian and Prasankumar: predicted materials must be synthesizable and screening must include practicality; Deng and Chu: pressure-quenched states need stability and larger samples. Mixed physics and design | new leaves: 2
- S4 | https://en.wikipedia.org/wiki/Room-temperature_superconductor | read in full: yes | Highest accepted ambient-pressure Tc is 151 K (after pressure quench); hydrides at 150 GPa; retracted claims; LK-99 failed replication. Experiment and theory limits | new leaves: 0 (context)
- S5 | https://ar5iv.arxiv.org/html/2101.09947 (skyrmion computing and memory review) | read in full: no (first 100k of 250k characters) | Skyrmion Hall deflection, pinning, deformation slowing, thermal annihilation, unreliable nucleation, positional accuracy, 7-20 V voltage-controlled nucleation hard to integrate with circuits; lifetimes uncertain by 30 orders of magnitude. Mostly physics/materials, with design for positional stability | new leaves: 2
- S6 | search results only: spintronics MRAM review search (arXiv 1908.10584, 2009.09917; PDFs unreadable by fetch) | read in full: no | High switching current, reliability, need for external field in spin-orbit-torque memory, integration with silicon | new leaves: 1
- S7 | search results only: REBCO tape and fusion magnets (Houston slides at indico.fnal.gov; arXiv 2308.12301, 2205.04441) | read in full: no | Tape cost over ten times what wide use needs; about 20,000 km needed for one compact fusion plant against a few thousand km a year of production; quench behaviour of large coils poorly understood; critical current inconsistent; neutron damage. Design and manufacturing | new leaves: 2
- S8 | search results only: machine-learning superconductor discovery (arXiv 2509.25186, 2503.20005, 2212.11855) | read in full: no | Training sets only thousands of electron-phonon superconductors; most predicted materials cannot be made; synthesis speed is the bottleneck | new leaves: 1
- S9 | search results only: fractional quantum Hall anyon computing (arXiv 1602.05035) | read in full: no | Braiding of the 5/2 state anyons is not universal (Clifford only), needs extra gates; no measured braiding fidelity found | new leaves: 0

## Value leaves
### V: A computer-designed topological qubit whose device layout makes the intended quantum state the only one that can produce the measured signal
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- wants: quantum-computer builders (Microsoft and academic groups); users of a machine needing far fewer physical qubits per reliable one
- state: stalled
- worth: speculative: if topological protection worked, error-correction overhead (thousands of physical qubits per reliable one) could shrink by orders of magnitude, which is the central cost of useful quantum computing
- model: designed
- obstacles: Disorder in nanowire devices creates impostor states giving the same signal (physics/experiment, but the tolerance of a layout to disorder is a design question); no agreed test of what a topological qubit is (experiment). Frolov and Mourik blame the field for fooling itself; Marcus says proof is open-ended (S1)
- practice: Device-by-device tuning of gates and magnetic field by experts; most devices fail; a flagship claim was retracted
- math: a disorder-robust design with a computed bound on the gap and a topological invariant that distinguishes the true phase from disorder-induced trivial states
- mark: in source
- source: S1

### V: A test that certifies an unknown quantum device is topological, or a protocol that works without needing to know
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- wants: the same builders; funders deciding which qubit platform to back
- state: stalled
- worth: speculative: avoids years and hundreds of millions of dollars spent on ambiguous experiments
- model: designed
- obstacles: Several physical states mimic a zero-bias peak; no single measurement is decisive (Frolov, Marcus in S1; experiment). Marcus suggests testing braiding directly, a protocol design question
- practice: Checklists of five signatures, none met together; arguing over data
- math: a set of measurements with a proved separation between the topological and trivial hypotheses (a certification or hypothesis-testing result)
- mark: in source
- source: S1

### V: Exact simulation of doped, repulsive interacting electrons (the Hubbard model of high-temperature superconductors) at low temperature, at realistic size
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- wants: materials scientists and companies designing superconductors; ultimately whoever wants to know if a material with high transition temperature at ambient pressure exists
- state: stalled
- worth: speculative: the superconductor market is about 10 billion dollars a year (MRI dominated); a design rule for high-Tc materials would open grid, fusion and transport uses worth far more
- model: designed (the Hubbard model is itself an idealised model; fidelity to real materials is a separate question)
- obstacles: The fermion sign problem makes cost grow exponentially; NP-hard in general; earlier proposed cures failed; no local fix as the sign is topological (S2; authors of S2 attribute it to algorithm design/representation, not physics)
- practice: Biased methods (fixed node, density matrix renormalisation group, quantum embedding) with disagreeing answers; the phase diagram is still unknown
- math: a new representation in which the weights are positive for a broader class of models, or a provable approximation with controlled error away from the sign-free symmetric points
- mark: in source
- source: S2

### V: A recipe that, from a crystal structure alone, predicts superconducting transition temperature to useful accuracy and tells whether the compound can be made
- topic: PHYS.condensed.superconductivity
- wants: superconductor developers; fusion and grid companies
- state: works at toy scale
- worth: speculative: 20-year discovery cycles shortened; a room-temperature ambient superconductor would be worth trillions in energy infrastructure
- model: fitted (for non-phonon superconductors); designed for phonon-driven ones
- obstacles: Pairing mechanism beyond phonons not known (physics); most predicted materials cannot be synthesised (experiment/design of synthesis route); small training data of thousands of known compounds (S3, S4, S8)
- practice: Machine learning screening finds mostly low-Tc compounds (e.g. PtPb3Bi at about 3 K); high-pressure hydrides predicted then confirmed at 150 GPa
- math: for the phonon case, a computable bound or exact functional for Tc; otherwise none seen
- mark: in source
- source: S3

### V: Superconducting tape at about a tenth of today's cost, in the lengths needed for fusion and power cables
- topic: PHYS.condensed.superconductivity
- wants: fusion companies, grid operators, accelerator labs, MRI makers
- state: works at cost
- worth: speculative: REBCO tape more than ten times above the price for broad use; one compact fusion plant needs about 20,000 km against a few thousand km a year (S7, Houston slides); fusion power is a multi-trillion-dollar prize if magnets are affordable
- model: designed
- obstacles: Manufacturing yield and inconsistent critical current (process control, design); scale alone reduces cost only about 3.6 times for a hundredfold volume (S7); brittleness, delamination
- practice: Expert tuning of deposition lines and long-length testing
- math: a process-control design with proved yield bounds across film growth, or a layered tape architecture that tolerates defects
- mark: in source
- source: S7

### V: A large high-temperature superconducting magnet whose behaviour in a sudden loss of superconductivity (quench) is computed and guaranteed safe before building it
- topic: PHYS.condensed.superconductivity
- wants: fusion machine builders, high-field magnet makers, accelerator labs
- state: works at toy scale
- worth: speculative: a magnet quench can destroy a hundred-million-dollar coil; fusion pilot plants depend on predictable protection
- model: designed
- obstacles: Current distribution during a quench in no-insulation coils is poorly understood; designers lack a validated model (S7; design/modelling question); degradation from neutrons (physics)
- practice: Building and quench-testing model coils (SPARC program), conservative margins
- math: a reduced model of current sharing in coupled conductor networks with proved bounds on peak temperature
- mark: in source
- source: S7

### V: Racetrack memory (bits stored as moving magnetic walls or skyrmions) that moves data reliably at high density
- topic: PHYS.condensed.magnetism-and-spintronics
- wants: memory makers; data centres
- state: abandoned
- worth: speculative: a dense non-volatile memory with no moving parts; the memory market is hundreds of billions of dollars a year
- model: designed
- obstacles: Skyrmion Hall deflection, pinning, thermal annihilation, unreliable creation; positional accuracy; high current for domain walls (about 10^12 A/m^2). Authors of S5 attribute these mostly to physics and materials, partly to circuit integration design. STT-MRAM already serves as competitor (S5, S6)
- practice: Lab demonstrations of single devices; commercial MRAM took the market niche
- math: a stable-logic design: shaped tracks and pinning sites with proved error-free shifting under noise
- mark: in source
- source: S5

### V: Magnetic memory that replaces cache and main memory, not just embedded niches
- topic: PHYS.condensed.magnetism-and-spintronics
- wants: chip makers, phone and data centre makers (standby energy)
- state: works at cost
- worth: speculative: leakage in cache memory is a large share of idle chip power; non-volatile cache could cut standby energy
- model: fitted
- obstacles: High switching current, write error and retention trade-off, field-free spin-orbit switching (S6; mostly materials and device design)
- practice: Heavily tuned stack engineering and large write-verify margins
- math: a compact model with proved trade-off between write error, retention and current over temperature and variation, usable for design
- mark: in source
- source: S6

### V: Spin qubits in silicon that behave the same from device to device with no per-device tuning
- topic: PHYS.condensed.semiconductor-physics
- wants: quantum computer makers using chip foundries
- state: works at toy scale
- worth: speculative: a million-qubit chip made in a standard foundry
- model: designed
- obstacles: Variability of interface charge and valley splitting between devices; calibration done by hand per qubit (design/materials; own view, no source read)
- practice: Automated and manual tuning of every gate voltage
- math: a control protocol robust to a stated spread of device parameters
- mark: own
- source: prior

### V: Doping rules for ultra-wide-gap semiconductors (diamond, gallium oxide, aluminium nitride) predicted by computation
- topic: PHYS.condensed.semiconductor-physics
- wants: power electronics makers (grid, electric vehicles)
- state: works at toy scale
- worth: speculative: power switches with several times lower loss than silicon carbide would save percent-level grid and vehicle energy
- model: fitted
- obstacles: Native defects compensate the dopants (physics, but predicting which defect wins is a computation question); not tested against sources here
- practice: Trial growth runs
- math: none seen
- mark: own
- source: prior

### V: A design that gives guaranteed fast sampling or optimisation on disordered magnet-like problems (spin glass) using classical or analogue hardware
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- wants: chip designers, logistics, and machine-learning training users
- state: works at toy scale
- worth: speculative: optimisation hardware (Ising machines) claims; no verified speedup so far
- model: designed
- obstacles: Freezing at low temperature, slow mixing near phase transitions (physics of the model, but hardness is a complexity question); not sourced
- practice: Tuned annealing schedules
- math: a rigorous mixing-time bound or a hardness proof telling which instances are easy
- mark: own
- source: prior

## Impressions
The strongest picture is that the failures here divide cleanly. Where the physics is unknown (the pairing mechanism of high-temperature superconductors, whether true Majorana states exist in a device), a mathematical result will not help much, and the sources say so. The two places where the authors blame the method rather than nature are the fermion sign problem (a representation problem; S2 says only a drastic change of representation would work) and device-level design for the topological qubit and superconducting magnets. The sign problem is the most promising leaf for a mathematical object: a new sign-free representation or provable approximation would feed straight into superconductor design. Magnet quench modelling and tape manufacture look like engineering with a clear model and money behind them, but the leverage of a theorem is modest. Surprise: the spintronics reviews put most blame on materials and circuit integration, so racetrack memory is probably not a mathematical target.

## Not covered
Quantum spin liquids; active and non-equilibrium matter; two-dimensional twisted materials (held elsewhere); thermoelectrics; photovoltaic materials; magnetocalorics; detail of the Ising-machine claims; experimental anyon braiding state after 2023.
