# Minimum-order functional observers: status report and four corrections

**Author:** maintainer of the MIN-ROWS / q1 project (an independent re-derivation attempt).
**Date:** 2026-11-01.
**Purpose:** after the 2026-11-01 internal handover, to report what changed, to submit four corrections to your judgement,
and to ask for advice on the one question that remains. This document is self-contained: no links, all notation defined.
It supersedes the status report of 2026-10-30 where the two disagree.

> **Superseded (2026-11-01, v2).** The quotient-dimension statement in §1 (the role of \(h-s\) versus \(r+t\)) and the
> C2/C3 definitions are corrected in `REPORT_FOR_EXPERT_2026-11-01_v2_EN.md` in this directory. The \(q_{\min}=5\)
> retraction of §4 is confirmed by the reviewer (Q1). This v1 is preserved as the reviewed draft.

---

## 0. Summary

The problem and **q1** are as in the 2026-10-30 report: given $(A,C,L_0)$, find the smallest $q$ such that an
augmentation $\mathcal L=[L_0;R]$ of $q$ rows satisfies

$$(5a)\ \operatorname{rank}[\mathcal L A;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal L A;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\quad\forall\lambda\in\mathbb C .$$

The two 2026 Fernando preprints (P1, P2) settle existence, the order spectrum, per-order necessary-and-sufficient
conditions and construction; neither gives a complexity statement. Our position is unchanged: the only open part of q1
is the **complexity of the fixed-order decision problem** (called $\mathrm{DEC}(q)$ below). We know
$\mathrm{DEC}(q)\in\exists\mathbb R$ with $O(n^3)$ variables and degree $\le n$; we do not know whether it is in P,
NP-hard, or $\exists\mathbb R$-complete.

Since the 2026-10-30 report we ran five internal branches and then a handover audit. While preparing this report we
found **four corrections**, of which the first is serious:

**(C1) Our claim "the second instance has $q_{\min}=5$" is false.** A three-line argument shows that for this instance
$(5b)$ fails at $\lambda=1$ for **every** $\mathcal L$, of any order. The instance has no solution at all
($q_{\min}=\infty$). We retract the claim; the details and the exact certificate are in §4. This also means that, at present,
we have **no verified finite $q_{\min}$ computation of our own**; the only finite examples are those of P1/P2.

**(C2) The linear coefficient criterion is necessary, not sufficient.** Our handover wrote "$r\ge2$: only sufficient";
the direction is reversed. The *exact* criterion (decomposability **and** admissibility) is sufficient, and is
necessary-and-sufficient exactly when $q=t$. The *linear relaxation* $a_0\notin\operatorname{span}\{a_j\}$ is necessary
for the exact criterion and can produce false positives (this is the G3 obstruction). Details and the corrected matrix are in §5.

**(C3) The 58 G3 examples are all outside the $q=t$ domain.** The five-branch report used them to argue "$r\ge2$: only
sufficient", but all 58 satisfy $q\ne t$; the $q=t$ evidence (trial60 and the second instance at $q=2,3$) is in a
**disjoint** domain. The two evidence sets cannot be compared, and the $q=t$ domain for $r\ge2$ is untested. Details in §6.

**(C4) A code object that several scripts used as "the criterion" is not the object verified in the determinant identity.**
`coeff_forms_of_S` has four duplicated definitions, contradictory status lines, and no domain guard; it computes an
$m$-row truncated object, not the full-row §41 object. This is a code/documentation bug, not a mathematical result, but it
means the 58-case study measured a different criterion. Two dimension identities in the same documents are also typos
($r+t=w-q$ and $r=w-v$; correct forms in §7).

**What we ask from you** (details in §9):

1. check the $q_{\min}=5$ disproof and, if correct, confirm that it must be retracted;
2. check the criterion matrix and the necessary/sufficient direction in §5;
3. tell us whether the remaining $\exists U$ problem (a linear section of a Grassmannian, with a decomposability condition)
   is known, polynomial, or $\exists\mathbb R$-hard, and point us to the relevant literature;
4. advise whether the project should attack hardness or an algorithm, and whether the $q=t$ order is the right target
   at all (the generic order has $q\ne t$).

---

## 1. Problem and the $Z$-formulation

Let $A\in\mathbb C^{n\times n}$, $C\in\mathbb C^{p\times n}$ of full row rank, and $L_0\in\mathbb C^{r_0\times n}$.
$\mathcal L=[L_0;R]$ has $q$ rows. Define

$$V=\ker[C;CA],\qquad W=\ker C,\qquad H=\ker[C;L_0],\qquad d=n-p-q .$$

For a feasible $\mathcal L$ of rank $q$ with $[C;\mathcal L]$ of full row rank, put $Z=\ker[C;\mathcal L]$;
then $\dim Z=d$, $Z\subseteq H$, and $S:=Z\cap V$. The two conditions become (we use the same letters as P1/P2):

$$(A)\quad \operatorname{rank}[Z\mid AZR_Z]=d,\quad \operatorname{im}R_Z=\ker(CAZ)
\qquad\Longleftrightarrow\qquad A(S)\subseteq Z,$$
$$(S)\quad \operatorname{rank}\big[(\lambda I-A)V\ \big|\ Z\big]=\operatorname{rank}[V\mid Z]\quad\forall\lambda\in\mathbb C .$$

For $(A)$: since $Z\subseteq W=\ker C$, $\ker(CAZ)=Z\cap V=S$, so the rank condition says exactly that $A$ maps $S$ into
$Z$; the converse uses $A(S)\subseteq V\subseteq W$ and $\ker\mathcal L\cap W=Z$. For $(S)$: the matrix is the pencil
$P_\Theta(\lambda)=[(\lambda I-A)V\mid Z]$; its rank is $h=\dim(V+Z)$.

$$\boxed{\ \mathrm{DEC}(q):\quad \exists Z\subseteq H,\ \dim Z=d,\ \text{such that }(A)\wedge(S)\ }$$

is equivalent to the existence of an order-$q$ observer; $q=w-d$ with $w=\dim W=n-p$. This is the same quantifier as
P2's $\exists Z$ (P2 Thm 5) and as our earlier $\exists(\mathcal U,\mathcal H)$.

For the fixed-$S$ analysis we quotient by $S$. Let

$$E=H/S,\qquad m=\dim E=h-s,\qquad r=d-s,\qquad t=v-s,\qquad w_m=w-s,$$

where $v=\dim V$, $s=\dim S$. A subspace $U\in\operatorname{Gr}(r,E)$ is **admissible** if
$T_S\subseteq U$ and $U\cap B=0$, where $T_S=(A(S)+S)/S$ and $B=G/S$, $G=V\cap H$. The pencil in the quotient is
$P(\lambda)=(A-\lambda I)|_{V/S}$, of size $w_m\times t$. For $q=t$ one has $r+t=w_m$ and the matrix $[U\mid P(\lambda)]$
is square; for $q\ne t$ it is not.

The two pencils used below are therefore:

- the **full pencil** $P_\Theta(\lambda)=[(\lambda I-A)V\mid Z]$ ($n$ rows, $h\times h$ maximal minors);
- the **quotient pencil** $[U\mid P(\lambda)]$ ($w_m$ rows, $r+t$ columns), obtained after factoring $S$; its relevant
  rank is $h-s$, and $h-s=w_m$ exactly when $q=t$.

This bookkeeping matters: the square condition for the single determinant is $r+t=w_m$, which is equivalent to $q=t$
(proof: $r+t=w-q+v-2s=w-s\iff q=v-s=t$). The earlier internal formula "$r+t=w-q$" is false (counterexample in §7).

---

## 2. What is settled, and what we retract

### 2.1 Settled by the literature (we do not re-prove)

P1 (arXiv:2609.33615) and P2 (arXiv:2609.37992):

- $q_0=\sum_j\eta_j$ is the smallest order at which $(A)$ is satisfiable, and is polynomial-time computable;
- $(A)$ is satisfiable at every order in $[q_0,n_0-p]$ (P2 Thm 2);
- at a fixed order $q$, an observer exists iff $\exists Z$ satisfying (8a)(8b)(8c) (P2 Thm 5), equivalently a chart
  $Z_I(\Theta)$ satisfying (14a)(14b) (P2 Thm 6);
- the order spectrum $\Sigma_{FO}\subseteq[q_0,n_0-p]$, $\nu_{\min}=\min\Sigma_{FO}$ (P2 Thm 9);
- no complexity statement anywhere.

### 2.2 Verified by us (with levels)

| result | level |
|---|---|
| $(A)$ and $(S)$ are independent; the old coefficient/minor criteria only test $(S)$ (except the `check_Z` path, which tests both) | exact + Lean witness |
| square condition $q=t$; single determinant only then equals "all maximal minors" | exact |
| $\det[U\mid P(\lambda)]=\sum_j\lambda^j\langle a_j,p_U\rangle$ (full-row version, $r\le3$) | exact, 8/8 in five runs |
| $r=1$, $q=t$: coefficient criterion agrees with the direct test on an instance with a True point (trial60: 4/24) | exact |
| second instance $q_{\min}=5$ | **retracted, see §4** |
| $\mathrm{DEC}(q)\in\exists\mathbb R$ (chart-free, $O(n^3)$ variables, degree $\le n$) | paper + partial Lean |
| 16 Lean files (structural lemmas and single-instance witnesses) | Lean, all exit 0 |

**Important:** none of our *criteria* is Lean-verified. The 16 Lean files cover structure (rank identities, quotient
dimensions) and one or two witness matrices; they do not formalise the criterion matrix of §5. We do not claim otherwise.

---

## 3. What the five branches did (2026-11-01), in one paragraph each

**Branch 1 (criterion chain).** Verified that the old A2 criteria (coefficient space, minors) test only $(S)$, not
$(A)$; produced the c282 counterexample (four "$(S)$-feasible lines" that fail $(A)$) and a Lean witness for the $(A)$
condition of R17. On R17 at $q=3$, over 26 lattice points: $(A)$ holds 24, $(S)$ 14, both 12 (a non-empty "ground check").

**Branch 2 (Bézout).** $\gcd(f_1,\dots,f_N)=1\iff\exists g_i:\sum g_if_i=1$; first non-trivial certificate with $N=4$,
$\deg g_i=1$; feasibility set constructible (not automatically open).

**Branch 3 (Lean).** `finrank_map_mkQ_add`: $\dim\phi(S)=\dim(A(S)+G)-\dim G$; the full semantic identity is blocked by
type bookkeeping, not mathematics.

**Branch 4 (Smith/adapted basis).** The applicable condition is $q=t$; the determinant identity holds for $r=1,2,3$ on
the full-row matrix; for $r=1$, $q=t$, the criterion has a True point (trial60: 24 admissible $u$, 4 direct feasible,
4 criterion feasible, 0 mismatch).

**Branch 5 ($D_{\rm adm}(K_S)$ vs $K_S$).** In 58 random (instance,$S$) pairs with $r=2$, found $D_{\rm adm}\subsetneq K_S$
with $D_{\rm adm}=0$ while $K_S\ne0$. This was read as "G3 is real". The audit found that all 58 pairs have $q\ne t$
(§6), so the reading needs qualification.

The handover audit then confirmed three points: the 58 cases are all $q\ne t$; `coeff_forms_of_S` is not the §41 object;
and $(A)$ is not a "bottleneck" (it is already constraint 4 of the $\exists\mathbb R$ encoding and (8a) of P2 Thm 5).

---

## 4. Correction C1: the second instance has no solution ($q_{\min}=\infty$)

This is the most serious finding. We state the instance, the three-line proof, and the exact check.

### 4.1 The instance

$n=6$, $p=1$, $C=e_0^{\mathsf T}$, $L_0=e_1^{\mathsf T}$, and

$$A e_5=e_0,\qquad A e_i=e_i\ (i=1,2,3,4),\qquad A e_0=0 .$$

(Equivalently $A_{0,5}=1$, $A_{1,1}=A_{2,2}=A_{3,3}=A_{4,4}=1$, all other entries zero.) Then

$$CA=e_5^{\mathsf T},\qquad V=\ker[C;CA]=\operatorname{span}\{e_1,e_2,e_3,e_4\}.$$

### 4.2 The proof

At $\lambda=1$, $(I-A)e_i=0$ for $i=1,2,3,4$. For **any** $\mathcal L=[L_0;R]$, and for each $i=1,\dots,4$,

$$C e_i=0,\qquad CA e_i=0,\qquad (I-A)e_i=0\ \Longrightarrow\ (\mathcal L-\mathcal L A)e_i=0 .$$

Hence $e_1,\dots,e_4$ lie in the kernel of $[\mathcal L-\mathcal L A;CA;C]$, so

$$\operatorname{rank}[\mathcal L-\mathcal L A;CA;C]\le 6-4=2 .$$

On the other hand $\mathcal L$ contains the row $L_0=e_1^{\mathsf T}$, and $CA=e_5^{\mathsf T}$, $C=e_0^{\mathsf T}$ are
independent rows, so

$$\operatorname{rank}[\mathcal L;CA;C]\ge \operatorname{rank}[e_1;e_5;e_0]=3 .$$

Therefore $(5b)$ fails at $\lambda=1$ for every $\mathcal L$, of every order. The instance has no observer at all:
$q_{\min}=\infty$.

### 4.3 Exact check and the rank-barrier cross-check

With the explicit full-row-rank $\mathcal L$ of $q=5$ rows used in the certificate script (and $[\mathcal L;C]$ invertible):

```
rank[L;CA;C]          = 6
rank[L-LA;CA;C] at 1  = 2
```

and the full-pencil spectral gcd for $Z=0$ (i.e. $d=0$) is

$$\gcd=(x-1)^4 .$$

The project's own rank barrier gives the same conclusion independently: with
$\mathcal J=\operatorname{row}[C;CA]=\operatorname{span}\{e_0,e_5\}$ and $\pi:\mathbb C^n\to\mathbb C^n/\mathcal J$,
one has $(\lambda I-A)\mathbb C^n=\mathcal J$ at $\lambda=1$, hence $r(1)=\dim\pi((\lambda I-A)\mathbb C^n)=0$,
while $\pi(L_0)=\pi(e_1)\ne0$ forces $\rho=\dim\pi(\mathcal V)\ge1$ for every feasible $\mathcal L$.
The barrier $\rho\le\min_\lambda r(\lambda)$ is violated; no solution.

### 4.4 What is retracted

Until this report, the internal documents (STATUS 2026-11-01, A2 §32.5, the archived handover, and
`workspace/项目梳理_2026-11-01.md`) stated:

> "$q=5$ ($d=0$): $Z=0$, $(5a)(5b)$ trivially hold, hence the second instance has $q_{\min}=5$."

The premise is false: $(5b)$ is not trivial at eigenvalues of $A$ with eigenvectors in $V$. The instance is the
opposite kind of example: a **no-solution certificate**, already covered by the rank barrier. The "$q\le4$" search is
consistent with this, but it is not the reason; it was also incomplete for $q=2,3$ (some $s$ not swept), which is now
moot because no order can work. We retract $q_{\min}=5$ and, with it, the statement that this was the project's only
concrete finite $q_{\min}$ computation. The internal lines are not edited in this report (they are part of the record);
we will add the retraction markers to STATUS and A2 once you confirm the argument.

The exact certificate (the rank table and the gcd $(x-1)^4$) is reproducible with the commands in §10.

---

## 5. Correction C2: the criterion matrix, and the reversed direction

### 5.1 The objects

Fix $S$ (or, equivalently, work over $E=H/S$). Let $K=\bigcap_{j\ge1}\ker a_j\subseteq\Lambda^r E$ be the linear space
defined by the $\lambda$-coefficients of the determinant, and let

$$X_S=\{p_U:\ U\in\operatorname{Gr}(r,E),\ T_S\subseteq U,\ U\cap B=0\}$$

be the admissible Plücker locus (a locally closed subset of $\Lambda^r E$). Let
$D_{\rm adm}(K)$ be the span of the decomposable points of $X_S\cap K$; for $r=1$, every nonzero vector of $E$ is
decomposable, so decomposability is automatic.

### 5.2 The matrix

| # | criterion | domain | relation to $(S)$ | evidence |
|---|---|---|---|---|
| C0 | gcd of **all** $(r+t)$-minors of $[U\mid P(\lambda)]$ is a nonzero constant | any $q$ | **iff** | B.1 / A2 §27; fixed-$U$ test |
| C1 | exact: $X_S\cap K\cap\{a_0\ne0\}\ne\varnothing$ (decomposable + admissible + $a_j=0$, $a_0\ne0$) | $q=t$ | **iff** | det identity + $q=t$ |
| C1 | same | $q\ne t$ | **sufficient, not necessary** | one constant maximal minor |
| C2 | linear over $K$: $a_0\notin\operatorname{span}\{a_j\}$ (i.e. $K\cap\{a_0\ne0\}\ne\varnothing$), no admissibility/decomposability | any | **necessary for C1** (hence for $(S)$ when $q=t$); **not sufficient**; for $q\ne t$ not necessary for $(S)$ | $K^\perp=\operatorname{span}\{a_j\}$ |
| C3 | linear over $X_S$: $X_S\cap K\cap\{a_0\ne0\}\ne\varnothing$, admissibility checked, decomposability not | $q=t$, $r=1$ | **iff** | every 1-vector decomposable |
| C3 | same | $q=t$, $r\ge2$ | **necessary for C1; not sufficient** (false positives = G3) | $D_{\rm adm}\subsetneq K$ |

### 5.3 The direction correction

The handover says "$r=1$: criterion iff; $r\ge2$: criterion only sufficient". That is **reversed** for C2/C3.
The correct implication chain is

$$\text{C1}\ \Longrightarrow\ a_0|_K\ne0\ \Longleftrightarrow\ \text{C2},$$

so C2/C3 are **necessary** for the exact criterion. They are not sufficient: a witness $p\in K$ with $a_0(p)\ne0$
need not be decomposable or admissible, and then there is no $U$. This is exactly the G3 phenomenon of your QA25 reply:
the linear criterion is valid iff $D_{\rm adm}(K)=K$; when $D_{\rm adm}\subsetneq K$, it can say "yes" when the exact
criterion says "no", i.e. it has **false positives**, which is a failure of sufficiency, not of necessity.

Practical consequence: C2/C3 can only be used to **rule out** the exact criterion (if they fail); they cannot be used
to **assert** $(S)$. Moreover, when $q\ne t$, even the exact criterion C1 is only sufficient (another maximal minor may
certify $(S)$), so "C2 fails" does not rule out $(S)$ either. The project's $q_{\min}=5$ did not use C2 (it used the
full `check_Z`), so this correction does not affect that claim — which is independently false by §4.

