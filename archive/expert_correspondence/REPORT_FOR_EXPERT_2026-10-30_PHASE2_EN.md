# Minimum-order functional observers: structure, a complexity upper bound, and the remaining gap

**Author:** the current maintainer of the re-derivation project (MIN-ROWS/q1).
**Date:** 2026-10-30 (evening session).
**Audience:** the reviewer who answered QA1–QA9. This document is self-contained; no links.

**What this is.** Since your QA9 review we followed your Phase I–III plan. This document reports (i) what we
could **prove**, (ii) what we could only **verify on instances**, (iii) what we **got wrong and retracted**,
and (iv) the **questions** on which we would value your judgement.

---

## 1. Setting and notation

Input: $A\in\mathbb R^{n\times n}$, $C\in\mathbb R^{p\times n}$, a prescribed $L_0\in\mathbb R^{r\times n}$.
For an augmentation $\mathcal L=[L_0;R]\in\mathbb R^{q\times n}$ of full row rank, the two conditions are

$$(A)\ \operatorname{rank}[\mathcal L A;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(S)\ \operatorname{rank}[\lambda\mathcal L-\mathcal L A;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \ \forall\lambda\in\mathbb C .$$

These are conditions (A)/(S) of the functional-observer literature. The question $q1$ is the **complexity** of
deciding the existence of an augmentation of a prescribed order.

In the "nullspace" formulation of P2 we use throughout:
$$V:=\ker[C;CA]\ (\dim=n-r_1,\ r_1=\operatorname{rank}[C;CA]),\qquad
Z:=\ker[C;L_0]\ (\dim=d=n-p-q),$$
$$P_\Theta(\lambda)=[(\lambda I-A)V\mid Z],\qquad h:=\operatorname{rank}[V\mid Z],\qquad N_c:=(n-r_1)+d,$$
with $Z$ running over the $d$-dimensional subspaces of $\ker[C;L_0]$ (Grassmannian charts $Z=K_LW$).
Then $(A)$ is the rank condition $\operatorname{rank}[Z,AZR_Z]=d$ with $\operatorname{im}R_Z=\ker(CAZ)$, and
$(S)$ is $\operatorname{rank}P_\Theta(\lambda)=h$ for all $\lambda$.

Throughout we take $L$ independent of $C$ ($\operatorname{rank}[C;L]=p+q$); we have a short lemma reducing the
general case to this one.

**Standing assumption of P1/P2:** functional observability, $\operatorname{row}L_0\subseteq\operatorname{row}\mathcal O_C$.

---

## 2. Literature status (as we read it)

P1 (arXiv:2609.33615) and P2 (arXiv:2609.37992) give, in our reading: the functional-observability indices
$\eta_j$ with $q_0=\sum_j\eta_j$ minimal under $(A)$; the complete minimum-$(A)$ family; the per-order
necessary-and-sufficient conditions; the order spectrum $\Sigma_{FO}\subseteq[q_0,n_0-p]$ and
$\nu_{\min}=\min\Sigma_{FO}$; and constructions. Neither paper states any complexity result. We verified their
two numerical examples with independent exact-arithmetic code (their $n=8$, $q_0=4$, $\nu_{\min}=4$ example
reproduces exactly, including the failure at $\lambda=-5$; their second example gives $(\eta_1,\eta_2)=(2,1)$,
$q_0=3$, $n_0=8$).

We therefore treat the **characterisation** as settled and concentrate on the **decision problem**. We should
say plainly that this reading rests on the abstracts, the theorem statements and the two examples; we did not
re-derive their proofs. A theorem-level audit of P1/P2 (their hypotheses, field conventions, and whether all
orders are covered) remains partly open on our side.

---

## 3. Phase I: $\mathrm{DEC}$-$\Theta\in\exists\mathbb R$ (proved)

Your QA9 asked for a Bézout-type representation of $(S)$ with explicit degree bounds, and warned that the
projection of a closed affine set need not be closed. We have the following.

**Lemma 1 ($\lambda=\infty$ never causes a spurious failure).** For fixed $\Theta$ and $Z$, let
$h=\operatorname{rank}[V\mid Z]$. As $\lambda\to\infty$ the column space of $(\lambda I-A)V$ tends to that of $V$,
hence $\operatorname{rank}P_\Theta(\lambda)=h$ for $|\lambda|$ large. Consequently, compactifying $\lambda$ to
$\mathbb P^1$ adds no point at infinity to the "bad" incidence variety.

**Lemma 2 (the corrected O1).** Let $S_c=\{\Theta:h(\Theta)=c\}$ (a locally closed rank stratum) and
$$B_c=\{\Theta\in S_c:\ \exists\lambda\in\mathbb C,\ \operatorname{rank}P_\Theta(\lambda)\le c-1\}.$$
Then $B_c$ is closed **in $S_c$**, so the good set is open in each stratum; globally the bad set is only
constructible (Chevalley), not closed. This is the statement you asked for ("prove it for your particular
pencil"), and Lemma 1 is what makes it work.

**Lemma 3 (Smith certificate).** Under $(A)$,
$$(S)\iff\exists\,U\in\mathbb R[\lambda]^{n\times n},\ W\in\mathbb R[\lambda]^{m\times m},\ \deg\le D:\quad
U(\lambda)P_\Theta(\lambda)W(\lambda)=\operatorname{diag}(I_h,0),\quad \det U,\det W\in\mathbb R\setminus\{0\}.$$
($\Leftarrow$ is immediate; $\Rightarrow$ is the Smith normal form over $\mathbb R[\lambda]$, whose invariant
factors are all $1$ exactly when the maximal minors have no common root. For real polynomials, gcd over
$\mathbb R[\lambda]$ and over $\mathbb C[\lambda]$ coincide.)

**Theorem (Phase I).** $\mathrm{DEC}$-$\Theta\in\exists\mathbb R$.

*Encoding sketch.* Variables: the entries of $Z$ (with $d\times n$ auxiliary $Z'$ encoding $\operatorname{rank}Z=d$),
of $R_Z$ (stratified by $r=\operatorname{rank}(CAZ)$), and the coefficients of $U,W$. Constraints: $CZ=0$,
$L_0Z=0$, $Z'Z=I_d$, $CAZ\,R_Z=0$, the polynomial identity $UP_\Theta W=\operatorname{diag}(I_h,0)$, and
$\det U,\det W\ne0$. All are polynomial; the size is polynomial in the input (we use the $Z$-formulation, so the
$\binom{m_L}{d}$ charts do **not** enter); the universal quantifier over $\lambda$ has disappeared.

We regard this as the clean answer to your §5: the universal spectral quantifier is eliminable, and the
problem is a genuine $\exists\mathbb R$ question — neither trivially polynomial nor obviously hard.

---

## 4. Phase II: structure

### 4.1 The complement obstruction (proved)

**Theorem A.** Assume $L$ independent of $C$, $\ker C=V\oplus Z$, $\dim V\ge1$. Then $(S)$ fails (for every
$\Theta$ satisfying $(A)$).

*Proof.* All columns of $P_\Theta(\lambda)$ lie in $\ker C$ (because $V\subseteq\ker C\cap\ker CA$ and $CZ=0$).
Under $\ker C=V\oplus Z$ and $N_c=h=\dim\ker C$, the pencil is square in a basis of $\ker C$, so the unique
maximal minor is $\det\tilde P_\Theta(\lambda)$; its $\lambda$-degree is $\dim V\ge1$ and its leading
coefficient is $\det[V\mid Z]\ne0$. It therefore has a complex root, and the rank drops there.

Note $\ker C=V\oplus Z$ with $\dim V\ge1$ forces $q=n-r_1$; so the complement obstruction can block at most
**one** order.

### 4.2 The top stratum (proved, plus data)

**Theorem B.** On the top stratum $\{\Theta:\operatorname{rank}(CAZ)=d\}$ one has $V\cap Z=0$ and $h=N_c$.

*Proof.* If $0\ne z\in V\cap Z$ then $CAz=0$, so $\operatorname{rank}(CAZ)<d$ — contradiction.

**Corollary.** On the top stratum, the complement condition is equivalent to $N_c=h=n-p$, i.e. to $q=n-r_1$.
Hence at $q=n-r_1$ the whole top stratum fails $(S)$ (Theorem A); at $q\ne n-r_1$ Theorem A does not apply.

**Data (what we can only verify).** In random instances ($n=5,6$, $p=1,2$, all orders), restricted to top-stratum
points *and* to instances with no eigenvector of $A$ in $V$:
at $q=n-r_1$: 104 points, all fail; at $q\ne n-r_1$: 84 points, all pass.
So empirically "on the top stratum, failure $\iff q=n-r_1$". We have the $\Rightarrow$ direction as a theorem;
the $\Leftarrow$ direction is only verified.

### 4.3 The thin layers (a partial theorem)

**Theorem C.** Let $Z\subseteq V$, $AZ\subseteq Z$, and $AV\subseteq V+Z$. If $\dim V>\dim Z$ then $(S)$ fails.

*Proof.* On $V/Z$ the pencil $T_\lambda(v\bmod Z)=(\lambda I-A)v\bmod Z$ equals $\lambda I-\bar\Phi$ for an
endomorphism $\bar\Phi$ of $V/Z$; over $\mathbb C$ it has an eigenvalue, so $T_\lambda$ is singular there,
which gives $\dim\{v\in V:(\lambda I-A)v\in Z\}>d$ and hence $\operatorname{rank}P_\Theta(\lambda)<h$.

Boundary: at $\dim V=\dim Z$ (i.e. $Z=V$) the map lives on the zero space and $(S)$ **does** hold (the column
span is exactly $V$). This is a genuine exception, and it is the one that fooled us once (see §6).

**Open.** When $AV\not\subseteq V+Z$ the argument fails. The criterion becomes
$$(S)\ \text{holds}\iff\forall v\in V\setminus Z:\ Av\bmod Z\not\propto v\bmod Z ,$$
i.e. the map $\Psi(v)=Av\bmod Z$ has no direction proportional to $\iota(v\bmod Z)$. We could neither construct
such an example nor prove impossibility. Our attempts to build one always forced $V=\ker C$, which in turn
forced trivial functional observability.

### 4.4 Where the common roots come from

The common roots of the maximal minors split into two kinds:
- **structural**: $(\lambda_0I-A)v=0$ with $v\in V$ (an eigenvalue of $A|_V$); independent of $Z$;
- **coupling**: the corresponding kernel vector has a nonzero $Z$-component; these roots depend on $Z$
  (hence on $\Theta$) and are genuinely generalised eigenvalues.

In the P2 example at $q=4$ all four roots are coupling type ($-1.93\pm0.36i$, $-1.52\pm0.72i$; the spectrum of
$A$ is only $\{-2,-1\}$). In a diagonal example the root is structural ($\lambda=3$). Consequently $(S)$ can
never be checked on the spectrum of $A$ alone.

### 4.5 An order-spectrum conjecture (conjecture, with evidence)

**Conjecture.** Under functional observability,
$$\text{feasible orders}=\{n_0-p\}\cup\{q:\ d\le p,\ q\ne n-r_1\}.$$
Equivalently: the terminal order is always feasible (P2, Theorem 7; we re-verified 40/40); for $d\le p$ every
order other than $q=n-r_1$ is feasible; and thin orders ($d>p$) are expected to be all-bad except the terminal
one.

**Evidence.** P2's example (predicts $\{5\}$, matches $\nu_{\min}=5$); the R15 example (predicts $\{1\}$, matches);
53/53 random order-by-order agreements; a nilpotent-unobservable-block family exhaustively enumerated over all
orders (4/4); a 675-point thin-layer search with no counterexample; a 38-point safe re-search with no counterexample.

We regard this as an empirical law, not a theorem. The missing piece is the thin-layer statement in the case
$AV\not\subseteq V+Z$ (§4.3).

---

## 5. Phase III: the hardness direction (skeleton only)

Following your two-stage advice:

**Stage 1 (abstract pencil).** Two maximal minors $f_1=\lambda+a(\Theta)$, $f_2=\lambda b(\Theta)+c(\Theta)$ have
a common root iff $c(\Theta)=a(\Theta)b(\Theta)$ — a bilinear equation, i.e. a usable encoding primitive.

**Stage 2 (realisability).** Any pencil of the form $\lambda[V\mid0]+[B\mid Z]$ is realisable as
$[(\lambda I-A)V\mid Z]$: choose $A$ with $AV=B$ (always solvable for $V$ of full column rank). What we cannot
yet control is the pair $(C,L_0)$ that pins $V=\ker[C;CA]$ and $Z=\ker[C;L_0]$.

**Partial structure.** $Z\subseteq V\iff\operatorname{rank}[C;CA;L_0]=\operatorname{rank}[C;L_0]$ (verified
300/300). When $Z\subseteq V$, condition $(A)$ is *equivalent* to $A$-invariance of $Z$ (proved); and the
thin-layer theorem above then applies. For $d>p$ there is no top stratum at all
($\operatorname{rank}(CAZ)\le p<d$), so $(A)$ is a thin condition everywhere — random sampling never meets it,
and any hardness gadget must construct $(A)$-points explicitly.

We are not yet in a position to claim a reduction. The missing ingredient is a construction of $(A)$-points at
thin, non-terminal orders.

---

## 6. What we got wrong (retracted or refuted)

We think it is important to list these; they are all documented with counterexample scripts.

- **R13.** We claimed $h=n-p\Rightarrow(S)$ fails and hence feasibility requires $h<n-p$. **False** for wide
  pencils: an explicit $n=5$ instance with $h=n-p$, $N_c=5>h$ satisfies $(S)$. The theorem survives only in the
  square case.
- **R14.** We claimed the complement position is the **only** spectral obstruction. **False**: an instance with
  $Z\subseteq V$, $A$-invariant, not complement, fails $(S)$. (Its instances are not functionally observable,
  which is why it does not contradict P2.)
- **R15.** The analogous statement under functional observability is also **false**: an $n=5$ functionally
  observable instance with $q_{\min}=n_0-p=1$ in which every intermediate order is all-bad, and the failures are
  not complement positions.
- **R16 (retracted).** We reported a counterexample to the order conjecture ($q=n-r_1$ feasible). It was an
  artefact of a **row/column action error**: we tested $A$-invariance with $v^{\mathsf T}A$ instead of $Av$.
  Re-checked with column action, $(A)$ fails for that instance; a corrected re-search (200 points) finds no
  counterexample. We have since added a direction assertion (`apply_col`) at the entry of the spectral tool.

A related process lesson: sampling $(S)$ on finitely many real $\lambda$ produces spurious "passes" (the common
roots can be complex); all our $(S)$ decisions now go through an exact maximal-minor gcd over $\mathbb Q[\lambda]$.

---

## 7. Questions

**Q1.** Is the order-spectrum conjecture plausible, and is there a known structural theorem in the
functional-observer literature that would imply (or contradict) it? Our obstruction at $q=n-r_1$ is an algebraic
one; we would like to know whether it is visible in P2's framework (e.g. through their Theorem 7/9).

**Q2.** For the open case $AV\not\subseteq V+Z$: the criterion is that $\Psi(v)=Av\bmod Z$ has no direction
proportional to $\iota(v\bmod Z)$. Is such a configuration possible under functional observability? We can
neither build one nor exclude it. A pointer to a known example (or a structural reason) would settle the
conjecture.

**Q3.** For Phase III, is the two-stage plan right? Specifically: is there a known $\exists\mathbb R$-hardness
result for constraints of the form "all maximal minors of a matrix pencil share a root", i.e. a rank-drop
condition as opposed to a Hurwitz-type open condition? Our Stage 1 gives bilinear primitives; we do not know
whether they are expressive enough once the $(C,L_0)$ pinning is imposed.

**Q4.** On Lemma 2 (stratified closedness): is this the formulation you had in mind as the hypothesis for the
generic-point argument? We have not tried to make the generic-point reduction effective (your §4.2 warning);
we would be glad to know whether you consider the stratified version the right target.

**Q5.** Does Theorem A (complement obstruction) already follow from something in P2 that we have missed? It
would be reassuring to know whether the obstruction is "new" or simply the negation of their spectral condition
in the square case.

---

## 8. Summary of the state

| Item | Grade |
|---|---|
| $\mathrm{DEC}$-$\Theta\in\exists\mathbb R$ (Phase I) | proved |
| Complement obstruction (Theorem A) | proved |
| Top stratum: $V\cap Z=0$, $h=N_c$; failure $\iff q=n-r_1$ | proved ($\Rightarrow$) + verified ($\Leftarrow$) |
| Thin layers with $AV\subseteq V+Z$: failure | proved |
| Thin layers with $AV\not\subseteq V+Z$ | **open** |
| Order-spectrum conjecture | conjecture (6 kinds of evidence) |
| Hardness | skeleton only |
| $q1$ | still open |

The single most valuable next step, in our view, is Q2: if the thin-layer case can be settled one way or the
other, the order spectrum becomes either a theorem or a refuted conjecture, and we would know whether the
remaining complexity question is about a single blocked order or about a thin algebraic locus.
