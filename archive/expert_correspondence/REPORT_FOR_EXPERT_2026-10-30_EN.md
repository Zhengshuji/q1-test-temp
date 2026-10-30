# Minimum-order functional observers: what is settled, what is not, and a proposed target

**Author:** the current maintainer of the MIN-ROWS project (an independent re-derivation attempt).
**Date:** 2026-10-30.
**Purpose:** to state precisely what we believe is already settled by the recent literature, what we believe
is still open, and to ask whether the target and the plan below are appropriate. This document is
self-contained: no links, all notation defined.

---

## 1. The problem (as the project states it)

Given $A\in\mathbb C^{n\times n}$, $C\in\mathbb C^{p\times n}$, and a prescribed functional $L_0\in\mathbb C^{r\times n}$,
find the smallest $q$ such that there exists $\mathcal L=[L_0;R]\in\mathbb C^{q\times n}$ of full row rank with

$$(5a)\quad \operatorname{rank}[\mathcal L A;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\quad \operatorname{rank}[\lambda\mathcal L-\mathcal L A;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \ \forall\lambda\in\mathbb C .$$

These are exactly conditions (A) and (S) of the functional-observer literature. The project's question **q1** is:
*is computing $q_{\min}$ polynomial-time solvable, or NP-hard?*

Our project spent a long time re-deriving a layer decomposition
$q=\rho+c$ with $\rho=\dim\pi(\mathcal V)$, $c=\dim(\mathcal V\cap\mathcal J)$,
$\mathcal J=\operatorname{row}[C;CA]$, $\pi:\mathbb C^n\to\mathbb C^n/\mathcal J$,
and a collection of cell-level criteria. We now believe most of that is **already in the literature**,
in a more general form, and we want to check this judgement and re-target the work.

## 2. What the recent literature settles

Two 2026 preprints by T. Fernando (Univ. of Western Australia) give a complete order-by-order characterization.
In our notation (they use $L$ for the prescribed functional and $\mathcal L$ for the augmentation):

1. **The algebraic minimum.** Define the *functional observability indices* $\eta_1,\dots,\eta_r$ by a global
   rank-retention procedure on the generator rows $(C_1,\dots,C_p,L_1,\dots,L_r)$ and their $A$-iterates
   (examine $g_iA^k$ for $k=0,1,2,\dots$, keep a row iff it increases the rank). Then
   $$q_0=\sum_{j=1}^{r}\eta_j$$
   is the smallest dimension for which $(A)$ is satisfiable, and it is computable in polynomial time.
   (They also show $(A)$ is satisfiable at *every* order in $[q_0,\,n_0-p]$, $n_0=\operatorname{rank}\mathcal O_C$.)

2. **The minimum-order family.** The complete family of minimum condition-$(A)$ augmentations is
   $$\mathcal L=\begin{pmatrix}L\\ X_J(\Theta)M_C+KC\end{pmatrix},\qquad
   J\subseteq\{1,\dots,s\},\ |J|=k,\ \Theta\in\Omega^\star_{A,J},\ K\in\mathbb R^{k\times p},$$
   and $\nu_{\min}=q_0$ iff at least one member of this family satisfies $(S)$.

3. **The fixed-order criterion.** At a prescribed order $q$, put $d=n-p-q$, let $K_L$ span $\ker[C;L]$, and
   let $\mathrm{Gr}(d,m_L)$ be the Grassmannian of $d$-subspaces. Then an order-$q$ observer exists iff
   there is a full-column-rank $Z\in\mathbb R^{n\times d}$ with
   $$CZ=0,\quad LZ=0,\qquad
   \operatorname{rank}[Z,\ AZR_Z]=d,\quad \operatorname{im}R_Z=\ker(CAZ),$$
   $$\operatorname{rank}[(\lambda I-A)V\ |\ Z]=\operatorname{rank}[V\ |\ Z]\quad\forall\lambda\in\Omega_S,$$
   where $\operatorname{im}V=\ker[C;CA]$. This is the same quantifier our project writes as $\exists(\mathcal U,\mathcal H)$.

4. **The chart parameterization.** Writing $Z=K_LW$ with $W\in\mathbb R^{m_L\times d}$ of rank $d$, and taking
   the standard charts $W_I(\Theta)=P_I^{\mathsf T}\binom{I_d}{\Theta}$, $\Theta\in\mathbb R^{(m_L-d)\times d}$, the
   fixed-order test becomes: *there is a chart $I$ and a $\Theta$ such that*
   $$(14a)\ \ \operatorname{rank}[Z_I(\Theta)\,A\,Z_I(\Theta)\,R_{Z_I(\Theta)}]=d,\qquad
   (14b)\ \ \operatorname{rank}[(\lambda I-A)V\ |\ Z_I(\Theta)]=\operatorname{rank}[V\ |\ Z_I(\Theta)]\ \ \forall\lambda,$$
   with $Z_I(\Theta)=K_LW_I(\Theta)$. For pole assignability ($\Omega_S=\mathbb C$), (14b) is equivalent to
   "the gcd of the maximal minors of the pencil $P_{I,\Theta}(\lambda)=[(\lambda I-A)V\ |\ Z_I(\Theta)]$ is a
   nonzero constant".

5. **The order spectrum.** $\nu_{\min}=q_0+\min\{k:\ \text{there is a chart and }\Theta\text{ at order }q_0+k\text{ satisfying (14)}\}$,
   and the terminal order $n_0-p$ is always feasible.

**Our reading:** items 1–5 settle *existence, the order spectrum, per-order necessary-and-sufficient conditions,
and construction*. Neither preprint gives any complexity statement: the words "complexity", "polynomial time",
"NP" do not occur; the $\exists\Theta$ in (4) is a semi-algebraic feasibility question over
(finitely many charts) $\times$ (a continuous parameter), and in their examples they evaluate it exactly only
because the family there is one-parameter.

## 3. What our project had, and how it compares

| our object | their object | verdict |
|---|---|---|
| $(5a),(5b)$ | $(A),(S)$ | identical |
| $\exists(\mathcal U,\mathcal H)$ (Grassmannian + lift) | $\exists Z$ (Grassmannian point) | the same quantifier |
| cell criteria C.1–C.5 for the $(3,1)$ layer | fixed $(q,\text{chart},\Theta)$ test | our criteria are a special case |
| $\rho_{ci}=P(T,B,U_0)$ computed in $O(n^4)$ | $q_0=\sum\eta_j$, polynomial, and $q_0\ge\rho_{ci}+c$ | ours is weaker |
| "layer program" (decide reachability layer by layer) | order spectrum $\Sigma_{FO}$ + per-order test | subsumed |
| removing the lift parameter $\tau$ (Bézout linearisation, maximal-minor gcd) | same gcd test inside (14b) | same method |

**Conclusion we have drawn:** the project should *stop* trying to prove the characterisation; it is published.
The only part of q1 that remains open is the complexity of the quantifier in (4).

## 4. What we believe is still open: DEC-$\Theta$

$$\textbf{DEC-}\Theta:\quad \text{given }(A,C,L)\text{ and }q,\ \text{decide whether there exist a chart }I
\text{ and }\Theta\in\mathbb R^{(m_L-d)\times d}\text{ satisfying }(14a)\text{ and }(14b).$$

Two outcomes matter:

- If DEC-$\Theta$ is decidable in polynomial time, then (by items 4–5) $q_{\min}$ is computable in polynomial
  time, and **q1 is false**.
- If DEC-$\Theta$ is $\exists\mathbb R$-hard, then **q1 is strongly hard** (not necessarily NP-hard: the free
  object is a continuous parameter on a Grassmannian, the prototypical $\exists\mathbb R$ shape).

We know of no work deciding this. It is the single question we would like to attack, and we want your opinion
on whether the formulation and the plan below are appropriate.

## 5. Structural observations that suggest an approach

Let us fix one chart $I$ and abbreviate $Z(\Theta)=Z_I(\Theta)$.

**(O1) The algebraic condition is closed; the spectral condition is open.**
$(14a)$ is a system of polynomial equations in $\Theta$ (rank equalities). In contrast, $(14b)$ fails iff
there exists $\lambda$ at which *all* maximal minors of $P_{I,\Theta}(\lambda)$ vanish; the set of such
$(\Theta,\lambda)$ is a closed set (an incidence variety), so its projection to $\Theta$ is closed and
$(14b)$ is **Zariski-open** in $\Theta$.

**(O2) Therefore, on a chart, "$\exists\Theta$" is "an open set meets the closed algebraic set
$\Omega^\star_I=\{\Theta:(14a)\}$".** If $\Omega^\star_I$ is irreducible (or, more generally, if we can
enumerate its components), then
$$\exists\Theta\in\Omega^\star_I\text{ with }(14b)\iff (14b)\text{ holds at the generic point of }\Omega^\star_I .$$
This converts a quantifier into **one evaluation at a generic point** — the same phenomenon we observed in a
small case ($d=4$, layer $(3,1)$, $\dim B=1$), where the admissible set turned out to be at most two points
rather than a two-dimensional family.

**(O3) The difficulty scales with $\dim\Omega^\star_I$, not with the number of charts.** In the degenerate case
where $\Omega^\star_I$ is a whole positive-dimensional family, one needs a genuine identity test on that family
(the "all-bad" phenomenon). This is exactly where our project kept getting stuck, and we suspect this is where
any hardness must live.

## 6. Proposed plan

**Plan A (aim: polynomial algorithm, i.e. q1 false).**
1. Prove rigorously that $(14b)$ is Zariski-open in $\Theta$ (O1) — should be a short argument via the
   incidence variety being proper over the chart.
2. Determine the geometry of $\Omega^\star_I$: is it irreducible? equidimensional? of what dimension?
   (It is defined by rank equations on a matrix that is polynomial in $\Theta$; in the rank-retention
   construction one parameterizes $\Omega^\star$ explicitly, which may make its component structure
   transparent.)
3. Replace "$\exists\Theta$" by "check $(14b)$ at a generic point of $\Omega^\star_I$", and make that check
   effective: either (a) produce a rational point of $\Omega^\star_I$ together with a certificate that it is a
   smooth point of the right dimension (so it cannot lie in the closed complement), or (b) compute the
   elimination polynomial and test whether it vanishes on $\Omega^\star_I$.
4. If steps 1–3 succeed chart by chart, combine with the order spectrum: at most $n_0-p-q_0+1$ orders.

**Plan B (aim: hardness, i.e. q1 true).**
Encode a real quadratic feasibility problem into $\Theta$ by choosing $(A,C,L)$ so that $\Omega^\star_I$ is a
prescribed affine space and $(14b)$ fails on it exactly when a quadratic system has a real solution. Our
project's failed attempts suggest that the obstruction is "the family is not a product set" (the $(A)$ condition
couples the chart and the parameters), so a hardness reduction would have to encode the coupling.

