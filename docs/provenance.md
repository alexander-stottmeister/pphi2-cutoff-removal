---
title: Provenance
---

# Provenance

How the manuscript was built, what it was built from, what was found wrong along the
way, and how to check any of it yourself.

## Frozen sources

`part_i/main.tex` is an assembly of earlier documents, each frozen at the moment it was
consumed. Every transcribed display carries a `% src:` comment naming its origin, and
`part_i/README.md` maps each section back to the draft it came from.

| file | role |
|---|---|
| `m6/main.tex` (v2, audited repair) | predecessor manuscript; statements and compressed proofs |
| `audit_2026/critical_proof_audit.tex` | independent audit, frozen against the v1 SHA-256 |
| `audit_2026/lamport_euclidean_to_gap.tex` | fully explicit proof, GJS ⟹ (M₂) + (G) |
| `audit_2026/lamport_gap_to_main.tex` | fully explicit proof, (M₂) + (G) ⟹ main theorem |
| `audit_2026/citation_screenshot_dossier.tex` + `evidence/` | page images for every import; the `.tex` shows 54 of the 97 images and none of the pages added since 31 October 2026, which are listed in the Dossier line of each assumption in `part_i/main.tex` and in the "Dossier map" at the end of `part_i/README.md` |
| `m4/r1-check.tex` | gate R1: h-uniformity of the Euclidean inputs |
| `m4/r2-check.tex` | gate R2: printed norms and exact constants, from the page image of p. 594 |
| `m0/m0.tex`, `m2/m2.tex`, `m3/m3.tex` | spectral passage; quadratic-model rate; dichotomy |
| `m4/m2-audit.tex`, `m4/g-side.tex` | superseded derivations, kept with update notices |
| `strategy.md` | the programme record: every phase, gate and adversarial round |

The two structured reconstructions follow Lamport's hierarchical proof format.

## Corrections history

- **7 December 2026.** The standalone Part I manuscript derives weak-coupling clustering by an expansion in independent white-noise cells. A six-member council examined its consequences for the Hamiltonian and lattice constructions. The companion proves a compact-cutoff spectral bound, sharp quadratic rates, the homogeneous quadratic ground-state classification, fixed-coarse trace-norm convergence, and the Gaussian joint limit. The earlier quadratic uniqueness claim and the fixed-volume scope of the quartic result are documented at their project entry points. Two independent builds produced the same 19-page PDF. [Part I](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/journal.pdf) · [Companion](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf) · [Status](status.md)

- **5 December 2026.** The revised main proof derives a common energy gap from
  parallel clustering. Comparing cutoffs on successively larger intervals gives the
  uniform sharp-time interaction moment. Appendix D retains the earlier proof using
  a transverse sharp-time estimate. Its additional time-smoothing argument gives a
  uniform moment for general spacetime cutoffs under fully integrated clustering.
  Theorem D.7 gives an independent proof of this moment by clearing and restoring
  the interaction in a disk. It uses single-time clustering for general compact
  spacetime cutoffs, including at a nearby weak coupling.
  A compact-time filter proves exponential convergence at the common gap exponent.
  Passing the centered spectral
  measures to the limit gives a simple gapped vacuum in its own representation and
  proves purity. The revision also repairs the vector integral in Lemma 9.1, the
  extension of the Feynman–Kac–Nelson formula to measurable insertions, and the strip
  and scaling formulas in Appendix D. The human reading record for the GJS pages
  remains open. [Result inventory](results.md) · [Source checks](imports.md)

- **v0 → v1 merge** (9 Aug 2026): filter-transform sign corrected to +1/E; a spurious
  factor ½ removed from the one-path bound; an unnecessary g″ detour eliminated; the
  averaging identity of the canonical-vacuum corollary repaired.
- **Gate R2** (9 Aug 2026, page-image inspection of GJS p. 594): prefactor K₁ to the
  first power; local weight K₂^{2N(Δ)}; an earlier "correction" in `m4/m2-audit.tex`
  Rem. 5.3(i) was itself an **OCR artifact** and is withdrawn; a half-degree slip in the
  v0 assembly was found and fixed. The cell-pair count for (M₂) is 9, not 32.
- **Independent audit** (9 Aug 2026): severity register P1 (the two-phase corollary was
  missing premise (B4) — repaired by conditioning on Hypothesis 13.1); S1–S3 (citation
  pinpoints for FKN, hypercontractivity, domain smoothing); L1–L6 (cell count, negative-
  time norm ratio, nonnegative FKN inputs, signed and clipped truncations, exponential-
  moment prefactor, spectral-parameter range); C1 (dimensionless scaling made explicit);
  C2 (all imports enumerated as A1–A8); H1–H2 (literature claims narrowed). **No P0
  defect was found.**