### 5.4 The exact criterion is a quadratic feasibility problem

For $q=t$, C1 is the system, in the Plücker coordinates $p_U\in\Lambda^r E$:

$$\text{Plücker quadrics}(p_U)=0,\qquad p_U\in K\ (\text{linear}),\qquad
T_S\subseteq U\ (\text{linear}),\qquad U\cap B=0\ (\text{open}),\qquad a_0(p_U)\ne0\ (\text{linear}).$$

Thus C1 is an $\exists\mathbb R$ formula with quadratic equations and linear (in)equalities. For fixed $U$ it is a
polynomial test (a single determinant constant); the difficulty is the quantifier over $U$. This is the object whose
complexity is q1.

---

## 6. Correction C3: the 58 cases are all $q\ne t$; the domains are disjoint

We reran the branch-5 generator (`c300_g3_check.py`, seed 20261101, $s=1$, $r=2$, $q=w-3$, $h-v\ge2$). It produces
**29 instances / 58 (instance,$S$) pairs**; for all 58:

$$m=r+t,\qquad q\ne t,\qquad h\ne w .$$

The algebra: $m=h-s$, $r=w-q-s$, $t=v-s$. Then

$$m=r+t\iff q=w-h+v-s;\qquad q=t\iff q=v-s .$$

Hence, **given $q=t$**, $m=r+t\iff h=w$, i.e. $H=W$ (the degenerate case $L_0\subseteq\operatorname{row}C$).
Therefore the §33 "$m$-row" object and the §40 "square" object coincide only in the degenerate case. The two evidence
sets are in disjoint domains:

