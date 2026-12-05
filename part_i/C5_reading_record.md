# C5 reading record — second human reader, GJS 1974 page images

**5 December 2026.** The revised Theorem 12.2 uses temporal clustering for two single-time groups at fixed spatial cutoff. The box-constant calculation in D.4, the integrated comparisons in D.5–D.6 and the single-time comparisons at general spacetime cutoffs in D.7 have separate source scopes. Remarks on (1.1.16) now explain how to bound the one-point prefactor on the required slabs or finite boxes. This revision leaves all thirteen human verdict fields available for comparison with the source pages. [Current proof and verification record](README.md)

**Purpose.** Audit closure item C5 (Part I, Appendix B "External residue"; `strategy.md` §5)
is the one residue of the Part I manuscript that is not closable by the machine record:
a second human reader confirms, on the page images in `audit_2026/evidence/`, that the
source passages transcribed into `part_i/main.tex` say what the manuscript says they say.
Every item below is a **verbatim comparison**, not a mathematical judgement.

**Source.** J. Glimm, A. Jaffe, T. Spencer, *The Wightman axioms and particle structure in
the P(φ)₂ quantum field model*, Ann. of Math. **100** (1974) 585–632 (`[GJS]` in main.tex).
Printed page = PDF page + 583 in the JSTOR scan.

**Verdict vocabulary.** For each item enter one of
`MATCHES` (the page image says exactly what the manuscript quotes/uses),
`DIFFERS` (state the difference verbatim),
`AMBIGUOUS` (state what is illegible or open to a second reading).
Leave the mathematics alone: the question is only "does the page say this".

| field | entry |
|---|---|
| Reader | _________________________ |
| Date read | _________________________ |
| Copy used | JSTOR scan (`gjs74.pdf`) / journal print / other: __________ |
| Overall verdict | _________________________ |

Manuscript build the record refers to: `part_i/main.tex`, integration of Appendix D of
7 November 2026 (title-page notice), Assumption A8 items (i)–(viii) with (iv-T), (vii′) and the
unnumbered source fact of the retired item (vi). Assumption A8 is unchanged in the version of
11 November 2026 (Appendix E); in the version of 23 November 2026 only the opening of its Scope
paragraph is reworded (the sentence on Theorem 1.1.8, pp. 595 and 597, now also citing p. 629,
and the sentence on a stricter standard), and no item (i)–(viii) and no point (a)–(d) of the
Scope changed. Since 7 November 2026, items 1–4 carry the
imports of A8 (Theorem 1.1.7 is the one GJS theorem imported; item 1(e) also the reading of
(1.8)); items 10–11, item 12(a),(c) and item 9(c) carry the readings of the Scope paragraph,
points (b)–(d), including the item A8(iv)-T (the transverse case: the printed statement
covers it, the rotation sentence of p. 597 and the "monomials of type (1.1.5)" of p. 596 show
that the printed proof does not reach it) and the reading of the monomials as the objects
constructed in Appendix D; the rest of items 5–9 and 12, and item 13 (Theorem 1.1.8,
Theorem 1.1.11 and the pages behind the retired item (vi)), are corroboration. From 31 October to 6 November 2026, items 1–4, 9, 12 and 13 carried the
imports of A8 (item 2 also the admissibility of B = I).

---

## Items 1–7 (original checklist, 16 August 2026)

### 1. Cutoff class and the measure `dq_h` — p. 589 (PDF 6)
- Image: `gjs-p589-06.png` (also `gjs-source-05/06.png`).
- To confirm: (a) the class is "Let h be a function with compact support in R², and let
  0 ≤ h ≤ 1"; (b) `dq_h` is the normalized interacting measure with cutoff h; (c) the
  phrase describing the limit is "h → 1 through rectangular cutoffs" (or record the exact
  wording); (d) footnote 5: "The construction [17] of the measure dq assumes Theorem 1.1.7,
  and consequently the n = 0 case of Theorem 1.1.11."; (e) (added 7 November 2026) the
  definition "(1.8) V(h) = λ∫_{R²} :P(Φ(x)): h(x)dx as a function on S′(R²), where : : denotes
  Wick order with respect to the measure dΦ, as in [9], [1]", as quoted in Appendix D,
  Remark N.2(iv) (the reading that identifies the record's U_h of Assumption A3 with GJS's V(h)
  rests on it; A8 Scope (d)).