- **Re-sourcing of A8(vi)** (31 Oct 2026): U_GJS read off the printed GJS Theorem 1.1.11 at
  B = I, n = 0, 0 < T < 1 (pp. 596, 600, 629); the hypothesis clause removed from Theorem 12.2
  and Proposition C.7; Appendix C's audit gains item M6 (the stability input (2.4.34), p. 624,
  it had missed); A8(ii) widened; the transverse case of Theorem 1.1.7 disclosed in A8's Scope
  paragraph — see `part_i/README.md`, "Re-sourcing of A8(vi) and documentation repairs
  (2026-10-31)", and `ugjs/PLAN.md`.
- **Integration of Appendix D** (7 Nov 2026): the moment bounds of §§5 and 7 derived from the
  printed GJS Theorem 1.1.7 (Lemmas D.1–D.2, Theorems D.3–D.4); A8(vi) retired; the
  transverse case of Theorem 1.1.7 listed as A8(iv)-T. Repaired in the same pass: three
  inputs of Appendix C that were neither proved nor imported; the cell count of §6, shifted
  by half a unit against the source's squares (two displayed norm bounds were false as
  stated; no theorem was affected); the missing construction of the Wick powers behind
  V(h); the affiliation of V(h) with the local algebras, asserted without an argument; and
  the locality of the net, used without being listed (now A6(iii)) — see `part_i/README.md`,
  "Integration of Appendix D (2026-11-07)".
- **This site, 7–11 Nov 2026**: the pages were not rebuilt after the integration. A statement
  added on 7 November contains two opening braces, which the page builder reads as template
  syntax, and every build failed; the files in the repository were current and the site
  showed the state of 31 October. Fixed on 11 November: the inventory is generated inside a
  raw block and `extract.py --check` tests every page for the pattern.
- **Free-field layer** (audit of 9 Nov 2026, round V4f; repaired 11 Nov 2026, published 21 Nov): the record
  named the momentum field π₀, the free Hamiltonian H₀, the translation unitaries and a
  dilation unitary, and used how translations, parity and dilations act on the fields,
  without defining these objects or deriving or importing those actions. No step was found
  to be false. Repaired by Appendix E (definitions through the unitary between Fock space
  and Q-space of Simon's Theorem I.11; the actions proved; the objects, except the dilation unitary,
  identified with those of GJ2), audited in rounds V5 to V5d, its documentation checked by a
  third agent on 12 Nov — see [status](status.md) and
  `part_i/README.md`, "Free-field appendix (2026-11-11)".
- **Audit of 23 Nov 2026** (published 24 Nov): the statement of Corollary 12.3 covered every
  cutoff of GJ3 §2, while its proof needs 0 ≤ g ≤ 1 (CRITICAL for that statement as written;
  no other result uses it); restricted to cutoffs 0 ≤ g ≤ 1 and P(ξ) = ξ⁴. Also:
  Proposition E.5(T) states the strong continuity of translations; Hypothesis 13.1 fixes the
  sense of "ground state"; the Scope paragraphs of A1 and A8, the source of A5(ii), the
  description of the rate's constants and smaller wording — see [status](status.md) and
  `part_i/README.md`, "Audit and corrections (2026-11-23)".
- **Scope amendment** (5 Sep 2026): the status of U_GJS re-based — see
  [imports](imports.md). No proof changed; all 125 labels unmoved.

**Withdrawn routes**, kept in the record and not used: `m4/h6-attack.tex` Thm. 2.3
(UV-divergent double commutator); the gap-based (H6) proofs; wavelet-MRA-as-Polchinski
decomposition, which moved to the Part II documents.

## The citation dossiers

The November dossier matched the citations supporting its proof to images of the pages
used, except GJ3 p. 205, GJ71 p. 255 and Rosen70 p. 158 (`part_i/README.md`, gate GA,
G4). The December extension of the Feynman–Kac–Nelson formula also cites GRS p. 132
for the Sobolev norm. The dossier sources are in the repository; the page images are
not — they are third-party copyrighted material, and the JSTOR scans additionally carry
a watermark naming the downloading institution. Building a dossier without the corpus
gives a framed placeholder naming each missing file, with every claim, page reference
and finding intact.

To regenerate the corpus of the 16 August 2026 audit, `fresh_audit_2026_08_16/evidence/`,
from your own copies of the sources:

```sh
sh fresh_audit_2026_08_16/render_evidence.sh
```

Each call is pinned to a one-based page number, so the images are reproducible for
anyone with legal access to the papers. The `render` lines name the file expected for
each source under `refs/`. The older dossier `audit_2026/evidence/`, the one
`part_i/main.tex` cites, has no render script; its page images behind the imports are listed
in the Dossier line of each assumption in `part_i/main.tex` and in the "Dossier map" at the
end of `part_i/README.md`.

## Checking the inventory

The [result inventory](results.md) is generated, and can be re-derived:

```sh
cd part_i && pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
cd .. && python3 docs/extract.py
```

`python3 docs/extract.py --check` exits non-zero if the committed inventory has drifted
from the manuscript, or if a page of this site contains a Liquid delimiter outside a raw
block (one such delimiter fails the whole site build). The numbers come from
`part_i/main.aux`, never from hand-editing.