| evidence | instances | $q=t$? | $m=r+t$? | $a_j$ object | what it can show |
|---|---|---|---|---|---|
| branch 4, $r=1$ | trial60; second instance $q=2,3$ | yes | no | full rows ($w_m$) | C1 iff for $r=1$, $q=t$ |
| branch 5, $r=2$ | 58 pairs | **no** | yes | $m$ rows (truncated) | $D_{\rm adm}\subsetneq K$ in the $q\ne t$ domain |

Consequently the "$r=1$ vs $r\ge2$" contrast is confounded with "$q=t$ vs $q\ne t$". The $q=t$, $r\ge2$ case — the one
that matters for C1 — has not been tested. The 58-case result is not evidence about C1; it is evidence about the
truncated $m$-row object, which the §40 correction already identified as the wrong object for $q\ne t$.

---

## 7. Correction C4: the code object, and two dimension typos

### 7.1 `coeff_forms_of_S` is not the §41 object

In `tools/verification/coeff_of_S.py`:

- the header says "status: unfinished"; the tail redefines the same function as "main entry, completed";
- four functions are defined twice (`coeff_forms_of_S`, `feasible_by_minors`, `hquot_rows`, `_to_WScorr`), the later
  definition silently overriding the earlier one;
- the live version has no domain guard: it calls `coeff_space.coeff_forms([P0,P1], m, r)`, which requires $t=m-r$;
  if $m>r+t$ it raises, and if $m<r+t$ it silently reads only the first $q=m-r$ columns.

