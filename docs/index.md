---
title: Overview
---

# Removal of the spatial cutoff for weakly coupled P(φ)₂

Documentation for a Hamiltonian proof that the net of spatially cutoff P(φ)₂ ground
states converges in norm on every local algebra. This is a research record, not a
published paper.

> **7 December 2026.** The journal manuscript gives an independent weak-coupling proof of the clustering estimate, a cutoff gap lower bound approaching the free mass, and an exact calculation for quadratic interactions. [Current results](status.md)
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
> Nothing here has been refereed; audit item C5 is open; the work is AI-assisted and
> human verification of it is ongoing. Treat every statement as a claim under active
> verification. See [status](status.md).

## The result

For the spatially cutoff P(φ)₂ Hamiltonian H(g) with ground state Ω_g, and ω_g the
induced state on the time-zero quasi-local algebra A, in the Glimm–Jaffe–Spencer
weak-coupling region 0 ≤ λ/m₀² < ε_P the **full net** (ω_g) — no subnets, no space
averaging — converges in norm on every local algebra A(O),

```latex
\lim_{g\in\mathcal G}\ \bigl\|(\omega_g-\omega_\infty)|_{\mathfrak A(O)}\bigr\| = 0 ,
```

with error bounded by D exp(−m₁d). Here d is the distance from O to the edge of the plateau and m₁ is the uniform gap lower bound in working coordinates. The limit is locally normal, translation invariant, invariant under the field-sign symmetry for even P, and a pure ground state of the Glimm–Jaffe dynamics. In its own representation the ground vector is unique up to scalar multiples and the excitation gap is at least m₁. Uniqueness among all locally normal ground states and the optimal decay exponent remain open. [Constants and units](notation.md)

## Where to go

| | |
|---|---|
| [Status](status.md) | what is proved, what is conditional, what is open, and the gate record |
| [Results](results.md) | every numbered statement, with dependencies — generated from the manuscript |
| [Imports](imports.md) | A1–A8, their sources, A8(iv)-T, and what U_GJS was |
| [Definitions](definitions.md) | the model, the three cutoff classes, the plateau net |
| [Notation](notation.md) | the frozen notation table |
| [Provenance](provenance.md) | gates, corrections history, the citation dossiers |
| [Figures](interactive/index.html) | eight interactive illustrations of the main results |

The manuscript itself is [`part_i/main.pdf`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/main.pdf).

## The shape of the proof

At fixed spatial cutoff the Feynman–Kac–Nelson slab formula and free hypercontractivity give enough integrability to pass the temporal clustering estimate to the ground state. Its decay exponent gives a common lower bound on excitation energies. One can then enlarge a cutoff by one shell and estimate the effect on a distant bounded observable. The bound decays exponentially with distance, while the initial moment bounds grow only polynomially with the size of the interval. Summing the changes and truncating the local interaction gives a uniform sharp-time moment for every spatial cutoff.

Along an affine path between two cutoffs, the gap, this moment bound, and finite propagation give an exponential bound on the change of any bounded local measurement. Completeness of each local dual space produces the limiting state. The spectral measures of centered local observables retain the gap in the limit, which gives a simple vacuum and purity in its representation. The fixed-filter argument illustrated in the figures gives a second, super-polynomial bound. [Imports](imports.md) · [Status](status.md)