- Manuscript sites: A8(i) (class `\mathcal C_E`, `lem:classes`), A8(vi) (slab family
  `\mathcal C_E^{slab}` ⊂ `\mathcal C_E`), A8(vii′)(a) (corroboration since 31 October 2026).
- Verdict: ________  Notes: ______________________________________________

### 2. Localized monomials, localization squares, N(Δ) — p. 593 (PDF 10)
- Image: `gjs-theorems-10.png`.
- To confirm: (1.1.5)–(1.1.6); the localization squares are unit lattice squares centred at
  lattice sites (record the exact convention printed); N(Δ) counts fields localized in Δ;
  the degree restriction n_i < n̄; footnote 9 wording; and (added 31 October 2026) the
  sentence "Since there is no restriction on r, Q still may have an arbitrarily large
  degree", on which the admissibility of a degree-zero monomial B = I in item 13 rests in
  part (the manuscript rests it first on GJS's own use, pp. 597, 600, 629).
- Manuscript sites: A8(ii), Remark 6.3 (`rem:row`), Lemma 7.4 (`lem:ce2strip`).
- Verdict: ________  Notes: ______________________________________________

### 3. The norms (1.1.7)–(1.1.9) — p. 594 (PDF 11)
- Image: `gjs-theorems-11.png`.
- To confirm, character by character: ‖Q‖ = K₁[∏_Δ K₂^{2N(Δ)} N(Δ)!] ‖w‖₂ and the same for
  ‖Q(x₀)‖ with ‖w(x₀,·)‖₂; **one** overall K₁ (first power); local weight K₂^{2N(Δ)}
  (exponent 2N(Δ), not N(Δ)); N(Δ)! (not (2N)!); (1.1.9) ‖Q‖ = Σ_i ‖Q_i‖ for sums of
  localized monomials.
- Manuscript sites: `eq:printednorm`, every explicit constant (e.g. the (M₂) constant
  M² = 9 C₈ K₁ K₂^{8p′} (4p′)! λ² (Σ|a_n|)² in §5), gate R2 note in the Scope paragraph.
- Verdict: ________  Notes: ______________________________________________

### 4. Theorem 1.1.7 (CE2) and the dilation — p. 594 (PDF 11) and p. 590 (PDF 7)
- Images: `gjs-theorems-11.png`, `gjs-scaling-07.png`.
- To confirm: Theorem 1.1.7 reads "Let m₀, K₂ and K₁ be sufficiently large and let λ be
  sufficiently small. There are constants 0 < m₁ and O(1) independent of h, Q₁ and Q₂ such
  that (1.1.10) |∫Q₁Q₂dq_h − ∫Q₁dq_h ∫Q₂dq_h| ≤ O(1) e^{−m₁d} ‖Q₁‖ ‖Q₂‖"; d is "the width of
  the widest strip bounded by two parallel lines, and separating the {Δ⁽¹⁾} from the
  {Δ⁽²⁾}" (any orientation); p. 590: the dilation sends (m₀, λ) ↦ (s⁻¹m₀, s⁻²λ).
- Manuscript sites: Source Fact 2.2 (`sf:CE2`), Lemma 7.4, Proposition 3.2 (`prop:scaling`).
- Verdict: ________  Notes: ______________________________________________

### 5. Theorem 1.1.8 (CE1) verbatim — p. 595 (PDF 12)
- Image: `gjs-theorems-12.png`.
- To confirm: "THEOREM 1.1.8. For Q(x₀) of the form (1.1.5), |∫Q(x₀)dq_h| ≤ O(1)‖Q(x₀)‖,
  uniformly as h → 1."; the Feynman–Kac identity ∫Q(x₀)dq = ⟨Ω, θ⟩ with θ from (1.1.13);
  the Remark's n-point bound |S_h(f₁⊗…⊗f_n)| ≤ n! ∏`|f_i|_{\mathcal S}` with the norm "independent of h".
- Manuscript sites: Source Fact 2.3 (`sf:CE1`). The one-sentence statement is a
  limit-uniformity statement; since 31 October 2026 the scope used is fixed by items 9, 12
  and 13 (A8(vi) read off Theorem 1.1.11), with items 6 and 8 as corroboration.
- Verdict: ________  Notes: ______________________________________________

### 6. The uniformity sentence and the special-case identification — p. 629 (PDF 46)
- Images: `gjs-uniform-46.png`, `gjs-uniformity-46.png`.
- To confirm: (a) "It is important to work with a translation invariant Hamiltonian, in
  order that time translation preserve subspaces of bounded momentum. The estimates of
  Theorems 1.1.8, 1.1.11, 3.1 and 4.1 are uniform in the space cutoff h, and the path space
  integrals converge as h → 1. Thus these theorems hold in the infinite volume limit, and we
  proceed to work in the limit h = 1."; (b) earlier on the same page: "Theorem 1.1.11 follows
  from this inequality, while Theorem 1.1.8 is the special case B = I, n = 0."; (c) the h of
  (a) is the dq_h cutoff of p. 589 (no other cutoff has been introduced under that name).
- Manuscript sites: Source Fact 2.4 (`sf:printed`), (vii′)(c), A8(vi) source fact (c), Scope paragraph points (a) and (d),
  Remark C.6 (via Source Fact 2.4).
- Verdict: ________  Notes: ______________________________________________

### 7. Hamiltonian cutoff class and ground state — p. 588 (PDF 5)
- Image: `gjs-source-05.png`.
- To confirm: (1.6) and the class of spatial cutoffs for H(g); essential self-adjointness;
  the ground eigenvalue is simple (record the exact statement and any citation the source
  gives for it); and (added 23 November 2026) the sentence that defines Fock space, "Fock
  space 𝓕 = L₂(𝒮′(R¹), dφ) is defined by the Gaussian measure dφ with mean zero and
  covariance μ⁻¹ = (− d²/dx₁² + m₀²)^{−1/2}, see [1]. Also : : denotes Wick ordering with
  respect to dφ." (transcribe exactly what `gjs-source-05.png` prints). The record's Gaussian
  measure dφ₀ has covariance C = (2μ)⁻¹ with μ = (−∂ₓ² + m₀²)^{1/2} (`main.tex` §2.1), and
  Assumption A1, Scope, records that the printed μ⁻¹ is literally 2C and that reading it as the
  inner product 2⟨f, Cg⟩ of ℋ_C is a reading not proved in the manuscript (since 23 November
  2026), and that the identification of the Fock-space sources' V(g), defined by normal
  ordering, with the record's V(g) is not proved in the manuscript and remains a reading.
- Manuscript sites: A8(i), A1 cross-reference.
- Verdict: ________  Notes: ______________________________________________

---

## Items 8–9 (added 5 September 2026 — scope of U_GJS)

### 8. Affine-path application of Theorem 1.1.7 — pp. 594–595 (PDF 11–12)
- Images: `gjs-theorems-11.png` (foot of p. 594), `gjs-theorems-12.png` (top of p. 595).
- To confirm, against Assumption A8(vii′)(a): (a) "For test functions f_i ∈ C₀^∞(`\mathcal O`) and for
  cutoff functions h₁ and h₂, we assert that (1.1.11) … ≤ 0(1)e^{−m₁d/2} [sic: the prefactor of
  (1.1.11) is printed with an upright digit zero, "0(1)", where the italic O(1) of (1.1.10) on the
  same page is meant; the manuscript transcribes it as printed since 7 November 2026] where
  d = dist(`\mathcal O`, suppt h₁ − h₂) [sic: "suppt" as printed], and then Theorem 1.1.1 follows."; (b) "let g = h₂ − h₁, and
  define g_i = gχ_{Δ_i}"; (c) (1.1.12): the derivative is taken along h₁ + αg, α ∈ [0, 1],
  and the three displayed lines match the manuscript's transcription (V(g), V(g_i),
  ⟨·⟩_{h₁+αg}); (d) "We apply Theorem 1.1.7 to each term in the sum to obtain
  |⟨Q⟩_{h₂} − ⟨Q⟩_{h₁}| ≤ Σ_{i∈Z²∩supp g} O(1)e^{−m₁ dist(`\mathcal O`,Δ_i)} ≤ O(1)e^{−m₁d/2}."; (e) "As a
  special case, the cutoff Schwinger functions S_h converge as h → 1."