For the second instance at $q=2$, $s=2$ ($m=2<r+t=3$), the function returns 2 coefficients $a_j$ of length 2, and the
resulting polynomial is identically zero on our sample; the full-row version returns 3 coefficients of length 3 and a
nonzero polynomial. So it is not the object of the verified identity. The callers are `c296`, `c297`, `c299`, `c300`;
the §41 verification scripts (`verify_det_identity*`, `verify_criterion_square_r1`) use the full-row version directly.
This is a code bug; no mathematical conclusion should rely on the 58-case $K_S$ until it is rerun with the full-row object.

### 7.2 Dimension typos

- A2 §40.1 and branch 4 write $r+t=w-q$. Counterexample c282: $w=6,q=4,s=1$ gives $w-q=2$, while $r+t=1+3=4$.
  The correct identity is $r+t=w-q+v-2s$; the equivalence $r+t=w-s\iff q=t$ is correct.
- A2 §41.8 and branch 4 write $r=w-v$. Counterexample c282: $r=1$ but $w-v=6-4=2$. The correct statement is
  $r\le w-v\le p$.
- The letter $d$ has two meanings in the project: the old $d=\dim X=n-\operatorname{rank}[C;CA]$ (docs/00) and the new
  $d=\dim Z=n-p-q$ (A2 §9 and the scripts). For R17 they are 4 and 3. Any future text must disambiguate.

