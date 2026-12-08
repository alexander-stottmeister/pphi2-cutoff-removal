---
title: Overview
---

# Removal of the spatial cutoff for weakly coupled P(φ)₂

Documentation for a Hamiltonian proof that the net of spatially cutoff P(φ)₂ ground
states converges in norm on every local algebra. This is a research record, not a
published paper.

> **8 December 2026.** At sufficiently weak coupling the periodic quartic lattice and continuum circle vacua converge to the line vacuum on every fixed finite set of physical coarse modes. The lattice resolution and volume can go to their limits at arbitrary relative rates. [Joint quartic limit](status.md#joint-quartic-limit-8-december-2026)
>
> **7 December 2026.** The journal manuscript derives weak-coupling Euclidean clustering and uses it to prove exponential local convergence on the line. The companion proves a weighted comparison of spacetime cutoffs, sharp local norm rates for quadratic interactions, and trace-norm convergence at fixed coarse resolution on a finite torus. [Current results](status.md) · [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)
>
> **5 December 2026.** Theorem 12.2 gives exponential convergence and a pure, gapped limiting vacuum. All five conclusions use the time-separated case of the classical clustering theorem. Appendix D also gives two proofs of a uniform sharp-time moment for general spacetime cutoffs, and a weaker exponential estimate for the particular transverse covariance used in D.4. Their source assumptions are stated separately. [Proof and source dependencies](imports.md)
>
> **21 November 2026.** An audit of 9 November found the record's free-field layer (momentum
> field, free Hamiltonian, the action of translations, parity and dilations) used without
> being stated. Appendix E of the record, dated 11 November, now defines and proves it; the
> notice that stood here from 11 to 21 November is withdrawn.
>
> **24 November 2026.** An audit of 23 November restricted Corollary 12.3 to cutoffs
> 0 ≤ g ≤ 1 and P(ξ) = ξ⁴; Theorem 12.2 is unchanged in substance. See [status](status.md).
>
> This AI-assisted research record is undergoing human verification. Audit item C5 covers the historical GJS source readings in the 5 December manuscript. [Review status](status.md#open-audit-item-c5)

## The result

Let ω_g be the ground state of the spatially cutoff P(φ)₂ Hamiltonian. For each fixed 0 < κ < 1 and sufficiently small λ/m², where m is the bare mass, the **full net** converges in norm on every local algebra A(O).

```latex
\lim_{g\in\mathcal G}\ \bigl\|(\omega_g-\omega_\infty)|_{\mathfrak A(O)}\bigr\| = 0 ,
```

The error is at most C exp(−κmd) when the cutoff equals one up to distance d around O. The limiting state is locally normal, translation invariant, pure, and invariant under field sign when P is even. Its time-translation generator has a simple eigenvalue at zero and a gap of at least κm. The optimal decay exponent for the general polynomial problem remains open. [Journal manuscript](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/journal.pdf)

For quadratic interactions with homogeneous mass μ = √(m² + 2λP₂), the companion proves the sharp local norm order `d^(−1/2) exp(−2μd)` in the centered case and `exp(−μd)` with a nonzero linear term, with matching lower bounds for step cutoffs at positive coupling. In the homogeneous quadratic theory, static field displacements give distinct pure, locally normal ground states with gap μ. The spatially translation-invariant ground state is unique within the locally normal class. [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)

At fixed torus size, Part II identifies the full lattice refinement limit on each fixed coarse Weyl algebra with the regular continuum torus vacuum. The companion upgrades this limit to trace norm for the corresponding coarse density matrices. An obstruction in the free theory rules out the finest-scale diagonal analogue. [Part II status](status.md#part-ii-and-the-fixed-coarse-torus-limit)

## Where to go

| | |
|---|---|
| [Status](status.md) | what is proved, what is conditional, what is open, and the gate record |
| [Results](results.md) | numbered statements and dependencies in the 5 December manuscript |
| [Imports](imports.md) | proof inputs for the journal and the historical A1–A8 inventory |
| [Definitions](definitions.md) | the model, the three cutoff classes, the plateau net |
| [Notation](notation.md) | the frozen notation table |
| [Provenance](provenance.md) | gates, corrections history, the citation dossiers |
| [Figures](interactive/index.html) | eight interactive illustrations of the main results |

The two Part I editions are the [journal manuscript](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/journal.pdf) and the [5 December manuscript](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/main.pdf).

## The shape of the proof

The journal derives Euclidean clustering from a connected expansion of the field built from massive Gaussian white noise. At fixed spatial cutoff, the Feynman–Kac–Nelson slab formula and free hypercontractivity transfer temporal clustering to the ground-state semigroup. Its decay exponent gives a common lower bound on excitation energies. Adding spatial shells then bounds the change in bounded local observables exponentially in the shell distance. Summing the changes and truncating the local interaction gives uniform sharp-time moments.

Along an affine path between two cutoffs, the gap, this moment bound, and finite propagation give an exponential bound on the change of any bounded local measurement. Completeness of each local dual space produces the limiting state. The spectral measures of centered local observables retain the gap in the limit, which gives a simple vacuum and purity in its representation. The figures also illustrate the 5 December manuscript’s fixed-filter bound. [Imports](imports.md) · [Status](status.md)