## 7. What we have verified ourselves (so that the above is not merely a reading of abstracts)

We re-derived the two numerical examples with exact rational arithmetic (independent code, not theirs):

- Their $n=8$, $r=2$ example with $q_0=4$: the matrices $L_{a,b}$ of the minimum family satisfy
  $(5a)$ for all $(a,b)$, $(S)$ fails exactly when $b=0$, and $(5a)\wedge(S)$ holds iff $b\ne0$ — we reproduce
  this on eight parameter values, including the failure at $\lambda=-5$.
- Their second $n=8$ example: $(\eta_1,\eta_2)=(2,1)$, $q_0=3$, $n_0=8$, so the order range is $\{3,4,5,6\}$ —
  reproduced.

Two further small facts we obtained along the way, which may or may not be new:

- **Rank barrier.** For any feasible $\mathcal L$, $\rho:=\dim\pi(\mathcal V)\le r(\lambda_0):=
  \dim\pi(\mathbb C^n(\lambda_0I-A))$ for every $\lambda_0$; hence layers with $\rho>\min_\lambda r(\lambda)$
  are infeasible. Consequently $q_{\min}\ge q_0$ is complemented by an upper barrier on $\rho$.
- **A no-solution class.** If $\min_\lambda r(\lambda)<\rho_{ci}$ then no solution exists at all
  (so $q_{\min}=\infty$); we exhibit rank-one instances where this happens.

