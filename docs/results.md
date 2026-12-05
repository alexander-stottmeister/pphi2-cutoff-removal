---
title: Results
---

<!-- {% raw %} -->

# Result inventory

Numbered results and assumptions of `part_i/main.tex`, in manuscript order.
Appendix D also has a separately numbered series of auxiliary results (N).
`docs/extract.py` generates this inventory from the source and its `.aux`.

`imports A8` marks statements whose references reach the Glimm–Jaffe–Spencer
assumptions. The main proof uses parallel clustering to obtain a common energy
gap. Comparing spatial cutoffs gives the uniform sharp-time interaction moment.
A compact-time filter bounds the local state error at the gap exponent.
For general spacetime cutoffs, Theorem D.4 gives its explicit constant using
transverse sharp-time clustering. Theorems D.5 and D.7 give other moment bounds
by time smoothing and by clearing and restoring the interaction in a disk.
`cites U_GJS` counts references to the retired moment inequality, including
historical mentions. The revised main proof derives its moment bound.
The [status page](status.md) describes the source assumptions.

| # | kind | statement | section | p. | imports A8 | cites U_GJS |
|---|---|---|---|---|---|---|
| `2.1` | Definition | cutoff classes | 2 Setting, notation, and standing imports | 9 | - | - |
| `A1` | Assumption | cutoff construction | 2 Setting, notation, and standing imports | 10 | yes | - |
| `A2` | Assumption | Feynman--Kac--Nelson transfer | 2 Setting, notation, and standing imports | 13 | - | - |
| `A3` | Assumption | finite-volume stability | 2 Setting, notation, and standing imports | 13 | yes | - |
| `A4` | Assumption | free hypercontractivity | 2 Setting, notation, and standing imports | 15 | yes | - |
| `A5` | Assumption | domain smoothing; common core | 2 Setting, notation, and standing imports | 15 | - | - |
| `A6` | Assumption | free propagation; patching; the dynamics $\alpha$ | 2 Setting, notation, and standing imports | 16 | - | - |
| `A7` | Assumption | covariance data | 2 Setting, notation, and standing imports | 16 | - | - |
| `A8` | Assumption | the GJS package | 2 Setting, notation, and standing imports | 17 | yes | yes |
| `2.2` | Source Fact | CE2 $=$ {\cite[Thm.~1.1.7]{GJS}}, p.~594 | 2 Setting, notation, and standing imports | 18 | yes | - |
| `2.3` | Source Fact | CE1 $=$ {\cite[Thm.~1.1.8]{GJS}}, p.~595 | 2 Setting, notation, and standing imports | 18 | yes | yes |
| `2.4` | Source Fact | {\cite[p.~629, \S4]{GJS}} | 2 Setting, notation, and standing imports | 20 | yes | - |
| `2.5` | Remark | conventions lock | 2 Setting, notation, and standing imports | 22 | - | - |
| `2.6` | Proposition | domain smoothing at the ground state | 2 Setting, notation, and standing imports | 22 | - | - |
| `2.7` | Proposition | cutoff propagation, uniformly in $g$ | 2 Setting, notation, and standing imports | 22 | - | - |
| `2.8` | Lemma | covariance and parity of the cutoff states | 2 Setting, notation, and standing imports | 23 | - | - |
| `3.1` | Lemma | class compatibility | 3 Dimensionless weak-coupling reduction | 24 | - | - |
| `3.2` | Proposition | dimensionless weak-coupling reduction | 3 Dimensionless weak-coupling reduction | 24 | yes | - |
| `3.3` | Remark | coordinate convention and transport of the conclusions | 3 Dimensionless weak-coupling reduction | 25 | yes | - |
| `4.1` | Lemma | slab FKN; bounded nonnegative arguments | 4 Slab transfer | 26 | - | - |
| `4.2` | Lemma | signed bounded extension | 4 Slab transfer | 27 | - | - |
| `4.3` | Lemma | unbounded extension | 4 Slab transfer | 27 | - | - |
| `4.4` | Lemma | slab vacuum; simplicity only | 4 Slab transfer | 28 | - | - |
| `4.5` | Lemma | Polynomial dependence on the length of the spatial cutoff | 4 Slab transfer | 28 | - | - |
| `5.1` | Theorem | uniform local interaction moment (M$_2$) | 5 The uniform local interaction moment | 29 | yes | - |
| `5.2` | Corollary | $\varphi^4$ instance | 5 The uniform local interaction moment | 30 | yes | - |
| `6.1` | Lemma | cell count | 6 GJS norms of sharp-time polynomial observables | 31 | - | - |
| `6.2` | Proposition | GJS norms of polynomial observables | 6 GJS norms of sharp-time polynomial observables | 31 | yes | - |
| `6.3` | Remark | row independence | 6 GJS norms of sharp-time polynomial observables | 32 | - | - |
| `7.1` | Lemma | moment transfer | 7 The uniform gap | 32 | yes | - |
| `7.2` | Lemma | one-point limit | 7 The uniform gap | 32 | yes | - |
| `7.3` | Lemma | two-point lower semicontinuity | 7 The uniform gap | 33 | yes | - |
| `7.4` | Lemma | CE2 across a horizontal strip | 7 The uniform gap | 33 | yes | - |
| `7.5` | Proposition | semigroup decay of centered observables | 7 The uniform gap | 34 | yes | - |
| `7.6` | Lemma | exponential moments | 7 The uniform gap | 34 | yes | - |
| `7.7` | Theorem | density of polynomial vectors | 7 The uniform gap | 35 | yes | - |
| `7.8` | Theorem | uniform gap (G) | 7 The uniform gap | 35 | yes | - |
| `7.9` | Remark | The fixed-cutoff one-point estimate in the parallel source proof | 7 The uniform gap | 37 | yes | - |
| `8.1` | Proposition | path regularity of the semigroup | 8 Affine-path regularity | 38 | - | - |
| `8.2` | Proposition | projection and eigenvector regularity; derivative formulas | 8 Affine-path regularity | 39 | - | - |
| `9.1` | Lemma | exact inverse-energy filter | 9 Filter, spectral separation, and clustering | 40 | - | - |
| `9.2` | Lemma | spectral separation | 9 Filter, spectral separation, and clustering | 41 | - | - |
| `9.3` | Lemma | clustering with one unbounded local argument | 9 Filter, spectral separation, and clustering | 42 | - | - |
| `10.1` | Lemma | state derivative | 10 The one-path LPPL estimate | 42 | - | - |
| `10.2` | Lemma | localization of the perturbation | 10 The one-path LPPL estimate | 43 | yes | - |
| `10.3` | Lemma | two-regime bound | 10 The one-path LPPL estimate | 43 | yes | - |
| `10.4` | Proposition | one-path estimate | 10 The one-path LPPL estimate | 43 | yes | - |
| `10.5` | Lemma | the rate function is super-polynomial | 10 The one-path LPPL estimate | 44 | yes | - |
| `10.6` | Lemma | a local matrix element of the reduced inverse | 10 The one-path LPPL estimate | 45 | - | - |
| `10.7` | Theorem | uniform sharp-time interaction moment from the cutoff gap | 10 The one-path LPPL estimate | 45 | - | - |
| `10.8` | Proposition | exponential cutoff comparison | 10 The one-path LPPL estimate | 46 | yes | - |
| `10.9` | Remark | Gaussian approximation and a weighted moment | 10 The one-path LPPL estimate | 47 | yes | - |
| `10.10` | Proposition | cutoff comparison at the gap exponent | 10 The one-path LPPL estimate | 48 | yes | - |
| `11.1` | Theorem | full-net convergence with rate | 11 Convergence of the full net; local normality | 49 | yes | - |
| `11.2` | Proposition | local normality | 11 Convergence of the full net; local normality | 49 | yes | - |
| `12.1` | Proposition | exact spectral passage | 12 Ground state, invariances, and the Main Theorem | 50 | - | - |
| `12.2` | Theorem | Main Theorem | 12 Ground state, invariances, and the Main Theorem | 50 | yes | - |
| `12.3` | Corollary | the Glimm--Jaffe vacuum is canonical at weak coupling, for cutoffs
$0\le g\le1$ | 12 Ground state, invariances, and the Main Theorem | 52 | yes | - |
| `13.1` | Hypothesis | structure of a broken phase | 13 The two-phase dichotomy | 53 | - | - |
| `13.2` | Theorem | conditional exclusion of a two-phase structure | 13 The two-phase dichotomy | 53 | yes | - |
| `13.3` | Remark | scope of the phase-transition literature | 13 The two-phase dichotomy | 54 | - | - |
| `13.4` | Corollary | Closing cutoff gaps under the phase classification | 13 The two-phase dichotomy | 54 | yes | - |
| `C.1` | Proposition | consequence of the audited source mechanisms | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 63 | - | - |
| `C.2` | Lemma | normalisation | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 65 | - | - |
| `C.3` | Lemma | Wick lower bound; the $h\ge0$ entry | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 65 | - | - |
| `C.4` | Lemma | ultraviolet difference; the $h\le1$ entry | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 66 | - | - |
| `C.5` | Theorem | $h$-uniform stability | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 67 | - | - |
| `C.6` | Remark | why the class is what it is | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 69 | yes | - |
| `C.7` | Proposition | coverage of every CE application | C \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites} | 69 | yes | - |
| `D.1` | Lemma | affine-path identity | D The Euclidean box comparison and its explicit moment constant | 96 | - | - |
| `D.2` | Lemma | localized comparison | D The Euclidean box comparison and its explicit moment constant | 100 | yes | - |
| `D.3` | Theorem | Phase A: fixed cutoff, parallel strips | D The Euclidean box comparison and its explicit moment constant | 107 | yes | - |
| `D.4` | Theorem | Phase B: uniform in the cutoff | D The Euclidean box comparison and its explicit moment constant | 112 | yes | - |
| `D.5` | Theorem | Uniform sharp-time moment for spacetime cutoffs by time smoothing | D The Euclidean box comparison and its explicit moment constant | 127 | yes | - |
| `D.6` | Corollary | A transverse estimate for the interaction pair | D The Euclidean box comparison and its explicit moment constant | 128 | yes | - |
| `D.7` | Theorem | Uniform Euclidean moment from single-time clustering | D The Euclidean box comparison and its explicit moment constant | 131 | yes | - |
| `E.1` | Lemma | the one-particle space in momentum variables | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 134 | - | - |
| `E.2` | Lemma | second quantization of a unitary | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 136 | - | - |
| `E.3` | Definition | number grading, momentum field, generators of the net, free Hamiltonian | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 136 | - | - |
| `E.4` | Lemma | transport by an orthogonal bijection of the index spaces | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 137 | - | - |
| `E.5` | Proposition | translations, parity, dilations | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 139 | - | - |
| `E.6` | Remark | the identities of Assumption~\ref{A:covar} | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 141 | - | - |
| `E.7` | Lemma | the objects of the sources | E The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations | 141 | - | - |

## Statements

### The one-path LPPL estimate

#### Lemma 10.1 (state derivative)

`lem:statederiv` &middot; page 42 &middot; proof in the manuscript

```latex
For self-adjoint $A\in B(\HH)$ and $0<s<1$,
\begin{equation}
 \frac d{ds}\,\omega_{g_s}(A)
 =-2\,\mathrm{Re}\int_\R W_\gamma(t)
 \Bigl[\ip{V(v)\Om_s}{\beta^{g_s}_t(A)\Om_s}
 -\ip{V(v)\Om_s}{\Om_s}\,\omega_{g_s}(A)\Bigr]dt ,
 \label{eq:statederiv}
\end{equation}
and the integral converges absolutely.
```

Provenance: `src: lamport_gap_to_main.tex <1>5 <2>1 (3.15); filter sign +1/E.`
Uses: `lem:filter`, `prop:projreg`, `prop:smoothing`

#### Lemma 10.2 (localization of the perturbation)

`lem:localize` &middot; page 43 &middot; imports A8 &middot; proof in the manuscript

```latex
Choose a smooth partition of unity $\sum_{j\in\Z}\eta_j=1$ with $0\le\eta_j\le1$ and
$\supp\eta_j\subset(j-1,j+1)$, and set $h_j:=\eta_jv$, $V_j:=V(h_j)$, $B_j:=\supp h_j$.
Then only finitely many $h_j$ are nonzero,
\begin{equation}
 V(v)\xi=\sum_jV_j\xi
 \quad\text{on common domains},\qquad
 \|V_j\Om_s\|\le M\quad(0\le s\le1).
 \label{eq:localize}
\end{equation}
```

Provenance: `src: lamport_gap_to_main.tex <1>5 <2>2 (3.16).`
Uses: `lem:classes`, `thm:M2`

#### Lemma 10.3 (two-regime bound)

`lem:tworegime` &middot; page 43 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $A=A^*\in\A(O)$ with $\|A\|\le1$, and for a nonzero $h_j$ put
$r_j:=\dist(B_j,O)$ and
\[
 C_{j,s}(t):=\ip{V_j\Om_s}{\beta^{g_s}_t(A)\Om_s}
 -\ip{V_j\Om_s}{\Om_s}\,\omega_{g_s}(A) .
\]
If $\gamma r_j/2\ge1$, then
\begin{equation}
 |C_{j,s}(t)|\le
 \begin{cases}
 2Me^{-\gamma r_j/4},&|t|\le r_j/2,\\[2pt]
 2M,&t\in\R .
 \end{cases}
 \label{eq:tworegime}
\end{equation}
```

Provenance: `src: lamport_gap_to_main.tex <1>6 <2>2 (3.17).`
Uses: `lem:cluster`, `lem:localize`, `prop:propagation`, `prop:smoothing`

#### Proposition 10.4 (one-path estimate)

`prop:onepath` &middot; page 43 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $d\ge d_0:=4+2/\gamma$ and suppose $g\equiv g'\equiv1$ on $O_d$. Then
\begin{equation}
 \|(\omega_g-\omega_{g'})|_{\A(O)}\|
 \le32M\sum_{n\ge\lfloor d\rfloor}
 \Bigl(\|W_\gamma\|_1e^{-\gamma n/4}+T_\gamma(n/2)\Bigr) .
 \label{eq:onepath}
\end{equation}
```

Provenance: `src: lamport_gap_to_main.tex <1>6 (3.18)-(3.19).`
Uses: `lem:localize`, `lem:statederiv`, `lem:tworegime`, `prop:projreg`

#### Lemma 10.5 (the rate function is super-polynomial)

`lem:rate` &middot; page 44 &middot; imports A8 &middot; proof in the manuscript

```latex
Define
\begin{equation}
 \Psi_\gamma(d):=
 \begin{cases}
 \displaystyle
 32M\sum_{n\ge\lfloor d\rfloor}
 \Bigl(\|W_\gamma\|_1e^{-\gamma n/4}+T_\gamma(n/2)\Bigr), & d\ge d_0,\\[6pt]
 \max\Bigl\{2,\ \text{the same expression}\Bigr\}, & 0\le d<d_0 .
 \end{cases}
 \label{eq:Psidef}
\end{equation}
Then for every $N\ge1$ there is $C_{N,\gamma,M}<\infty$ with
\begin{equation}
 \Psi_\gamma(d)\le C_{N,\gamma,M}\,(1+d)^{-N}\qquad(d\ge0) .
 \label{eq:Psitail}
\end{equation}
In particular $\|(\omega_g-\omega_{g'})|_{\A(O)}\|\le\Psi_\gamma(d)$ whenever
$g\equiv g'\equiv1$ on $O_d$, $d\ge0$.
```

Provenance: `src: lamport_gap_to_main.tex <1>7 (3.20)-(3.21).`
Uses: `lem:filter`, `prop:onepath`

#### Lemma 10.6 (a local matrix element of the reduced inverse)

`lem:cell-resolvent` &middot; page 45 &middot; proof in the manuscript

```latex
Let $g\in\CH$, $H=H(g)$, $\Om=\Om_g$ and $Q=1-|\Om\rangle\langle\Om|$.
Assume \eqref{eq:Ggamma}. Take a bounded self-adjoint $A\in\A(O)$, and
$X=V(b)$ with real bounded compactly supported $b$ and nonempty support
at distance $r\ge0$ from $O$. Then for every $0<c<1$,
\begin{equation}
 \big|\ip{QX\Om}{H^{-1}QA\Om}\big|
 \le \frac{\|QX\Om\|\,\|A\|}{\gamma\sqrt{1-c^2}}e^{-c\gamma r}.
 \label{eq:cell-resolvent}
\end{equation}
Only individual domain membership $\Om\in D(X)$ is required.
```

Uses: `lem:cluster`, `prop:smoothing`

#### Theorem 10.7 (uniform sharp-time interaction moment from the cutoff gap)

`thm:bootstrap-moment` &middot; page 45 &middot; proof in the manuscript

```latex
In working coordinates assume the cutoff gap \eqref{eq:Ggamma}, local propagation
of Proposition~\ref{prop:propagation}, the affine variation formula
\eqref{eq:derivform} for measurable compact cutoffs in $\CH$, and
Lemma~\ref{lem:volume-moments}.
There is a finite $M_{\rm loc}$ depending only on the working model parameters and
$\gamma$ such that
\[
  \sup_{g\in\CH}\|V(h)\Om_g\|\le M_{\rm loc}
\]
for every real measurable $|h|\le1$ supported in an interval of length two.
```

Uses: `lem:cell-resolvent`, `lem:volume-moments`, `prop:projreg`, `prop:propagation`

#### Proposition 10.8 (exponential cutoff comparison)

`prop:exponential-path` &middot; page 46 &middot; imports A8 &middot; proof in the manuscript

```latex
Assume \eqref{eq:Ggamma} and let $M$ be any uniform sharp-time moment
bound in \eqref{eq:M2}, for instance $M=M_{\rm loc}$ from
Theorem~\ref{thm:bootstrap-moment}.
In working coordinates, for $0<c<1$ put
\begin{equation}
 D_{\gamma,c}(M):=\frac{12M}{\gamma\sqrt{1-c^2}\,(1-e^{-c\gamma})}.
 \label{eq:exponential-prefactor}
\end{equation}
For every bounded open interval $O$, every $d\ge0$, and $g,g'\in\CH$ equal almost everywhere on $O_d$,
\begin{align}
 \| (\omega_g-\omega_{g'})|_{\A(O)}\|
 &\le D_{\gamma,c}(M)e^{-c\gamma d}
       &&(0<c<1),\label{eq:exponential-path}\\
 \| (\omega_g-\omega_{g'})|_{\A(O)}\|
 &\le \frac{12eM}{\gamma(1-e^{-\gamma/2})}
        \sqrt{2+\gamma d}\,e^{-\gamma d}.\label{eq:exponential-envelope}
\end{align}
```

Uses: `lem:cell-resolvent`, `lem:localize`, `prop:projreg`, `thm:bootstrap-moment`

#### Remark 10.9 (Gaussian approximation and a weighted moment)

`rem:weighted-exponential` &middot; page 47 &middot; imports A8

```latex
A distance-dependent approximate inverse also gives an exponential estimate using a
weaker moment bound. Keep the path regularity, the uniform gap and the locality
hypotheses above. For each cell retain $\Om_s\in D(V_j)$, supplied individually by
Proposition~\ref{prop:smoothing}. Suppose that for a fixed $\lambda_0>0$ one has
\[
 \bigl\|(\lambda_0-iH_s)^{-1}Q_sV_j\Om_s\bigr\|\le M'
\]
uniformly over cells, cutoffs and path parameters. Then
\begin{equation}
 \|(\omega_g-\omega_{g'})|_{\A(O)}\|
 \le \frac{12M'(3+2\lambda_0/\gamma)}{1-e^{-\gamma/2}}\,e^{-\gamma d/2}
 \qquad(g=g'\ \text{a.e.\ on }O_d).
 \label{eq:weighted-exponential}
\end{equation}

Indeed, for $a>0$ let $k_a(t)=-\tfrac i2\operatorname{sgn}(t)
\operatorname{erfc}(|t|/\sqrt{2a})$, where
$\operatorname{erfc}(x)=(2/\sqrt\pi)\int_x^\infty e^{-y^2}\,dy$.
Integration by parts in its sine transform and the Gaussian cosine transform give
$\int k_a(t)e^{itE}\,dt=(1-e^{-aE^2/2})/E$, with value $0$ at $E=0$.
For each cell take $H,\Om,Q,X,r,F$ as in Lemma~\ref{lem:cell-resolvent} and put $w=QA\Om$,
$u=(\lambda_0-iH)^{-1}QX\Om$ and $\widetilde F(t)=\ip u{e^{itH}w}$.
Differentiating $\ip{e^{-itH}u}{w}$ uses $u\in D(H)$ and gives
$F=\lambda_0\widetilde F+\widetilde F'$, while $|\widetilde F|\le M'$.
The error on substituting this Fourier multiplier for the reduced inverse in the
matrix element is at most $M'(1+\lambda_0/\gamma)e^{-a\gamma^2/2}$. Indeed the
error multiplier after moving $\lambda_0-iH$ off the first vector is
$(\lambda_0+iE)e^{-aE^2/2}/E$ for $E\ge\gamma$.

Suppose $r>0$. The real part of $k_a(t)F(t)$ is zero on $(-r,r)$ by locality.
On the two complementary half-lines integrate $k_a\widetilde F'$ by parts.
The endpoint terms together cost at most $M'\operatorname{erfc}(r/\sqrt{2a})$,
and the integral of $|k_a'|$ on both tails gives the same bound after multiplication
by $M'$. Also $\operatorname{erfc}(x)\le e^{-x^2}$ for $x\ge0$, by translating
the defining Gaussian integral, so
$\int_{|t|\ge r}|k_a(t)|\,dt\le(a/r)e^{-r^2/(2a)}$.
Taking $a=r/\gamma$, twice the absolute real part of the reduced-inverse matrix
element is at most $2M'(3+2\lambda_0/\gamma)e^{-\gamma r/2}$.
For $r=0$, the direct bound $2M'(1+\lambda_0/\gamma)$ follows from the multiplier
$(\lambda_0+iE)/E$ on the excited subspace. The same six-cell shell sum and path
integration prove \eqref{eq:weighted-exponential}. The sharp-time bound
\eqref{eq:M2} supplies $M'=M/\lambda_0$ when it is available. The alternative
derivation in \texttt{ugjs/route\_t/}, Theorem~T.16, supplies the weighted bound for
$\lambda_0\ge1$ under the time-integrated clustering assumptions specified there.

The compactly supported time average of Proposition~\ref{prop:endpoint-path}
strengthens this bound to the full gap exponent under the same hypotheses.
```

Uses: `lem:cell-resolvent`, `prop:endpoint-path`, `prop:smoothing`

#### Proposition 10.10 (cutoff comparison at the gap exponent)

`prop:endpoint-path` &middot; page 48 &middot; imports A8 &middot; proof in the manuscript

```latex
Assume the uniform gap \eqref{eq:Ggamma} in working coordinates.
Let $O$ be a bounded open interval, $d\ge0$, and let $g,g'\in\CH$
agree almost everywhere on $O_d$. With a uniform sharp-time moment
$M$ as in \eqref{eq:M2}, put
\begin{equation}
 D_\gamma(M):=\frac{24M}{\gamma(1-e^{-\gamma})}.
 \label{eq:endpoint-prefactor}
\end{equation}
Then
\begin{equation}
 \|(\omega_g-\omega_{g'})|_{\A(O)}\|
 \le D_\gamma(M)e^{-\gamma d}.
 \label{eq:endpoint-path}
\end{equation}
Alternatively, it suffices to have the weighted bound
$\|(\lambda_0-iH_s)^{-1}Q_sV(h_j)\Om_s\|\le M'$
for the path and cells of \S\ref{sec:path}, with $\lambda_0>0$
and the individual memberships $\Om_s\in D(V(h_j))$. In this case
\begin{equation}
 \|(\omega_g-\omega_{g'})|_{\A(O)}\|
 \le \frac{24M'\sqrt{1+(\lambda_0/\gamma)^2}}{1-e^{-\gamma}}\,
 e^{-\gamma d}.
 \label{eq:endpoint-weighted}
\end{equation}
```

Uses: `lem:cell-resolvent`, `prop:exponential-path`
### Convergence of the full net; local normality

#### Theorem 11.1 (full-net convergence with rate)

`thm:cauchy` &middot; page 49 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $0\le\lambda/m_0^2<\varepsilon_{\mathscr P}$. There is a state $\omega_\infty$ on $\A$
such that, for every bounded open interval $O$,
\[
 \lim_{g\in\G}\bigl\|(\omega_g-\omega_\infty)|_{\A(O)}\bigr\|=0 ,
\]
and
\begin{equation}
 \|(\omega_g-\omega_\infty)|_{\A(O)}\|
 \le D_{m_1}(M)e^{-m_1d}
 \qquad (d\ge0,\ g\equiv1\text{ on }O_d).
 \label{eq:rate}