These are documentation fixes; they do not change the criterion matrix, but they have already caused confusion in the
handover.

---

## 8. What is genuinely open now

### 8.1 The target

$$\boxed{\ \text{the exact complexity of }\mathrm{DEC}(q)\text{ (fixed }q\text{): P, NP-hard, or }\exists\mathbb R\text{-complete?}\ }$$

We know $\mathrm{DEC}(q)\in\exists\mathbb R$ via the chart-free encoding ($O(n^3)$ variables, degree $\le n$). We do not
know a lower bound or a polynomial algorithm.

### 8.2 The fixed-$U$ test is not the issue

For fixed $Z$ (or fixed $U$), $(S)$ is a rank condition on a polynomial pencil; the gcd of the maximal minors is a
determinantal divisor and can be computed by a Smith normal form over $\mathbb C[\lambda]$ in polynomial time in the
input size and degree (we believe; our implementation enumerates minors, which is exponential, but that is an
implementation choice). If this is right, the hardness of q1 is entirely in the **quantifier** $\exists U$ (or
$\exists Z$), not in the fixed-$U$ test. We would like your confirmation and, if possible, a reference for the
polynomial-time rank/gcd test on polynomial matrices of this shape.

### 8.3 The $\exists U$ problem

For $q=t$, C1 is: does the linear section $X_S\cap K$ of $\operatorname{Gr}(r,E)$ contain a point with $a_0\ne0$?
Equivalently, does a linear subspace $K\subset\Lambda^r E$ contain a decomposable tensor that also satisfies the linear
conditions $T_S\subseteq U$, $U\cap B=0$? For $r=1$ this is linear algebra. For $r=2$ the Plücker ideal is generated by
quadrics (one per 4-subset); for $r\ge3$ there are more. This is a quadratic feasibility problem over $\mathbb C$
(or a real quadratic system after splitting into real and imaginary parts).

