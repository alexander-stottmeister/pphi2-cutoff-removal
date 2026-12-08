# Part II — resolution on a spatial torus

The 8 December manuscript identifies the weakly coupled periodic quartic vacua
with the Part I line vacuum on every fixed finite set of physical coarse modes.
The December companion gives the fixed-torus and Gaussian results used below.
[Joint quartic limit](local-quartic-limit.pdf) · [Research and verification note](local-quartic-research.md) · [Cutoffs and resolution](../companion/cutoffs-and-resolution.pdf)

## Mathematical status

- **Matched Wick quartic on a fixed torus.** Fix the spatial torus of circumference
  $2L$, mass $m>0$, coupling $\lambda\ge0$, and coarse scale $M$. The full sequence
  of nearest-neighbour lattice ground states with $g_N\equiv1$, pulled back by
  $\alpha_M^N$, converges to the ground state of V3's continuum Hamiltonian $K_L$
  pulled back by $\beta_M$. V4 closes (II.11) on Weyl generators and identifies the
  projective limit. At this fixed coarse scale the two regular representations
  give trace-one densities in the same finite-mode Schrödinger representation.
  The densities converge in trace norm, equivalently in the norm of the restricted
  states on the whole coarse Weyl algebra. The density argument gives a qualitative
  quartic vacuum limit. V4's explicit rate concerns thermal expectations on bounded
  positive-time windows. [V4](v4_assembly.pdf)
- **Fixed-volume gap and Wick convention.** The lattice gaps
  $E_1(N)-E_0(N)$ converge to the strictly positive continuum torus gap $\gamma_L$.
  In particular they are bounded away from zero at sufficiently fine scales for
  each fixed $L$. The lattice and continuum quartics each use their own vacuum Wick
  covariance. Their tadpole offset $\log(4/\pi)/(2\pi)$ cancels in the comparison,
  giving the continuum Wick quartic with no added quadratic or constant term.
  [V2](v2_interaction_comparison.pdf) · [V3](v3_continuum_package.pdf) ·
  [V4](v4_assembly.pdf)
- **Gaussian fixed-coarse rate and joint limit.** At fixed $L$ and $M$, free
  lattice-to-continuum convergence holds on the whole coarse algebra in trace norm
  at rate $O(2^{-\theta(N-M)})$, with $\eta=2-\log_2 3$ and
  $\theta=2\eta/(5+\eta)$. For any fixed finite set $X\subset\varepsilon_M\mathbb Z$
  of physical coarse sites, the free lattice pullbacks also converge in trace norm
  to the line free vacuum pulled back by the unperiodized $D4$ map. With the physical
  mesh $\varepsilon_M$ fixed and dyadic half-lengths $L=2^j\varepsilon_M$ ($j\ge M$),
  the trace-norm error at large $L$ is bounded by
  $C_{m,\varepsilon_M,X}(2^{-\theta(N-M)}+s_L^{-1/2}e^{-ms_L})$, where $s_L$ is
  $2L$ minus the diameter of the union of the coarse scaling-function supports.
  The homogeneous quadratic comparison uses the common effective mass and, when
  there is a linear term, the same coherent displacement in both models.
  [Covariance rate](lamport_part_ii_free_fixed_coarse_rate.pdf)
- **Moving ultraviolet obstruction.** The finest-scale local state-norm target
  fails already for the free massive field. Norm-one momentum Weyl operators
  supported in a fixed physical interval probe momenta of order
  $\varepsilon_N^{-1}$ and leave a positive limiting lower bound on the state-norm
  difference. This obstruction also survives a common homogeneous quadratic mass
  change and a matched linear displacement.
  [Quadratic obstruction](lamport_part_ii_quadratic_obstruction.tex)