\end{equation}
The bounds \eqref{eq:exponential-path}--\eqref{eq:exponential-envelope} and the fixed-filter estimate
$\Psi_{m_1}(d)$ also hold with $\omega_{g'}$ replaced by $\omega_\infty$.
```

Provenance: `src: lamport_gap_to_main.tex <1>8.`
Uses: `lem:rate`, `prop:endpoint-path`, `prop:exponential-path`

#### Proposition 11.2 (local normality)

`prop:normal` &middot; page 49 &middot; imports A8 &middot; proof in the manuscript

```latex
$\omega_\infty|_{\A(O)}$ is normal for every bounded open interval $O$.
```

Provenance: `src: lamport_gap_to_main.tex <1>9 (3.23).`
Uses: `thm:cauchy`
### Ground state, invariances, and the Main Theorem

#### Proposition 12.1 (exact spectral passage)

`prop:spectral` &middot; page 50 &middot; proof in the manuscript

```latex
If $(g_n)\subseteq\G$ satisfies $d(g_n,O)\to\infty$ for every bounded open interval $O$, and
$\omega$ is a state on $\A$ with $\omega_{g_n}\to\omega$ in norm on every $\A(O)$, then $\omega$
is a ground state of
$(\A,\alpha)$ in the spectral sense: $\omega\circ\alpha_t=\omega$ for all $t$; the
function $t\mapsto\omega(A\alpha_t(B))$ is continuous and bounded for all $A,B\in\A$; and
\[
 \int_\R f(t)\,\omega(A\alpha_t(B))\,dt=0
\]
for every $f\in L^1(\R)$ whose transform $\check f(E)=\int f(t)e^{itE}\,dt$ vanishes on
$[0,\infty)$.
```

Provenance: `src: m6/main.tex prop:M0-main(i) (v2), transcribed; = lamport_gap_to_main.tex <1>10.`

#### Theorem 12.2 (Main Theorem)

`thm:MAIN` &middot; page 50 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $0\le\lambda/m_0^2<\varepsilon_{\mathscr P}$. Then there is a state $\omega_\infty$ on
$\A$ such that:
\begin{enumerate}
\item[\rm(1)] \emph{(full-net convergence with rate)} for every bounded open interval $O$,
      $\lim_{g\in\G}\|(\omega_g-\omega_\infty)|_{\A(O)}\|=0$, and
      $\|(\omega_g-\omega_\infty)|_{\A(O)}\|\le D_{m_1}(M)e^{-m_1d}$ whenever
      $d\ge0$ and $g\equiv1$ on $O_d$, with
      $D_{m_1}(M)=24M/[m_1(1-e^{-m_1})]$ in working coordinates.
\item[\rm(2)] \emph{(local normality)} $\omega_\infty|_{\A(O)}$ is normal for every $O$;
\item[\rm(3)] \emph{(pure gapped ground state)} $\omega_\infty$ is a pure state of
      $\A$ and a ground state of $(\A,\alpha)$ in the spectral sense. In its GNS
      representation $(\pi,\HH_\infty,\Om)$ the canonical time translations have
      a strongly continuous implementation $e^{itH_\infty}$ with
      $\ker H_\infty=\C\Om$ and $\spec H_\infty\subseteq\{0\}\cup[m_1,\infty)$;
\item[\rm(4)] \emph{(invariances)} $\omega_\infty\circ\tau_a=\omega_\infty$ for all $a\in\R$;
      and for even $\mathscr P$, $\omega_\infty\circ\theta=\omega_\infty$;
\item[\rm(5)] \emph{(spectra and local moment)}
      \[
       \spec H(g)\subseteq\{0\}\cup[m_1,\infty)\quad(g\in\CH),
       \qquad \dim\ker H(g)=1,
      \]
      and $\sup_{g\in\CH}\|V(h)\Om_g\|\le M$ for real $h$ with $\|h\|_\infty\le1$ supported
      in an interval of length $2$.
\end{enumerate}
Here $M=M_{\rm loc}$ suffices. The sole weak-coupling theorem used in the
primary proof is GJS Theorem 1.1.7 for two groups of spatially smeared fields,
each at a single time, separated in time at fixed spatial cutoff
(Source Fact~\ref{sf:CE2}, Lemma~\ref{lem:ce2strip}). The fixed-cutoff
proof of Theorem~\ref{thm:G} passes that bound to the Hamiltonian.
Lemma~\ref{lem:volume-moments} and Theorem~\ref{thm:bootstrap-moment}
give the sharp-time moment, using the fixed-box stability of
Theorem~\ref{thm:stability}. The remaining inputs are the classical
construction and field identifications of \S\ref{subsec:imports}.
Remark~\ref{rem:parallel-source} details the scope when tracing temporal
clustering through the source approximation theorem. The transverse
hypothesis A8(iv)-T is needed for the distinct explicit constant $M_B$ in
Theorem~\ref{thm:D4}.
```

Provenance: `src: m6/main.tex thm:MAIN (v2), transcribed; import references adapted to (A1)-(A8);`
Uses: `lem:ce2strip`, `lem:covparity`, `lem:volume-moments`, `prop:ff-symmetries`, `prop:normal`, `prop:spectral`, `rem:parallel-source`, `sf:CE2`, `thm:D4`, `thm:G`, `thm:bootstrap-moment`, `thm:cauchy`, `thm:stability`

#### Corollary 12.3 (the Glimm--Jaffe vacuum is canonical at weak coupling, for cutoffs
$0\le g\le1$)

`cor:canonical` &middot; page 52 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $\mathscr P(\xi)=\xi^4$, and let the cutoff $g$ of \cite[(2.3)]{GJ3} be chosen in $\G$, that
is, with $0\le g\le1$.  Then every $w^*$ limit point of the averaged states $\omega_n$ of
\cite[(2.4)]{GJ3} and of the unaveraged states $\omega_{g_n}$, $g_n=g(\cdot/n)$, coincides on
each $\A(O)$ with $\omega_\infty$; in particular, for such $g$, the construction of
\cite[\S2]{GJ3} is subsequence- and averaging-independent in the weak-coupling region.
```

Provenance: `src: m6/main.tex cor:canonical (v2), transcribed; statement restricted 23 November 2026`
Uses: `lem:ff-sources`, `prop:ff-symmetries`, `thm:MAIN`
### The two-phase dichotomy

#### Hypothesis 13.1 (structure of a broken phase)

`hyp:broken` &middot; page 53

```latex
$\mathscr P$ is even, and:
\begin{enumerate}
\item[\rm(B1)] there are translation-invariant ground states $\omega_+$ and $\omega_-$ of
      $(\A,\alpha)$ such that, for all bounded local $X,Y$,
      \[
       \omega_\pm(X\tau_a(Y))-\omega_\pm(X)\,\omega_\pm(\tau_a(Y))
       \longrightarrow0\qquad(|a|\to\infty);
      \]
\item[\rm(B2)] $\omega_+\circ\theta=\omega_-$ and $\omega_-\circ\theta=\omega_+$;
\item[\rm(B3)] there are a bounded local observable $B=B^*\in\A(O)$ and $m\ne0$ such that
      $\omega_\pm(B)=\pm m$;
\item[\rm(B4)] every $\theta$-invariant ground state of $(\A,\alpha)$ equals
      $\tfrac12(\omega_++\omega_-)$.
\end{enumerate}
In (B1) and (B4), ``ground state'' is meant in the spectral sense of
Proposition~\ref{prop:spectral}.
```

Provenance: `src: m6/main.tex cor:nobreak items (B1)-(B4) (v2); m3/m3.tex hyp:broken states (B4)`
Uses: `prop:spectral`

#### Theorem 13.2 (conditional exclusion of a two-phase structure)

`thm:dichotomy` &middot; page 53 &middot; imports A8 &middot; proof in the manuscript

```latex
Assume that $\mathscr P$ is even and $0\le\lambda/m_0^2<\varepsilon_{\mathscr P}$. Then
no pair of states on $\A$ can satisfy both {\rm(B3)} and {\rm(B4)}
of Hypothesis~\ref{hyp:broken}. This excludes the full two-phase structure.
```

Provenance: `src: m6/main.tex cor:nobreak (v2), statement transcribed.`
Uses: `hyp:broken`, `thm:MAIN`

#### Remark 13.3 (scope of the phase-transition literature)

`rem:gjs7576` &middot; page 54

```latex
The GJS phase-transition and mean-field papers \cite{GJS75,GJS76} prove the existence of
phase transitions and of two pure phases in specified strong-coupling regimes. As cited
here, they are context: they do not, by themselves, supply the full Hamiltonian
phase-space classification (B1)--(B4) --- in particular not the midpoint identification
(B4) --- for the state space of $(\A,\alpha)$. Whether (B4) holds in the Hamiltonian state space at any given
coupling remains a classification problem. The following consequence uses
only (B3), (B4) and the finite-cutoff structure at that coupling.
```

Provenance: `src: lamport_gap_to_main.tex \S6; audit \S4-\S5.`

#### Corollary 13.4 (Closing cutoff gaps under the phase classification)

`cor:phase-gap-collapse` &middot; page 54 &middot; imports A8 &middot; proof in the manuscript

```latex
Fix $m_0>0$ and $\lambda\ge0$ at which the cutoff construction and field
inputs of Assumptions~\ref{A:cutoff}--\ref{A:covar} and the stability
bound of Theorem~\ref{thm:stability} apply. Suppose $\mathscr P$ is even
and two states satisfy \textup{(B3)} and \textup{(B4)}. Put
$\Delta(g)=\inf(\spec H(g)\setminus\{0\})$, with the infimum of the empty
set understood as infinity. Then
\[
  \liminf_{g\in\G}\Delta(g)=0.
\]
In particular there is an increasing cofinal sequence of smooth plateau
cutoffs, equal to one on $(-n,n)$ at its $n$th term, whose gaps tend to zero.
```

Uses: `A:covar`, `A:cutoff`, `def:classes`, `lem:cell-resolvent`, `lem:volume-moments`, `thm:MAIN`, `thm:cauchy`, `thm:stability`
### Setting, notation, and standing imports

#### Definition 2.1 (cutoff classes)

`def:classes` &middot; page 9

```latex
\begin{align*}
 \CE&:=\{h:\R^2\to[0,1]\ \text{measurable},\ \supp h\ \text{compact}\}
 &&\text{(Euclidean class)},\\
 \CH&:=\{g:\R\to[0,1]\ \text{measurable},\ \supp g\ \text{compact}\}
 &&\text{(Hamiltonian class)},\\
 \G&:=\{g\in C_c^\infty(\R):0\le g\le1,\ g\equiv1\ \text{on a nonempty open interval}\}
 &&\text{(plateau net class)}.
\end{align*}
The first two are the printed classes of \cite[p.~589]{GJS} and
\cite[(1.6), p.~588]{GJS}, respectively.
$\G$ is directed by $g\preccurlyeq g'\iff\{g=1\}^\circ\subseteq\{g'=1\}^\circ$. For a bounded
interval $O$ and $r\ge0$ set
\[
 O_0:=O,\qquad O_r:=\{x\in\R:\dist(x,O)<r\}\quad(r>0),\qquad
 d(g,O):=\dist\bigl(O,\R\setminus\{g=1\}^\circ\bigr).
\]
```


#### Assumption A1 (cutoff construction)

`A:cutoff` &middot; page 10 &middot; imports A8

```latex
For every $g\in\CH$: $K(g)=H_0+V(g)$ is essentially self-adjoint and bounded below; its closure
(again denoted $K(g)$) has $E(g)=\inf\spec K(g)$ as a \emph{simple} eigenvalue, and the
normalized eigenvector $\Om_g$ may be chosen strictly positive $d\phi_0$-a.e.\ in $Q$-space.
For every real $h\in L^1\cap L^2$ of compact support, $V(h)$ is self-adjoint on its maximal
multiplication domain.

\emph{Wick powers of the time-zero field} (added 7 November 2026; the construction behind
$V(h)$ of \S\ref{subsec:model}).  Let $\HH_C$ be the real Hilbert space obtained by
completing the real-valued $\mathcal S(\R)$ in the inner product $2\ip f{Cg}$ ($C$ is bounded and
strictly positive, so this is an inner product, and $\mathcal S(\R)$ is a dense continuously
imbedded subspace, $2\ip f{Cf}\le\|f\|_2^2/m_0$).  $Q$-space with $d\phi_0$ and $\varphi_0$ is
the Gaussian random process indexed by $\HH_C$ in the source's normalisation, ``(c)
$\langle\phi(v)\phi(w)\rangle=\frac12\langle v,w\rangle$, the inner product on $\mathcal H$''
\cite[Definition, p.~15]{SimonBook}: $(\varphi_0(f))_f$ is a centred Gaussian family with
$\E[\varphi_0(f)\varphi_0(g)]=\ip f{Cg}$; such a process is determined by its index space up to
isomorphism \cite[Thm.~I.6, p.~15]{SimonBook}.  The
source's definitions are used as printed.
\emph{(a)}~For Gaussian random variables $f_1,\dots,f_k$, ``The Wick product
${:}f_1^{n_1}\cdots f_k^{n_k}{:}$ is defined recursively in $n\equiv n_1+\dots+n_k$ by
${:}f_1^0\cdots f_k^0{:}=1$, $\langle{:}f_1^{n_1}\cdots f_k^{n_k}{:}\rangle=0\,(n\ne0)$ and
$\frac{\partial}{\partial f_i}{:}f_1^{n_1}\cdots f_k^{n_k}{:}=n_i\,{:}f_1^{n_1}\cdots
f_i^{n_i-1}\cdots f_k^{n_k}{:}$'' \cite[p.~12]{SimonBook}; for one variable,
${:}f^n{:}$ is the coefficient of $\alpha^n/n!$ in ${:}\exp(\alpha f){:}=\exp(\alpha
f-\frac12\alpha^2\langle f^2\rangle)$ \cite[(I.15), (I.18a), p.~10]{SimonBook}, explicitly
${:}f^n{:}=\sum_{m=0}^{[n/2]}\frac{n!}{m!\,(n-2m)!}\,f^{n-2m}\bigl(-\tfrac12\langle
f^2\rangle\bigr)^m$ \cite[(I.18b), p.~10]{SimonBook}.
\emph{(b)}~$\langle{:}f^n{:}\;{:}g^m{:}\rangle=\delta_{nm}\,n!\,\langle fg\rangle^n$ for
jointly Gaussian random variables $f,g$ \cite[Thm.~I.3, (I.21), p.~11]{SimonBook} (its proof
uses that $\alpha f+\beta g$ is Gaussian; every use below is within one Gaussian process), and
$\langle{:}f_1\cdots f_n{:}\;{:}g_1\cdots g_m{:}\rangle=0$ if $n\ne m$
\cite[Cor.~I.4, (I.23a), p.~12]{SimonBook}.
\emph{(c)}~$\Gamma_n(\HH)$ is ``the closed subspace[\,] generated by
$\{{:}\phi(f_1)\cdots\phi(f_n){:}\mid f_i\in\mathcal H\}$'' \cite[p.~16]{SimonBook} (p.~17
says ``spanned by''), with $\Gamma(\HH)=L^2(d\phi_0)$ for $\HH=\HH_C$; by (b) the spaces
$\Gamma_n$, $n\ge0$, are mutually orthogonal, $\Gamma_0$ being the constants.
\emph{(d)}~For $n\ge1$ and $g\in L^{1+\varepsilon}(\R)$, $0<\varepsilon\le1$, the Wick power
${:}\varphi_0^n(g){:}_C$ is ``the unique random variable in $\Gamma_m(\HH)$ with
$\langle{:}\phi(h_1)\cdots\phi(h_m){:},{:}\phi^m(g){:}\rangle=m!\int[\prod_{j=1}^mh(x_j)
S(x_j,y)]g(y)\,dx\,dy$'' \cite[(V.3), p.~136]{SimonBook} (printed with $h(x_j)$ where
$h_j(x_j)$ is meant [sic]), taken with $m=n$, $\HH=\HH_C$ and the kernel $S$ of the
source's (V.1), ``$\frac12\langle f,g\rangle_{\mathcal H}=S(f\otimes g)$'' \cite[p.~134]{SimonBook},
which for the inner product $2\ip f{Cg}$ of $\HH_C$ is $S(x,y)=C(x-y)$, the kernel of
$\ip\cdot{C\,\cdot}$ (Lemma~\ref{aux:notation-kernel}); that is, for real
$f_1,\dots,f_n\in\mathcal S(\R)$,
\begin{equation*}
 \bigl\langle{:}\varphi_0(f_1)\cdots\varphi_0(f_n){:},\,{:}\varphi_0^n(g){:}_C\bigr\rangle
 =n!\int\Bigl[\prod_{j=1}^n\int f_j(x_j)\,C(x_j-y)\,dx_j\Bigr]g(y)\,dy .
 \tag{W.1}\label{eq:wickpairing}
\end{equation*}
It exists for this class: ``${:}\phi_F^n{:}$ exists for any $n$ as a random process for
$L^{1+\varepsilon}(R)$ for each $\varepsilon\,\epsilon\,(0,1]$.  Moreover, for any such
$\varepsilon$ and any $p\ge2$, $\|{:}\phi_F^n(g){:}\|_p\le c(p-1)^{n/2}\|g\|_{1+\varepsilon}$
(V.6b)'' \cite[Thm.~V.2(b), p.~138]{SimonBook}, with $\|{:}\phi^m(g){:}\|^2=m!\int
g(x)g(y)S(x,y)^m\,dx\,dy$ \cite[p.~137]{SimonBook}.  The source prints (V.3) for
$g\in\mathcal S$ and says ``If the map $g\mapsto{:}\phi^m(g){:}$ from $\mathcal S$ to
$\Gamma_m(\mathcal H)$ extends to a larger test function space, $X$, than $\mathcal S$ we say
${:}\phi^m{:}$ exists for $X$'' \cite[p.~136]{SimonBook}: for $g\in L^{1+\varepsilon}$,
${:}\varphi_0^n(g){:}_C$ is that extension, continuous for $\|\cdot\|_{1+\varepsilon}$ by
(V.6b) at $p=2$, and \eqref{eq:wickpairing} persists for it, both sides being continuous in
$g$ (the right side by H\"older's inequality, since $\prod_j\int f_j(x)C(x-\cdot)\,dx$ is
bounded and integrable for $f_j\in\mathcal S(\R)$, $C\in L^1(\R)$); an element of
$\Gamma_n(\HH_C)$ is determined by its pairings with the Wick monomials with real
$f_j\in\mathcal S(\R)$, as the source's ``unique'' in (V.3) asserts.  For $n=0$ and $g\in L^1(\R)$,
\eqref{eq:wickpairing} with the empty product determines the constant
${:}\varphi_0^0(g){:}_C:=\int g$; it is not continuous for $\|\cdot\|_{1+\varepsilon}$, and
(V.6b) is used only for $n\ge1$.  Every real $h\in L^1\cap L^2$ of compact support lies in
$L^{1+\varepsilon}(\R)$, so $V(h)=\lambda\sum_na_n{:}\varphi_0^n(h){:}_C$ of
\S\ref{subsec:model} is defined, real, and linear in $h$.
\emph{Fock space and the free field} (added 11 November 2026; the printed statements behind
$\pi_0$, $H_0$ and the unitaries of translation, parity and dilation,
Appendix~\ref{app:freefield}).  The source states them for a real Hilbert space, which it
writes $\mathcal H$, with complexification written $\mathcal H_C$; in items (e)--(f) these two
symbols are the source's, and its $\mathcal H_C$ is not the space $\HH_C$ of this assumption,
which is real and takes the place of the source's $\mathcal H$.
\emph{(e)}~``$\mathcal F_n(\mathcal H)=\mathcal H_C\otimes_s\cdots\otimes_s\mathcal H_C$
($n$ times)'', ``$\mathcal F(\mathcal H)=\bigoplus_{n=0}^\infty\mathcal F_n(\mathcal H)$''
and ``Let $\mathcal F_F(\mathcal H)$ be the incompleted direct sum of the $\mathcal F_n$''
\cite[(I.28), p.~23]{SimonBook}; ``Given $f\in\mathcal H$ and $\psi\in\mathcal F_n(\mathcal
H)$, we define $A^*(f)\psi=\sqrt{n+1}\,S_{n+1}(f\otimes\psi)$ (I.29a) where $S_{n+1}$ is the
symmetrization operator'', ``$A(f)=A^*(f)^*\upharpoonright\mathcal F_F(\mathcal H)$'' and
``$\phi(f)=\frac1{\sqrt2}(A^*(f)+A(f))$'' \cite[(I.29), pp.~23--24]{SimonBook}; ``the
$\phi(f)$ are essentially self-adjoint on $\mathcal F_F(\mathcal H)$''
\cite[p.~24]{SimonBook}; and, with $\Omega_0$ ``the vector $(1,0,\dots,0,\dots)\in\mathcal
F(\mathcal H)$'': ``\textsc{Theorem I.11.} $\mathcal F(\mathcal H)$ is unitarily equivalent
to $\Gamma(\mathcal H)$ under a unitary $D$ so that (a) $D\Omega_0=1$ (b)
$D\phi(f)D^{-1}=\phi_{\mathcal H}(f)$ (c) $D\mathcal F_n=\Gamma_n$'' \cite[p.~24]{SimonBook}.
\emph{(f)}~For ``a (not necessarily bounded) operator'' $A$ ``on $\mathcal H$ (with domain
$D(A)$)'', with ``$D_n(A)\subset\Gamma_n(\mathcal H)$'' the ``(incomplete tensor product)''
$D(A)\otimes\dots\otimes D(A)$: ``$d\Gamma(A)\upharpoonright\Gamma_n(\mathcal H)=A\otimes
I\otimes\dots\otimes I+\dots+I\otimes\dots\otimes I\otimes A$'' \cite[(I.40),
p.~31]{SimonBook}; ``Let $A$ generate a contraction semigroup on $\mathcal H$.  Then the
closure of $d\Gamma(A)$ generates a contraction semigroup on $L^2(Q_{\mathcal H},d\mu)$
[\,\dots] and $e^{-t\,d\Gamma(A)}=\Gamma(e^{-tA})$ (I.41).  In particular, this holds if $A$
is a positive self-adjoint operator on $\mathcal H$'' \cite[Example 3, p.~32]{SimonBook}; and,
for the free field of mass $m_0$, on $F_{m_0}$, ``the Hilbert space of all real distributions
on $R$ whose Fourier transforms are functions with the property that the norm'' (II.46),
$\|f\|_F^2=\int|\hat f(k)|^2(k^2+m_0^2)^{-1/2}\,dk$, ``is finite'', and with the operator
$\mu=(-\Delta+m_0^2)^{1/2}$ of (II.47): ``$H_0=d\Gamma(\mu)$'' \cite[Thm.~II.17,
(II.46)--(II.48), pp.~78--79]{SimonBook}.
\emph{(g)}~The Fock-space objects of the cutoff construction; they are quoted to identify
them with the objects of this manuscript (Lemma~\ref{lem:ff-sources}), and no proof uses them
otherwise.  ``The Fock space $\mathcal F$ is the Hilbert space completion of the symmetric
tensor algebra over $L_2(R)$'', with the vacuum ``$\Omega_0=\{1,0,0,\cdots\}$'',
``$(H_0\psi)_n(k_1,\cdots,k_n)=\sum_{j=1}^n\mu(k_j)\psi_n(k_1,\cdots,k_n)$'',
``$\mu(k)=(k^2+m_0^2)^{1/2}$'' and ``$(a(k)\psi)_{n-1}(k_1,\cdots,k_{n-1})=n^{1/2}\psi_n(k,k_1,
\cdots,k_{n-1})$'' \cite[(1.2.1)--(1.2.6), p.~364]{GJ2}; ``the set $\mathfrak S$ of vectors
$\psi$ in $\mathcal F$ with $\psi_n=0$ for large $n$ and $\psi_n\in\mathcal S(R^n)$ for all
$n$'', the form ``$(a^*(k)\psi)_{n+1}(k_1,\cdots,k_{n+1})=(n+1)^{-1/2}\sum_{j=1}^{n+1}
\delta(k-k_j)\psi_n(k_1,\cdots,\hat k_j,\cdots,k_{n+1})$'', ``$\varphi(x)=(4\pi)^{-1/2}\int
e^{-ikx}\mu(k)^{-1/2}\{a^*(k)+a(-k)\}dk$'' and ``$\pi(x)=i(4\pi)^{-1/2}\int e^{-ikx}\mu(k)^{1/2}
\{a^*(k)-a(-k)\}dk$'' \cite[(1.2.7), (1.2.10), (1.2.11), p.~365]{GJ2}; and the translation
unitaries ``$U(\alpha)\theta(k_1,\cdots,k_j)=e^{+i\alpha(k_1+\cdots+k_j)}\theta(k_1,\cdots,k_j)$''
\cite[(3.6.2), p.~398]{GJ2}.