- What this settles: the source applies Theorem 1.1.7 with its h-independent constant at
  every cutoff h₁ + α(h₂ − h₁) of an affine path between **arbitrary** cutoff functions of the
  p. 589 class — not only at rectangular cutoffs and not only in the limit. The manuscript's
  path h_{T,g_s} = (1−s)h_{T,g} + s h_{T,g′} is this family (A8(vii′)(a); corroboration since
  31 October 2026).
- Note that no restriction on h₁, h₂ beyond "cutoff functions" appears between (1.1.11) and
  the end of the proof; if the reader finds one, record it verbatim.
- Verdict: ________  Notes: ______________________________________________

### 9. Derivation of Theorem 1.1.7 from Theorems 1.1.8 and 1.1.11 — pp. 596–597 (PDF 13–14)
- Images: `gjs-proof-14.png` (p. 597); the proof heading is the last line of p. 596
  (PDF 13; the scan's OCR layer reads "Proof of Theorem 1.1.7, assuming Theorems 1.1.8 and
  1.1.11. Take").
- To confirm, against Assumption A8(vii′)(b): (a) heading as above; (b) "n = 0 in Theorem
  1.1.11 Then Q is a polynomial of degree zero, i. e., a constant. From the choice B = I, it
  follows that Q = ∫A dq_h + O(1)‖A‖e^{−m₀(1−ε)T}."; (c) "After rotating and translating the
  strip separating Q₁ and Q₂ in Theorem 1.1.7, and after choosing A = Q₁, B_T = Q₂ in Theorem
  1.1.11, the proof follows from Theorem 1.1.8, (1.1.16) and the above determination of Q.";
  (d) p. 596, (1.1.16): "|∫(A − Q)B_T dq_h| ≤ O(1)‖A‖‖B‖e^{−γT}, uniformly in h. We shall
  choose t_j = j, j ∈ Z."
- What this carries: from 31 October to 6 November 2026, (1.1.16) "uniformly in h" was the
  literal basis of A8(vi), together with items 12–13 (corroboration since A8(vi) was retired on
  7 November 2026); sub-item (c), the rotation sentence, carries the disclosure A8(iv)-T; the derivation of Theorem 1.1.7's constant from
  Theorem 1.1.8 **at the same h** is recorded in the Scope paragraph, point (c), as a fact about
  the source's proof that the record does not re-verify.
- Verdict: ________  Notes: ______________________________________________

---

## Items 10–13 (added 31 October 2026 — the re-sourcing of A8(vi) and the transverse case)

### 10. The two forms (1.1.5)–(1.1.6) and the multi-time notation — p. 593 (PDF 10) and p. 595 (PDF 12)
- Images: `gjs-theorems-10.png` (p. 593), `gjs-theorems-12.png` (p. 595).
- To confirm: (a) "(1.1.5) Q(x₀) = ∫dx⃗ w(x) ∏_{i=1}^r :Φ(x_i)^{n_i}:" and "(1.1.6) Q = ∫dx₀ Q(x₀)";
  (b) "Q is said to be localized if w(x) is supported in a product Δ_{j₁} × ··· × Δ_{j_n} ⊂ R^{2r}
  where Δ_{j_i} is the unit lattice square in R² centered at the lattice side j_i ∈ Z²" (the
  misprint "side" for "site" as printed); (c) "For a localized monomial Q or Q(x₀), let N(Δ) be
  the local degree"; (d) p. 595: "In the monomial Q(x₀) of (1.1.5), suppose x₀ = (x_{1,0}, ···,
  x_{r,0}) where x_{1,0} ≤ ··· ≤ x_{r,0}."