## 8. Questions

**Q1.** Is $\Omega^\star_I=\{\Theta:(14a)\}$ known to be irreducible (or its component structure known)?
It is a determinantal-type set; if irreducibility is available, observation (O2) becomes a theorem.
*Is the reduction "open set meets closed set" $\iff$ "open set holds at the generic point" acceptable in this
setting, given that the chart is affine and the conditions are polynomial?*

**Q2.** If (O2) holds, what is the right effective route: implicitization of $\Omega^\star_I$, Gröbner
elimination of the incidence variety, or "random rational point + smoothness certificate"? Which would you
consider publishable as a *polynomial-time* algorithm, and which only as "decidable"?

**Q3.** If (O2) fails (e.g. $\Omega^\star_I$ has components entirely contained in the failure set), is there a
known mechanism/example in the functional-observer literature? Our project observed exactly this phenomenon in
small cases and called it "all-bad"; we would like to know whether it is genuinely possible here or an artefact
of our coordinates.

**Q4.** For the hardness direction: is there any known reduction that encodes a semialgebraic feasibility
problem into a *matrix-pencil gcd* condition? The closest we know is Löfberg's NP-hardness of static output
feedback, but that gadget produces a Hurwitz-type (open) condition, whereas here we need the *closed* condition
"all maximal minors share a root", i.e. a rank drop, which is of a different nature. Is there a known way to
force such a rank drop?

**Q5.** Are we right that q1, as stated, is *not* NP-hard in the usual sense but rather an $\exists\mathbb R$
question? (The free objects are a Grassmannian point and a continuous $\Theta$; the constraints are polynomial
equalities and inequalities.) If so, would the community consider "$\exists\mathbb R$-hard" a satisfactory
answer to q1, or should the problem be re-stated?

---

*We would be grateful for any pointer: a known irreducibility statement, an example where the generic-point
reduction fails, or a reason why the hardness direction cannot work.*