For $q\ne t$, C0 is the same quantifier with "gcd of all maximal minors" in place of the single determinant.

### 8.4 The $q=t$ versus $q\ne t$ question

$q=t$ is one order (the square case). For a generic order $q\ne t$, the correct criterion is C0, not C1. If the
"generic" q1 instance has $q\ne t$, then the coefficient criterion C1 is not the target; the gcd-of-minors criterion C0
is. This changes which quantifier we should attack. Your view would be valuable.

### 8.5 P2 Thm 5 and $(A)$

We read P2 Thm 5 as containing $(A)$ as (8a) and $(S)$ as (8b)(8c); if that is right, our $(A)$ correction is internal
(the old project criteria omitted $(A)$; P2 did not). If P2's (8a) is something else, the $(A)$ gap is more serious.
Please confirm.

---

## 9. Questions

**Q1 (the $q_{\min}=5$ disproof).** Is the argument of §4.2 correct? It uses only: $C e_i=CA e_i=(I-A)e_i=0$ for
$i=1,\dots,4$, and the three independent rows $e_1,e_5,e_0$ in $[\mathcal L;CA;C]$. If correct, do you agree that the
second instance has no solution and that the claim $q_{\min}=5$ must be retracted? (The rank barrier gives the same
answer: $\rho\ge1$, $\min_\lambda r(\lambda)=0$.)

