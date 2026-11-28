# Quantum error correction

Area: physics. Written 27 November 2026 from memory; no source was read. Figures are approximate.

## What is computed, and by whom

A quantum computer's physical quantum bits fail about once in a thousand operations. Error correction spreads one reliable "logical" bit over many physical ones and repeatedly measures checks to find and undo errors. Four computed objects sit in that loop:

- **The code:** which physical bits each check touches. It fixes how many physical bits are needed per logical bit and how many errors are survived.
- **The decoder:** a classical algorithm that reads check results and decides what went wrong, about every microsecond.
- **The logical operations:** how to compute on encoded data. The expensive part is producing special resource states ("magic states") that operations outside the easy set need.
- **The compiler:** turns an algorithm into a schedule of the above.

The users are hardware builders (Google, IBM, Quantinuum, QuEra, PsiQuantum, Microsoft, Amazon and others) and the government programmes funding them.

## Scale

Public and private spending on quantum computing is several billion dollars a year. The standard surface code needs on the order of a thousand physical bits per logical bit at useful error rates. Estimates for breaking 2048-bit RSA fell from about 20 million physical bits (2019) to under one million (2025), entirely through better codes, operations and compilation.

## What limits it

Overhead. Every machine being built is designed around a specific code, and the number of physical bits decides cost and schedule. Codes with far lower overhead exist on paper (low-density parity-check codes) but need long-range connections, lack cheap logical operations, or lack fast decoders.

## Empirical practice

Codes are found by computer search and judged by simulation under a noise model. Decoders are benchmarked. Distances of small codes are computed exactly; for larger codes they are bounded by search.

## If it were ten times better

A tenfold cut in overhead moves useful machines from millions of physical bits to hundreds of thousands, which several vendors could build this decade. It changes which hardware types are viable, since some have connectivity that others lack.

## Where mathematics enters

- A code is a pair of matrices with a commutation condition; its parameters are exactly checkable. **Exact.**
- A set of fault-tolerant logical operations for a code is a finite object that can be verified. **Exact.**
- Bounds on what any code with given connectivity can achieve are theorems, and several are known for two-dimensional layouts.
- Decoder correctness up to a given number of errors is exact; decoder accuracy under noise is measured.

## What mathematics can move, in principle

- **Ceiling.** Without long-range connections, a proved bound ties overhead to code distance, and the surface code is near it. With long-range connections, codes with constant overhead exist in theory, so the gap between the roughly 1,000 to 1 of the surface code and the limit is about two orders of magnitude. Published codes have taken about one of those on paper. A further factor of 3 to 10 in total machine size, counting the cost of logical operations, looks available.
- **How much needs mathematics.** Nearly all of it. The objects are codes and operation schedules; nothing here is fixed by fitting to data. Codes are found by search and checked by computation, so the product is a new object more than a proof.
- **What it is worth.** It moves the date of a useful machine by years and decides which hardware types are viable. The money value is conditional on quantum computers being useful, which is itself uncertain.
- **Verdict: survives.** The whole of the stated limit is movable by mathematics. The discount is on the value of the end product, not on the share.

## What I am unsure of

How fast this is moving. Several major results date from 2024 and 2025, so any candidate here needs a search before anything else. This is also a field where strong mathematicians already work.