- Manuscript sites: A8(ii) (widened 31 October 2026); A8 Scope paragraph point (b), on which
  p. 595's multi-time notation bears (the transverse case; Phase B of `ugjs/PLAN.md`).
- Verdict: ________  Notes: ______________________________________________

### 11. Theorem 1.1.7's pair and strip, with no orientation prescribed — p. 594 (PDF 11)
- Image: `gjs-theorems-11.png`.
- To confirm: "For two localized monomials Q₁ and Q₂, with disjoint localization squares
  {Δ^{(1)}_{j_i}} and {Δ^{(2)}_{j_l}} respectively, let d be the width of the widest strip
  bounded by two parallel lines, and separating the {Δ^{(1)}_{j_i}} from the {Δ^{(2)}_{j_l}}";
  then Theorem 1.1.7 as in item 4, with no orientation of the strip prescribed.
- Manuscript sites: Source Fact 2.2, A8 Scope paragraph point (b), Lemma 7.4.
- Verdict: ________  Notes: ______________________________________________

### 12. Theorem 1.1.11's setting and the rotation sentence — pp. 596–597 (PDF 13–14)
- Images: `gjs-thm1111-13.png` (p. 596; new, 31 October 2026), `gjs-proof-14.png` (p. 597).
- To confirm, against the unnumbered source fact of A8(vi): (a) "We let A and B denote
  monomials of type (1.1.5) of degree |A| and |B| and with kernels w_A and w_B respectively.
  We assume that A is localized at times x_{i0} ≤ 0, and that B is localized at times
  x_{i0} ≥ 0. Let B_T denote the translate of B at time T > 0, so that B_T is localized at
  times ≥ T."; (b) Theorem 1.1.11 verbatim with (1.1.14)–(1.1.16) and "uniformly in h. We
  shall choose t_j = j, j ∈ Z."; and p. 596's restriction "In the next two results, we take all
  times x_{1,0} = t = ··· = x_{r,0} equal in Q(x₀). To indicate this restriction, we write Q(t)
  in place of Q(x₀)."; (c) p. 597: "After rotating and translating the strip
  separating Q₁ and Q₂ in Theorem 1.1.7, and after choosing A = Q₁, B_T = Q₂ in Theorem
  1.1.11, the proof follows from Theorem 1.1.8, (1.1.16) and the above determination of Q."
