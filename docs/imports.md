---
title: Imports
---

# Proof inputs and historical imports

## The 7 December journal manuscript

Theorem 2.1 derives weak-coupling clustering using independent restrictions of massive Gaussian white noise to unit squares. It supplies degree-dependent bounds for Wick products integrated over squares and line segments. The construction of the cutoff Hamiltonian, Gaussian hypercontractivity, Feynman–Kac–Nelson transfer, stability and free finite propagation enter the Hamiltonian proof at their stated scopes. The theorem supplies the clustering input used to prove Theorem 1.1 and the companion’s Euclidean comparison. [Journal manuscript](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/part_i/journal.pdf) · [Cutoffs and resolution](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/companion/cutoffs-and-resolution.pdf)

Part II’s V4 proof uses separate finite-torus thermal and spectral estimates. For a fixed torus and coarse scale, the companion’s norm upgrade uses the regularity of the identified continuum vacuum and finite-dimensional Weyl inversion. The lattice-to-line comparison with growing torus size requires its own volume and resolution estimates. [Part II status](status.md#part-ii-and-the-fixed-coarse-torus-limit)

## The standing imports A1–A8 in the 5 December manuscript

The weak-coupling input for Theorem 12.2 is the Glimm–Jaffe–Spencer (GJS) estimate across a strip parallel to the time-zero line. The proof uses two sharp-time observables at separate times to derive a cutoff-uniform gap. It obtains the sharp-time interaction moment from that gap and finite-volume estimates. Appendix D also treats cutoffs varying in both space and time. The C5 checklist tracks the pending second human reading of this edition’s GJS transcriptions and source identifications. The journal uses its own clustering theorem. [Source reading status](status.md#open-audit-item-c5) · [Result inventory](results.md)

| | assumption | what it supplies |
|---|---|---|
| A1 | cutoff construction | existence and normalization of the ground state Ω_g of H(g); since 7 November 2026 also the construction of the Wick powers in V(h) (Simon, pp. 10–12, 15–17, 134–138); since 11 November 2026 also the Fock space of the free field with its unitary onto Q-space (Simon, Theorem I.11, p. 24) and the second quantization behind H₀ (Simon, pp. 31–32, 78–79), on which Appendix E builds π₀, H₀ and the unitaries of translation, parity and dilation |
| A2 | Feynman–Kac–Nelson transfer | finite-slab transfer with cylinder insertions. Section 4 extends the needed identities to bounded measurable insertions by approximation and to positive insertions by truncation |
| A3 | finite-volume stability | finite-volume exponential integrability and the construction of U_h from Simon’s Wick powers. Appendix C bounds the Boltzmann weight uniformly for cutoffs supported in one fixed compact set |
| A4 | free hypercontractivity | the L^p smoothing used in the moment estimates, and the moment comparison on the chaoses (Simon, Theorem I.22) |
| A5 | domain smoothing; common core | Ω_g ∈ D(V_j), and a core on which the algebra acts |
| A6 | free propagation; patching; the dynamics α | free propagation at speed one, the Trotter formula, and the patched limit dynamics α; since 7 November 2026 also the locality of the time-zero net, item (iii) (GJ2 p. 397), which the record used before without listing it; since 11 November 2026 item (i) is stated as the inclusion e^{itH₀}A(O)e^{−itH₀} ⊆ A(O_{|t|}) that Proposition 2.7 uses, and is quoted from Glimm–Jaffe 1968, eq. (3.4), p. 1948; the cutoff light cone itself is derived (Proposition 2.7) |
| A7 | covariance data | the covariance of the cutoff Hamiltonian K(g) under the translation unitaries, and the parity of H₀ and of V(g) for even P. Since 11 November 2026 these three identities are also proved in the record (Appendix E, Remark E.6), as is the action of translations and parity on the fields and on the local algebras (Proposition E.5), which is not part of A7 |
| A8 | the GJS package | the GJS cutoff and observable classes, their norms, and the temporal clustering estimate of Theorem 1.1.7 for the main proof. Appendix D specifies the additional assumptions for each Euclidean comparison |

A1–A7 are printed statements, cited to the page (A6(iii), the locality of the net, is a sentence printed inside the proof of Theorem 3.5.1 of GJ2, p. 397). Of the sources of A1, GJS works in Q-space: its "Fock space" is L₂(𝒮′(R¹), dφ), with covariance printed as μ⁻¹, literally 2C (p. 588); GJ2, GJ71 and Rosen70 work in Fock space. Since 11 November 2026 the dictionary between the Fock space of GJ2 and Q-space is written out (Appendix E, Lemma E.7: a unitary that carries GJ2's vacuum, time-zero fields, free Hamiltonian and translation unitaries to those of the record). What remains declared readings of the sources (Scope paragraphs of A1, A3 and A6): that GJS's dφ is the record's dφ₀, μ⁻¹ being read as the inner product 2⟨f, Cg⟩, and that GJ71 and Rosen70 use the objects of GJ2 (both since 23 November 2026); that the unitary carries the Fock-space sources' interaction to the V(g) of the record; that Simon's ∫g:P(φ): of Theorem V.7 is the V(h) of GJS (1.8), p. 589 (A3); that the time-zero fields of GJ2 p. 397 and the fields of the 1968 paper are those of GJ2 (1.2.1)–(1.2.11), with real test functions; and that for negative times the region O_t of (3.4) is O expanded by |t|. The remaining Gaussian and interacting-operator identifications are recorded in the Scope paragraphs of A1, A3, A6 and A8.

## The temporal and transverse uses of GJS

The source states Theorem 1.1.7 for two localized monomials separated by a strip of any orientation (p. 594). Its printed proof rotates the strip (p. 597). If one monomial is smeared in space at a fixed time, a quarter turn fixes its spatial position. The result lies outside the class of spatial square-integrable kernels controlled by that argument. This is the issue called A8(iv)-T.

In the 5 December proof the two sharp-time observables used for the gap are separated in time. Their strip already has the required orientation. Fixed-cutoff slab smoothing gives the moments and density needed to pass the estimate to the ground-state semigroup. Local comparison of successive spatial shells then yields uniform sharp-time moments in the cutoff *ground states*. This proves all five conclusions using the temporal clustering input.

The 5 December proof takes the temporal clustering exponent and its weak-coupling regime from GJS. A reader tracing the source proof will find a one-point estimate at the same cutoff on p. 597, a statement about cutoffs tending to one on p. 595, and a reference to uniformity in the space cutoff on p. 629. For the gap alone, the historical manuscript also gives a derivation from Theorem 1.1.11, (1.1.16), applied to the two observables and then with the second observable replaced by the identity. At each fixed spatial cutoff the slab limit supplies the needed one-point moment. Its value may depend on the cutoff because only the temporal decay exponent has to be common. This derivation uses the uniformity of (1.1.16) for product slabs and sharp-time insertions. [GJS publication](https://annals.math.princeton.edu/1974/100-3/p04) · [Source readings and checklist](status.md#open-audit-item-c5)

### Cutoffs that vary in space and time

The original explicit constant M_B of Theorem D.4 uses A8(iv)-T. Theorem D.5 obtains a uniform sharp-time second moment over **all compact spacetime cutoffs** by averaging the interaction over a short time interval and controlling the error as that interval shrinks. Corollary D.6 gives exponential decay of the covariance *used in D.4*, between the squared sharp-time interaction and an integrated interaction in a distant square. The resulting exponent is smaller than the GJS exponent.

Theorem D.5 and Corollary D.6 assume clustering for fully time-integrated factors in the two coordinate directions. Tracing that input through the source requires its observable class to allow different times among factors, and uses rotation covariance for the integrated fields and cutoff measures. Theorem D.7 obtains the uniform moment by temporarily clearing the interaction from a disk and then restoring it. Each group of fields in its clustering estimates lies at a single time. This proof needs temporal clustering at arbitrary compact spacetime cutoffs and at a slightly larger coupling still inside the weak-coupling region.

When (1.1.16) applies on these compact cutoffs, finite-box estimates bound its one-point prefactors by a polynomial in the box size. The exponential comparison across the box sums these costs. This source argument for D.5–D.7 handles the one-point term directly. Only D.5–D.6 need the multi-time reading. General transverse sharp-time monomials and the original GJS constants remain a separate source question.

## U_GJS: what it was

From 16 August to 30 October 2026, A8(vi) — the cutoff-uniform Glimm–Jaffe–Spencer moment estimate on the slab family — was a named hypothesis of Theorem 12.2, documented on 5 September 2026 as the quantifier GJS state on p. 629 and consume in their printed proofs on pp. 594–597, "assembled from four pages". On 31 October 2026 it was read off one printed theorem, GJS Theorem 1.1.11, (1.1.16), at B = I, n = 0 (p. 596; GJS's own specialization on p. 600, named on p. 629): a re-sourcing, not a proof — the same mathematics with different bookkeeping.

The 7 November proof retired U_GJS. Theorem D.3 compares the cutoff with its restriction to a box at fixed spatial support, using parallel strips, while Theorem D.4 uses transverse strips to bound the local interaction uniformly over spacetime cutoffs. Its constant M_B contains S₂, the stability constant in Definition N.14. These estimates remain available under their stated hypotheses.

The separate November Route T note derives conclusions (1)–(4) using a resolvent-weighted interaction and clustering of time-integrated fields, under the qualifications just described. The distance-dependent time average in §10 shows that this weighted moment also suffices for an error bound proportional to exp(−γd) at the gap exponent γ. [Route T and its assumptions](https://github.com/alexander-stottmeister/pphi2-cutoff-removal/blob/main/ugjs/route_t/README.md)

## Reading the sources yourself

Every transcribed display in the 5 December manuscript carries a `% src:` comment naming its
origin, and each citation is matched to a page image in the dossiers, except GJ3 p. 205, GJ71 p. 255 and Rosen70 p. 158, cited since 23 November 2026 (`part_i/README.md`, gate GA, G4). The page images
are third-party copyrighted material and are not redistributed here; see
[provenance](provenance.md) for how to regenerate them from your own copies.
