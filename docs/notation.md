---
title: Notation
---

# Notation

The frozen notation table of the manuscript (§2.3). Every symbol imported from a frozen
source is converted to this notation at transcription time; the conversion log is in
[`part_i/README.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/README.md).

| symbol | meaning / convention |
|---|---|
| P, 2p′ | interaction polynomial; deg P = 2p′, a_{2p′} > 0, p′ ≥ 1 |
| ⟨·,·⟩ | inner product, conjugate-linear in the **first** argument |
| C, μ | time-zero covariance C = (2μ)⁻¹, μ = (−∂ₓ² + m₀²)^{1/2} |
| C_E, C_H, G | the cutoff classes of [Definition 2.1](definitions.md), in the roles fixed there |
| K(g), E(g), H(g), Ω_g, ω_g, β^g | cutoff Hamiltonian data (§2.1) |
| φ₀, π₀, H₀, i^N | time-zero field (A1); momentum field, free Hamiltonian, number grading (Definition E.3) |
| α, τ_a, U_a | patched dynamics (A6); space translations τ_a = Ad U_a and their Q-space unitaries (Proposition E.5); on functions, (τ_a f)(x) = f(x − a) |
| Θ, θ | parity unitary Θ = Γ(−1) = (−1)^N; parity automorphism θ = Ad Θ (Proposition E.5) |
| K₁, K₂, C₇, m₁ | GJS constants (A8); normalization K₂ ≥ 1 |
| ‖·‖_GJS | the printed observable norm (1.1.7)–(1.1.9) of [GJS] |
| N_I | number of columns [k − ½, k + ½), k ∈ ℤ, of the squares of [GJS, p. 593] meeting the interval I in positive measure (Appendix D, Definition N.1) |
| M | uniform bound for the norm of the local interaction applied to the ground vector. The Hamiltonian proof supplies M_loc in Theorem 10.7 |
| M_B, M_E | their squares bound the sharp-time second moment over compact spacetime cutoffs. The D.4 constant M_B uses A8(iv)-T. D.5 gives a constant M_E by time smoothing. D.7 proves finiteness through a disk comparison under its own assumptions |
| S₂(B), c_U, A, B′ | constants of Appendix D (S₂ finite, not evaluated) |
| γ vs. m₁ | γ is the abstract gap parameter in §§8–10; instantiated as γ = m₁ in §11 |
| `\mathfrak m` | total-variation bound in the spectral-separation lemma, §9 |
| h_{T,g}, ψ_s, ψ̂_s, c_g | slab objects (A2; §4) |
| D_γ(M) | prefactor of the exponential local-state bound at the common gap exponent γ |
| D_{γ,c}(M) | prefactor from complex-time reflection for any 0 < c < 1 |
| Ψ_γ | rate function of the fixed-filter estimate, §10 |
| d₀ | threshold d₀ = 4 + 2/γ in the fixed-filter calculation |

Two deliberate renamings relative to the frozen sources: the separation-lemma variation
bound is `\mathfrak m` — it was M₀ in `lamport_gap_to_main.tex`, colliding with the moment constant
M — and Θ = Γ(−1) is reserved for the parity unitary throughout.

## Constants

For a plateau margin d in working coordinates, the local state error is bounded by

```latex
D_\gamma(M)e^{-\gamma d}, \qquad
D_\gamma(M)=\frac{24M}{\gamma(1-e^{-\gamma})}.
```

The same estimate holds between two cutoffs that agree up to distance d around the observation interval. The finite constant at the gap exponent follows by a time average adapted to the distance of each changed cell. Under the dilation s = m₀/M_* of Remark 3.3, the working bound is evaluated at sd and uses the working gap m₁,*. The resulting exponential in physical distance is exp(−s m₁,* d).

Appendix A records the constants and their defining formulas. Each row was re-verified by hand at gates G3a and G3b
(10 August 2026); the constants new on 7 November 2026 (Appendices C and D) were recomputed
by hand in the comparison note and by the auditors of round V4 (gate GI, `part_i/README.md`). The constant C₈ of the retired item A8(vi) is no longer listed. The
two quantities in the fixed-filter illustrations are

```latex
d_0 = 4 + 2/\gamma,
\qquad
\Psi_\gamma(d) = 32M\sum_{n\ge\lfloor d\rfloor}
   \Bigl(\|W_\gamma\|_1 e^{-\gamma n/4} + T_\gamma(n/2)\Bigr) ,
```

with Ψ_γ(d) ≤ C_{N,γ,M}(1+d)^{−N} for every N ≥ 1.