- What this carries: from 31 October to 6 November 2026, the re-sourcing of A8(vi) (degree-zero
  B; the printed range T > 0; corroboration since 7 November 2026); and, now, sub-items (a) and
  (c) the Scope paragraph's point (b) and the import A8(iv)-T (the printed proof reaches
  sharp-time monomials only across strips parallel to the time-zero line).
- Verdict: ________  Notes: ______________________________________________

### 13. GJS's own specialization, and the hypotheses of Theorem 4.1 — p. 600 (PDF 17) and p. 628 (PDF 45)
- Images: `gjs-proof118-17.png` (p. 600), `gjs-thm41-45.png` (p. 628); both new, 31 October 2026.
- To confirm, p. 600: "Proof of Theorem 1.1.8, assuming Theorem 1.1.10. Choose T = 0 and B = I in
  Theorem 1.1.11. Then Q = 0, so Theorem 1.1.8 is a special case of Theorem 1.1.10." (the
  printed "1.1.10" where the argument uses 1.1.11, as recorded [sic] in the manuscript); and,
  lower on the page, "convergence of our expansions requires both sufficiently small λ and
  sufficiently large m₀". P. 628: "THEOREM 4.1. Let ε and n be given. Let m₀, K₂ and K₁ be
  sufficiently large, and let λ be sufficiently small. Then the n-particle cluster expansion
  (4.3) is norm decreasing." and the heading "Proof of Theorems 1.1.8 and 1.1.11. Divide (4.3)
  by ∫e^{−V}dΦ_{C₀} and set".
- Manuscript sites: A8(vi) source fact (b), the reading paragraph and its remark (3); §2.6.
- Verdict: ________  Notes: ______________________________________________

---

## What a completed record closes

- All thirteen `MATCHES` (items 1–13): C5 is closed; Appendix B "External residue" and `strategy.md` can be
  updated to "closed on <date> by <reader>". The status of the imports does not change (they
  are printed statements by design), but their transcription is then independently
  confirmed.
- Any `DIFFERS`: quote the difference here, then check whether a constant or a quantifier
  in `main.tex` depends on it (items 3, 4 → the constants of §§5–7 and Appendix D; items 10–11,
  9(c), 12(a),(c) → the Scope paragraph's points (b)–(d) and A8(iv)-T; item 1(e) → the reading
  of (1.8); the rest of items 2, 9, 12 and item 13 → the retired item (vi), corroboration only).
- Any `AMBIGUOUS`: consult a second copy of the source (journal print or a higher-resolution
  scan) before recording a verdict.