**Q2 (the direction).** Do you agree that C2/C3 are **necessary** for the exact criterion C1, not sufficient, and that
our handover's "$r\ge2$: only sufficient" is reversed? Is the criterion matrix of §5.2 the right way to state the
four objects?

**Q3 (fixed-$U$ test).** Is the fixed-$U$ $(S)$-test polynomial via Smith normal form, so that the hardness of q1 is
entirely in $\exists U$? If not, what is the right complexity statement for the fixed-$U$ test?

**Q4 (the $\exists U$ problem).** Is the problem "a linear section of $\operatorname{Gr}(r,E)$ meets a linear subspace
$K\subset\Lambda^r E$ in a decomposable tensor with $a_0\ne0$" known? Is it polynomial for $r=2$ (a quadric section),
and is it $\exists\mathbb R$-hard for $r\ge3$? We would be grateful for any pointer: linear sections of Grassmannians,
decomposable tensors in a subspace, rank-one tensors, quadratic feasibility over $\mathbb C$.

**Q5 (P2 Thm 5).** Is (8a) exactly $(A)$ and (8b)(8c) exactly $(S)$? If yes, our correction is internal; if not, we
have a real gap between our $Z$-formulation and P2.

**Q6 (strategy).** Given the corrections, would you attack hardness (an $\exists\mathbb R$-hardness reduction from
quadratic feasibility) or an algorithm (exploit the special $K_S$ produced by the observer construction)? And is the
$q=t$ order the right domain for q1, or should we work with the generic $q\ne t$ and the gcd criterion C0?