- **Interacting torus-to-line and joint limits.** At sufficiently weak coupling the
  continuum circle vacua and the matched quartic lattice vacua converge in trace
  norm to the Part I line vacuum on each fixed finite set of physical D4 modes.
  The continuum circumferences are arbitrary. On the compatible dyadic lattices
  the refinement and volume limits may be taken at any relative speed. Lattice
  profiles in $[0,1]$ may tend to one in local physical mean. For the homogeneous
  lattice the refinement error relative to the matching circle tends to zero
  uniformly over sufficiently large admissible volumes.
  [Theorem 1.1](local-quartic-limit.pdf) · [Source](local-quartic-limit.tex)
- **Uniform estimates at weak coupling.** For any fixed $0<\kappa<1$ and
  sufficiently small $\lambda/m^2$, the excitation gap is at least $\kappa m$
  on homogeneous continuum circles and sufficiently fine periodic lattices with
  arbitrary profiles in $[0,1]$, for $2mL\ge1$. All fixed local sharp-time
  interaction moments are bounded uniformly in these regulators. A uniform
  bound on the occupation of the fixed coarse modes converts errors in finitely
  many Weyl measurements into a bound for their reduced density. An explicit
  trace-norm rate in the mesh and circumference remains open.
  [Estimates and remaining questions](local-quartic-research.md)
- **Momentum and dynamics.** For $p\ne0$, a sharp-time momentum source $\delta'_0\otimes p$
  has infinite free Euclidean covariance norm even at fixed spatial lattice
  spacing, since Euclidean time is continuous. The thermal Weyl formula instead
  implements the momentum factor by a field-configuration jump and its harmonic
  mean shift. A resolution-uniform interacting Lieb–Robinson bound for the Wick
  quartic remains open here. The cited anharmonic bound assumes
  $V'\in L^1(\mathbb R)$, while the Wick quartic derivative grows cubically.
  [Momentum-source obstruction](gate_II11_scoping.pdf) ·
  [Thermal Weyl formula](v1_thermal_representations.pdf) ·
  [Lieb–Robinson hypothesis](lamport_part_ii_weyl_reduction.pdf)

## Files

- `lamport_part_ii_quadratic_obstruction.tex`: Lamport-form proof, exact free estimates,
  source-scope audit, claim ledger, and corrected dependency order.
- `lamport_part_ii_model_sheet.tex`: exact torus/lattice/CCR conventions, \(D4\) map,
  nearest-neighbour Hamiltonian, Wick convention, and closed-form construction of the
  finite-scale interacting ground states.
- `lamport_part_ii_projective_compactness.tex`: the earlier cofinal-subnet
  compactness theorem, symmetry inheritance, and counterexamples concerning
  iterated and joint limits. V4 upgrades the fixed-volume cluster statement
  to full-sequence convergence and identifies the limit.
- `lamport_part_ii_free_fixed_coarse_rate.tex`: explicit covariance-symbol proof of
  \[
    |\omega_{M+r,L}^{(0)}\circ\alpha_M^{M+r}(W_M(\xi))
      -\omega_L^{(0)}\circ\beta_M(W_M(\xi))|
    \le (C_Q/4)2^{-\theta r},
  \]
  with \(\theta=2\eta/(5+\eta)\) and
  \(\eta=2(1-\log_2\sqrt3)\).
- `v1_thermal_representations.tex`, `v2_interaction_comparison.tex`,
  `v3_continuum_package.tex`, `v4_assembly.tex`: thermal Weyl formulas,
  interaction comparison and stability, the continuum torus Hamiltonian,
  and the proof of the fixed-volume limit.
- `gate_II11_scoping.tex`: formulation of (II.11), the momentum-source
  obstruction, and the spectral lemmas used in V4.
- `lamport_part_ii_weyl_reduction.tex`: proof that convergence on every fixed coarse
  Weyl generator implies convergence on the whole coarse algebra, projective consistency,
  and continuum identification; it also proves the precise failure of the cited
  anharmonic Lieb--Robinson hypothesis for the Wick quartic.
- `citation_screenshot_dossier_part_ii.tex`: page images for every source result used in the
  source-scope audit, with explicit positive and negative scope statements.