\emph{Sources.} \cite[p.~588]{GJS}; existence and uniqueness of the cutoff vacuum:
\cite[Thms.~2.2.1, 2.3.1]{GJ2}; lower bounds and positivity: \cite{GJ71}; the semigroup
construction: \cite[Thm.~5.3]{Rosen70}; the Wick powers: \cite[pp.~10--12, 15--17,
134--138]{SimonBook}, read on the page images on 7 November 2026; Fock space, Theorem I.11
and the second quantization: \cite[pp.~23--24, 27, 31--32, 78--79]{SimonBook}, and the
Fock-space objects of the cutoff construction: \cite[pp.~364--365, 398]{GJ2}, read on the page
images on 9 and 11 November 2026.

\emph{Scope.} Strict positivity of $\Om_g$ is the standard positivity-improving semigroup
argument of the cited construction; simplicity is used below only through the two consequences
$c_g:=\ip{\Om_g}{\Om_0}>0$ and the absence of a second ground vector. \emph{Isolation of
$E(g)$ (a gap) is not imported}; the gap of \S\ref{sec:G} is an output.
Of the Wick powers: the facts (a)--(c) are printed in Chapter~I for the Gaussian process
indexed by any real Hilbert space, and the definition (V.3) for a real Hilbert space
$\mathcal H$ containing $\mathcal S_R(R^n)$ as a dense continuously imbedded subspace, with the
kernel $S$ of (V.1) locally integrable \cite[pp.~134--135]{SimonBook}; $\HH_C$ satisfies these
hypotheses (above), and $C$ is locally integrable (Lemma~\ref{aux:notation-kernel}).  The
normalisation of the source's ``time zero Minkowski field'' $\phi_F$ of Theorem V.2(b) was not
re-checked; its existence statement and (V.6b) are used for $\phi_F$ read as the process
indexed by $\HH_C$.  For bounded $h$ of compact support, the only $h$ for which a proof below
uses $V(h)$ (the general statements of this assumption, of Assumption~\ref{A:domain}(i) and of
Proposition~\ref{prop:smoothing} are applied only to such $h$), the same
element is constructed in this manuscript as an explicit $L^2(d\phi_0)$-limit
(Lemma~\ref{aux:notation-ident}(iii) with Lemma~\ref{aux:notation-wick}(iii)), so nothing
below rests on that reading alone.  Items (a)--(d) and Lemma~\ref{aux:notation-kernel} hold
for every mass $m_0>0$, and Remark~\ref{rem:wlog} with Proposition~\ref{prop:ff-symmetries}(D)
uses them at the mass $M_*$ as well.  Of items (e)--(g): the source's $\Omega_0$ is the Fock
vacuum, which the unitary $D$ carries to the constant function $\Om_0=1$ of
\S\ref{subsec:model}; the statements are printed for ``the'' Gaussian random process indexed by
$\mathcal H$ and are used for the realisation of \S\ref{subsec:model}, any two realisations
being isomorphic (Theorem I.6, above); item (e) and the statements (I.40),
(I.41) of item (f) are printed for an arbitrary real Hilbert space and are used with the
source's real space taken to be the space $\HH_C$ of this assumption, formed with the mass
$m_0$ and, in Remark~\ref{rem:wlog}, with the mass $M_*$ (Appendix~\ref{app:freefield} writes
$\mathcal K_m$ for it and $\mathcal K_m^{\C}$ for its complexification); item (b) of Theorem I.11 is read as an identity
between the closure of $\phi(f)$ and the operator of multiplication by
$\phi_{\mathcal H}(f)$, and the proof of Lemma~\ref{lem:ff-transport}(ii) shows that the
weaker reading, an identity on $D\mathcal F_F$, gives the same; Example 3 is used for $A=\mu$,
which is a positive self-adjoint operator on $\HH_C$ (under the isometry $j$ of
Lemma~\ref{lem:ff-onepart} it is multiplication by $\mu(k)\ge m_0$ on $L^2_{\rm r}(\R)$), and
only in Lemma~\ref{lem:ff-sources}(b); (II.48) is printed for the space $F_{m_0}$ only and is
quoted as the source's definition of $H_0$, and $F_{m_0}$ is $\HH_C$: the source normalizes the
Fourier transform ``throughout these notes'' by ``$\hat F(t_1,\dots,t_n)=(2\pi)^{-n/2}\int
e^{-i\sum t_ix_i}F(x_1,\dots,x_n)\,d^nx$'' \cite[p.~27]{SimonBook}, as
Appendix~\ref{app:freefield} does, so the map $f\mapsto\mu^{-1/2}\hat f$ carries $F_{m_0}$
isometrically onto $L^2_{\rm r}(\R)$, and the image of the real Schwartz functions is dense
there (Lemma~\ref{lem:ff-onepart}(i)).  Of the sources of the cutoff construction,
\cite{GJS} works in $Q$-space: its ``Fock space $\mathcal F=L_2(\mathcal S'(R^1),d\phi)$'' has ``covariance
$\mu^{-1}=(-d^2/dx_1^2+m_0^2)^{-1/2}$, see [1]'' and ``Wick ordering with respect to
$d\phi$'' \cite[p.~588]{GJS}.  Literally $\mu^{-1}=2C$; reading $\mu^{-1}$ as the inner product
$2\ip f{Cg}$ of $\HH_C$, which makes $d\phi$ our $d\phi_0$ consistently with
$\Phi(0,\vec x)=\phi_0(\vec x)$ and the covariance $(-\Delta+m_0^2)^{-1}$ of $d\Phi$
\cite[p.~589]{GJS} (Remark~\ref{rem:conv}), is a reading of the kind recorded in
Assumption~\ref{A:gjs}, Scope~(d), not proved here (the source's [1] is not among ours).
\cite[p.~364]{GJ2}, \cite[p.~255]{GJ71} and \cite[p.~158]{Rosen70} work in Fock space; the
dictionary between the Fock space of \cite{GJ2} and $Q$-space is the unitary $\mathfrak D$ of
Lemma~\ref{lem:ff-sources}, which carries its vacuum to $1$, its time-zero fields to
$\varphi_0$ and $\pi_0$, its free Hamiltonian to $H_0$ and its translation unitary $U(-a)$
to $U_a$; that \cite{GJ71,Rosen70} use the same objects is a reading of those sources.
They define $V(g)$ by normal ordering in Fock space; that $\mathfrak D$ carries their $V(g)$
to the $V(g)$ defined here is not proved in this manuscript and remains a reading of the kind
recorded in Assumption~\ref{A:gjs}, Scope~(d).

\emph{Used in.} \S\ref{subsec:model} (the construction and locality of $V(h)$),
\S\ref{sec:slab} (slab limits), \S\ref{sec:M2} (Step~1; weak-graph passage),
\S\ref{sec:G} (density, spectral projections), \S\ref{sec:path} (simple Perron root),
\S\ref{sec:ground} and \S\ref{sec:dichotomy} (covariance and parity via
Lemma~\ref{lem:covparity}), Appendix~\ref{app:huniform} (Lemma~\ref{lem:Z} uses item (c)),
Appendix~\ref{app:comparison} (Lemmas~\ref{aux:notation-wick} and~\ref{aux:notation-ident}),
Appendix~\ref{app:freefield} (items (a), (c)--(g)).

{\raggedright\emph{Dossier.} \texttt{gj2-ground-existence-08}, \texttt{gjii-ground-12},
\texttt{gj71-lower-bound-02}, \texttt{gj71-theorem2-04}, \texttt{rosen-semigroup-22},
\texttt{rosen-selfadjoint-23}, \texttt{gjs-source-05/06} (E04--E06, E10--E13, E20); Wick
powers (added 7 November 2026): \texttt{simon-wickgen-032}, \texttt{simon-wickpair-033},
\texttt{simon-wickprod-034}, \texttt{simon-gaussproc-037}, \texttt{simon-gamman-038/039},
\texttt{simon-wickdef-156/157/158}, \texttt{simon-wickthm-159/160}; Fock space and the free
field (added 11 November 2026): \texttt{simon-fock-045/046}, \texttt{simon-fourier-049},
\texttt{simon-dgamma-053/054}, \texttt{simon-freefield-100/101}, \texttt{gj2-fock-04},
\texttt{gj2-fields-05}, \texttt{gj2-cutoff-independence-38}.\par}
```

Uses: `A:domain`, `A:gjs`, `lem:Z`, `lem:covparity`, `lem:ff-onepart`, `lem:ff-sources`, `lem:ff-transport`, `prop:ff-symmetries`, `prop:smoothing`, `rem:conv`, `rem:wlog`

#### Assumption A2 (Feynman--Kac--Nelson transfer)

`A:fkn` &middot; page 13

```latex
Let $d\mu_0$ be the free Euclidean Gaussian measure with covariance
$(-\Delta_{\R^2}+m_0^2)^{-1}$, $J_t$ the sharp-time embeddings, and, for $h\in\CE$,
$\mathcal U_h:=\lambda\int h(z){:}\mathscr P(\Phi(z)){:}\,dz$. For all bounded time-zero
functions $f,h'$, $T>0$, and $g\in\CH$,
\[
 \ip{f}{e^{-TK(g)}h'}
 =\int\overline{(J_Tf)}\,(J_0h')\,e^{-\mathcal U_{\mathbf 1_{[0,T]}\otimes g}}\,d\mu_0 ,
\]
with the interaction over exactly the slab $[0,T]$ carrying the two embeddings. We also
use the finite-slab multi-time formula with bounded continuous interior insertions depending
on finitely many time-zero fields smeared with real Schwartz functions. These smearing
functions belong to the one-particle space $F$ in \cite[Thm.~V.15]{SimonBook} by its
Sobolev norm (see \cite[p.~132]{GRS75}). Lemma~\ref{lem:slabFKN} extends the one- and
two-time identities of \S\ref{sec:slab} to bounded nonnegative measurable insertions for
the normalized measures $dq_{h_{T,g}}$, $h_{T,g}:=\mathbf 1_{[-T,T]}\otimes g\in\CE$.

\emph{Sources.} Free-field FKN: \cite[Thm.~III.6]{SimonBook}; interacting form:
\cite[Cor.~V.14, Thm.~V.15]{SimonBook}; see also \cite[Thms.~II.14, II.16]{GRS75}.

\emph{Scope.} \cite[Thm.~III.12]{SimonBook} is a projection-product estimate, % negative-scope mention (whitelisted): III.12
\emph{not} an FKN theorem, and is nowhere used (audit finding S1).
The identification of sharp-time Wick functionals with $Q$-space multiplication operators is
the conventions lock, Remark~\ref{rem:conv}.

\emph{Used in.} \S\ref{sec:slab} (slab identities), \S\ref{sec:M2} (Step~1: the sharp-time
embedding $J_0$), \S\ref{sec:path} (path formula), Appendix~\ref{app:huniform} (through
Lemma~\ref{aux:d1-cov}(i)), Appendix~\ref{app:comparison}.

{\raggedright\emph{Dossier.} \texttt{simon-free-fkn-111}, \texttt{simon-fkn-184/185},
\texttt{grs-fkn-39/40}, \texttt{simon-wrong-iii12-119} (E27--E43 range).\par}
```

Uses: `lem:slabFKN`, `rem:conv`

#### Assumption A3 (finite-volume stability)

`A:stability` &middot; page 13 &middot; imports A8

```latex
For every $h\in\CE$: $\mathcal U_h\in L^p(d\mu_0)$ for every $p<\infty$, and
$e^{-\varrho\,\mathcal U_h}\in L^1(d\mu_0)$ for every finite $\varrho>0$. In particular
$0<Z(h):=\int e^{-\mathcal U_h}d\mu_0<\infty$, and the interacting measures
\[
 dq_h:=Z(h)^{-1}e^{-\mathcal U_h}\,d\mu_0 ,\qquad h\in\CE ,
\]
are well-defined probability measures.

\emph{Construction of $\mathcal U_h$} (added 7 November 2026; repair R8 of the V3 audit,
Appendix~\ref{app:provenance}).  Let $\HH_G$ be the real Hilbert space obtained by
completing the real-valued $\mathcal S(\R^2)$ in the inner product
$2\ip f{(-\Delta_{\R^2}+m_0^2)^{-1}g}$; $(\mathcal S'(\R^2),d\mu_0,\Phi)$ of
Assumption~\ref{A:fkn} is the Gaussian random process indexed by $\HH_G$ in the source's
normalisation (as for $\HH_C$ in Assumption~\ref{A:cutoff}), so that the kernel of (V.1) is
$G(z-z')$ of Lemma~\ref{aux:notation-kernel}(v), which is locally integrable.  The
Wick products, the pairing facts and the chaoses $\Gamma_n(\HH_G)\subseteq L^2(d\mu_0)$ are
those of Assumption~\ref{A:cutoff}, items (a)--(c), for $\HH=\HH_G$; for $n\ge1$ and $g\in
L^{1+\varepsilon}(\R^2)$, $0<\varepsilon\le1$, the Wick power ${:}\Phi^n(g){:}$ is the
unique element of $\Gamma_n(\HH_G)$ with
\begin{equation*}
 \bigl\langle{:}\Phi(f_1)\cdots\Phi(f_n){:},\,{:}\Phi^n(g){:}\bigr\rangle
 =n!\int\Bigl[\prod_{j=1}^n\int f_j(z_j)\,G(z_j-z)\,dz_j\Bigr]g(z)\,dz
 \qquad(f_j\in\mathcal S(\R^2)),
 \tag{W.2}\label{eq:wickpairingE}
\end{equation*}
\cite[(V.3), p.~136]{SimonBook} (for $g\notin\mathcal S$ the continuous extension, as in
Assumption~\ref{A:cutoff}(d)); it exists for this class, ``${:}\phi^n{:}$ exists for any
$n$ as a random process for $L^{1+\varepsilon}(R^2)$ for each $\varepsilon\,\epsilon\,(0,1]$''
\cite[Thm.~V.2(a), p.~137]{SimonBook}, with
\begin{equation*}
 \|{:}\Phi^n(g){:}\|_{L^2(d\mu_0)}^2=n!\iint g(z)\,g(z')\,G(z-z')^n\,dz\,dz'
 \tag{W.3}\label{eq:wickisometry}
\end{equation*}
\cite[p.~137]{SimonBook}, and, for every $p\ge2$, $\|{:}\Phi^n(g){:}\|_p\le
c\,(p-1)^{n/2}\|g\|_{1+\varepsilon}$ with $c$ depending on $\varepsilon$ and $n$ only
\cite[(V.6a), p.~137; Remark~1, p.~138]{SimonBook}.  For $n=0$ and $g\in L^1(\R^2)$,
\eqref{eq:wickpairingE} with the empty product gives the constant ${:}\Phi^0(g){:}:=\int g$,
as in Assumption~\ref{A:cutoff}(d); the bound above is used only for $n\ge1$.  Every
$h\in\CE$ is bounded with compact support, hence in $L^1\cap L^{1+\varepsilon}(\R^2)$, and
\[
 \mathcal U_h:=\lambda\sum_{n=0}^{2p'}a_n\,{:}\Phi^n(h){:}\in\bigoplus_{n=0}^{2p'}\Gamma_n(\HH_G),
 \qquad {:}\Phi^0(h){:}=\int h\,dz ,
\]
which is linear in $h$ and lies in every $L^p(d\mu_0)$ by (V.6a); this makes the first clause
of the assumption a consequence of the construction, and the clause on
$e^{-\varrho\,\mathcal U_h}$ is the import proper.  Appendix~\ref{app:huniform} shows that
$\mathcal U_h$ is the $L^2(d\mu_0)$-limit of its mollified versions
(Lemma~\ref{lem:uv} with Lemma~\ref{aux:notation-ident}(iii)).  The second quantization of a
contraction $c$ on $\HH_G$ acts on the Wick monomials by $\Gamma(c)\,{:}\Phi(f_1)\cdots
\Phi(f_n){:}={:}\Phi(cf_1)\cdots\Phi(cf_n){:}$ \cite[(I.32), p.~25]{SimonBook}; in
particular $\Gamma(e^{-t}\mathbf 1)$ is multiplication by $e^{-nt}$ on $\Gamma_n(\HH_G)$.

\emph{Source.} The first clause: \cite[Thm.~V.2(a), (V.6a), p.~137]{SimonBook}; the
second, with $P:=\varrho\lambda\mathscr P$ (semibounded, since $\varrho\lambda\ge0$ and
$a_{2p'}>0$) and $g:=h\ge0$: \cite[Thm.~V.7(a), (V.28a), p.~152]{SimonBook}
(``Let $P$ be a fixed semibounded polynomial. Then (a) If $g\ge0$, $g\,\epsilon\,L^1\cap
L^{1+\epsilon}(R^2)$, then $\exp(-\int g(x){:}P(\phi(x)){:}d^2x)\,\epsilon
\bigcap_{p<\infty}L^p(Q_N,d\mu_{0,N})$'', dossier image \texttt{simon-exp-174})
and its chapter context; the construction: \cite[pp.~135--137]{SimonBook}, read on the page
images on 7 November 2026 (until then the assumption cited Theorem V.7 for both clauses and
stated no construction; V3 audit, findings M-3 and m-9).

\emph{Scope.} Only finite slabs and compactly supported $h$ occur below; no infinite-volume
stability is imported. A self-contained quantitative lower bound on $Z(h)$ and an $L^p$
bound on $e^{-\mathcal U_h}$, uniform for $h$ supported in one fixed compact set, are proved
in Appendix~\ref{app:huniform} from the construction above and Assumption~\ref{A:hyper}.  That the source's
$\int g\,{:}P(\phi){:}$ in Theorem V.7 is the $\mathcal U_h$ constructed from its own (V.3)
is read off the chapter (both are built on the same Wick powers); that it is the $V(h)$ of
\cite[(1.8), p.~589]{GJS}, which prints ``Wick order with respect to the measure $d\Phi$''
and no construction, is a reading of the kind recorded in Assumption~\ref{A:gjs},
Scope~(d).

\emph{Used in.} \S\ref{sec:reduction} (Lemma~\ref{lem:classes}), \S\ref{sec:slab},
\S\ref{sec:path} (H\"older/Vitali chains), Appendix~\ref{app:huniform},
Appendix~\ref{app:comparison}.

{\raggedright\emph{Dossier.} \texttt{simon-exp-174}, \texttt{simon-transfer-178/179/180} (E33--E43 range);
construction of $\mathcal U_h$ (added 7 November 2026): \texttt{simon-wickdef-156/157/158},
\texttt{simon-wickthm-159}, \texttt{simon-secondq-047}.\par}
```

Uses: `A:cutoff`, `A:fkn`, `A:gjs`, `A:hyper`, `lem:classes`, `lem:uv`

#### Assumption A4 (free hypercontractivity)

`A:hyper` &middot; page 15 &middot; imports A8

```latex
The free time-zero Markov semigroup $\mathsf P_T$ satisfies
\[
 \|\mathsf P_TF\|_{q}\le\|F\|_{p}
 \qquad\text{whenever}\qquad \frac{q-1}{p-1}=e^{2m_0T},\quad 1<p\le q<\infty .
\]

More generally (the abstract form of the same source): for the second quantization
$\Gamma(c)$ of a contraction $c$ on the one-particle space of any Gaussian $L^2$-space,
$\|\Gamma(c)F\|_{q}\le\|F\|_{p}$ whenever $\|c\|^2\le(p-1)/(q-1)$; the display is the
case $c=e^{-T\mu}$, and the Mehler case $c=e^{-t}\mathbf 1$ on $L^2(d\mu_0)$ is the form
used in Appendix~\ref{app:huniform}.

\emph{Sources.} \cite[Thm.~I.17]{SimonBook} (the abstract form and the display); the
time-region form is \cite[Thm.~III.17]{SimonBook}.  The moment comparison on the chaoses
that Appendix~\ref{app:huniform} derives from the abstract form is also printed as
\cite[Thm.~I.22, (I.47), p.~38]{SimonBook}: ``if $\psi\,\epsilon\bigoplus_{n=0}^m
\Gamma_n(\mathcal H)$, then $\|\psi\|_p\le(p-1)^{m/2}\|\psi\|_2$ for all $p>2$'' (read on
the page image on 7 November 2026).

\emph{Scope.} \cite[Thms.~V.10, V.12]{SimonBook} are, respectively, a transfer-matrix % negative-scope mention (whitelisted): V.10, V.12
application and an essential-self-adjointness theorem; neither is the hypercontractivity input
and neither is cited for it (audit finding S2).  The abstract form is printed for
$p,q\in(1,\infty)$, $p\le q$ \cite[Thm.~I.17, p.~34]{SimonBook}; every use below has
$1<p\le q<\infty$. Lemma~\ref{lem:volume-moments} uses $(p,q)=(8/5,16)$.
Section~\ref{sec:path} uses $p=1+e^{-m_0T}$ and the comparisons on finite
Gaussian chaoses start from $p=2$.  How $\Gamma(c)$ acts on the chaoses, (I.32), is recorded in
Assumption~\ref{A:stability}.

\emph{Used in.} Lemma~\ref{lem:volume-moments} and the fixed-cutoff proof
of Theorem~\ref{thm:G}, \S\ref{sec:path} (the pairing bound), Appendix~\ref{app:huniform} (tail
estimate; the comparison $\|Y\|_q\le(q-1)^{p'}\|Y\|_2$), Appendix~\ref{app:comparison}
(including the finite-chaos comparisons in Theorem~\ref{thm:euclidean-smoothed-moment}).

{\raggedright\emph{Dossier.} \texttt{simon-hyper-056}, \texttt{simon-timeslice-125/126};
Theorem I.22 (added 7 November 2026): \texttt{simon-thm122-060}.\par}
```

Uses: `A:stability`, `lem:volume-moments`, `thm:G`, `thm:euclidean-smoothed-moment`

#### Assumption A5 (domain smoothing; common core)

`A:domain` &middot; page 15

```latex
\emph{(i)} For every $g\in\CH$ and $t>0$,
\[
 \Ran e^{-tK(g)}\subseteq D(H_0)\cap D(V')
\]
for every polynomial multiplication operator $V'$ of the time-zero field with coefficients in
$L^1\cap L^2$ of compact support (in particular for every $V(h)$ as in
\S\ref{subsec:model}).
\emph{(ii)} For every affine path $g_s=(1-s)g+sg'$, $g,g'\in\CH$, there is a common core
$\mathscr C$ for all $K(g_s)$, $s\in[0,1]$, on which
$K(g_s)\xi=K(g_{s_0})\xi+(s-s_0)V(g'-g)\xi$.

\emph{Sources.} (i) is the model-specific smoothing theorem \cite[Ch.~7, Thm.~7.4]{GJExp}.
(ii): ``Let $g\ge0$, $g\,\epsilon\,L^1\cap L^{1+\epsilon}$.  Let $H(g)$ be given by (V.15).
Then (a) $H(g)$ is essentially self-adjoint on $C^\infty(H_0)$'' \cite[Thm.~V.12, p.~158]{SimonBook}, % whitelisted: V.12 in its audited positive role (esa), not the S2 misuse
(V.15) being ``$H(g)=H_0+H_I(g)$'', ``$H_I(g)=\int g(x)\,{:}P(\phi_F(x)){:}\,dx$'', with $P$
``semibounded'' \cite[pp.~141, 146]{SimonBook}; also \cite[Thm.~5.3]{Rosen70}, \cite{GJ2}.

\emph{Scope.} \cite[Thm.~7.3]{GJExp} alone assumes a potential bounded below % negative-scope mention (whitelisted): Thm. 7.3
and is therefore \emph{not} sufficient here; the citation is to Theorem~7.4
(audit finding S3).  For (ii), Theorem V.12(a) at each $g_s$ % whitelisted: V.12 in its audited positive role (esa), not the S2 misuse
($0\le g_s\le1$ measurable of compact support, hence $g_s\in L^1\cap L^{1+\varepsilon}$, $P:=\lambda\mathscr P$
semibounded, $\phi_F$ as in the Scope of~\ref{A:cutoff}, so $H(g_s)=H_0+V(g_s)$) puts
$\mathscr C:=C^\infty(H_0)=\bigcap_nD(H_0^n)$ in $D(H_0)\cap D(V(g_s))$ as a core of the
self-adjoint $K(g_s)$; the identity on $\mathscr C$ is the linearity of $h\mapsto V(h)$.

\emph{Used in.} Proposition~\ref{prop:smoothing}, \S\ref{sec:slab} (dominators),
\S\ref{sec:path} (eigenvalue differentiation).

{\raggedright\emph{Dossier.} \texttt{gjexp-domain-165/166/167} (E17--E19); item (ii):
\texttt{simon-semibounded-163}, \texttt{simon-hg-168}, \texttt{simon-transfer-180}.\par}
```

Uses: `A:cutoff`, `prop:smoothing`

#### Assumption A6 (free propagation; patching; the dynamics $\alpha$)

`A:patch` &middot; page 16

```latex
\emph{(i)} The free dynamics $\mathrm{Ad}\,e^{itH_0}$ has propagation speed one
(Klein--Gordon finite propagation): $e^{itH_0}\A(O)e^{-itH_0}\subseteq\A(O_{|t|})$ for every
bounded open interval $O$ and $t\in\R$ (stated as this inclusion since 11 November 2026); and
the Trotter product formula for $e^{itK(g)}$ converges strongly.
\emph{(ii)} There is a one-parameter automorphism group $\alpha$ of $\A$, independent of $g$,
with
\begin{equation*}
 \alpha_t(\A(O))\subseteq\A(O_{|t|}),\qquad
 \alpha_t(A)=\beta^g_t(A)\ \ \text{if } g\equiv1 \text{ on } O_{|t|}\ (A\in\A(O)).
 \tag{P}\label{eq:P}
\end{equation*}
\emph{(iii)} The net is local: $\A(O)\subseteq\A(O')'$ for disjoint bounded open intervals
$O$, $O'$ (listed on 7 November 2026; used before without being listed).

\emph{Sources.} \cite[\S III]{GJ1} (item (i): (3.4), p.~1948); \cite[\S\S3.5--3.6]{GJ2};
\cite[\S4.1 and Ch.~4]{GJExp};
(iii): \cite[p.~397, proof of Thm.~3.5.1]{GJ2}, read on the page image on 7 November 2026.

\emph{Scope.} Proposition~\ref{prop:propagation} and its construction below
derive \eqref{eq:P} from (i), (iii) and the local Wick multiplications.
The historical source identifies the resulting group with the Glimm--Jaffe
dynamics under the field and interaction identifications recorded here.  Item (iii) is printed for the algebra the source
defines, for an open set in space, ``as the weak closure of the bounded functions of the
$t=0$ fields'' $\int\varphi(x,0)f(x)\,dx$ and $\int\pi(x,0)f(x)\,dx$ ``as $f$ runs over the
$C^\infty$ functions with support in'' that set: for two ``disjoint open sets'', ``elements
of'' the two algebras ``commute''.  The unitary $\mathfrak D$ of Lemma~\ref{lem:ff-sources}
carries the closures of the source's Fock-space fields $\varphi(f)$, $\pi(f)$,
(1.2.10)--(1.2.11), to $\varphi_0(f)$, $\pi_0(f)$, and its free Hamiltonian to $H_0$; so it
carries the algebra so defined for an interval $O$ onto the $\A(O)$ of
\S\ref{subsec:model}, which is generated by the bounded Borel functions of $\varphi_0(f)$ and
$\pi_0(f)$, $f\in C_c^\infty(O)$ real.  That the source's time-zero fields $\varphi(x,0)$,
$\pi(x,0)$ of p.~397 are its (1.2.10)--(1.2.11), and that its test functions are real, is a
reading of the source.  Items (i) and (ii) are imported through the same unitary; for item
(ii) this includes the reading recorded in the Scope of Assumption~\ref{A:cutoff}, that the
source's interaction is carried to $V(g)$.  The identity \eqref{eq:P} is printed with ``let
$g\equiv1$ on $B_t$'' \cite[Thm.~4.1.2, p.~42]{GJExp}.  \cite[p.~398]{GJ2} prints the
condition for the same cutoff independence as ``$g(y)=\lambda$ for $|x-y|>|t|$'', and in the
next clause ``$|x+\alpha-y|>|t|$'', with $>$ where (3.5.1) of p.~397 (``distance less than
$|\sigma|$'') calls for $<$ [sic]; those clauses are not used.  Item (i) is printed as ``we
infer that $e^{iH_0t}\mathfrak A(O)e^{-iH_0t}\subset\mathfrak A(O_t)$, (3.4) where $O_t$ is
the region $O$ expanded by $t$'', for $O$ ``an open region of space'' and $\mathfrak A(O)$
``the von Neumann algebra of operators generated by the spectral projections of all the
fields $\varphi(f)$ and $\pi(f)$, supp $f\subset O$'' \cite[\S III, p.~1948]{GJ1} (read on the
page image on 11 November 2026); for $t<0$ the region is read as $O$ expanded by $|t|$.  That
the fields and the Fock space of \cite{GJ1} are those of \cite[(1.2.1)--(1.2.11)]{GJ2}, and
that its test functions are real, is a reading of the source, of the same kind as for item
(iii).  (Until 11 November 2026 this paragraph called the identification of the fields a
reading and mentioned the Weyl relations, which this manuscript does not state; they are not
used, see Appendix~\ref{app:freefield}.)

\emph{Used in.} Proposition~\ref{prop:propagation}, \S\ref{sec:filter} (locality identity),
\S\ref{sec:lppl}, \S\ref{sec:ground}; item (iii): \S\ref{subsec:model} (\emph{Locality}, hence
Proposition~\ref{prop:propagation} and the two-regime bound of \S\ref{sec:lppl}) and
\S\ref{sec:dichotomy} (Step~1 of the proof of the dichotomy theorem).

{\raggedright\emph{Dossier.} \texttt{gj1-locality-06}, \texttt{gjexp-054/055/056},
\texttt{gj2-cutoff-independence-38}, \texttt{gj2-local-algebra-40} (E03, E06,
E14--E16); item (iii) (added 7 November 2026): \texttt{gj2-locality-37}; item (i), the
printed inclusion (added 11 November 2026): \texttt{gj1-propagation-04}.\par}
```

Uses: `A:cutoff`, `lem:ff-sources`, `prop:propagation`

#### Assumption A7 (covariance data)

`A:covar` &middot; page 16

```latex
Let $U_a$, $a\in\R$, be the translation unitaries and $\Theta=(-1)^N$ the parity unitary of
Proposition~\ref{prop:ff-symmetries}, $\tau_a=\mathrm{Ad}\,U_a$ and
$\theta=\mathrm{Ad}\,\Theta$; in the notation of second quantization $\Theta=\Gamma(-1)$, and
$(\Theta\psi)(q)=\psi(-q)$ in $Q$-space.  Then, for every
$g\in\CH$,
\[
 U_aK(g)U_a^*=K(\tau_ag),\qquad \Theta H_0\Theta=H_0,\qquad
 \Theta V(g)\Theta=V(g)\ \ \text{for even }\mathscr P .
\]

\emph{Sources.} \cite[p.~398]{GJ2} (cutoff covariance): ``$U(-\alpha)H(g)U(+\alpha)=H(g')$,
where $g'(x)=g(x-\alpha)$'', for the source's translation unitaries $U(\alpha)$, of which
$U_a$ is $U(-a)$ under the dictionary (Lemma~\ref{lem:ff-sources}(a)); the transformation of
Wick powers under $\Gamma(-1)$ is the parity of the polynomial.

\emph{Scope.} Only the displayed operator identities are imported; the state-level
consequences are derived in Lemma~\ref{lem:covparity}.  Since 11 November 2026 the three
identities are also proved in this manuscript, for every $\mathscr P$ of \S\ref{subsec:model}
(Proposition~\ref{prop:ff-symmetries}(T), (P) and Remark~\ref{rem:ff-A7}); the assumption is
kept under its number and with its source.  The source prints the first identity for its
$(\varphi^4)_2$ Hamiltonian.  How $U_a$ and $\Theta$ act on the fields and on the local
algebras, which \S\ref{sec:ground} and \S\ref{sec:dichotomy} use, is
Proposition~\ref{prop:ff-symmetries}; until 11 November 2026 it was used without proof
(Appendix~\ref{app:provenance}).  The description $(\Theta\psi)(q)=\psi(-q)$ presupposes a
realisation of $Q$-space on which $q\mapsto-q$ preserves the measure
(Proposition~\ref{prop:ff-symmetries}(P)); no proof depends on it.  The same page of the
source says ``from the definition (1.2.11)'' where $\varphi(x)$ is its (1.2.10) [sic].

\emph{Used in.} Lemma~\ref{lem:covparity}; thence \S\ref{sec:ground},
\S\ref{sec:dichotomy}.

{\raggedright\emph{Dossier.} \texttt{gj2-cutoff-independence-38} (E06).\par}
```

Uses: `lem:covparity`, `lem:ff-sources`, `prop:ff-symmetries`, `rem:ff-A7`

#### Assumption A8 (the GJS package)

`A:gjs` &middot; page 17 &middot; imports A8

```latex
The Euclidean input is \cite{GJS}, used exactly as printed, as follows.

\emph{(i) Measures.} For $h\in\CE$, $dq_h=Z(h)^{-1}e^{-\mathcal U_h}d\mu_0$ as in
Assumption~\ref{A:stability}; the Hamiltonian cutoff class of \cite[(1.6), p.~588]{GJS} is
$\CH$.

\emph{(ii) Observable class.} The class (1.1.5) of \cite{GJS} consists of sharp-time monomials
$Q(x^0)=\int d\vec x\,w(\vec x)\prod_i{:}\Phi(x_i)^{m_i}{:}$ with $L^2$ kernels; equal times
are allowed, and products of individually Wick-ordered powers are admissible without
reordering.  Equation (1.1.6) of \cite{GJS}, $Q=\int dx^0\,Q(x^0)$, defines the
time-integrated monomials with kernels in $L^2$ of space-time; ``localized'' is defined for
both forms by support in a product of unit lattice squares ``centered at the lattice side
[sic] $j_i\in\mathbb Z^2$'' (p.~593), i.e.\ squares centred at integer points.  The spatial
cells used in \S\S\ref{sec:M2}--\ref{sec:norms} are the columns $[k-\frac12,k+\frac12)$,
$k\in\Z$, of these squares (Definition~\ref{aux:notation-squares} fixes the convention on
the lattice lines); the count bounds used below (at most three columns for a support of
length $2$, Theorem~\ref{thm:M2}, Step~2; $N_I\le\lfloor L\rfloor+2$,
Lemma~\ref{lem:cells}) are proved on them.  (Until 7 November 2026 these sections counted
in the cells $[j,j+1)$, a lattice shifted by one half unit, on which the displayed norm bounds
of Proposition~\ref{prop:gjsnorms} can fail for the norm of p.~594; Appendix~\ref{app:provenance},
corrections history.) GJS bound the degree of each \emph{individual} Wick factor: $n_i<\bar n$ for a fixed
finite $\bar n$. Including a factor of degree $\deg\mathscr P$ requires
$\bar n>\deg\mathscr P$. The printed text
adds ``Since there is no restriction on $r$, $Q$ still may have an arbitrarily large
degree'' (p.~593). Footnote~9 permits $\bar n=\infty$ at the price
$N(\Delta)!\to(N(\Delta)!)^3$ in (1.1.7), (1.1.8), (2.4.5). Every observable used below
has individual factor degrees $\le\max(2p',1)$, so the fixed finite choice
$\bar n=2p'+1$ applies and the printed first-power weights are used as displayed; the
\emph{total} degrees of the observables of \S\ref{sec:G} are unbounded, exactly as the
printed sentence licenses.

\emph{(iii) Printed norms.}
\begin{equation}
\begin{gathered}
 \textup{(1.1.7)}\ \ \|Q\|_{\rm GJS}=K_1\Bigl[\prod_\Delta K_2^{2N(\Delta)}N(\Delta)!\Bigr]\|w\|_2,\\
 \textup{(1.1.8)}\ \ \|Q(x_0)\|_{\rm GJS}=K_1\Bigl[\prod_\Delta K_2^{2N(\Delta)}N(\Delta)!\Bigr]\|w(x_0,\cdot)\|_2,
\end{gathered}
 \label{eq:printednorm}
\end{equation}
where $N(\Delta)$ is the total degree localized in the unit square $\Delta$, and
\textup{(1.1.9)}: a nonlocalized polynomial is normed by summing its localized pieces.
Replacing $K_2$ by $\max\{1,K_2\}$ only enlarges right-hand sides; \emph{we fix $K_2\ge1$}.

\emph{(iv) CE2.}
\begin{srcfact}[CE2 $=$ {\cite[Thm.~1.1.7]{GJS}}, p.~594]\label{sf:CE2}
For localized monomials $Q_1,Q_2$ with disjoint localization squares separated by a strip of
width $d$ bounded by two parallel lines (any orientation),
\[
  \Bigl|\int Q_1Q_2\,dq_h-\int Q_1dq_h\int Q_2dq_h\Bigr|\le C_7e^{-m_1d}\|Q_1\|_{\rm GJS}\|Q_2\|_{\rm GJS} ,
\]
with $m_1>0$ and $C_7$ \emph{independent of $h$, $Q_1$, $Q_2$} (so stated in the source).
\end{srcfact}

\emph{(iv-T) The transverse case, listed separately (A8(iv)-T; added 7 November 2026).}
GJS Theorem 1.1.7 is printed for localized monomials separated by a strip of any
orientation (p.~594). Its printed proof rotates the strip into the time direction
(p.~597) and so reaches sharp-time monomials only across strips parallel to the time-zero
line. Lemma~\ref{lem:ce2strip} uses only that case; Appendix~\ref{app:comparison} also uses
the transverse case, listed separately as A8(iv)-T.  Namely, \emph{A8(iv)-T} is Source
Fact~\ref{sf:CE2} applied to a sharp-time monomial $Q_1$ of type (1.1.5) and a localized
monomial $Q_2$ across a strip that is not parallel to the time-zero line (transverse in the
sense of Definition~\ref{aux:notation-stripdef}), at every $h\in\CE$: a case of the printed
statement that its printed proof does not reach (Scope, point (b)).  In every use that a
proof of this manuscript makes (Theorem~\ref{thm:D4}), $Q_2$ is of type (1.1.6) and the strip
is bounded by two lines of constant $x^1$.  It is
listed for transparency, not as a different import standard: it is the printed statement
at its printed scope, exactly as items (i)--(iv).  It is not a narrower form of the retired
item (vi): that was a moment bound on the slab class and stated no clustering, and neither
statement is known to imply the other.  Used in Theorem~\ref{thm:D4} (through
Lemma~\ref{lem:D2}), hence in the optional value $M_B$ of Theorem~\ref{thm:M2}.
The constant $M_{\rm loc}$ of Theorem~\ref{thm:bootstrap-moment} and the
proof of Theorem~\ref{thm:MAIN} use only temporal clustering.

\emph{(v) CE1 (provenance; not used since 7 November 2026).}
\begin{srcfact}[CE1 $=$ {\cite[Thm.~1.1.8]{GJS}}, p.~595]\label{sf:CE1}
The printed estimate is
\[
 \bigl|\int Q(x^0)\,dq_h\bigr|\le C_8\|Q(x^0)\|_{\rm GJS},
\]
stated uniformly as the source cutoff tends to one.  This item records the literal
one-sentence statement of Theorem 1.1.8.  The cutoff-uniform form that \S\S\ref{sec:M2}
and~\ref{sec:G} consumed until 7 November 2026 was item~(vi), read off the printed Theorem
1.1.11 (p.~596) in the specialization the source itself prints as its proof of Theorem 1.1.8
(p.~600). The alternative Euclidean bounds of Theorems~\ref{thm:D3} and~\ref{thm:D4}
use item (iv) with items (i)--(iii), Assumptions~\ref{A:fkn}--\ref{A:hyper}
and Appendix~\ref{app:huniform}. The primary proof uses the temporal case of item (iv). Remark~\ref{rem:parallel-source}
can also start from the source's approximation estimate without using \eqref{eq:UGJS}.
\end{srcfact}

\emph{(vi) The cutoff-uniform moment estimate $U_{\rm GJS}$ (GJS Theorem 1.1.11 at
$B=I$, $n=0$; imported as printed from 31 October 2026; \textbf{retired on 7 November
2026}: the estimate \eqref{eq:UGJS} remains retired. The quotation of
(1.1.16) below also supports Remark~\ref{rem:parallel-source}.}
For
\[
 \CE^{\rm slab}:=
 \{h_{T,g}=\mathbf1_{[-T,T]}\otimes g:T>0,\ g\in\CH\}\subset\CE,
\]
one and the same constant $C_8$ satisfies
\begin{equation*}
 \left|\int Q(x^0)\,dq_{h_{T,g}}\right|
 \le C_8\|Q(x^0)\|_{\rm GJS}
 \quad(T>0,\ g\in\CH) .
 \tag{$U_{\rm GJS}$}\label{eq:UGJS}
\end{equation*}
The quantifiers include every affine cutoff
$g_s=(1-s)g+sg'$ used later, because $g_s\in\CH$.  Equation
\eqref{eq:UGJS} was the CE1 uniformity needed in \S\S\ref{sec:M2} and \ref{sec:G} until
7 November 2026, when Theorems~\ref{thm:D3} and~\ref{thm:D4} supplied those
estimates. From 31 October 2026 it was read off the following printed theorem.
\begin{srcfactstar}[{\cite[pp.~596, 600 and 629]{GJS}}]
\emph{(a) p.~596.} ``We let $A$ and $B$ denote monomials of type (1.1.5) of degree $|A|$
and $|B|$ and with kernels $w_A$ and $w_B$ respectively. We assume that $A$ is localized at
times $x_{i0}\le0$, and that $B$ is localized at times $x_{i0}\ge0$. Let $B_T$ denote the
translate of $B$ at time $T>0$, so that $B_T$ is localized at times $\ge T$.''
``In the next two results, we take all times $x_{1,0}=t=\dots=x_{r,0}$ equal in $Q(x_0)$.
To indicate this restriction, we write $Q(t)$ in place of $Q(x_0)$.'' [\dots]
``\textsc{Theorem} 1.1.11. Let $n$ and $\varepsilon>0$ be given and let
$\gamma=(n+1)m_0(1-\varepsilon)$. For any $A$, we may choose $n$\textsuperscript{th} degree
polynomials $Q_n(t_j)$ of the form (1.1.5) with $r=1$, so that
\[
 \textup{(1.1.14)}\qquad \sum\nolimits_{t_j>0}e^{\gamma t_j}\|Q_n(t_j)\|\le O(1)\|A\|
\]
and so that
\[
 \textup{(1.1.15)}\qquad Q=\sum\nolimits_{0<t_j<T}Q_n(t_j)
\]
satisfies
\[
 \textup{(1.1.16)}\qquad \Bigl|\int(A-Q)B_T\,dq_h\Bigr|\le O(1)\|A\|\,\|B\|\,e^{-\gamma T} ,
\]
uniformly in $h$. We shall choose $t_j=j$, $j\in\mathbb Z$.''
\emph{(b) p.~600.} ``Proof of Theorem 1.1.8, assuming Theorem 1.1.10 [sic]. Choose $T=0$
and $B=I$ in Theorem 1.1.11. Then $Q=0$, so Theorem 1.1.8 is a special case of Theorem
1.1.10 [sic].''
\emph{(c) p.~629.} ``Theorem 1.1.11 follows from this inequality, while Theorem 1.1.8 is the
special case $B=I$, $n=0$.''
\end{srcfactstar}

\emph{Reading (vi) off the source fact.}  Take $n=0$ and $B=I$ in Theorem 1.1.11, as the
source does on p.~600 ($B=I$, $T=0$) and names on p.~629 ($B=I$, $n=0$).  For $0<T<1$ the sum (1.1.15) over the integers
$0<t_j<T$ is empty, so $Q=0$ and $I_T=I$, and (1.1.16) reads
$|\int A\,dq_h|\le O(1)\|A\|\,\|I\|\,e^{-\gamma T}\le O(1)\|A\|\,\|I\|$, uniformly in $h$,
for every monomial $A$ of type (1.1.5) localized at times $\le0$; the source's own choice
$T=0$ (p.~600) gives the same bound, and $0<T<1$ is used here because the source introduces
$B_T$ for $T>0$.  By (1.1.7)--(1.1.8), $\|I\|=K_1$ (no Wick factors: the product is empty and the kernel is
the constant $1$), so
\eqref{eq:UGJS} holds with
\[
 C_8:=O(1)\,K_1 ,
\]
$O(1)$ the constant of Theorem 1.1.11 at $n=0$ and a fixed $\varepsilon\in(0,1)$; it holds for
every $h\in\CE$, in particular on $\CE^{\rm slab}$, and $C_8$ depends on the printed
thresholds only.  Three remarks make the reading exact.  \emph{(1)} A sharp-time monomial at
an arbitrary time $x^0$ is carried to a time in $(-1,0]$ by an integer time translation,
which maps the lattice squares of p.~593 onto themselves, preserves the norms
(1.1.7)--(1.1.8), the class $\CE$ and the measure $d\mu_0$, and carries $dq_h$ to $dq_{h'}$
with $h'$ the translated cutoff; the bound at $h'$ is the bound at $h$.  \emph{(2)} A general
$Q(x^0)$ with kernel of bounded support is a finite sum of localized monomials, and
$\|Q(x^0)\|_{\rm GJS}$ is the sum of their norms by (1.1.9); the bound is applied to each
piece, whose times are all equal, as the source requires for Theorems 1.1.10--1.1.11
(p.~596).  \emph{(3)} The smallness
hypotheses under which Theorem 1.1.11 holds are not printed in its statement; the source
prints them with Theorem 4.1, from which Theorems 1.1.8 and 1.1.11 are proved on pp.~628--629
(``Let $m_0$, $K_2$ and $K_1$ be sufficiently large, and let $\lambda$ be sufficiently
small''), and on p.~600 (``convergence of our expansions requires both sufficiently small
$\lambda$ and sufficiently large $m_0$''); \S\ref{subsec:weak} fixes the working constants
accordingly.  The admissibility of the degree-zero $B=I$ rests on the source's own use of it
(pp.~597, 600, 629) and on p.~593's ``there is no restriction on $r$''.

\emph{(vii) Printed corroboration of (vi).}
\begin{srcfact}[{\cite[p.~629, \S4]{GJS}}]\label{sf:printed}
``It is important to work with a translation invariant Hamiltonian, in order that time
translation preserve subspaces of bounded momentum. The estimates of Theorems 1.1.8, 1.1.11,
3.1 and 4.1 are uniform in the space cutoff $h$, and the path space integrals converge as
$h\to1$. Thus these theorems hold in the infinite volume limit, and we proceed to work in the
limit $h=1$.''
\end{srcfact}

\emph{(vii$'$) Printed use of the quantifier by the source (corroboration).}  The following
passages show the source stating the cutoff-uniform quantifier of \eqref{eq:UGJS} and
consuming it for arbitrary cutoff functions of its class, not only in the limit $h\to1$.  The
source's $V(g)$ is the interaction $\mathcal U_g$ of item~(i); its
$\langle F\rangle_h$ is $\int F\,dq_h$.
\begin{srcfactstar}[{\cite[pp.~594--597 and 629]{GJS}}]
\emph{(a) Proof of Theorem 1.1.1, pp.~594--595.}  ``For test functions
$f_i\in C_0^\infty(\mathcal O)$ and for cutoff functions $h_1$ and $h_2$, we assert that
\[
 \Bigl|\int\prod_i\Phi(f_i)\,dq_{h_1}-\int\prod_i\Phi(f_i)\,dq_{h_2}\Bigr|
 \le 0(1)e^{-m_1d/2}
 \tag{1.1.11}
\]
[sic: p.~594 prints the prefactor of (1.1.11) with an upright digit zero, ``0(1)'', where
the $O(1)$ of (1.1.10) on the same page is meant; transcribed as printed since 7 November
2026] where $d=\operatorname{dist}(\mathcal O,\operatorname{suppt}\,h_1-h_2)$, and then
Theorem 1.1.1 follows.  To prove (1.1.11) let $g=h_2-h_1$, and define
$g_i=g\chi_{\Delta_i}$, where $\chi_{\Delta_i}$ is the characteristic function of
$\Delta_i$.  Also we use the notation $\langle F\rangle_h=\int F\,dq_h$, and set
$Q=\prod_i\Phi(f_i)$.  Then
\begin{align*}
 \langle Q\rangle_{h_2}-\langle Q\rangle_{h_1}
 &=\int_0^1d\alpha\,\frac{d}{d\alpha}\langle Q\rangle_{h_1+\alpha g}\\
 &=-\int_0^1d\alpha\bigl[\langle QV(g)\rangle_{h_1+\alpha g}
   -\langle Q\rangle_{h_1+\alpha g}\langle V(g)\rangle_{h_1+\alpha g}\bigr]
 \tag{1.1.12}\\
 &=-\int_0^1d\alpha\sum_{i\in\mathbb Z^2}\bigl[\langle QV(g_i)\rangle_{h_1+\alpha g}
   -\langle Q\rangle_{h_1+\alpha g}\langle V(g_i)\rangle_{h_1+\alpha g}\bigr] .
\end{align*}
We apply Theorem 1.1.7 to each term in the sum to obtain
\[
 |\langle Q\rangle_{h_2}-\langle Q\rangle_{h_1}|
 \le\sum_{i\in\mathbb Z^2\cap\operatorname{supp}g}
 O(1)e^{-m_1\operatorname{dist}(\mathcal O,\Delta_i)}
 \le O(1)e^{-m_1d/2} .
\]
As a special case, the cutoff Schwinger functions $S_h$ converge as $h\to1$.''

\emph{(b) Proof of Theorem 1.1.7, pp.~596--597.}  ``Proof of Theorem 1.1.7, assuming
Theorems 1.1.8 and 1.1.11.  Take $n=0$ in Theorem 1.1.11 Then $Q$ is a polynomial of
degree zero, i.\ e., a constant.  From the choice $B=I$, it follows that
\[
 Q=\int A\,dq_h+O(1)\|A\|e^{-m_0(1-\varepsilon)T} .
\]
After rotating and translating the strip separating $Q_1$ and $Q_2$ in Theorem 1.1.7,
and after choosing $A=Q_1$, $B_T=Q_2$ in Theorem 1.1.11, the proof follows from Theorem
1.1.8, (1.1.16) and the above determination of $Q$.''  The estimate (1.1.16), p.~596,
reads ``$|\int(A-Q)B_T\,dq_h|\le O(1)\|A\|\,\|B\|e^{-\gamma T}$, uniformly in $h$.''

\emph{(c) p.~629.}  ``Theorem 1.1.11 follows from this inequality, while Theorem 1.1.8
is the special case $B=I$, $n=0$.''  The uniformity sentence of the same page is Source
Fact~\ref{sf:printed}.
\end{srcfactstar}

\emph{(viii) Scaling.} The unitary space-time dilation of \cite[p.~590]{GJS} sends
$(m_0,\lambda)$ to $(s^{-1}m_0,s^{-2}\lambda)$; the exact reduction of the dimensionless
smallness hypothesis to the printed one is Proposition~\ref{prop:scaling}.

\emph{Scope.} Every item of this assumption is a printed statement of \cite{GJS}, used at
the scope at which it is printed; this is the standard under which
Assumptions~\ref{A:cutoff}--\ref{A:covar} are imported.  The printed proof of Theorem 1.1.7
takes its $h$-independent constant from Theorem 1.1.8 at the same $h$ (p.~597), whose
estimate is printed ``uniformly as $h\to1$'' (p.~595) and ``uniform in the space cutoff $h$''
(p.~629, Source Fact~\ref{sf:printed}).  For the primary proof Theorem~\ref{thm:G} needs only
two equal-time groups on distinct time slices. Remark~\ref{rem:parallel-source}
recovers its required prefactor from fixed-cutoff FKN in the historical
argument. The transverse case enters the separate estimates of
Appendix~\ref{app:comparison}.
Four points of scope are recorded.
\emph{(a) Item (vi), retired.}  From 16 August to 30 October 2026 the slab-uniform estimate
\eqref{eq:UGJS} was carried as a named hypothesis of Theorem~\ref{thm:MAIN}, documented
on 5 September 2026 as the quantifier the source states on p.~629 and consumes on
pp.~594--597 (items (vii), (vii$'$)) but ``assembled from four pages of the source rather
than read off one theorem''.  The source fact of item (vi) shows that it is read off one printed theorem,
Theorem 1.1.11, whose estimate (1.1.16) is printed ``uniformly in $h$'', in the
specialization the source itself prints as its proof of Theorem 1.1.8; the reading of
5 September 2026 used the same pages as evidence for Theorem 1.1.8 and is the same
mathematics with different bookkeeping.  Accordingly, from 31 October 2026, item (vi) was
imported as printed and Theorem~\ref{thm:MAIN} no longer carried it as a separate
hypothesis. On 7 November 2026 the Euclidean comparisons in
Appendix~\ref{app:comparison} replaced \eqref{eq:UGJS}. They derive their
bounds from item (iv) with Lemma~\ref{lem:Z}, Lemma~\ref{lem:uv} and
Theorem~\ref{thm:stability}. Today the primary proof uses the temporal case
of Theorem 1.1.7. Remark~\ref{rem:parallel-source} gives its alternative
source input at fixed spatial cutoff.  The manuscript still does not re-derive the cluster
expansion; Appendix~\ref{app:huniform} audits the source mechanism and proves the analytic
prerequisites that Appendix~\ref{app:comparison} consumes.  Items (v)--(vii$'$) are kept
as provenance.
\emph{(b) Item (iv).}  GJS Theorem 1.1.7 is printed for localized monomials separated by a
strip of any orientation (p.~594).  Its printed proof rotates the strip into the time
direction (p.~597) and so reaches sharp-time monomials only across strips parallel to the
time-zero line.  Lemma~\ref{lem:ce2strip} uses only that case; Appendix~\ref{app:comparison}
also uses the transverse case, listed separately as A8(iv)-T.  Theorem~\ref{thm:D4} uses this orientation for its
explicit spatial-box constant $M_B$. Theorem~\ref{thm:bootstrap-moment}
proves the Hamiltonian moment with $M_{\rm loc}$ from temporal clustering,
and Theorem~\ref{thm:MAIN} can use this latter constant throughout.
\emph{(c)} In the source proof of Theorem 1.1.7 the one-point estimate is
applied at the same cutoff (p.~597). For the two-time application in
Theorem~\ref{thm:G}, fixed-$g$ smoothing bounds this term directly on its
slabs. Remark~\ref{rem:parallel-source} gives the argument using the
$n=0$ remainder estimate (1.1.16) of the source as an alternative starting
point. The underlying weak-coupling clustering or approximation estimate
remains classical input.
\emph{(d) Readings made explicit.}  Theorem 1.1.7's ``independent of $h$'' is read over
the class of p.~589 (compact support, $0\le h\le1$), the only class of space-time cutoffs
$h$ of the measures $dq_h$ that the source defines; the quantifier ``uniformly in $h$'' of
(1.1.16), in the retired item (vi), was read the same way, and p.~629 states the
uniformity of Theorems 1.1.8 and 1.1.11 ``in the space cutoff $h$''
(Source Fact~\ref{sf:printed}).  The constants $O(1)$ of (1.1.10) and (1.1.16) are read as
depending on the standing thresholds (and, for (1.1.16), on $n$ and $\varepsilon$) only,
not on $Q_1$, $Q_2$, $A$, $B$, $T$ or $h$, as the source's $O(1)$ is read throughout this
manuscript (Source Facts~\ref{sf:CE2}--\ref{sf:CE1}). For the fixed-cutoff gap
argument, each polynomial may have its own finite prefactor depending on $g$,
uniform in slab length and time separation. Only the decay exponent must be common.  The stability input (2.4.34) of the source's proof
(Appendix~\ref{app:huniform}, M6) enters Theorem 1.1.7; under the import standard it
belongs to the proof this manuscript does not re-verify.  The monomials (1.1.5)--(1.1.6),
which GJS print as formal integrals with ``${:}\ {:}$'' denoting ``Wick order with respect
to the measure $d\Phi$'' (p.~589), are read as the objects constructed in
Appendix~\ref{app:comparison} (Definition~\ref{aux:d1-obs}), and the source's $V(h)$ of
(1.8), p.~589, as the $\mathcal U_h$ of Assumption~\ref{A:stability}
(Remark~\ref{aux:notation-gjslattice}(iv)); items 1 and 10 of \texttt{part\_i/C5\_reading\_record.md}
ask a human reader to confirm the printed text these readings rest on (the definition (1.8) on
p.~589; the forms (1.1.5)--(1.1.6) on pp.~593 and 595).  The formerly
illegible norm prefactor was settled by page-image inspection: $K_1$ enters to the first
power and the local weight is $K_2^{2N(\Delta)}$ (gate R2, \texttt{m4/r2-check.tex}).  All
constants in this manuscript use the exact reading \eqref{eq:printednorm}.

\emph{Used in.} \S\ref{sec:reduction} (scaling), \S\ref{sec:slab}, \S\ref{sec:M2}
(items (ii)--(iii): Steps~1--4), \S\ref{sec:norms} (norms), \S\ref{sec:G} (CE2, parallel case), Appendix~\ref{app:huniform},
Appendix~\ref{app:comparison} (CE2 in both orientations; items (i)--(iii)); items (v),
(vi), (vii) and (vii$'$) also document the alternative source argument
in Remark~\ref{rem:parallel-source}. The retired estimate \eqref{eq:UGJS}
is not needed there.

{\raggedright\emph{Dossier.} \texttt{gjs-source-05/06}, \texttt{gjs-p589-06}, \texttt{gjs-scaling-07},
\texttt{gjs-theorems-10/11/12}, \texttt{gjs-core-11/12}, \texttt{gjs-uniform-46},
\texttt{gjs-uniformity-46}, \texttt{gjs-proof-14} (E20--E26, E54);
\texttt{gjs-thm1111-13} (p.~596), \texttt{gjs-proof118-17} (p.~600), \texttt{gjs-thm41-45}
(p.~628), added 31 October 2026.\par}
```

Provenance: `src: GJS p. 596 (PDF page 13) and p. 600 (PDF page 17), transcribed from page images rendered`; `src: audit_2026/evidence/gjs-theorems-11.png (p.594), gjs-theorems-12.png (p.595),`; `src: gjs-proof-14.png (p.597), gjs-uniform-46.png (p.629); transcribed from the page images.`; `src: m4/r1-check.tex sf:printed (page image of p.629), transcribed.`; `src: m4/r2-check.tex, Source Fact 1.1 (page image of p.594), transcribed.`; `src: m6/main.tex sf:CE1 (v2), transcribed.`; `src: m6/main.tex sf:CE2 (v2), transcribed.`
Uses: `A:covar`, `A:cutoff`, `A:fkn`, `A:hyper`, `A:stability`, `lem:D2`, `lem:Z`, `lem:ce2strip`, `lem:cells`, `lem:uv`, `prop:gjsnorms`, `prop:scaling`, `rem:parallel-source`, `sf:CE1`, `sf:CE2`, `sf:printed`, `thm:D3`, `thm:D4`, `thm:G`, `thm:M2`, `thm:MAIN`, `thm:bootstrap-moment`, `thm:stability`

#### Source Fact 2.2 (CE2 $=$ {\cite[Thm.~1.1.7]{GJS}}, p.~594)

`sf:CE2` &middot; page 18 &middot; imports A8

```latex
For localized monomials $Q_1,Q_2$ with disjoint localization squares separated by a strip of
width $d$ bounded by two parallel lines (any orientation),
\[
  \Bigl|\int Q_1Q_2\,dq_h-\int Q_1dq_h\int Q_2dq_h\Bigr|\le C_7e^{-m_1d}\|Q_1\|_{\rm GJS}\|Q_2\|_{\rm GJS} ,
\]
with $m_1>0$ and $C_7$ \emph{independent of $h$, $Q_1$, $Q_2$} (so stated in the source).
```

Provenance: `src: m6/main.tex sf:CE2 (v2), transcribed.`
Uses: `A:gjs`

#### Source Fact 2.3 (CE1 $=$ {\cite[Thm.~1.1.8]{GJS}}, p.~595)

`sf:CE1` &middot; page 18 &middot; imports A8

```latex
The printed estimate is
\[
 \bigl|\int Q(x^0)\,dq_h\bigr|\le C_8\|Q(x^0)\|_{\rm GJS},
\]
stated uniformly as the source cutoff tends to one.  This item records the literal
one-sentence statement of Theorem 1.1.8.  The cutoff-uniform form that \S\S\ref{sec:M2}
and~\ref{sec:G} consumed until 7 November 2026 was item~(vi), read off the printed Theorem
1.1.11 (p.~596) in the specialization the source itself prints as its proof of Theorem 1.1.8
(p.~600). The alternative Euclidean bounds of Theorems~\ref{thm:D3} and~\ref{thm:D4}
use item (iv) with items (i)--(iii), Assumptions~\ref{A:fkn}--\ref{A:hyper}
and Appendix~\ref{app:huniform}. The primary proof uses the temporal case of item (iv). Remark~\ref{rem:parallel-source}
can also start from the source's approximation estimate without using \eqref{eq:UGJS}.
```

Provenance: `src: m6/main.tex sf:CE1 (v2), transcribed.`
Uses: `A:fkn`, `A:gjs`, `A:hyper`, `rem:parallel-source`, `thm:D3`, `thm:D4`

#### Source Fact 2.4 ({\cite[p.~629, \S4]{GJS}})

`sf:printed` &middot; page 20 &middot; imports A8

```latex
``It is important to work with a translation invariant Hamiltonian, in order that time
translation preserve subspaces of bounded momentum. The estimates of Theorems 1.1.8, 1.1.11,
3.1 and 4.1 are uniform in the space cutoff $h$, and the path space integrals converge as
$h\to1$. Thus these theorems hold in the infinite volume limit, and we proceed to work in the
limit $h=1$.''
```

Provenance: `src: m4/r1-check.tex sf:printed (page image of p.629), transcribed.`
Uses: `A:gjs`

#### Remark 2.5 (conventions lock)

`rem:conv` &middot; page 22

```latex
The sharp-time restriction of the Euclidean covariance equals $C$:
$\int\frac{dk_0}{2\pi}(k_0^2+\mu(k)^2)^{-1}=(2\mu(k))^{-1}$ exactly. Hence sharp-time
$d\mu_0$-Wick ordering coincides, constant by constant, with the $C$-Wick ordering used in
$V(h)$, and sharp-time functionals of $\Phi(0,\cdot)$ are multiplication operators on $\HH$.
No Wick-mass conversion arises anywhere below.
```

Provenance: `src: m6/main.tex rem:conv (v2), transcribed.`

#### Proposition 2.6 (domain smoothing at the ground state)

`prop:smoothing` &middot; page 22 &middot; proof in the manuscript

```latex
$\Om_g\in D(V(h))$ for every $g\in\CH$ and every real $h\in L^1\cap L^2$ of compact support.
```

Uses: `A:domain`

#### Proposition 2.7 (cutoff propagation, uniformly in $g$)

`prop:propagation` &middot; page 22 &middot; proof in the manuscript

```latex
$\beta^g_t(\A(O))\subseteq\A(O_{|t|})$ for every $g\in\CH$ and $t\in\R$, with propagation
speed $\le1$ independent of $g$.
```

Uses: `A:patch`

#### Lemma 2.8 (covariance and parity of the cutoff states)

`lem:covparity` &middot; page 23 &middot; proof in the manuscript

```latex
For every $g\in\CH$ and $a\in\R$:
\begin{equation*}
 \omega_{\tau_ag}=\omega_g\circ\tau_{-a} .
 \tag{T}\label{eq:T}
\end{equation*}
For even $\mathscr P$: $\omega_g\circ\theta=\omega_g$.
```

Uses: `A:covar`, `A:cutoff`, `lem:ff-transport`, `prop:ff-symmetries`
### Dimensionless weak-coupling reduction

#### Lemma 3.1 (class compatibility)

`lem:classes` &middot; page 24 &middot; proof in the manuscript

```latex
\emph{(i)} $\G\subset\CH$.
\emph{(ii)} For every $g\in\CH$ and every compact interval $I\subset\R$, the slab
cutoff $\mathbf 1_I\otimes g$ belongs to $\CE$; in particular
$h_{T,g}=\mathbf 1_{[-T,T]}\otimes g\in\CE$ and $\mathbf 1_{[0,T]}\otimes g\in\CE$.
\emph{(iii)} For $g,g'\in\CH$ and $s\in[0,1]$, the affine path $g_s:=(1-s)g+sg'$ stays in
$\CH$, and $\mathbf 1_I\otimes g_s=(1-s)\,\mathbf 1_I\otimes g+s\,\mathbf 1_I\otimes g'$
for every compact interval $I$, so that
$s\mapsto\mathcal U_{\mathbf 1_I\otimes g_s}
=(1-s)\mathcal U_{\mathbf 1_I\otimes g}+s\,\mathcal U_{\mathbf 1_I\otimes g'}$ is
affine. If moreover $g,g'\in\G$ and $\{g=1\}^\circ\cap\{g'=1\}^\circ\ne\varnothing$, then
$g_s\in\G$ with $\{g_s=1\}^\circ\supseteq\{g=1\}^\circ\cap\{g'=1\}^\circ$; in particular
$d(g_s,O)\ge\min\{d(g,O),d(g',O)\}$ for every bounded interval $O$.
```

Uses: `A:stability`

#### Proposition 3.2 (dimensionless weak-coupling reduction)

`prop:scaling` &middot; page 24 &middot; imports A8 &middot; proof in the manuscript

```latex
The standing inequality $0\le\lambda/m_0^2<\varepsilon_{\mathscr P}$ implies the source
smallness hypothesis of Assumption~\ref{A:gjs}. More precisely, the GJS unitary dilation
with $s=m_0/M_*$ sends
\[
  (m_0,\lambda)\longmapsto
  (s^{-1}m_0,s^{-2}\lambda)
  =\left(M_*,\frac{M_*^2}{m_0^2}\lambda\right),
\]
and the transformed coupling is strictly smaller than $\lambda_*$.
```

Provenance: `src: m6/main.tex prop:scaling (v2) = lamport_euclidean_to_gap.tex <1>1, transcribed.`
Uses: `A:gjs`, `rem:wlog`

#### Remark 3.3 (coordinate convention and transport of the conclusions)

`rem:wlog` &middot; page 25 &middot; imports A8

```latex
The dilation behind Proposition~\ref{prop:scaling} identifies the model at
$(m_0,\lambda)$ with the model at $(M_*,\lambda')$, $\lambda'=(M_*/m_0)^2\lambda
<\lambda_*$, as follows.  Let $s=m_0/M_*$ and let $U_s$ be the unitary of
Proposition~\ref{prop:ff-symmetries}(D), with $m=m_0$ and $m'=M_*$, from the $Q$-space of
mass $m_0$ onto the $Q$-space of mass $M_*$.  A superscript $(m_0)$ names an object of the
model at $(m_0,\lambda)$, a superscript $(M_*)$ an object of the model at $(M_*,\lambda')$.
By that proposition $U_s\Om_0^{(m_0)}=\Om_0^{(M_*)}$,
\begin{gather*}
 U_s\varphi_0^{(m_0)}(f)U_s^*=\varphi_0^{(M_*)}(s^{-1}f(\cdot/s)),\qquad
 U_s\pi_0^{(m_0)}(h)U_s^*=\pi_0^{(M_*)}(h(\cdot/s)),\\
 U_s\,\A^{(m_0)}(O)\,U_s^*=\A^{(M_*)}(sO),
\end{gather*}
$U_sH_0^{(m_0)}U_s^*=s\,H_0^{(M_*)}$ and
$U_sV_{m_0,\lambda}(g)U_s^*=s\,V_{M_*,\lambda'}(g(\cdot/s))$; hence
(Remark~\ref{rem:ff-A7})
\[
 U_s\,K_{m_0,\lambda}(g)\,U_s^*=s\,K_{M_*,\lambda'}(g(\cdot/s)),
 \qquad g\in\CH .
\]
Consequently $g\mapsto g(\cdot/s)$ is an order isomorphism of $\G$ onto $\G$ (and a
bijection of $\CH$); $E^{(m_0)}(g)=s\,E^{(M_*)}(g(\cdot/s))$ and
$U_sH^{(m_0)}(g)U_s^*=s\,H^{(M_*)}(g(\cdot/s))$; and $U_s$ maps the ground vector of
$K_{m_0,\lambda}(g)$ to a ground vector of $K_{M_*,\lambda'}(g(\cdot/s))$, so that
\[
 \omega^{(m_0)}_g=\omega^{(M_*)}_{g(\cdot/s)}\circ\mathrm{Ad}\,U_s ,\qquad
 \mathrm{Ad}\,U_s\circ\beta^{g,(m_0)}_t=\beta^{g(\cdot/s),(M_*)}_{st}\circ\mathrm{Ad}\,U_s .
\]
The dynamics $\alpha^{(m_0)}$ of the original model is that of Assumption~\ref{A:patch}(ii)
at $(m_0,\lambda)$.  Let $A\in\A^{(m_0)}(O)$ and $t\in\R$, and choose $g\in\G$ with $g\equiv1$
on $O_{|t|}$.  Then $U_sAU_s^*\in\A^{(M_*)}(sO)$ and $g(\cdot/s)\equiv1$ on
$s\,O_{|t|}=(sO)_{s|t|}$, so \eqref{eq:P}, used for both models, and the last display give
$\mathrm{Ad}\,U_s(\alpha^{(m_0)}_t(A))=\mathrm{Ad}\,U_s(\beta^{g,(m_0)}_t(A))=
\beta^{g(\cdot/s),(M_*)}_{st}(U_sAU_s^*)=\alpha^{(M_*)}_{st}(U_sAU_s^*)$.  The local algebras
being norm dense in $\A^{(m_0)}$ and all maps isometric,
\[
 \mathrm{Ad}\,U_s\circ\alpha^{(m_0)}_t=\alpha^{(M_*)}_{st}\circ\mathrm{Ad}\,U_s
 \qquad\text{on }\A^{(m_0)},\ t\in\R .
\]
Theorem~\ref{thm:MAIN} is proved below in the working (scaled) coordinates, that is, for the
model at $(M_*,\lambda')$; write $\omega^{(M_*)}_\infty$, $m_{1,*}$, $M$ and $\Psi_{m_{1,*}}$
for its limit state, its gap lower bound, its moment constant and its rate function.  With
$\omega^{(m_0)}_\infty:=\omega^{(M_*)}_\infty\circ\mathrm{Ad}\,U_s$ on $\A^{(m_0)}$, every
conclusion of the theorem holds for the original model, in the following form.
\emph{(1)}~If $g\in\G$ and $g\equiv1$ on $O_d$, then $g(\cdot/s)\equiv1$ on $(sO)_{sd}$ and
\begin{align*}
 \bigl\|(\omega^{(m_0)}_g-\omega^{(m_0)}_\infty)|_{\A^{(m_0)}(O)}\bigr\|
 &=\bigl\|(\omega^{(M_*)}_{g(\cdot/s)}-\omega^{(M_*)}_\infty)|_{\A^{(M_*)}(sO)}\bigr\|\\
 &\le D_{m_{1,*}}(M)e^{-m_{1,*}s d}.
\end{align*}
The net converges since $g\mapsto g(\cdot/s)$ is an order isomorphism of
$\G$. In the additional bounds from the complex-time and fixed-filter estimates
use the working-coordinate constants and replace $d$ by $sd$.
\emph{(2)}~$\mathrm{Ad}\,U_s$ is a spatial isomorphism of $\A^{(m_0)}(O)$ onto
$\A^{(M_*)}(sO)$, hence normal, so $\omega^{(m_0)}_\infty|_{\A^{(m_0)}(O)}$ is normal.
\emph{(3)}~By the intertwining relation for $\alpha$,
$\omega^{(m_0)}_\infty\circ\alpha^{(m_0)}_t=\omega^{(m_0)}_\infty$ and, for $A,B\in
\A^{(m_0)}$ with $A'=U_sAU_s^*$, $B'=U_sBU_s^*$,
$\omega^{(m_0)}_\infty(A\alpha^{(m_0)}_t(B))=\omega^{(M_*)}_\infty(A'\alpha^{(M_*)}_{st}(B'))$,
which is continuous and bounded in $t$.  If $f\in L^1(\R)$ and $\check f$ vanishes on
$[0,\infty)$, then $f_s(t):=s^{-1}f(t/s)$ is in $L^1(\R)$ and $\check f_s(E)=\check f(sE)$
vanishes on $[0,\infty)$, because $s>0$; hence
$\int f(t)\,\omega^{(m_0)}_\infty(A\alpha^{(m_0)}_t(B))\,dt
=\int f_s(t)\,\omega^{(M_*)}_\infty(A'\alpha^{(M_*)}_t(B'))\,dt=0$.  So $\omega^{(m_0)}_\infty$
is a ground state of $(\A^{(m_0)},\alpha^{(m_0)})$ in the sense of
Proposition~\ref{prop:spectral}. The GNS unitary sending
$\pi_{m_0}(A)\Om_{m_0}$ to $\pi_{M_*}(U_sAU_s^*)\Om_{M_*}$
intertwines the time implementations with $t\mapsto st$. It preserves
purity and the simple vacuum and multiplies the generator by $s$.
Thus its positive spectrum begins at or above $s\,m_{1,*}$.
\emph{(4)}~$U_sU^{(m_0)}_aU_s^*=U^{(M_*)}_{sa}$ and $U_s\Theta^{(m_0)}U_s^*=\Theta^{(M_*)}$
(Proposition~\ref{prop:ff-symmetries}(D)), so $\tau^{(m_0)}_a$ corresponds to
$\tau^{(M_*)}_{sa}$ and $\theta^{(m_0)}$ to $\theta^{(M_*)}$, and the two invariances
transport.
\emph{(5)}~$\spec H^{(m_0)}(g)=s\,\spec H^{(M_*)}(g(\cdot/s))\subseteq\{0\}\cup[s\,m_{1,*},
\infty)$ and $\dim\ker H^{(m_0)}(g)=1$. A lower bound for the original gap is $s\,m_{1,*}$,
the number called $m_1$ at the end of the proof of Proposition~\ref{prop:scaling}.
For real $h$ with $\|h\|_\infty\le1$ supported in an interval of length $2/s$,
$\|V_{m_0,\lambda}(h)\Om^{(m_0)}_g\|=s\,\|V_{M_*,\lambda'}(h(\cdot/s))\Om^{(M_*)}_{g(\cdot/s)}\|
\le s\,M$.  Consequently, for real $h$ with $\|h\|_\infty\le1$ supported in an interval of
length $2$: split $h$ by a partition of unity into at most $\lceil s\rceil+1$ pieces of
support length $\le2/s$ (one piece if $s\le1$); $\Om^{(m_0)}_g$ lies in the domain of $V$ of
each piece (Proposition~\ref{prop:smoothing}) and $V$ is finitely additive, so
$\|V_{m_0,\lambda}(h)\Om^{(m_0)}_g\|\le(\lceil s\rceil+1)\,s\,M$.

Thus in physical coordinates the exponential is $e^{-s m_{1,*} d}$,
the gap lower bound is $s m_{1,*}$, and the optional fixed-filter estimate is
$\Psi_{m_{1,*}}(sd)$.

All displayed constants of
\S\S\ref{sec:slab}--\ref{sec:lppl} and of
Appendices~\ref{app:constants}, \ref{app:huniform} and~\ref{app:comparison} are the constants
of the working coordinates, in which the unit-lattice geometry of Assumption~\ref{A:gjs} is literal.
```

Uses: `A:gjs`, `A:patch`, `prop:ff-symmetries`, `prop:scaling`, `prop:smoothing`, `prop:spectral`, `rem:ff-A7`, `thm:MAIN`
### Slab transfer

#### Lemma 4.1 (slab FKN; bounded nonnegative arguments)

`lem:slabFKN` &middot; page 26 &middot; proof in the manuscript

```latex
For $T>0$, $t\in[0,2T]$, $s\in[-T,T]$, and bounded nonnegative measurable functions
$F_1,F_2$ of the time-zero field:
\begin{align}
  \int F_1\bigl(\Phi(-\tfrac t2,\cdot)\bigr)F_2\bigl(\Phi(\tfrac t2,\cdot)\bigr)dq_{h_{T,g}}
  &=\frac{\ip{F_1\psi_{T-t/2}}{e^{-tH(g)}F_2\psi_{T-t/2}}}{\|\psi_T\|^2},\label{eq:fkn2}\\
  \int F_1\bigl(\Phi(s,\cdot)\bigr)\,dq_{h_{T,g}}
  &=\frac{\ip{\psi_{T-s}}{F_1\,\psi_{T+s}}}{\|\psi_T\|^2};\label{eq:fkn1}
\end{align}
all energy shifts cancel in the ratios.
```

Provenance: `src: m6/main.tex lem:FKN-main (v2), statement split; = lamport_euclidean_to_gap.tex <1>2<2>1.`
Uses: `A:cutoff`, `A:fkn`, `A:stability`

#### Lemma 4.2 (signed bounded extension)

`lem:slabsigned` &middot; page 27 &middot; proof in the manuscript

```latex
Equations \eqref{eq:fkn2}--\eqref{eq:fkn1} hold for bounded signed measurable $F_1,F_2$.
```

Provenance: `src: m6/main.tex lem:FKN-main proof (v2) = lamport_euclidean_to_gap.tex <1>2<2>2.`
Uses: `lem:slabFKN`

#### Lemma 4.3 (unbounded extension)

`lem:slabunbdd` &middot; page 27 &middot; proof in the manuscript

```latex
\emph{(i)} For nonnegative measurable $F_1$ and $F_2$, the identities
\eqref{eq:fkn2}--\eqref{eq:fkn1} hold in $[0,\infty]$. The right side in \eqref{eq:fkn2}
is defined as the supremum of the bounded expressions for $F_1\wedge m,F_2\wedge n$ over
$m,n\in\mathbb N$, and in \eqref{eq:fkn1} as the supremum for $F_1\wedge m$ over $m$.
These definitions agree with the Hilbert-space pairings when the displayed vectors lie in $\HH$.
\emph{(ii)} For real measurable $F$, define the clipped truncation
$F^{[\ell]}:=(-\ell)\vee(F\wedge\ell)$, $\ell>0$. Whenever $F\psi_a\in\HH$,
\[
 \|(F-F^{[\ell]})\psi_a\|^2
 =\int |F-F^{[\ell]}|^2|\psi_a|^2\,d\phi_0\longrightarrow0
 \qquad(\ell\uparrow\infty),
\]
by dominated convergence with dominator $|F|^2|\psi_a|^2$; and on path space
\[
 |F_1(\Phi(s_1,\cdot))F_2(\Phi(s_2,\cdot))|
 \le\tfrac12\bigl(F_1(\Phi(s_1,\cdot))^2+F_2(\Phi(s_2,\cdot))^2\bigr)
\]
is a dominated-convergence majorant whenever the two square moments are finite. Consequently
the signed identities used below are limits of the bounded signed identities of
Lemma~\ref{lem:slabsigned}, with no formal manipulation of products of unbounded operators.
```

Provenance: `src: m6/main.tex lem:FKN-main proof (v2) = lamport_euclidean_to_gap.tex <1>2<2>3; audit repairs L3, L4.`
Uses: `A:domain`, `A:fkn`, `A:stability`, `lem:slabFKN`, `lem:slabsigned`

#### Lemma 4.4 (slab vacuum; simplicity only)

`lem:slabvac` &middot; page 28 &middot; proof in the manuscript

```latex
$\hat\psi_s\to\Om_g$ in norm, $\|\psi_s\|\downarrow c_g$, and
$\|\psi_{s'}\|/\|\psi_s\|\in[1,1/c_g]$ for $0\le s'\le s$; the ratio tends to $1$ whenever
$s,s'\to\infty$. \emph{No isolation of the ground-state eigenvalue is used.}
```

Provenance: `src: m6/main.tex lem:vac-main (v2), transcribed; = lamport_euclidean_to_gap.tex <1>3.`
Uses: `A:cutoff`

#### Lemma 4.5 (Polynomial dependence on the length of the spatial cutoff)

`lem:volume-moments` &middot; page 28 &middot; proof in the manuscript

```latex
Write $q=\deg\mathscr P/2=p'$. For $b\in\CH$ supported in an interval of length $L$ put
$X=V(h)$, with $|h|\le1$ real and supported in any interval of length two.
There are constants $C,C_k$ depending only on the working parameters, the
fixed mollifier and, for $C_k$, the integer $k\ge1$, such that
\[
  \log\|\Om_b\|_4\le C(1+L)^2,\qquad
  \|X^k\Om_b\|_2\le C_k(1+L)^{2kq}.
\]
All function norms are for the free time-zero measure. At $\tau=(\log5)/m_0$
one also has $\|e^{-\tau H(b)}\|_{2\to4}\le e^{\tau E(b)}\|w_b\|_5$,
where $w_b$ is the Boltzmann weight on $[0,\tau]\times\operatorname{supp}b$.
```

Uses: `thm:stability`
### The uniform local interaction moment

#### Theorem 5.1 (uniform local interaction moment (M$_2$))

`thm:M2` &middot; page 29 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $0\le\lambda/m_0^2<\varepsilon_{\mathscr P}$. For every $g\in\CH$ and every real
measurable $h$ with $\|h\|_\infty\le1$ and $\supp h$ contained in an interval of length
$2$,
\begin{equation*}
 \|V(h)\Om_g\|\le M,
 \tag{M$_2$}\label{eq:M2}
\end{equation*}
where $M=M_{\rm loc}$ from Theorem~\ref{thm:bootstrap-moment} is sufficient.
If the transverse comparison of Theorem~\ref{thm:D4} is used, one may instead
take the explicit box constant $M=M_B$ with
\begin{gather*}
 M_B^2=e^{15\lambda|a_0|}\,S_2(B_{3\times5})\,9^{p'}\,V_*
 +9\,C_7\,c_U\,\overline\Sigma_{3\times5}\,\mathfrak K(p')\,\lambda^2\Bigl(\sum_{n=0}^{2p'}|a_n|\Bigr)^2,\\
 \mathfrak K(p'):=K_1K_2^{8p'}(4p')! ,
\end{gather*}
the constants $S_2(B_{3\times5})$ (finite, not evaluated), $V_*$, $c_U$ and
$\overline\Sigma_{3\times5}$ being those of Theorem~\ref{thm:D4}
(Appendix~\ref{app:comparison}); $M_B$ depends on $(\lambda,\mathscr P,m_0)$ through $C_7$,
$m_1$, $K_1$, $K_2$, $S_2(B_{3\times5})$ and $V_*$, in working coordinates
(Remark~\ref{rem:wlog}), and on nothing else.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>4; constant m4/r2-check.tex Prop. 2.1, Cor. 2.2;`
Uses: `A:fkn`, `A:gjs`, `lem:ce2strip`, `lem:classes`, `lem:slabunbdd`, `lem:slabvac`, `rem:conv`, `rem:wlog`, `thm:D4`, `thm:bootstrap-moment`

#### Corollary 5.2 ($\varphi^4$ instance)

`cor:M2phi4` &middot; page 30 &middot; imports A8

```latex
Using Theorem~\ref{thm:D4}, the choice $M=M_B$ for
$\mathscr P(\xi)=\xi^4$ ($p'=2$, $a_4=1$, $a_0=\dots=a_3=0$, $\sum_n|a_n|=1$;
degrees exactly $4+4=8$) gives
\[
 M^2=81\,S_2(B_{3\times5})\,V_*+8\,709\,120\;C_7K_1^2K_2^{24}\,\overline\Sigma_{3\times5}\,\lambda^3,
 \qquad
 V_*\le24\,\lambda^2\int_{-1}^1\!\!\int_{-1}^1C(x-y)^4\,dx\,dy ,
\]
with $C$ the kernel of $(2\mu)^{-1}$ (Lemma~\ref{aux:notation-kernel}): here
$e^{15\lambda|a_0|}=1$, $9^{p'}=81$, $c_U=24\lambda K_1K_2^8$
(Lemma~\ref{aux:notation-cU}), $9\,\mathfrak K(2)\lambda^2=9\cdot8!\,K_1K_2^{16}\lambda^2=
362\,880\,K_1K_2^{16}\lambda^2$, and $24\cdot362\,880=8\,709\,120$
(Remark~\ref{aux:constants-phi4}).  The value is not a number, since $S_2$ is not evaluated.  Through Theorem~\ref{thm:D4} it
rests on A8(iv)-T.
```

Provenance: `src: m4/r2-check.tex Cor. 2.2, transcribed; restated with M_B 7 November 2026`
Uses: `thm:D4`
### GJS norms of sharp-time polynomial observables

#### Lemma 6.1 (cell count)

`lem:cells` &middot; page 31 &middot; proof in the manuscript

```latex
$N_I\le\lfloor L\rfloor+2\le L+2$. The bound $L+1$ is % negative-scope mention (whitelisted): L+1
false for nonintegral $L$: the interval $I=(0.4,0.6)$ has length $0.2$ and meets both
$[-\frac12,\frac12)$ and $[\frac12,\frac32)$ in positive measure.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>5 <2>1; audit repair L1; columns since 7 November 2026.`

#### Proposition 6.2 (GJS norms of polynomial observables)

`prop:gjsnorms` &middot; page 31 &middot; imports A8 &middot; proof in the manuscript

```latex
\begin{align}
 \|Q\|_{\rm GJS}
 &\le K_1K_2^{2r}r!\,N_I^{r/2}\prod_{i=1}^r\|f_i\|_2,\label{eq:normQ}\\
 \|Q^2\|_{\rm GJS}
 &\le K_1K_2^{4r}(2r)!\,N_I^{r}\prod_{i=1}^r\|f_i\|_2^2
   =:\mathfrak n(Q)^2 .\label{eq:normQ2}
\end{align}
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>5 <2>2, (5.1)-(5.2).`
Uses: `A:gjs`

#### Remark 6.3 (row independence)

`rem:row` &middot; page 32

```latex
The norm of a sharp-time monomial is independent of the common sharp time $s$: at every $s$
all factors occupy one temporal row, and changing $s$ changes only that common row label,
not the spatial cell assignments, local degrees, kernel norms, or the product of weights.
This is the precise statement; arbitrary time translation does not literally preserve the
fixed lattice of unit squares.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>5 <2>3.`
### The uniform gap

#### Lemma 7.1 (moment transfer)

`lem:transfer` &middot; page 32 &middot; imports A8 &middot; proof in the manuscript

```latex
If the interval $I$ of \S\ref{sec:norms} has length $L>0$, let $A$ and $B'$ be the
constants of Theorem~\ref{thm:D3} for the cutoff $g$, the interval $I$ and the time $s=0$;
if $L=0$, put $A:=B':=0$ (then every $f_i$ vanishes and $Q=0$).  Then
$\displaystyle\sup_{T>0}\|Q\hat\psi_T\|^2\le A\,\|Q^2\|_{L^2(d\phi_0)}+B'\,\mathfrak n(Q)^2$;
moreover $\Om_g\in D(Q)$ and $\|Q\Om_g\|^2\le A\,\|Q^2\|_{L^2(d\phi_0)}+B'\,\mathfrak n(Q)^2$.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>6 <2>1 (6.1); statement and proof replaced 7 November 2026`
Uses: `lem:slabunbdd`, `lem:slabvac`, `thm:D3`

#### Lemma 7.2 (one-point limit)

`lem:onepoint` &middot; page 32 &middot; imports A8 &middot; proof in the manuscript

```latex
For every fixed $s\in\R$,
\[
 \int Q(s)\,dq_{h_{T,g}}\longrightarrow\ip{\Om_g}{Q\Om_g}
 \qquad(T\to\infty).
\]
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>6 <2>2 (6.2)-(6.4); audit repair L2.`
Uses: `lem:slabunbdd`, `lem:slabvac`, `lem:transfer`, `thm:D3`

#### Lemma 7.3 (two-point lower semicontinuity)

`lem:twopoint` &middot; page 33 &middot; imports A8 &middot; proof in the manuscript

```latex
For every $t\ge0$, with the Euclidean integrals over slabs of half-width $T\ge t/2$
(so that \eqref{eq:fkn2} applies),
\[
 \ip{Q\Om_g}{e^{-tH(g)}Q\Om_g}
 \le\liminf_{T\to\infty}\int Q(-t/2)\,Q(t/2)\,dq_{h_{T,g}} .
\]
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>6 <2>3 (6.5)-(6.6).`
Uses: `lem:onepoint`, `lem:slabunbdd`, `lem:slabvac`, `lem:transfer`, `thm:D3`

#### Lemma 7.4 (CE2 across a horizontal strip)

`lem:ce2strip` &middot; page 33 &middot; imports A8 &middot; proof in the manuscript

```latex
For $t>2$ and every $h\in\CE$,
\[
 \Bigl|\int Q(-t/2)Q(t/2)\,dq_h
 -\int Q(-t/2)\,dq_h\int Q(t/2)\,dq_h\Bigr|
 \le C_7e^{2m_1}e^{-m_1t}\,\|Q\|_{\rm GJS}^2 .
\]
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>6 <2>4 (6.7).`
Uses: `rem:row`, `sf:CE2`

#### Proposition 7.5 (semigroup decay of centered observables)

`prop:semidecay` &middot; page 34 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $\psi_Q:=Q\Om_g-\ip{\Om_g}{Q\Om_g}\Om_g$. Then
\[
 \ip{\psi_Q}{e^{-tH(g)}\psi_Q}\le\widehat C_Q\,e^{-m_1t}\qquad(t\ge0),
 \qquad
 \widehat C_Q:=\max\bigl\{C_7e^{2m_1}\|Q\|_{\rm GJS}^2,\;e^{3m_1}\|\psi_Q\|^2\bigr\} .
\]
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>6 <2>5 (6.8).`
Uses: `lem:ce2strip`, `lem:onepoint`, `lem:twopoint`

#### Lemma 7.6 (exponential moments)

`lem:expmom` &middot; page 34 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $d\mu_g:=|\Om_g|^2\,d\phi_0$ and $X_f:=\varphi_0(f)$ for real
$f\in C_c^\infty(\R)$, $f\ne0$, supported in an interval $I$ of length $L$, and put
$K':=K_2^{2}N_I^{1/2}\|f\|_2>0$, $\sigma_f^2:=\ip f{Cf}$, $K_f:=\max\{K',\sqrt2\,\sigma_f\}$
and $A_f:=A+B'K_1$, with $A$ and $B'$ as in Lemma~\ref{lem:transfer} for this $I$ (which
has $L>0$, since $f\ne0$). Then
\[
 \E_{\mu_g}\bigl[X_f^{2n}\bigr]\le A_f\,K_f^{2n}\,(2n)! \qquad(n\ge1),
\]
and consequently
\[
 \E_{\mu_g}e^{s|X_f|}
 \le2\max\{1,A_f\}\sum_{n=0}^\infty(sK_f)^{2n}<\infty
 \qquad(0\le s<1/K_f) .
\]
$A_f$ and $K_f$ do not depend on $n$; $A_f$ depends on $g$ (through $N_g$, $N_B$) and on
$I$, $K_f$ on $f$, on $I$ (through $N_I$), on $K_2$ and on $m_0$, and not on $g$.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>7 <2>1 (7.1)-(7.2); audit repair L5; statement and proof`
Uses: `lem:transfer`, `thm:D3`, `thm:G`

#### Theorem 7.7 (density of polynomial vectors)

`thm:dense` &middot; page 35 &middot; imports A8 &middot; proof in the manuscript

```latex
Cylinder polynomials are dense in $L^2(d\mu_g)$. Equivalently, since $\Om_g>0$ a.e.\ makes
multiplication by $\Om_g$ a unitary from $L^2(d\mu_g)$ onto $\HH$, the linear span of
$\Om_g$ and the vectors $Q\Om_g$ ($Q$ a cylinder monomial) is dense in $\HH$.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>7 <2>2-<2>5.`
Uses: `lem:expmom`

#### Theorem 7.8 (uniform gap (G))

`thm:G` &middot; page 35 &middot; imports A8 &middot; proof in the manuscript

```latex
Let $0\le\lambda/m_0^2<\varepsilon_{\mathscr P}$. For every $g\in\CH$,
\begin{equation*}
 \spec H(g)\subseteq\{0\}\cup[m_1,\infty),
 \tag{G}\label{eq:G}
\end{equation*}
and $0$ is a simple eigenvalue.
```

Provenance: `src: lamport_euclidean_to_gap.tex <1>8; audit repair L6.`
Uses: `A:cutoff`, `lem:ce2strip`, `lem:slabFKN`, `lem:slabunbdd`, `lem:slabvac`, `lem:volume-moments`, `thm:dense`

#### Remark 7.9 (The fixed-cutoff one-point estimate in the parallel source proof)

`rem:parallel-source` &middot; page 37 &middot; imports A8

```latex
Here is a direct check of the only one-point estimate used in the proof of
\cite[Thm.~1.1.7, p.~597]{GJS} for the correlations needed for the gap.
It also describes an alternative derivation from \cite[(1.1.16), p.~596]{GJS}.
Fix $g\in\CH$ and $H=K(g)-E(g)$. With $\psi_a=e^{-aH}1$,
$c_g=\langle \Om_g,1\rangle>0$, set $D_g=\sup_{a\geq0}\|\psi_a\|_4$.
This constant is finite before a gap is known. Indeed for $a\geq\tau=(\log5)/m_0$
apply the fixed-$\tau$ bound $e^{-\tau H}:L^2\to L^4$ to $\psi_{a-\tau}$,
whose $L^2$ norm is at most one. For $0<a\leq\tau$, the endpoint FKN formula
identifies $e^{-aK(g)}1$ with the conditional expectation of the Boltzmann
weight on $[0,a]\times\operatorname{supp}g$ given its terminal time slice.
Its $L^4$ norm is bounded by the $L^4$ norm of the weight, uniformly in $a$
by Theorem~\ref{thm:stability} on a fixed compact set. The energy shift costs
at most $e^{\tau|E(g)|}$. At $a=0$, $\psi_0=1$.
Writing $\langle\cdot\rangle_S$ for expectation in $dq_{h_{S,g}}$, the one-time
FKN formula, H\"older with exponents $4,2,4$, and
$\|\psi_S\|_2^2\geq c_g^2$ give for a one-time polynomial $B$ and $|s|\leq S$
\[
 |\langle B(s)\rangle_S|\leq c_g^{-2}D_g^2\|B\|_{L^2(d\phi_0)}.
\]
Clipping gives this formula for the polynomial; both the Gaussian polynomial
moments and the path weight at each finite $S$ have all finite moments.

For clarity, the following is the precise source estimate used by the
alternative. In (1.1.16) take $n=0$, choose $0<\varepsilon<1$ in the
source's convergence regime and write $\eta=m_0(1-\varepsilon)$. Use $A$ at
time $-1$ and $B$ at time $+1$, both localized sharp-time pieces. Let $j$
be a positive integer and $B_j$ the translate of $B$ to time $1+j$. The
integer shifts preserve the source's lattice; all squares for $A$ lie before
time zero and all those for $B$ after it. The degree-zero approximant is a
scalar $a$. The source uses its same choice for $B$ and for $I$ in the
proof on p.~597; it need only be common at the specified $A,j,h$.
Equation (1.1.16), first for $B$ and then for $I$, gives
\begin{align*}
 |\langle A B_j\rangle_S-a\langle B_j\rangle_S|
 &\leq C\|A\|_{\rm GJS}\|B\|_{\rm GJS}e^{-\eta j},\\
 |\langle A\rangle_S-a|
 &\leq C\|A\|_{\rm GJS}\|I\|_{\rm GJS}e^{-\eta j}.
\end{align*}
Subtract and use the one-point estimate above. The resulting connected
correlation is bounded by
\[
 C\|A\|_{\rm GJS}\bigl(\|B\|_{\rm GJS}
       +\|I\|_{\rm GJS}\,c_g^{-2}D_g^2\|B\|_2\bigr)e^{-\eta j}.
\]
Here $S>j+1$. The argument uses (1.1.16) for $h_{S,g}$ with its bound
uniform in $S,j$ at fixed $g,A,B$; its statement is transcribed in
Assumption~\ref{A:gjs}(vi). It derives the needed one-point bound without
using Theorem~1.1.8 on all compact cutoffs.

Pass $S\to\infty$ at fixed $j$. Spectral dominated convergence gives
$\psi_a\to c_g\Om_g$ in $L^2$, and the fixed-$\tau$ smoothing of
$\psi_a=e^{-\tau H}\psi_{a-\tau}$ gives convergence also in $L^4$.
Thus $A\psi_{S-1}\to c_g A\Om_g$ and
$B\psi_{S-j-1}\to c_g B\Om_g$ in $L^2$ for the cylinder polynomials of
\S\ref{sec:G}. In the symmetric slab $[-S,S]$ the chronological FKN
numerator is precisely
$\langle B\psi_{S-j-1},e^{-(j+2)H}A\psi_{S-1}\rangle$; dividing by
$\|\psi_S\|_2^2\to c_g^2$ passes the displayed bound to the centered
Hamiltonian matrix element at time $j+2$. This instance of the finite-slab
formula has endpoint functions $1$ and the two real insertions at $-1,j+1$.
Bounded clipped cylinder functions first give it directly, and then their
$L^2$ and $L^4$ approximations and the finite-slab weight pass it to the
polynomials. Alternatively take even $j$ and translate the whole slab and
both insertions by $-j/2$; this is an integer translation to times
$\pm(j+2)/2$, preserves all lattice weights, and merely translates the slab
cutoff. Summing over the finite spatial column decompositions and choosing
the same real polynomial at both times bounds
$\langle \zeta,e^{-(j+2)H}\zeta\rangle$ by $C_{g,Q}e^{-\eta j}$
for $\zeta=(Q-\omega_g(Q))\Om_g$. One sequence $j\to\infty$ suffices for
the spectral-projection argument in Theorem~\ref{thm:G}: an energy
$\beta<\eta$ would contribute at least
$e^{-\beta(j+2)}\|{\bf1}_{[0,\beta]}(H)\zeta\|^2$. The centered polynomial
vectors are dense in $\Om_g^\perp$ by the fixed-cutoff Gaussian exponential
moment argument in the first proof of Theorem~\ref{thm:G}.

If the external estimate is instead available for the time-stationary
measure at each purely spatial cutoff $g$, the same argument applies to
its correlations directly. They are the fixed-$j$ limits just computed by
FKN. Its one-point bound is $\|\Om_g\|_4^2\|B\|_2$, independent of $j$.
This alternative is conditional on (1.1.16) for those stationary measures;
it does not identify this as the meaning of the source's phrase on p.~629.
The preceding finite-slab argument uses the statement of (1.1.16) at the
specified slabs, in the notation of p.~589. Both variants require only
single-time insertions and the classical approximation estimate. Neither
reconstructs that estimate's underlying cluster expansion. The resulting
exponent $\eta$ is the exponent in that estimate. When a common name with
the exponent in Theorem~1.1.7 is required, use the smaller of the two
admissible witnesses and the intersection of their weak-coupling thresholds.
```

Uses: `A:gjs`, `thm:G`, `thm:stability`
### Affine-path regularity

#### Proposition 8.1 (path regularity of the semigroup)

`prop:pathreg` &middot; page 38 &middot; proof in the manuscript

```latex
For each $T>0$, the family $s\mapsto e^{-TK_s}$ is norm-continuous on $[0,1]$ and
norm-$C^1$ on $(0,1)$, with derivative given by the FKN kernel of $-\,\mathcal U_vw_s$
in the notation of the proof.
```

Provenance: `src: lamport_gap_to_main.tex <1>1 <2>1.`
Uses: `A:fkn`, `A:hyper`, `A:stability`, `lem:classes`

#### Proposition 8.2 (projection and eigenvector regularity; derivative formulas)

`prop:projreg` &middot; page 39 &middot; proof in the manuscript

```latex
\emph{(i)} $s\mapsto P_s$ is norm-continuous on $[0,1]$ and norm-$C^1$ on $(0,1)$.
\emph{(ii)} Locally on $(0,1)$ one may choose normalized $C^1$ vectors $\Om_s$ in the
parallel gauge $\ip{\Om_s}{\dot\Om_s}=0$, and then
\begin{equation}
 \dot E_s=\ip{\Om_s}{V(v)\Om_s},\qquad
 \dot\Om_s=-H_s^{-1}Q_sV(v)\Om_s ,
 \label{eq:derivform}
\end{equation}
with $\|H_s^{-1}Q_s\|\le\gamma^{-1}$.
```

Provenance: `src: lamport_gap_to_main.tex <1>1 <2>2-<2>3.`
Uses: `A:cutoff`, `A:domain`, `prop:pathreg`, `prop:smoothing`
### Filter, spectral separation, and clustering

#### Lemma 9.1 (exact inverse-energy filter)

`lem:filter` &middot; page 40 &middot; proof in the manuscript

```latex
Fix, once for each $\gamma>0$, an even $\chi\in C^\infty(\R;[0,1])$ with $\chi=0$ on
$[-\gamma/2,\gamma/2]$ and $\chi=1$ outside $(-\gamma,\gamma)$; $W_\gamma$, $T_\gamma$,
$C_{q,\gamma}$ below and $\Psi_\gamma$, $C_\gamma'$, $C_{N,\gamma,M}$ of \S\ref{sec:lppl}
depend on this choice.  Set
\begin{equation}
 \widehat W_\gamma(E):=\begin{cases}\chi(E)/E,&E\ne0,\\0,&E=0,\end{cases}
 \qquad
 W_\gamma(t):=\frac1{2\pi}\int_\R e^{-itE}\,\widehat W_\gamma(E)\,dE .
 \label{eq:filterdef}
\end{equation}
Then:
\emph{(i)} $W_\gamma\in L^1(\R)$ and, for every $q\ge0$,
$\int_\R(1+|t|)^q|W_\gamma(t)|\,dt<\infty$; in particular
\[
 T_\gamma(r):=\int_{|t|>r}|W_\gamma(t)|\,dt
 \le C_{q,\gamma}(1+r)^{-q}\qquad(q\ge0,\ r\ge0).
\]
\emph{(ii)} If $H$ is self-adjoint with
$\spec H\subseteq\{0\}\cup[\gamma,\infty)$, then
\begin{equation}
 H^{-1}(1-P_{\ker H})=\int_\R W_\gamma(t)\,e^{itH}(1-P_{\ker H})\,dt ,
 \label{eq:filterid}
\end{equation}
where the right-hand side is a Hilbert-space Bochner integral on each vector.
Truncation to $[-R,R]$ has operator-norm error at most $T_\gamma(R)$.
```

Provenance: `src: lamport_gap_to_main.tex <1>2.`

#### Lemma 9.2 (spectral separation)

`lem:separation` &middot; page 41 &middot; proof in the manuscript

```latex
Let
\[
 F(t)=\int_{[\gamma,\infty)}e^{itE}\,d\rho(E),\qquad
 G(t)=\int_{(-\infty,-\gamma]}e^{itE}\,d\sigma(E),
\]
with complex measures obeying $|\rho|(\R),|\sigma|(\R)\le\mathfrak m$, and suppose
$F=G$ on $(-R,R)$ with $\gamma R\ge1$. Then
\begin{equation}
 |F(0)|\le2\,\mathfrak m\,e^{-\gamma R/2} .
 \label{eq:sep}
\end{equation}
```

Provenance: `src: lamport_gap_to_main.tex <1>3; variation bound renamed M_0 -> \mathfrak m per the freeze.`

#### Lemma 9.3 (clustering with one unbounded local argument)

`lem:cluster` &middot; page 42 &middot; proof in the manuscript

```latex
Let $g\in\CH$, write $H=H(g)$, $\Om=\Om_g$, $\beta_t=\beta^g_t$, and assume
\eqref{eq:Ggamma}. Let $B\subset\R$ be compact, let $X=X^*$ be affiliated with $\A(O')'$ for
every bounded open interval $O'$ with $\dist(B,O')>0$, with $\Om\in D(X)$, and let
$A\in\A(O)$ for a bounded open interval $O$. If $R:=\dist(B,O)>0$ satisfies $\gamma R\ge1$, then
\begin{equation}
 \bigl|\ip{X\Om}{A\Om}-\ip{X\Om}{\Om}\ip{\Om}{A\Om}\bigr|
 \le2\,\|X\Om\|\,\|A\|\,e^{-\gamma R/2} .
 \label{eq:cluster}
\end{equation}
```

Provenance: `src: lamport_gap_to_main.tex <1>4.`
Uses: `lem:separation`, `prop:propagation`
### \texorpdfstring{$h$-uniformity: source audit and analytic prerequisites}{Cutoff uniformity, source audit and analytic prerequisites}

#### Proposition C.1 (consequence of the audited source mechanisms)

`prop:struct` &middot; page 63 &middot; proof in the manuscript

```latex
Within mechanisms M1--M5 as recorded above, and excluding the stability input of M6,
which lies outside them, every displayed quantitative bound is unchanged when $h$ ranges
over $0\le h\le1$: M3 replaces its only vertex occurrence by $|h|\le1$, while M4--M5 use
identities or exact cancellation.  Consequently the constants visible in those mechanisms
depend on $(m_0,K_2,K_1,\lambda,n,\varepsilon,\mathscr P)$ and not on $h$; the
$h$-uniformity of $K_3$ in M6 is not among the audited mechanisms.
```

Provenance: `src: m4/r1-check.tex prop:struct, transcribed; statement narrowed 31 October 2026.`

#### Lemma C.2 (normalisation)

`lem:Z` &middot; page 65 &middot; proof in the manuscript

```latex
For every $h\in\CE$ with $\supp h\subseteq\Lambda$:
$Z(h)\ge e^{-\lambda|a_0|\,|\Lambda|}>0$, and $Z(h)<\infty$ by
Theorem~\ref{thm:stability}. Hence $dq_h$ is a well-defined probability measure on the
whole class $\CE$.
```

Provenance: `src: m4/r1-check.tex lem:Z, transcribed.`
Uses: `A:cutoff`, `A:stability`, `thm:stability`

#### Lemma C.3 (Wick lower bound; the $h\ge0$ entry)

`lem:wick` &middot; page 65 &middot; proof in the manuscript

```latex
With
\begin{gather*}
 C(\mathscr P):=\sum_{n=0}^{2p'}|a_n|\max_{0\le j\le n/2}\frac{n!}{j!\,(n-2j)!\,2^j},\\
 C_{p'}:=\max\Bigl\{1,\ \max_{1\le m<2p'}\frac{2p'-m}{2p'}\,(2m)^{m/(2p'-m)}\Bigr\},
\end{gather*}
\[
 b(\mathscr P):=C_{p'}\sum_{m=0}^{2p'-1}C(\mathscr P)^{2p'/(2p'-m)}\,a_{2p'}^{-m/(2p'-m)} ,
\]
one has ${:}\mathscr P{:}_c(x)\ge-b(\mathscr P)\,(1+c)^{p'}$ for all $c\ge0$ and $x\in\R$.
Consequently, for every $h\in\CE$ with $\supp h\subseteq\Lambda$ and every $\kappa\ge2$,
\[
  \mathcal U_{h,\kappa}\ \ge\
  -\lambda\,b(\mathscr P)\,|\Lambda|\,\bigl(1+C_*+\tfrac1{2\pi}\log\kappa\bigr)^{p'}
  \ \ge\ -c_1\,(\log\kappa)^{p'},
\]
\[
  c_1:=\max\Bigl\{1,\ \lambda\,b(\mathscr P)\,|\Lambda|\Bigl(\frac{1+C_*}{\log2}+\frac1{2\pi}
  \Bigr)^{p'}\Bigr\}>0 ,
\]
with $C_*$ of \eqref{eq:ckappa}; $c_1$ depends on $\lambda$, $\mathscr P$, $|\Lambda|$, $m_0$
and $\|\delta\|_\infty$ (the last two through $C_*$), and the maximum with $1$ makes
$c_1\ge1$, which the proof of Theorem~\ref{thm:stability} uses (for its threshold $b_1$).
```

Provenance: `src: m4/r1-check.tex lem:wick, transcribed; constants derived 7 November 2026 (repair R7).`
Uses: `thm:stability`

#### Lemma C.4 (ultraviolet difference; the $h\le1$ entry)

`lem:uv` &middot; page 66 &middot; proof in the manuscript

```latex
For $n\ge1$ and $R\ge0$ put
\begin{gather*}
 A_n:=16\pi\Bigl[(4\pi)^{-n}2^{n-1}\bigl((b_0+2)^n+2^{n+1}n!\bigr)+3\bigl(\|\delta\|_\infty
 (b_0+2)\bigr)^n\Bigr],\\
 L_m(R):=\int_0^R\bigl(b_0+2+2|\log r|\bigr)^m\,dr\ \ (m\ge0),\qquad
 B_n(R):=12\,n\,(4\pi)^{-(n-1)}L_{n-1}(R),\\
 c_2:=\lambda^2|\Lambda|\sum_{n=1}^{2p'}a_n^2\,n!\Bigl[\frac{A_n}2\Bigl(1+\frac1{\log2}\Bigr)^n
 (\log2)^{n-2p'}+B_n(R)\,(\log2)^{-2p'}\Bigr] .
\end{gather*}
Then for all $h\in\CE$ with $\supp h\subseteq\Lambda$, $R=\operatorname{diam}\Lambda$, and all
$\kappa\ge2$,
\[
  \bigl\|\mathcal U_h-\mathcal U_{h,\kappa}\bigr\|_{L^2(d\mu_0)}^2
  \ \le\ c_2\,\kappa^{-1}(\log\kappa)^{2p'} .
\]
The constant $c_2$ depends on $\lambda$, $\mathscr P$, $|\Lambda|$, $\operatorname{diam}
\Lambda$, $m_0$ (through $b_0$) and $\|\delta\|_\infty$, and on nothing else; every
$L_m(R)$ is finite, the logarithmic singularity being integrable.
```

Provenance: `src: m4/r1-check.tex lem:uv, transcribed; kernel facts derived and constant made explicit`

#### Theorem C.5 ($h$-uniform stability)

`thm:stability` &middot; page 67 &middot; proof in the manuscript

```latex
For every $p<\infty$ and compact $\Lambda$,
\[
  \sup\bigl\{\|e^{-\mathcal U_h}\|_{L^p(d\mu_0)}\ :\ h\in\CE,\
  \supp h\subseteq\Lambda\bigr\}\ \le\ \bigl(1+e^{pb_*}\bigr)^{1/p}<\infty ,
\]
where $b_*=b_*(p,p',c_1,c_2)$ is the threshold defined in the proof, with $c_1$ of
Lemma~\ref{lem:wick} and $c_2$ of Lemma~\ref{lem:uv}.  The bound depends on $\Lambda$ only
through $|\Lambda|$ and $\operatorname{diam}\Lambda$ (monotonically), and otherwise on
$p$, $\lambda$, $\mathscr P$, $m_0$ and $\|\delta\|_\infty$; in particular it is the same
for all translates of $\Lambda$.
```

Provenance: `src: m4/r1-check.tex thm:stability, transcribed; thresholds written as inequalities and the`
Uses: `A:hyper`, `A:stability`, `lem:uv`, `lem:wick`

#### Remark C.6 (why the class is what it is)

`rem:whyclass` &middot; page 69 &middot; imports A8

```latex
The two halves of the constraint $0\le h\le1$ are used in complementary places:
positivity in the pointwise lower bound of Lemma~\ref{lem:wick} (at fixed $\kappa$ the
Wick polynomial has positive leading coefficient, so for $\lambda>0$ a negative value of
$h$ turns its unbounded positive tail into a negative one), and boundedness in the $L^2$
kernel estimate (Lemma~\ref{lem:uv}) and in M3; the upper bound
also enters, through $\int h\le|\Lambda|$, in Lemmas~\ref{lem:Z} and~\ref{lem:wick}.
Nothing else about
$h$ --- smoothness, shape, time extent, monotonicity along a sequence --- is touched in
Lemmas~\ref{lem:wick}--\ref{lem:uv} or in M3; the stability input of the source's own proof
(M6) is a separate matter. This is the structural content of Source Fact~\ref{sf:printed}.
```

Provenance: `src: m4/r1-check.tex, closing remark of \S4, transcribed.`
Uses: `lem:Z`, `lem:uv`, `lem:wick`, `sf:printed`

#### Proposition C.7 (coverage of every CE application)

`prop:discharge` &middot; page 69 &middot; imports A8 &middot; proof in the manuscript

```latex
The primary proof uses the temporal case of Source Fact~\ref{sf:CE2} for two
single-time groups, with the fixed-cutoff alternative of Remark~\ref{rem:parallel-source}.
In the earlier Euclidean comparison Theorem~\ref{thm:D3} uses parallel strips,
and Theorem~\ref{thm:D4} uses parallel and transverse strips for its explicit constant
$M_B$. Theorem~\ref{thm:euclidean-smoothed-moment} and
Corollary~\ref{cor:specific-transverse} use the clustering statement only for
time-integrated pairs. Theorem~\ref{thm:euclidean-cavity} uses temporal
single-time pairs over compact spacetime cutoffs at the couplings stated there.
Lemmas~\ref{lem:Z} and~\ref{lem:uv} and Theorem~\ref{thm:stability}
supply the normalization, ultraviolet limit and integrability used in these comparisons.
```

Provenance: `src: m4/r1-check.tex thm:verdict, transcribed; hypothesis clause removed 31 October 2026;`
Uses: `cor:specific-transverse`, `lem:D2`, `lem:Z`, `lem:uv`, `rem:parallel-source`, `sf:CE2`, `thm:D3`, `thm:D4`, `thm:G`, `thm:bootstrap-moment`, `thm:euclidean-cavity`, `thm:euclidean-smoothed-moment`, `thm:stability`
### The Euclidean box comparison and its explicit moment constant

#### Lemma D.1 (affine-path identity)

`lem:D1` &middot; page 96

```latex
Let $h_1,h_2\in\CE$, and let $F$ be a finite sum of localized monomials of type $(1.1.5)$ or
$(1.1.6)$, with kernels in $L^2$ and $n_i<\bar n$, that is, $F\in\mathfrak F$
(Definition~\ref{aux:d1-obs}). Then $h_\alpha\in\CE$ for every $\alpha\in[0,1]$; the functions
$F$, $\Uc_{h_2-h_1}$ and $F\,\Uc_{h_2-h_1}$ are $dq_{h_\alpha}$-integrable for every
$\alpha\in[0,1]$; the map $\alpha\mapsto\ev{F}{h_1+\alpha(h_2-h_1)}$ is $C^1$ on $[0,1]$
(one-sided derivatives at the endpoints), with
\begin{equation}\label{eq:d1-deriv}
 \frac{d}{d\alpha}\ev{F}{h_\alpha}=-\Cov_{h_\alpha}\bigl(F,\Uc_{h_2-h_1}\bigr);
\end{equation}
and
\begin{equation}\label{eq:d1-identity}
 \ev{F}{h_2}-\ev{F}{h_1}=-\int_0^1\Cov_{h_\alpha}\bigl(F,\Uc_{h_2-h_1}\bigr)\,d\alpha .
\end{equation}
```


#### Lemma D.2 (localized comparison)

`lem:D2` &middot; page 100 &middot; imports A8

```latex
Assume the standing assumption of \S\ref{sub:d2-conv}.  Let $F=\sum_{a\in\mathfrak A}F_a$ be a
finite sum of localized monomials $F_a$ of type (1.1.5) or (1.1.6) \cite[p.~593]{GJS}, with
kernels in $L^2$ and every individual degree $n_i<\bar n$, and put
$\GJS{F}:=\sum_{a\in\mathfrak A}\GJS{F_a}$, the norm (1.1.9) of this decomposition.  Let $R$
be a non-empty finite set of squares containing every localization square of every $F_a$, let
$B\supseteq R$ be a box, let $h\in\CE$, and let $\mathcal D:=\mathcal D(h,B)$.
\begin{enumerate}
\item[\rm(a)] Suppose that to every $\Delta\in\mathcal D$ a strip $S_\Delta$ of positive width
$w_\Delta$ separating $\Delta$ from $\bigcup R$ is assigned.  Then
\[
 \bigl|\ev{F}{h}-\ev{F}{h^B}\bigr|\le C_7\,c_U\,\GJS{F}\sum_{\Delta\in\mathcal D}e^{-m_1w_\Delta} .
\]
Every estimate behind this bound is Source Fact~\ref{sf:CE2} (GJS (1.1.10)) for a pair
$(F_a,U_{\Delta,n})$, across the strip $S_\Delta$, at a cutoff $h_\alpha\in\CE$; the
orientation of $S_\Delta$ is the orientation of that application.  If $S_\Delta$ is transverse
to the time-zero line and $F_a$ is of type (1.1.5), that application is the transverse case of
GJS Theorem~1.1.7, used at the printed statement's scope and listed as A8(iv)-T
(Assumption~\ref{A:gjs}, item (iv-T)).
\item[\rm(b)] (A form of the statement of \texttt{ugjs/PLAN.md}, Part~1, with positive widths;
the plan's form does not require positive width.)  If every square $\Delta\not\subseteq B$
meeting $\supp h$ is separated from $\bigcup R$ by a strip of positive width, then
\[
 \bigl|\ev{F}{h}-\ev{F}{h^B}\bigr|\le C_7\,c_U\,\GJS{F}
 \sum_{\Delta\not\subseteq B,\ \Delta\cap\supp h\ne\varnothing}e^{-m_1d(\Delta,R)} .
\]
The widest strips used here are not controlled in orientation
(Remark~\ref{aux:d2-uses}(2)); where one is transverse to the time-zero line and some $F_a$
is of type (1.1.5), form (b) uses the transverse case of GJS Theorem~1.1.7 at the printed
statement's scope (A8(iv)-T, Assumption~\ref{A:gjs}, item (iv-T)).
\end{enumerate}
The constants $C_7$ and $m_1$ are those of Theorem~1.1.7 in working coordinates (Remark~\ref{rem:wlog}), and $c_U$ is that of Lemma~\ref{aux:notation-cU}; none depends on $h$, $B$, $R$ or
$F$.
```

Uses: `A:gjs`, `rem:wlog`, `sf:CE2`

#### Theorem D.3 (Phase A: fixed cutoff, parallel strips)

`thm:D3` &middot; page 107 &middot; imports A8

```latex
Assume the standing assumption of \S\ref{sub:d2-conv}.  Let $g\in\CH$, let $I\subset\R$ be a
bounded interval of positive length, let $s\in\R$, and let $l_s$, $N_g$, $N_B$, $B=B_s(g,I)$ be
as in \S\ref{sub:d3-setting}.  Let $F=\sum_\beta c_\beta Q_\beta$ be a finite real linear
combination of cylinder monomials supported in $I$, and $F(s)$ its value at sharp time $s$.
Then for every $T>0$,
\[
 \Bigl|\int F(s)\,dq_{h_{T,g}}\Bigr|\le A\,\|F\|_{L^2(\dphi)}+B'\,\GJS{F(s)} ,
\]
\[
 A:=e^{3\lambda|a_0|N_B}\,S_2(B),\qquad
 B':=2\,C_7\,c_U\,N_g\,\frac{e^{-m_1}}{1-e^{-m_1}} ,
\]
where $S_2(B)$ is the constant of Definition~\ref{aux:notation-S2def}.  The norm $\GJS{F(s)}$
is that of the decomposition in Lemma~\ref{aux:d3-cyl}(v), which bounds it in terms of the
functions $f_{\beta,i}$.  In working coordinates (Remark~\ref{rem:wlog}), the constant $A$
depends only on $(\lambda,\mathscr P,m_0)$ and on $N_B$, through the unevaluated constant $S_2$;
the constant $B'$ depends only on $C_7$, $m_1$, $K_1$, $K_2$, $\lambda$, $\mathscr P$ and $N_g$.
Both are independent of $T$ and $s$, and $B'$ is independent of $I$.
```

Uses: `rem:wlog`

#### Theorem D.4 (Phase B: uniform in the cutoff)

`thm:D4` &middot; page 112 &middot; imports A8

```latex
Assume the standing assumption of \S\ref{sub:d2-conv}.  For every $h\in\CE$, every $a\in\R$ and
every real measurable $h'$ with $\|h'\|_\infty\le1$ and $\supp h'\subseteq[a,a+2]$,
\[
 \int V(h')(0)^2\,dq_h\le M_B^2 ,
\]
\[
 M_B^2:=e^{15\lambda|a_0|}\,S_2(B_{3\times5})\cdot9^{p'}\,V_*
 +C_7\,c_U\,\overline\Sigma_{3\times5}\cdot9\,K_1K_2^{8p'}(4p')!\,\lambda^2
 \Bigl(\sum_{n=0}^{2p'}|a_n|\Bigr)^2 ,
\]
with $V(h')(0)$, $V_*$ and $\overline\Sigma_{3\times5}$ as in \S\ref{sub:d4-setting}, $c_U$ of
Lemma~\ref{aux:notation-cU}, and $S_2(B_{3\times5})$ the common value of
Definition~\ref{aux:notation-S2def} at all boxes of $3$ rows and $5$ columns
(Proposition~\ref{aux:notation-S2}(iii)).  In working coordinates (Remark~\ref{rem:wlog}), $M_B$
depends on $(\lambda,\mathscr P,m_0)$ through $C_7$, $m_1$, $K_1$, $K_2$, the unevaluated
constant $S_2(B_{3\times5})$ of Definition~\ref{aux:notation-S2def}, finite by
Theorem~\ref{thm:stability}, and $V_*$; it does not depend on $h$, $a$
or $h'$.  The proof uses GJS Theorem~1.1.7 across strips transverse to the time-zero line, a case
its printed proof does not reach (A8(iv)-T, Assumption~\ref{A:gjs}, item (iv-T); \S\ref{sub:d4-transverse}).
```

Uses: `A:gjs`, `rem:wlog`, `thm:stability`

#### Theorem D.5 (Uniform sharp-time moment for spacetime cutoffs by time smoothing)

`thm:euclidean-smoothed-moment` &middot; page 127 &middot; imports A8 &middot; proof in the manuscript

```latex
In working coordinates assume the clustering estimate of
Source Fact~\ref{sf:CE2} for pairs of \emph{time-integrated} localized
monomials of type (1.1.6), for $h\in\CE$ and for the axial strips used below.
Then there is a constant $M_{\rm E}<\infty$ such that
\[
  \sup_{h\in\CE}\int (J_0V(f))^2\,dq_h\le M_{\rm E}^2
\]
uniformly for all real measurable $f$ with $|f|\le1$ supported in an interval of length two.
```

Uses: `lem:D2`, `lem:Z`, `sf:CE2`, `thm:stability`

#### Corollary D.6 (A transverse estimate for the interaction pair)

`cor:specific-transverse` &middot; page 128 &middot; imports A8 &middot; proof in the manuscript

```latex
Under the integrated clustering hypothesis of
Theorem~\ref{thm:euclidean-smoothed-moment}, take the same $Y=J_0V(f)$,
and let $U$ be an integrated one-square interaction with its kernel bounded
by the model coefficients (Definition~\ref{aux:notation-UDelta}).
If its square $\Delta$ is in ring $n\ge1$ of $B_{3\times5}$, then
\[
 |\operatorname{Cov}_{q_h}(Y^2,U)|\le C e^{-m_1 n/64},
 \qquad h\in\CE.
\]
Here $C$ depends only on the working model parameters, the constants
$m_1,C_7,K_1,K_2$ of the integrated clustering bound, and the two fixed
mollifiers. In particular it is uniform in the position of the observation
interval, $h,f,\Delta$ and the allowed one-square kernel. On a side ring this
is a sharp-time versus integrated covariance across a transverse strip.
The estimate has its own constant and decay exponent.
```

Uses: `lem:D2`, `sf:CE2`, `thm:euclidean-smoothed-moment`

#### Theorem D.7 (Uniform Euclidean moment from single-time clustering)

`thm:euclidean-cavity` &middot; page 131 &middot; imports A8 &middot; proof in the manuscript

```latex
In working coordinates let $d=\deg\mathscr P=2p'$. Assume the temporal
clustering estimate of Source Fact~\ref{sf:CE2} for two groups, each at
one common time, for all compact spacetime cutoffs and each fixed coupling
in the open source interval $[0,\lambda_*)$. Then for each fixed coupling
in that interval there is a constant $M_{\rm E,1}<\infty$ with
\[
 \sup_{q\in\CE}\ \sup_{\substack{a\in\R,\ |b|\le1,\ b\ {\rm real}\\
                         \supp b\subseteq[a,a+2]}}
       \mathbb E_q |J_0V(b)|^2\le M_{\rm E,1}^2 .
\]
Every fixed finite order also has a uniform bound. The measure defining
$\mathbb E_q$ has density $Z(q)^{-1}e^{-\mathcal U_q}$ relative to $\mu_0$.
```

Uses: `A:stability`, `lem:D1`, `lem:Z`, `sf:CE2`, `thm:stability`
### The free field on \texorpdfstring{$Q$}{Q}-space: momentum field, free Hamiltonian,
translations, parity, dilations

#### Lemma E.1 (the one-particle space in momentum variables)

`lem:ff-onepart` &middot; page 134 &middot; proof in the manuscript

```latex
Let $m>0$ and let $L^2_{\rm r}(\R):=\{\theta\in L^2(\R,dk):\theta(-k)=\overline{\theta(k)}
\text{ for a.e.\ }k\}$, a closed real-linear subspace of $L^2(\R,dk)$.
\begin{enumerate}
\item[\textup{(i)}] The map $j_mf:=\mu_m^{-1/2}\hat f$, $f\in\mathcal S_\R(\R)$, extends to a
real-linear isometry of $\mathcal K_m$ onto $L^2_{\rm r}(\R)$, and $j_m^{\C}(v+iw):=j_mv+i\,j_mw$
$(v,w\in\mathcal K_m)$ is a unitary of $\mathcal K_m^{\C}$ onto $L^2(\R,dk)$.
\item[\textup{(ii)}] For $f\in\mathcal S_\R(\R)$ and $a\in\R$: $\mu_mf\in\mathcal S_\R(\R)$,
$\tau_af\in\mathcal S_\R(\R)$, $j_m(\mu_mf)=\mu_m(\cdot)\,j_mf$ and
$j_m(\tau_af)=e^{-ia\,\cdot}\,j_mf$.  Hence $\tau_a$ extends to an orthogonal bijection of
$\mathcal K_m$ with inverse $\tau_{-a}$, $\tau_a\mu_mf=\mu_m\tau_af$, and, for the
complex-linear extension $\tau_a^{\C}$, $j_m^{\C}\tau_a^{\C}=e^{-ia\,\cdot}\,j_m^{\C}$ on
$\mathcal K_m^{\C}$.  The closure of $\mu_m\upharpoonright\mathcal S_\R(\R)$ in $\mathcal K_m$
is $j_m^{-1}\mu_m(\cdot)\,j_m$ on the domain $\{f\in\mathcal K_m:\mu_m(\cdot)\,j_mf\in L^2\}$;
it is self-adjoint and bounded below by $m$.
\item[\textup{(iii)}] Let $s>0$ and $m=sm'$.  Then $d_s$ maps $\mathcal S_\R(\R)$ onto itself,
$\|d_sf\|_{m'}=\|f\|_m$, and $d_s$ extends to an orthogonal bijection of $\mathcal K_m$ onto
$\mathcal K_{m'}$.  For $f\in\mathcal S_\R(\R)$,
\begin{gather*}
 j_{m'}d_sf=u_sj_mf\quad\text{with }(u_s\theta)(k):=s^{1/2}\theta(sk),\\
 d_s\mu_mf=\mu_{m'}\,e_sf,\qquad d_s\tau_af=\tau_{sa}d_sf .
\end{gather*}
$u_s$ is a unitary of $L^2(\R,dk)$, $j_{m'}^{\C}d_s^{\C}=u_sj_m^{\C}$ on $\mathcal K_m^{\C}$
for the complex-linear extension $d_s^{\C}$, and $u_s\,w(\cdot)\,u_s^{-1}=w(s\,\cdot)$ for the
operator of multiplication by a bounded measurable function $w$; in particular
$u_s\,e^{it\mu_m(\cdot)}\,u_s^{-1}=e^{its\mu_{m'}(\cdot)}$ for $t\in\R$.
\end{enumerate}
```


#### Lemma E.2 (second quantization of a unitary)

`lem:ff-gamma` &middot; page 136 &middot; proof in the manuscript

```latex
Let $u:\mathfrak h\to\mathfrak h'$ be a unitary between complex Hilbert spaces and put
$\Gamma_{\!\mathcal F}(u):=\bigoplus_{n\ge0}u^{\otimes n}\upharpoonright\mathcal F_n(\mathfrak h)$
$(u^{\otimes0}:=1)$.
\begin{enumerate}
\item[\textup{(i)}] $\Gamma_{\!\mathcal F}(u)$ is a unitary of $\mathcal F(\mathfrak h)$ onto
$\mathcal F(\mathfrak h')$; it maps $\mathcal F_n(\mathfrak h)$ onto $\mathcal F_n(\mathfrak h')$,
$\mathcal F_{\rm fin}(\mathfrak h)$ onto $\mathcal F_{\rm fin}(\mathfrak h')$ and
$\Omega_{\mathcal F}$ to $\Omega_{\mathcal F}$.  Moreover $\Gamma_{\!\mathcal F}(u'u)=
\Gamma_{\!\mathcal F}(u')\Gamma_{\!\mathcal F}(u)$ and $\Gamma_{\!\mathcal F}(u)^{-1}=
\Gamma_{\!\mathcal F}(u^{-1})$.
\item[\textup{(ii)}] $\Gamma_{\!\mathcal F}(u)A^*(v)\psi=A^*(uv)\Gamma_{\!\mathcal F}(u)\psi$ and
$\Gamma_{\!\mathcal F}(u)A(v)\psi=A(uv)\Gamma_{\!\mathcal F}(u)\psi$ for $v\in\mathfrak h$,
$\psi\in\mathcal F_{\rm fin}(\mathfrak h)$.
\item[\textup{(iii)}] $\Gamma_{\!\mathcal F}(u)\,\varphi_{\mathcal F}(v)\,
\Gamma_{\!\mathcal F}(u)^{-1}=\varphi_{\mathcal F}(uv)$ for $v\in\mathfrak h$.
\item[\textup{(iv)}] If $(u_t)_{t\in\R}$ is a strongly continuous one-parameter unitary group
on $\mathfrak h$, then $(\Gamma_{\!\mathcal F}(u_t))_{t\in\R}$ is one on
$\mathcal F(\mathfrak h)$.
\end{enumerate}
```


#### Definition E.3 (number grading, momentum field, generators of the net, free Hamiltonian)

`def:ff-objects` &middot; page 136

```latex
Let $m>0$, $\mathcal K=\mathcal K_m$, $\mu=\mu_m$, $j=j_m$, and let $D=D_m:\mathcal F(\mathcal
K^{\C})\to\Gamma(\mathcal K)$ be the unitary of Assumption~\ref{A:cutoff}(e) (the source's
Theorem I.11); it is unique (Lemma~\ref{lem:ff-transport}(vi)).
\begin{enumerate}
\item[\textup{(a)}] By item (c) of that theorem, $D\mathcal F_n(\mathcal K^{\C})=
\Gamma_n(\mathcal K)$; as $D$ is unitary, $L^2(d\phi_0)=\bigoplus_{n\ge0}\Gamma_n(\mathcal K)$.
For $z\in\C$ with $|z|=1$, $z^N$ denotes the unitary that multiplies $\Gamma_n(\mathcal K)$ by
$z^n$; thus $z^N=D\,\Gamma_{\!\mathcal F}(z\mathbf 1)\,D^{-1}$ and $z^N1=1$.  (The exponent $N$
stands for the grading by $n$; it is not the count $N_I$ of \S\ref{subsec:freeze}.)
\item[\textup{(b)}] For real $h\in\mathcal S(\R)$, so that $\mu h\in\mathcal S_\R(\R)\subset
\mathcal K$ (Lemma~\ref{lem:ff-onepart}(ii)),
\[
 \pi_0(h):=i^N\,\varphi_0(\mu h)\,i^{-N} .
\]
It is self-adjoint, being unitarily equivalent to the multiplication operator
$\varphi_0(\mu h)$, and $\pi_0(th)=t\,\pi_0(h)$ for $t\in\R$.
\item[\textup{(c)}] $W(f,0):=e^{i\varphi_0(f)}$ for $f\in\mathcal K$, and
$W(0,h):=e^{i\pi_0(h)}=i^N\,e^{i\varphi_0(\mu h)}\,i^{-N}$ for real $h\in\mathcal S(\R)$.
\item[\textup{(d)}] Let $\mu^{\C}:=(j^{\C})^{-1}\mu(\cdot)\,j^{\C}$, where $\mu(\cdot)$ is the
operator of multiplication by $\mu(k)$ on $L^2(\R,dk)$; it is self-adjoint on
$\mathcal K^{\C}$, and $\mu^{\C}f=\mu f$ for $f\in\mathcal S_\R(\R)$
(Lemma~\ref{lem:ff-onepart}(ii)).  By Lemma~\ref{lem:ff-gamma}(iv), $t\mapsto
\Gamma_{\!\mathcal F}(e^{it\mu^{\C}})$ is a strongly continuous one-parameter unitary group.
$H_0$ is the self-adjoint operator on $L^2(d\phi_0)$ with
\[
 e^{itH_0}=D\,\Gamma_{\!\mathcal F}(e^{it\mu^{\C}})\,D^{-1}\qquad(t\in\R)
\]
(Stone's theorem).
\end{enumerate}
```

Uses: `A:cutoff`, `lem:ff-gamma`, `lem:ff-onepart`, `lem:ff-transport`

#### Lemma E.4 (transport by an orthogonal bijection of the index spaces)

`lem:ff-transport` &middot; page 137 &middot; proof in the manuscript

```latex
For $i=1,2$ let $\mathcal K_i$ be a real Hilbert space, $\varphi_i$ the Gaussian random process
indexed by $\mathcal K_i$, with measure $d\phi_i$, and $D_i$ the unitary of
Assumption~\ref{A:cutoff}(e).  Let $T:\mathcal K_1\to\mathcal K_2$ be an orthogonal bijection,
$T^{\C}$ its complex-linear extension, and
\[
 U_T:=D_2\,\Gamma_{\!\mathcal F}(T^{\C})\,D_1^{-1}:L^2(d\phi_1)\to L^2(d\phi_2) .
\]
\begin{enumerate}
\item[\textup{(i)}] $U_T$ is unitary, $U_T1=1$, $U_T\Gamma_n(\mathcal K_1)=\Gamma_n(\mathcal
K_2)$ for every $n$, and $U_Tz^N=z^NU_T$ for $|z|=1$.
\item[\textup{(ii)}] $U_T\,\varphi_1(f)\,U_T^{-1}=\varphi_2(Tf)$ for every $f\in\mathcal K_1$.
\item[\textup{(iii)}] For every polynomial $P$ in $r$ variables and $f_1,\dots,f_r\in
\mathcal K_1$, $U_T\,P(\varphi_1(f_1),\dots,\varphi_1(f_r))=P(\varphi_2(Tf_1),\dots,
\varphi_2(Tf_r))$ as elements of $L^2$; and $U_T\,{:}\varphi_1(f_1)\cdots\varphi_1(f_n){:}=
{:}\varphi_2(Tf_1)\cdots\varphi_2(Tf_n){:}$.
\item[\textup{(iv)}] For every real $F\in L^2(d\phi_1)$, $U_TF$ is real and
$U_T\,M_F\,U_T^{-1}=M_{U_TF}$; if $F\ge0$, then $U_TF\ge0$.
\item[\textup{(v)}] A unitary $W:L^2(d\phi_1)\to L^2(d\phi_2)$ with $W1=1$ and
$W\varphi_1(f)W^{-1}=\varphi_2(Tf)$ for all $f\in\mathcal K_1$ equals $U_T$.  Consequently
$U_{T'T}=U_{T'}U_T$ for an orthogonal bijection $T':\mathcal K_2\to\mathcal K_3$, and
$U_{T^{-1}}=U_T^{-1}$.
\item[\textup{(vi)}] The unitary $D_1$ of Assumption~\ref{A:cutoff}(e) is unique: a unitary
$D':\mathcal F(\mathcal K_1^{\C})\to L^2(d\phi_1)$ with $D'\Omega_{\mathcal F}=1$ and
$D'\varphi_{\mathcal F}(f)D'^{-1}=\varphi_1(f)$ for all $f\in\mathcal K_1$ equals $D_1$.
\end{enumerate}
```

Uses: `A:cutoff`, `def:ff-objects`, `lem:ff-gamma`

#### Proposition E.5 (translations, parity, dilations)

`prop:ff-symmetries` &middot; page 139 &middot; proof in the manuscript

```latex
\leavevmode
\begin{enumerate}
\item[\textup{(T)}] Let $m>0$ and, for $a\in\R$, $U_a:=U_{\tau_a}$
(Lemmas~\ref{lem:ff-onepart}(ii) and~\ref{lem:ff-transport}), and $\tau_a:=\mathrm{Ad}\,U_a$.
Then $U_a1=1$, $U_aU_b=U_{a+b}$, $a\mapsto U_a$ is a strongly continuous one-parameter unitary
group, and for $f\in\mathcal K_m$ and real $h\in\mathcal S(\R)$
\[
 U_a\varphi_0(f)U_a^*=\varphi_0(\tau_af),\qquad U_a\pi_0(h)U_a^*=\pi_0(\tau_ah),
\]
so that $\tau_a(W(f,0))=W(\tau_af,0)$ and $\tau_a(W(0,h))=W(0,\tau_ah)$.  For every bounded open
interval $O$, $\tau_a(\A(O))=\A(O+a)$, and $\tau_a$ restricts to an automorphism of $\A$.
Moreover $U_aH_0U_a^*=H_0$, and for $n\ge0$ and real $g\in L^1\cap L^2$ of compact support,
\[
 U_a\,{:}\varphi_0^n(g){:}_C={:}\varphi_0^n(\tau_ag){:}_C,\qquad U_aV(g)U_a^*=V(\tau_ag) .
\]
\item[\textup{(P)}] Let $\Theta:=U_{-\mathbf 1}=(-1)^N$ and $\theta:=\mathrm{Ad}\,\Theta$.  Then
$\Theta=\Theta^*=\Theta^{-1}$, $\Theta1=1$,
\[
 \Theta\varphi_0(f)\Theta=-\varphi_0(f),\qquad\Theta\pi_0(h)\Theta=-\pi_0(h),
\]
so that $\theta(W(f,0))=W(-f,0)$ and $\theta(W(0,h))=W(0,-h)$; $\theta(\A(O))=\A(O)$ for every
bounded open interval $O$, and $\theta$ restricts to an automorphism of $\A$.  Moreover
$\Theta H_0\Theta=H_0$, $\Theta\,{:}\varphi_0^n(g){:}_C=(-1)^n{:}\varphi_0^n(g){:}_C$ for $n\ge0$
and real $g\in L^1\cap L^2$ of compact support, and $\Theta V(g)\Theta=V(g)$ if $\mathscr P$ is
even ($a_n=0$ for odd $n$).  If the Gaussian
measure is realised on a real vector space $Q$ on which $q\mapsto-q$ is measurable and measure
preserving and $\varphi_0(f)(-q)=-\varphi_0(f)(q)$, then $(\Theta\psi)(q)=\psi(-q)$.
\item[\textup{(D)}] Let $s>0$, $m=sm'$, and $U_s:=U_{d_s}:L^2(d\phi_0^{(m)})\to
L^2(d\phi_0^{(m')})$ (Lemmas~\ref{lem:ff-onepart}(iii) and~\ref{lem:ff-transport}).  Then
$U_s1=1$ and, for $f\in\mathcal K_m$, real $h\in\mathcal S(\R)$, $a\in\R$ and every bounded open
interval $O$,
\begin{gather*}
 U_s\varphi_0^{(m)}(f)U_s^*=\varphi_0^{(m')}(d_sf),\qquad
 U_s\pi_0^{(m)}(h)U_s^*=\pi_0^{(m')}(e_sh),\\
 U_s\,\A^{(m)}(O)\,U_s^*=\A^{(m')}(sO),\qquad U_sH_0^{(m)}U_s^*=s\,H_0^{(m')},\\
 U_sU_a^{(m)}U_s^*=U_{sa}^{(m')},\qquad U_s\Theta^{(m)}U_s^*=\Theta^{(m')} ,
\end{gather*}
where the superscripts name the mass with which an object is formed.  Moreover, for $n\ge0$ and
real $g\in L^1\cap L^2$ of compact support,
\begin{gather*}
 U_s\,{:}\varphi_0^n(g){:}_{C_m}=s^{-1}\,{:}\varphi_0^n(e_sg){:}_{C_{m'}},\\
 U_s\,V_{m,\lambda}(g)\,U_s^*=s\,V_{m',\lambda'}(e_sg),\qquad\lambda':=s^{-2}\lambda ,
\end{gather*}
where $V_{m,\lambda}(g)=\lambda\sum_na_n{:}\varphi_0^n(g){:}_{C_m}$ is the interaction of
\S\ref{subsec:model} formed with the mass $m$ and the coupling $\lambda$.
\end{enumerate}
```

Uses: `A:cutoff`, `def:ff-objects`, `lem:ff-gamma`, `lem:ff-onepart`, `lem:ff-transport`

#### Remark E.6 (the identities of Assumption~\ref{A:covar})

`rem:ff-A7` &middot; page 141

```latex
For $g\in\CH$, $K(g)$ is the closure of the operator sum $H_0+V(g)$, whose domain is
$D(H_0)\cap D(V(g))$ and which is essentially self-adjoint (Assumption~\ref{A:cutoff}).  By Proposition~\ref{prop:ff-symmetries}(T), $U_a$ maps that
domain onto $D(H_0)\cap D(V(\tau_ag))$, and $U_a(H_0+V(g))U_a^*=H_0+V(\tau_ag)$ there; so
$U_aK(g)U_a^*=K(\tau_ag)$.  Part (P) gives $\Theta H_0\Theta=H_0$ and, for even $\mathscr P$,
$\Theta V(g)\Theta=V(g)$; then $\Theta$ maps $D(H_0)\cap D(V(g))$ onto itself and commutes with
$H_0+V(g)$ there, so $\Theta K(g)\Theta=K(g)$.  These are the three identities of Assumption~\ref{A:covar}, for
every polynomial $\mathscr P$ of \S\ref{subsec:model}.  In the same way
Proposition~\ref{prop:ff-symmetries}(D) gives $U_sK_{m,\lambda}(g)U_s^*=
s\,K_{m',\lambda'}(e_sg)$ for $g\in\CH$.
```

Uses: `A:covar`, `A:cutoff`, `prop:ff-symmetries`

#### Lemma E.7 (the objects of the sources)

`lem:ff-sources` &middot; page 141 &middot; proof in the manuscript

```latex
Let $m>0$, $\mathcal K=\mathcal K_m$, $\mu=\mu_m$, $j=j_m$, $D=D_m$.
\begin{enumerate}
\item[\textup{(a)}] \textup{(The Fock space of \cite{GJ2}.)}  $\Upsilon:=\Gamma_{\!\mathcal F}(j^{\C})$
is a unitary of $\mathcal F(\mathcal K^{\C})$ onto $\mathcal F(L^2(\R,dk))$, which is the Fock
space (1.2.1)--(1.2.2) of the source (Assumption~\ref{A:cutoff}(g)), its $n$-particle space
being the symmetric functions in $L^2(\R^n)$.  The unitary $\mathfrak D:=D\Upsilon^{-1}:
\mathcal F(L^2(\R,dk))\to L^2(d\phi_0)$ has the following properties.
 \begin{enumerate}
 \item[\textup{(1)}] $\mathfrak D\,\Omega_{\mathcal F}=1$, where $\Omega_{\mathcal F}$ is the source's vacuum (1.2.3), which
 the source writes $\Omega_0$.
 \item[\textup{(2)}] For real $f,h\in\mathcal S(\R)$, the source's bilinear forms
 $\varphi(f)=\int\varphi(x)f(x)\,dx$ and $\pi(h)=\int\pi(x)h(x)\,dx$, (1.2.10)--(1.2.11), are,
 on the source's domain $\mathfrak S\times\mathfrak S$, the forms of the operators
 $2^{-1/2}(A^*(jf)+A(jf))$ and $2^{-1/2}(A^*(i\,j\mu h)+A(i\,j\mu h))$.  The closures of these
 operators on $\mathfrak S$ are $\varphi_{\mathcal F}(jf)$ and $\varphi_{\mathcal F}(i\,j\mu h)$,
 and
 \[
  \mathfrak D\,\varphi_{\mathcal F}(jf)\,\mathfrak D^{-1}=\varphi_0(f),\qquad
  \mathfrak D\,\varphi_{\mathcal F}(i\,j\mu h)\,\mathfrak D^{-1}=\pi_0(h) .
 \]
 \item[\textup{(3)}] $\mathfrak D\,H_0^{\rm GJ}\,\mathfrak D^{-1}=H_0$, where $H_0^{\rm GJ}$ is
 the source's operator (1.2.5), multiplication by $\sum_{j=1}^n\mu(k_j)$ on the $n$-particle
 space, on its maximal domain.
 \item[\textup{(4)}] $\mathfrak D\,U(-a)\,\mathfrak D^{-1}=U_a$ for the source's translation
 unitaries (3.6.2), and $\mathfrak D\,\Gamma_{\!\mathcal F}(-\mathbf 1)\,\mathfrak D^{-1}=\Theta$.
 \end{enumerate}
\item[\textup{(b)}] \textup{(The $Q$-space source \cite{SimonBook}.)}  $H_0$ is the closure of
the operator $d\Gamma(\mu)$ of the source's (I.40) and (II.48) (Assumption~\ref{A:cutoff}(f)).
\end{enumerate}
```

Uses: `A:cutoff`, `def:ff-objects`, `lem:ff-gamma`, `lem:ff-onepart`, `lem:ff-transport`, `prop:ff-symmetries`

<!-- {% endraw %} -->
