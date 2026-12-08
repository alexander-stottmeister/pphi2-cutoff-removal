---
title: Status
---

# Status

Current results and the dated proof and audit record.

## Joint quartic limit, 8 December 2026

At sufficiently weak coupling the periodic quartic vacuum converges in trace norm to the Part I line vacuum on every fixed finite set of physical D4 modes. This holds for arbitrary growing continuum circumferences and for every joint sequence of refinements and growing compatible lattice tori. Lattice interaction profiles in $[0,1]$ may approach one locally in physical mean. The theorem and the bounds on the spectral gap, sharp-time interaction moments, and coarse-mode occupation are in `part_ii/local-quartic-limit.pdf`. [Part II results](#part-ii-and-the-fixed-coarse-torus-limit)

## Part I journal manuscript, 7 December 2026

Theorem 2.1 derives weak-coupling clustering uniformly for compact measurable spacetime cutoffs. Theorem 1.1 gives a cutoff gap of at least κm and a local vacuum error bounded by C exp(−κmd) for any fixed 0 < κ < 1 and sufficiently small λ/m², where m is the bare mass and d is the spatial plateau buffer. The line vacuum is pure and locally normal, and its own time-translation generator has a simple zero eigenvalue and gap at least κm. Proposition 3.5 gives the exact compact-cutoff gap m for quadratic interactions at all couplings. The general polynomial proof uses the journal’s connected expansion. [Journal manuscript](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/journal.pdf) · [Proof dependencies](imports.md)

## Consequences of the cutoff and resolution results

- **Euclidean thermodynamic limit.** The weighted comparison derived from Theorem 2.1 gives cutoff-independent limits of compactly supported Wick expectations under local L² convergence of the spacetime profiles to one. A plateau buffer of physical width d gives an error bounded by a constant times `(1 + md) exp(−κmd)`. Slab transfer identifies the sharp-time Wick expectations and the joint laws of compactly smeared fields on a fixed time slice with those of the line vacuum. [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)
- **Finite-cutoff spectra.** Every compact-cutoff Hamiltonian has essential spectrum containing $[m,\infty)$ at every nonnegative coupling in the construction. The infimum of the gaps over any smooth plateau tail equals the infimum over all compact cutoffs. The journal’s weak-coupling bound therefore gives $\kappa m\le\Delta(g)\le m$ for each compact cutoff in its range. [Companion, Proposition 2.1](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)
- **Sharp quadratic cutoff rates.** Write P(y) = P₂y² + P₁y + P₀ and μ = √(m² + 2λP₂). The full local algebra norm error is bounded by a constant times `d^(−1/2) exp(−2μd)` when P₁ = 0 and by a constant times `exp(−μd)` when λP₁ ≠ 0. For positive coupling, step cutoffs attain the corresponding orders on a fixed nonempty observation interval. The exponent κm in the general polynomial theorem remains a lower bound on the decay rate. [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)
- **Ground-state uniqueness.** In the homogeneous quadratic theory, shifting the field by a nonzero static solution s(x) = a exp(μx) + b exp(−μx) gives a distinct pure, locally normal ground state with gap μ. These shifts commute with the time evolution and are locally implemented by Weyl unitaries. The companion classifies the locally normal quadratic ground states as mixtures of these displacements and proves uniqueness within the spatially translation-invariant class. The corresponding classification for nonquadratic interactions remains open. [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)

## Part I revision of 5 December 2026

**Theorem 12.2.** At weak coupling, the error on a fixed local algebra is bounded by a constant times exp(−m₁d), where m₁ is the common lower bound on excitation energies and d is the distance to the cutoff. The associated vacuum is pure. Its time-translation generator has a simple eigenvalue at zero and the same lower bound on its excitation energies. [Rate formula](notation.md)

The proof of the gap uses GJS clustering between sharp-time observables separated in time. Finite-volume smoothing supplies the moment and density arguments for each cutoff. The gap then bounds the influence of a distant shell of interaction. Summation over shells gives uniform local moments of every finite order for cutoff ground states. This resolves the transverse-dependence issue for every conclusion of the main theorem.

For general spacetime cutoffs, Theorem D.5 and Corollary D.6 use time-integrated clustering to obtain a uniform sharp-time second moment and a weaker exponential estimate for its covariance with a distant interaction square. Theorem D.7 proves the moment independently by clearing and restoring the interaction in a disk. Its temporal clustering input ranges over all compact spacetime cutoffs and includes a nearby weak coupling. The original D.4 constant M_B uses A8(iv)-T. The scope of the GJS rotation argument and the second human reading remain questions about this edition’s source imports. [Imports and remaining source questions](imports.md)

The revision also specifies how to extend Feynman–Kac–Nelson slab formulas to the needed unbounded observables, proves the spectral-filter integral on individual vectors, and corrects the strip assignments and physical-coordinate moment bound in Appendix D.

At any coupling with the stated finite-cutoff construction for an even interaction, Corollary 13.4 also proves a conditional implication. If B3 and B4 hold, the cutoff gaps approach zero along an increasing cofinal sequence. Those hypotheses require a bounded local observable distinguishing two states and identify every symmetric ground state as their midpoint. Establishing them at a particular strong coupling is a separate problem.

## The free-field layer: found on 9 November 2026, repaired on 11 November, published on 21 November

A fresh audit on 9 November 2026 (round V4f; report
[`ugjs/council/v4f-free-field-report.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/ugjs/council/v4f-free-field-report.md))
found that `part_i/main.tex` used four standard properties of the free field that it neither
defined, derived nor imported:

1. the time-zero momentum field π₀ and the free Hamiltonian H₀ on Q-space, which were named
   and never defined;
2. the space translations as automorphisms of the algebra, which Theorem 12.2(4),
   Corollary 12.3 and Theorem 13.2 use, and their action on the net, τ_a(A(O)) = A(O + a),
   used in the proofs of Theorem 12.2(4) and Theorem 13.2;
3. the parity relation Θπ₀(h)Θ = −π₀(h), used in the proof of Theorem 12.2(4) and through it
   in Theorem 13.2;
4. the dilation unitary of Remark 3.3, on which the reduction to the source's mass rests.

No step was found to be false, and all four gaps were older than the integration of
7 November. From 11 to 21 November the public pages carried a notice that Theorem 12.2
was proved conditional on these four items (commit d2b106c). The record now has an Appendix E.
It defines the objects through the unitary between Fock space and Q-space of Simon's
Theorem I.11, proves how translations, parity and dilations act on the fields, on the local
algebras, on H₀ and on the interaction V(g), and, except for the dilation unitary, which has no
counterpart in the sources, identifies the objects with those of GJ2 (for GJ71 and Rosen70 a
declared reading since 23 November 2026). The printed statements it uses are listed in Assumption A1, whose items
(e)–(g) are new. Two fresh agents audited the repair on 11 November (round V5: one the
mathematics, one the sources and the integration). They found no critical error and three
major points: Remark 3.3 stated how the dynamics transports under the dilation without
deriving it, and two statements of the record about itself were inaccurate. These and the
minor points were repaired, and each repair to the manuscript was re-checked by the auditor who
had raised the finding (rounds V5b to V5d; reports
[`v5-math-report.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/ugjs/council/v5-math-report.md) and
[`v5-sources-report.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/ugjs/council/v5-sources-report.md)). The repair was committed on
11 November (73bbb76) and published on 21 November, after a third agent had checked its
documentation on 12 November and that check's three major and eight minor points had been
applied. All of them concern the documentation; two of the minor ones concern the title-page
notice of the manuscript, which was rebuilt (no statement, label or page number changed)
([`docs-check-2026-11-12-report.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/ugjs/council/docs-check-2026-11-12-report.md);
gate record in [`part_i/README.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/README.md), "Free-field appendix (2026-11-11)"). The notice is withdrawn: the status sentence stands as on
7 November, with the free-field layer now written out. That record had 125 pages; in that repair no
numbered statement changed its number, and no statement of a theorem, proposition, lemma or
corollary changed (Assumptions A1, A6 and A7 and Remark 3.3 did).

**Audit of 23 November 2026: one corollary restricted, wording corrected (published on 24 November).**
On 22 November a status council of three agents found no critical or major point and ten minor
ones (wording, sourcing, notation, machine paths). The author then commissioned two audits and the corrections. On 23 November
two fresh agents audited Appendix E for the third time and the passages on the path to
Theorems 12.2 and 13.2 that one agent or none had checked since their last change, among them
Theorem 13.2, Steps 2–4, and §14, which had had no full audit since August (`ugjs/council/v6-appendix-e-audit.md`, `ugjs/council/v6-chain-audit.md`).
Every proof they read holds for what it covers: Appendix E (E.1–E.7; every quotation it uses
compared with its page image, except A1(d)'s, Simon pp. 137–138, which E.5 inherits), the Locality paragraph of §2.1, Proposition 2.7, Lemma 2.8,
Lemma 9.3, Proposition 12.1, items (2), (3) and (5) of Theorem 12.2, and Theorem 13.2. One
statement claimed more than its proof. Corollary 12.3 spoke of all the ground states constructed
in §2 of Glimm and Jaffe's third paper, whose cutoff is not required to be at most 1, while its
proof, like Theorem 12.2, covers cutoffs 0 ≤ g ≤ 1 only. The corollary is now restricted to those
cutoffs and to P(ξ) = ξ⁴, the model of that paper. No other statement uses the corollary, and
Theorem 12.2 is unchanged in substance (only an attribution sentence inside it changed). Also
corrected:

- Hypothesis 13.1 now says that "ground state" is meant in the spectral sense of Proposition 12.1,
  and §13 that hypothesis (B2) is not used by Theorem 13.2;
- Proposition E.5(T) now states that translations are strongly continuous, which the proof of
  Corollary 12.3 uses;
- Proposition 12.1 and Lemma 9.3 say "bounded open interval", and Proposition 12.1 that ω is a
  state on the quasi-local algebra;
- §§1.3, 1.4, 13 and 14: the two-phase statement rests on the uniform gap and the uniform local
  moment together; the rate of the quadratic model in `m2/` has a proof sketch and numerics
  only; "not exponential" holds for λ > 0; Part II re-uses one argument of Appendix C;
- the description of the rate's constants: the rate is an explicit formula in constants that
  are not evaluated, those of GJS Theorem 1.1.7 and the stability constant S₂ (Definition N.14,
  finite by Theorem C.5); Appendix A also names V_*, which the record bounds explicitly, and
  the filter of Lemma 9.1;
- the Scope paragraphs of A1 (GJS p. 588 works on Q-space; its printed covariance μ⁻¹ is
  literally twice the record's C, and reading μ⁻¹ as the inner product 2⟨f, Cg⟩, so that GJS's
  measure is the record's dφ₀, is a declared reading) and of A8 (Theorem 1.1.8 is
  printed "uniformly as h → 1" on p. 595 and uniform in the space cutoff on p. 629);
- A5(ii) is now quoted from Simon's Theorem V.12(a); the filter of Lemma 9.1 is fixed once for
  each γ; the page range of the reference [MMST] is 299–360 (it read 1299–1367).

A third fresh agent re-checked every change (`ugjs/council/v6-repairs-check.md`): no critical or
major point. The audit left two minor points open. The summaries of the rate's constants in the
abstract and the title-page notice leave out V_* and the filter, and the record does not state
that V_* equals its explicit bound. The proof of Corollary 12.3 gives no source for
identifying the translation automorphisms of the third Glimm–Jaffe paper with its own. The November audit also left stale remarks in §14 and the Part II notes about the interacting limit. V4 gives the current fixed-coarse status. The record is dated 23 November 2026 and has 127 pages. No label changed
its number; thirteen statement environments changed their text (Corollary 12.3, Hypothesis 13.1,
Propositions 12.1 and E.5, Lemmas 9.1 and 9.3, Assumptions A1, A5 and A8, Remarks 13.3 and N.46,
and the attribution sentences inside Theorems 12.2 and D.4). Gate record: `part_i/README.md`,
"Audit and corrections (2026-11-23)".

## Earlier Part I revisions

The following entries describe the proofs and audits at their respective dates. In the 7–23 November versions the uniform local moment used Theorem D.4 and its transverse instance of GJS Theorem 1.1.7. The 5 December proof derives the uniform moment by spatial shell comparison from the temporal clustering input. The 7 December journal derives its own clustering estimate.

How the record got here:

- **16 August – 30 October 2026.** The cutoff-uniform moment estimate U_GJS, A8(vi), was a named hypothesis of Theorem 12.2 ("assembled from four pages" of the source).
- **31 October 2026 (re-sourcing).** A8(vi) was read off one printed theorem, GJS Theorem 1.1.11, (1.1.16), at B = I, n = 0 (p. 596; p. 600; p. 629). A re-sourcing, not a proof: the same mathematics with different bookkeeping.
- **7 November 2026 (integration of Appendix D).** The moment bounds that §§5 and 7 consume are derived from the printed clustering theorem, GJS Theorem 1.1.7, by comparing a cutoff with its restriction to a box of the source's lattice squares (Lemmas D.1–D.2, Theorems D.3–D.4), with the normalization, ultraviolet and stability results of Appendix C. A8(vi) is retired; GJS Theorem 1.1.11 is no longer used. The uniform gap (Theorem 7.8) rests on the parallel case of Theorem 1.1.7 alone; the uniform local moment (Theorem 5.1), and through its constant M everything from Lemma 10.2 on, uses the transverse case A8(iv)-T as well. M now contains the finite, unevaluated constant of Theorem C.5, so the rate of Theorem 12.2(1) is explicit up to that constant (read since 23 November 2026: the constant is S₂ of Definition N.14, finite by Theorem C.5, and the rate is also a formula in the unevaluated constants of GJS Theorem 1.1.7).
- **11 November 2026 (free-field appendix; published 21 November).** Appendix E defines the momentum field π₀, the free Hamiltonian H₀ and the unitaries of translation, parity and dilation on Q-space and proves how they act; until then the record had used them without stating them (section above). Theorem 12.2 and its proof are unchanged apart from the references to that appendix; Remark 3.3, which reduces a general pair (m₀, λ) to the source's mass, is rewritten and transports each conclusion of Theorem 12.2 explicitly.
- **23 November 2026 (audit and corrections; published 24 November).** A third audit of Appendix E and an audit of the passages on the path to Theorems 12.2 and 13.2 that one agent or none had checked since their last change found every proof they read to hold for what it covers, and one statement that claimed more than its proof: Corollary 12.3, now restricted to cutoffs 0 ≤ g ≤ 1 and to P(ξ) = ξ⁴. Theorem 12.2 is unchanged in substance. Hypothesis 13.1 and Propositions 12.1 and E.5(T) were made precise, the description of the rate's constants and the Scope paragraphs of A1 and A8 were corrected, and A5(ii) is quoted from its source (section above). The record has 127 pages.

In the pass of 7 November three defects of the record were repaired (Appendix B, corrections history): Appendix C's analytic lemmas rested on three inputs that were neither proved nor imported (found by the independent audit V3 of 2 November 2026; now derived or imported, every constant explicit); §6 counted spatial cells shifted by half a unit against the source's squares, which made the displayed norm bounds (7)–(8) false as stated (now counted on the source's columns; no theorem was affected); and the record wrote the interaction V(h) and its Euclidean counterpart as formal integrals with no construction of their Wick powers (now constructed in Assumptions A1 and A3, with Lemma N.23′ identifying them with the limits used in Appendix D). The record of that date has 110 pages; from 11 November 2026 it had 125, and the 23 November version has 127.

The plan, the council that wrote Appendix D and its four audit rounds are in [`ugjs/`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/ugjs/PLAN.md). See [imports](imports.md).

For the 5 December manuscript, the result inventory marks which numbered statements reach A8 through their `\ref` chain. Its mechanical search includes forward references. It omits prose dependencies such as the standing hypothesis (G_γ) of §§8–10, which Theorem 7.8 supplies. [Result inventory](results.md)

### Gate record (Part I)

| gate | requirement | status |
|---|---|---|
| G0 | compiles; every cite/ref resolves; every assumption has a "Used in" line | passed 10 Aug 2026 |
| G1 / G2 | every ⟨i⟩⟨j⟩ step of the Lamport sources maps to a unique environment or display; no unmapped step, no orphan | passed 10 Aug 2026 |
| G3a / G3b | constants recomputed **by hand**; forbidden-string check | passed 10 Aug 2026 |
| G4 | citation ↔ dossier bijection; regression greps | passed 10 Aug 2026 |
| G5 | 3 × pdflatex, zero unresolved; every page rendered and inspected | passed 10 Aug 2026 |
| G6 | adversarial pass; zero confirmed findings, or all fixed and re-verified | passed 10 Aug 2026 |
| GI | integration of Appendix D: G0 re-run on the 110 pages; the 125 earlier labels keep their numbers; step map of the replaced proofs; constants re-derived by hand; audit rounds V4 and V4b, with the re-checks V4c–V4e | passed 7 Nov 2026, without G4 and G5 |
| GF | free-field appendix E: G0 re-run on the 125 pages; all 230 earlier labels keep their numbers; no statement of a theorem, proposition, lemma or corollary changed; the scaling identities re-derived by hand by the auditor; audit rounds V5 to V5d; its documentation checked by a third agent on 12 Nov | passed 11 Nov 2026, without G4 and G5; published 21 Nov 2026 |
| GA | audit and corrections of 23 Nov: G0 re-run on the 127 pages; all 238 labels keep their numbers; thirteen statement environments changed their text, among them the statement of Corollary 12.3 (restricted); two audits (Appendix E; the path to Theorems 12.2 and 13.2) and an independent re-check of every change | passed 23 Nov 2026, without G4 and G5; published 24 Nov 2026 |

G0–G6 are the gates of the manuscript of 10 August 2026. For the build of 7 November 2026 the
corresponding record is gate GI. Two of its parts were **not run**: the dossier index was not
extended to the new page images (G4), and the 110 pages were not each inspected (G5). The
audit of 9 November 2026 (round V4f, above) came after GI and is not a gate; the repair it led
to has its own record, gate GF, with the same two parts **not run** for the 125 pages. The audit and the
corrections of 23 November 2026 are gate GA: again the dossier index was not extended (two page images were added) and the
127 pages were not each inspected (the pages with changed text were, by the editing agent and, for the last edits, in part by the re-checker).

The full records, including the findings G6 raised and their dispositions, are in
[`part_i/README.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/README.md).

## Open audit item C5

**No second human reader has yet checked the GJS page images against the
transcriptions in §2 of the 5 December manuscript.** The itemized checklist is
[`part_i/C5_reading_record.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/C5_reading_record.md); all thirteen verdict fields
are blank. C5 covers the GJS pages only: the transcriptions from the other sources of A1–A7
and Appendix E (Simon's book and the Glimm–Jaffe papers among them) have no human checklist,
and on record only agents have compared them with the page images
([`part_i/README.md`](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/README.md)).

C5 records transcription fidelity. Items 1–4 cover the cutoff class, observable norms and clustering statement. Items 10–11, 9(c) and 12(a),(c) include source-object identifications and material on the transverse rotation. The 7 December journal proves its clustering input in Theorem 2.1 and states its construction, Gaussian, and Feynman–Kac–Nelson inputs separately. Human verification of the journal and companion is part of the wider review of the record. [Imports](imports.md)

## Part II and the fixed-coarse torus limit

Part II studies lattice refinement for the homogeneous Wick-quartic model on a fixed torus. V4 Theorems 6.2 and 6.4 close gate (II.11), identifying the full-sequence limit on each fixed coarse Weyl algebra with the regular continuum torus vacuum at the stated parameters. The companion shows that the coarse density matrices converge in trace norm, equivalently in the norm of the restricted states on that algebra. In V4 both the coarse scale and the torus size are fixed. The 8 December theorem treats the joint limit at weak coupling. [V4 assembly](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_ii/v4_assembly.tex) · [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)

| claim | status |
|---|---|
| finest-scale diagonal norm convergence | **disproved** by a free high-frequency counterexample |
| exact finite-torus interacting model and ground state | **constructed** |
| interacting fixed-coarse projective cluster state along a cofinal subnet | earlier compactness result, strengthened by V4’s full-sequence identification |
| MMST free fixed-coarse / projective convergence | proved in the source, **strengthened here** to an explicit D4 power rate |
| exact free gap, group-velocity bound, Wick logarithm | **proved** in the Lamport note |
| Battle–Federbush as a source for OAR-uniform CE1/CE2 | **not available** — the cited note treats different phase-cell variables |
| fixed-torus interacting gap along lattice refinement | converges to the strictly positive continuum torus gap by V4 Theorem 5.2 |
| full-sequence interacting convergence in norm at fixed coarse resolution | **proved** for each fixed torus and coarse scale by the companion |
| interacting gap and sharp-time local interaction moments uniform in torus size | proved at weak coupling for fine lattices with any profile in $[0,1]$ and for homogeneous continuum circles |
| joint quartic volume and resolution limit to the line on fixed physical coarse modes | proved in trace norm at weak coupling |
| quantitative quartic trace-norm rate in lattice spacing and circumference | open. The exterior interaction error is exponentially small for each fixed Weyl measurement |
| interacting real-time Lieb–Robinson bound uniform in resolution | open |
| the cited Nachtergaele–Raz–Schlein–Sims theorem | **inapplicable** to the Wick quartic: it assumes V′ ∈ L¹(ℝ) |
| the former path (1−s)H_N + sH | **undefined** without a common Hilbert-space/form realization; removed from the corrected program |

## The record itself

This is an AI-assisted research record and an experiment in open science. Nothing in it
has been refereed. The author's own line-by-line check of the machine-assisted material
is still in progress. Every phase, gate and adversarial round is published in
`strategy.md`, including the rounds that found errors in earlier rounds' repairs.