- `m2_ii_checkpoint.py`: reproducible finite-torus evaluation of the analytically derived
  quadratic forms, group velocity, and Wick asymptotic.
- `m2_ii_checkpoint.out`: checked output from the project virtual environment.
- `free_rate_checkpoint.py`: sampled arithmetic and normalization checks for the analytic
  \(D4\) filter envelope, filter tail, and dispersion inequalities.

## Reproduction

From the repository root:

```sh
python3 part_ii/m2_ii_checkpoint.py
python3 part_ii/free_rate_checkpoint.py
OPENBLAS_NUM_THREADS=1 python3 part_ii/local_quartic_jump_check.py
```

The scripts use NumPy. The quadratic and compact-jump calculations also use
SciPy. The compact-jump check compares an oscillator wavefunction overlap
with imaginary-time propagation in a nonzero Wick-quartic potential.

## August 2026 development and audit history

**12 August 2026.** The status at the start of this sequence recorded the completion
of the then-current Part I argument in `../part_i/main.tex` (then 36 pp) and the
absence of dependencies on its earlier status. The remaining Part II gate was
(II.11). Its preparatory scoping pass in `gate_II11_scoping.tex` (then 9 pp) set out
the minimal logical requirements
(pointwise-in-ξ suffices — uniformity demoted), the sharp-time momentum-source
obstruction (Lemma 2.1: the H⁻¹ integral diverges, so step (2) of the old attack plan
is unimplementable as written), the amended architecture (thermal two-torus route,
statements A1–A8, with the interchange and Laplace-transfer lemmas proved), the
fallback route B and its precise defect, the import-acquisition list
(Høegh-Krohn 1974; Figari–Høegh-Krohn–Nappi 1975), and the V0–V4 execution phases with
gates. Phase V0 (numeric falsification checkpoint) **passed 2026-08-12**:
`v0_checkpoint.py` / `v0_checkpoint.out` — thermal formulas ED-verified (corner-projected
CCR checks after a truncation-artifact diagnosis), thermal rate t-uniform (slopes drift
0.0000; measured decay 2^{−1.01r}), interchange mechanism verified on Wick-quartic toys,
and the A4b dictionary constant identified and confirmed to 3.6e-10:
δ_∞ = log(4/π)/(2π). Phase V1 **complete 2026-08-12**:
`v1_thermal_representations.tex` (12 pp) proves A2(a) (kernel identity + exact
interacting mean-shift representation — the harmonic jump interpolant is Mehler-chain
harmonic exactly, the shift constant is the classical action = the momentum half of
¼Q^{(t)}, and the shift phase cancels the CCR phase), A3(a) (lattice + continuum free
closed forms, two independent proofs agreeing), and A3(b) (thermal fixed-coarse rate,
uniform on [t₀,∞]); A2(b) is reduced to the single clause (A1-iv) (periodic FK for
e^{−tK_L}), reassigned to V3. Phase V2 **complete 2026-08-12**:
`v2_interaction_comparison.tex` (16 pp) proves A4(a) (same-noise coupling;
‖`\mathcal U_N`−`\mathcal U`‖_{L²} ≤ C(1+t)(1+L)·ε_N·log_N^{3/2}, all three error mechanisms —
dispersion/missing-modes/aliasing — at O(ε²log^{2–3}) of the squared norm; the second
chaos via an exact-square identity), A4(b) (dictionary |δ_N − log(4/π)/(2π)| ≤ C(m,L)ε_N
with explicit constant; the initial convention lock claimed a shifted
truncation-convention polynomial φ⁴ − 6δ_∞φ² + 3δ_∞². Round 2 overturned that identification), A4(c)
(closed-form interpolant H = (ρ/2)sh(ω(s−t/2))/sh(ωt/2); shift fields bounded by coarse
data Σ_M(p) uniformly in N; symbol convergence at rate 2^{−r(1+η)/2}; shifted-interaction
comparison O(2^{−r(1+η)/4} + ε_N log_N)), and A5 (uniform-in-N Nelson bounds, plain and
shifted, by the Part-I App-C pattern: dyadic comparison scale, Γ(e^{−τ})
hypercontractive comparison, doubly-exponential tail). Import register in its §8.
Phase V3 **complete 2026-08-12**: `v3_continuum_package.tex` (15 pp) proves Statement
A1 in full and closes A2(b) — (A1-i) K_L constructed as the strong limit of mode-truncated
semigroups, self-adjoint, ≥ −c_λ and ≥ ½H₀−c, acting as H₀+V_L on cylinder vectors
(operator and form sum; ESA/Segal uniqueness scope-fenced as not consumed); (A1-ii)
e^{−tK_L} trace class ∀t>0 with `\mathcal J_1`-norm cylinder approximation, discrete spectrum,
μ_j ≥ ½ν_j−c, eigenvalue convergence (hypercontractive ladder + one Duhamel at t₂=2s₄
⟹ norm convergence; eigenvalue-DCT); (A1-iii) positivity improving (limit FK + Simon
Thm I.16 two-time pair positivity) ⟹ simple ground state Ω_L > 0, gap γ_L > 0,
ω^{ct}_{L,λ} = its vector state on `\mathfrak W(T_L)`; (A1-iv) Z_∞(t) = Z₀(t)E_per[e^{−`\mathcal U_t`}] and
the Weyl mean-shift identity for e^{−tK_L} in V1 Def 8.1's exact form for all D4-refined
symbols — A2(b) closed (Cor 6.3). Import decision: **proof, not import** — Høegh-Krohn
(1974)/FHN (1975) not consumed; only printed import = Simon-book Γ(A) cluster
(I.12/I.15/I.16/I.17 — the Part-I A:hyper source), dossier addendum E19–E23 with page
images in `dossier_images/`. Phase V4 **proof content complete 2026-08-12**: `v4_assembly.tex` (9 pp) proves A6
(|F_N(t;ξ) − F_∞(t;ξ)| ≤ C_ξ(2^{−rη/4} + ε_N log^{3/2}), via the two mean-shift
representations compared on the V2 coupling space; new action-prefactor and
source-phase lemmas), A7 (normal-ordered partition convergence Z̃_N(t) → Tr e^{−tK_L};
uniform Ẽ₀-bound; scoping Lemma 3.2 ⟹ Ẽ_j(N) → μ_j, E₁(N)−E₀(N) → γ_L > 0 —
the derived eventual gap — and D_N(t) → D_∞(t); the final version restricts the
partition and tail limits to $t\ge t_*$), and A8 (spectral tail bound + scoping
Lemma 3.1 ⟹ **gate (II.11) closed** pointwise in M, ξ; Weyl-reduction Thm 1.1 +
Cor 3.1 + Prop 4.1 ⟹ full-sequence identified fixed-coarse theorem: unique Ω_∞ on
`\mathfrak W_∞` with Ω_∞ = ω^{ct}_{L,λ}∘β, ℤ₂-invariant; the cofinal-subnet cluster statement is
superseded). Errata register (v4 Rem 1.1): V1 (14) integrand reading (interaction only);
scoping A7 free-factor display must be normal-ordered. The initial adversarial pass
over V0–V4 was run
2026-08-12 but was cut short by usage-credit exhaustion: reviewers for V1, V3 and
V4+scoping completed; the V2 reviewer and the cross-document interface/citation auditor
died mid-run; the independent verification fleet never launched. 14 findings (0
breaking, 5 moderate, 9 minor) were adjudicated by the author instead of independent
refuters and **all 14 are repaired** (all five documents recompile clean). The five
moderate ones: V1 display (15) double-counted the Wick correction (Appell property);
V1 import (I1) cited the flat-kernel model-sheet FK where the Mehler-reference FK is
needed — repaired by restating (I1) as V3 Thm 3.1(ii) under the lattice dictionary,
with an acyclicity note (this shows erratum E1 was understated); V3 Thm 4.1(i)'s form
extension was invalid (lower semicontinuity runs the wrong way) — repaired by a
self-contained Legendre/resolvent-antitonicity argument needing no form core; V3
Lemma 2.5 needed hypothesis (N0) (ℓ-increments ≤ log 2, automatic for the full tails
used); the symbol-difference exponent is −2, not −3 (V4 Lemma 3.2(ii), V2 Lemma 6.4 —
both conclusions survive). New V4 Lemma 6.3 supplies the injective *-hom
β: `\mathfrak W_∞` → `\mathfrak W_{ct}` that Weyl-reduction Cor 3.1 assumes. **Round 2 (12 Aug 2026) closed those coverage gaps** — V2 review, interface/citation
audit, 4 audits of the round-1 repairs, and the verification layer; 11 agents, all
completed. It found **one BREAKING defect, independently by both reviewers and
confirmed by four verifiers: V2 Corollary 5.2 (the "convention lock") was false.** The
lattice and continuum fields' equal-point variances differ by the same δ_∞ as their
Wick constants, so the offsets cancel and **no counterterm survives: the gate endpoint
is (a,b) = (0,0) and the continuum polynomial is plain φ⁴** (V3 §1 had inherited the
wrong endpoint, which would have identified the limit with the ground state of the
wrong operator). No estimate in V0–V4 changes: V3 is proved for arbitrary (a,b) and V4
was already written for (0,0). δ_∞ = log(4/π)/(2π) remains correct as the tadpole
offset. Round 2 also found **7 of the 14 round-1 repairs not sound**, including one
(the hypercontractive-ladder fix) that a failed edit script had never written to the
file, and a numbering regression in which a newly numbered V1 display silently broke 8
citations in V4 (fixed by de-numbering it). All round-2 findings are repaired; all five
documents recompile clean (0 errors, 0 undefined refs, 0 overfulls; V1 13pp, V2 17pp,
V3 16pp, V4 10pp, scoping 10pp). **Round 3 (12 Aug 2026)** audited the round-2 repairs, re-reviewed the corrected
convention, and added an end-to-end chain auditor charged with the species of error
round 2 exposed (is the gate's endpoint the same object at every link?). A mechanical
presence check first confirmed 26/26 round-2 edits were in the files. Outcome: **13
findings, all MINOR — 0 breaking, 0 moderate**, the first round with nothing above
minor, and the chain trace found no mismatch. Two of the round-2 repairs were themselves
slightly wrong (a mis-transcribed constant, 2π too large; and a sparse-family witness
that does not actually witness the necessity of hypothesis (N0) — only a *tower* family
does); V1's uniform shift bound did not follow from the display it cited (true, but only
via the closed form); V4's B₁ was a lattice-only supremum applied to a continuum
quantity; and V2's abstract still carried the refuted δ_∞ framing. All 13 repaired,
all verified present, all five documents compile clean (V1 13pp, V2 17pp, V3 16pp,
V4 10pp, scoping 10pp; 0 errors, 0 undefined refs, 0 overfulls). Severity across the
three rounds: breaking 0→1→0, moderate 5→(7 defective repairs)→0. **The mathematical
content of gate (II.11) and of the full-sequence identified fixed-coarse theorem stands
as written.** **Round 4 (12 Aug 2026)** audited those 13 repairs (three per-file auditors plus a
cross-cutting auditor covering truncation-family consistency, the full citation digraph,
a δ_∞ sweep, ledger truth and every quoted numeric value): **26 verdicts — 19 SOUND,
7 INCOMPLETE, 0 WRONG** — plus 21 new findings, all minor. First round in which no
repair was mathematically wrong; every INCOMPLETE was a citation, register or
statement-vs-proof mismatch. Notable: V4's B₁ cited V3 Lemma 6.1(iv) for the continuum
member when that lemma covers only the truncated family (fixed upstream by extending the
lemma); V1 Theorem 5.4's statement had not been updated to its own repaired proof
(‖H_p‖_∞ ≤ ½‖p‖, no t₀ or m dependence); the round-3 V1 repair had created an unrecorded
V1→V2 citation edge (removed by making the derivation self-contained); V3's
(N0)-necessity remark was wrong in three further ways (witnesses outside Γ_∞, a lossy
ρ_b arguing the wrong direction, and claiming divergence of the integral where only the
proof's bound diverges); and the Γ_N-vs-symmetric-band one-mode asymmetry that round 3
fixed in V2 §5 still survived in §4. All repaired; 19/19 presence check; all five
documents compile clean (V1 13pp, V2 17pp, V3 16pp, V4 11pp, scoping 10pp).
Convergence: breaking 0→1→0→0, moderate 5→7→0→0. Round 4 recorded a clean
end-to-end trace with no outstanding breaking or moderate finding. Further rounds
and the independent audit followed. It also recorded a notation collision between
the coupling-space field and the $D4$ exponent, and tracked the second-reader check
for the GJS page images used in the historical Part I route. See [strategy.md](../strategy.md).

**16 August 2026.** A fresh reconstruction and source audit led to repairs for the
omitted four-edge sector, the false asymmetric-band cross equality, the complex
mixed surrogate, the undefined shifted remainder, and the missing $j=3$ input-tail
derivation in V2. Repairs to V3 covered its periodic tails, finite-mode normalization,
and the invalid use of interaction coercivity for compactness at $\lambda=0$.
V4 and the gate use the repaired statements. All target PDFs compiled without
unresolved references or citations. [Post-repair checks](../repair_2026_08_16/) ·
[Fresh audit and reconstruction](../fresh_audit_2026_08_16/)

Eight session-rounds ran over `v1`-`v4` and `gate_II11_scoping` (13 Aug: rounds 1-4
repair-audits; rounds 5-7 re-derivations that found and fixed the defective coupling, the
Nyquist zero, and the small-t threading), followed by the **independent fresh audit of
16 Aug 2026** (`../fresh_audit_2026_08_16/`, `../repair_2026_08_16/`): a full Lamport
reconstruction of Parts I+II, a severity-ranked critical audit (8 findings, one CRITICAL:
V2 section 6 judged not derived and rebuilt with an exact Fourier partition), a citation
dossier with page images, and a post-repair audit that found and repaired two further
proof-breaking defects (the complex asymmetric mixed surrogate, now Re(.); the invalid
lambda=0 compactness argument, now a free-form Hermite-tail proof). The two instruments
cross-validated: the fresh audit caught a false edge-sector claim written by the session
rounds hours earlier (four edge momenta CAN conserve; Delta_4e = O(t eps^5)), and the
session rounds' amended coupling, exact second chaos, and standing hypotheses all
survived its re-derivation verbatim.

**Verification of 25 Aug 2026:** frozen SHA-256 hashes match the sources; all 13
load-bearing round-5-7 items present; 109/109 by-number cross-document citations
resolve; independent numerics reproduce the edge enumeration {0:489,1:288,2:108,3:0,4:6},
the cyclic-covariance inverse (5.2e-16), the complex-surrogate witness, and
Delta_4e/eps^5 = const; all five documents compile clean (V1 14pp, V2 24pp, V3 21pp,
V4 14pp, scoping 11pp). V1 Remark 5.5 gained a one-sentence normalization clarification
(canonical modes carry c_omega; verified against the diagonalized chain to 4e-14) —
the only post-freeze edit.

The 25 August record also confirmed (II.11) and the completion of the independent
pass at the stated import scope. The estimates that use the periodic convolution
bounds take $t\ge t_0$ with $t_0L\ge1$. The A5 constants can depend on
$arepsilon_M$, and the target continuum state is the vacuum of the constructed
$K_L$. The record retained the V2/V4 notation collision and the second-reader
check for the imported GJS pages in the historical Part I route.