**Q7 (the $d=0$ convention).** The second instance shows that $q=w$ ($d=0$) is not automatically feasible: $(5b)$ can
fail at eigenvalues of $A$ with eigenvectors in $V$. In general, is there a clean statement of when the $d=0$ boundary
is feasible? (This is now mostly a sanity condition, since the instance is infeasible anyway.)

---

## 10. Reproduction and limitations

### 10.1 Reproduction (exact arithmetic, no external libraries)

```
python proof/layer_program/c259_chartfree_full.py        # R17 left-inverse certificate
python proof/layer_program/c264_general_check.py         # second instance: 10 structural checks
python workspace/A3_basefamily/scripts/a3_groundcheck_r17.py
python workspace/A3_basefamily/scripts/a2_condition_A.py
python workspace/A3_basefamily/scripts/verify_det_identity.py
python workspace/A3_basefamily/scripts/verify_det_identity_r2.py
python workspace/A3_basefamily/scripts/verify_det_identity_r3.py
python workspace/A3_basefamily/scripts/verify_criterion_square_r1.py
python workspace/review_2026-11-01/check_handover2.py    # the 58-case and coeff_forms_of_S audit
python workspace/review_2026-11-01/check_qmin5.py        # the q_min=5 disproof (ranks, gcd, barrier)
```

The $q_{\min}=5$ disproof is a three-line hand computation; `check_qmin5.py` prints and **asserts** the rank table of
§4.3, the full-pencil gcd $(x-1)^4$ for $Z=0$, and the rank-barrier values $r(1)=0$, $\dim\pi(L_0)=1$.

### 10.2 Limitations

1. The $q_{\min}=5$ disproof is ours; it has not been reviewed by anyone else. It is elementary, but please check it.
2. The 16 Lean files are structural; no criterion is Lean-verified.
3. The 58-case study is one parameter regime ($s=1$, $r=2$, $q=w-3$), and it used the truncated object; the full-row
   rerun is not done.
4. The exact criterion C1 is stated for $q=t$; the quotient bookkeeping ($S\subseteq V\cap Z$, $h-s=w_m$) is the point
   most likely to hide an error. We have verified it on the examples, not in general.
5. We did not read P1/P2 in full; the literature summary is from the project's 2026-10-30 note and the abstracts.
6. We have not run the full test matrix of your QA25 reply ((2,4), (2,5), $T_S=0$, $B=0$, both); that is the next
   experiment if the criterion matrix is accepted.

---

*We would be grateful for a judgement on Q1 and Q2 in particular: if the $q_{\min}=5$ claim is indeed false, the
project's empirical base is much thinner than we reported on 2026-10-30, and the priority should shift to the
criterion matrix and the $\exists U$ complexity question. Any pointer to the Grassmannian/decomposable-tensor
literature would directly change our plan.*
