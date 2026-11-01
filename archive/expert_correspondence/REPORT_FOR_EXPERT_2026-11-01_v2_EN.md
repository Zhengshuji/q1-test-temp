# Revised mathematical specification (v2) — response to the 2026-11-01 review

**Author:** maintainer of the MIN-ROWS / q1 project.
**Date:** 2026-11-01 (v2).
**Relation to v1:** this document supersedes `REPORT_FOR_EXPERT_2026-11-01_EN.md` on (i) the quotient dimensions,
(ii) the C2/C3 definitions, and (iii) the retraction action. V1 is preserved as the reviewed draft. The two documents
should be read together: v1 contains the audit narrative; v2 is the corrected specification the review asked for.

**What this document is:** a self-contained mathematical specification of the fixed-order decision problem, the
quotient equivalence theorem, and the exact/relaxed criteria. It adopts the reviewer's corrections and does not
re-ask the questions the reviewer answered.

---

## 0. What we accept, and what changes

1. **Q1 is confirmed.** The alleged \(q_{\min}=5\) example is infeasible. We retract the claim in every current
   document (§4), mark the experiments that used it as invalid for finite-order validation, and keep the proof as a
   permanent no-solution certificate.
2. **The necessary/sufficient direction is confirmed.** The linear relaxation \(a_0\notin\operatorname{span}\{a_j\}\)
   is necessary for the exact decomposable-tensor criterion, not sufficient. The handover's "\(r\ge2\): only
   sufficient" is withdrawn. The definitions of C2/C3 are revised; C3 as stated in v1 is removed because it is not a
   well-defined Plücker object (§3).
3. **The dimension bookkeeping is corrected.** The rank tested by the quotient pencil is \(r+t\), not \(h-s\).
   The statement "\(h-s=w_m\) exactly when \(q=t\)" is false: \(h-s=w_m\iff h=w\), and this is unrelated to \(q=t\).
   The correct square condition is \(r+t=w_m\iff q=t\) (§1).
4. **The quotient equivalence theorem is proved** (§2). It accounts for the quotient by \(S\), the invariance
   \(A(S)\subseteq Z\), and the embedding \(H/S\subseteq W/S\).
5. **The fixed-\(U\) spectral test is polynomial** via determinantal divisors/Smith form, subject to the coefficient
   representation caveat of the review (§5).
6. **The remaining problem is the existential choice of \(U\)**; the \(r=2\) bivector problem is the first nonlinear
   target; no hardness claim is made before the object is fixed (§6).
7. **Roadmap:** the five tasks of the review, in the review's order (§7).

---

## 1. Corrected dimensions

### 1.1 Definitions

\[
W=\ker C,\quad H=\ker[C;L_0],\quad V=\ker[C;CA],\quad Z=\ker[C;\mathcal L],\quad S=Z\cap V,
\]
\[
w=\dim W,\quad h=\dim H,\quad v=\dim V,\quad s=\dim S,\quad d=\dim Z=w-q.
\]

The quotient objects are
\[
E=H/S,\qquad W_m=W/S,\qquad U=Z/S,\qquad \overline V=V/S,
\]
with
\[
m:=\dim E=h-s,\qquad w_m:=\dim W_m=w-s,\qquad r:=\dim U=d-s,\qquad t:=\dim\overline V=v-s.
\]

Because \(Z\cap V=S\), we have \(U\cap\overline V=0\), hence
\[
\dim(U+\overline V)=r+t.
\]

### 1.2 The correct rank and the correct square condition

The quotient pencil is
\[
Q_U(\lambda)=[\,U\mid P(\lambda)\,]\in\mathbb C^{w_m\times(r+t)},\qquad
P(\lambda)=(A-\lambda I)|_{V/S}\ \text{(modulo the }U\text{-ambiguity)}.
\]

The fixed-\(U\) spectral condition is **full column rank**:
\[
\boxed{\ \operatorname{rank}Q_U(\lambda)=r+t\quad\forall\lambda\in\mathbb C.\ }
\]

The matrix is square exactly when
\[
r+t=w_m.
\]
Substituting \(r=w-q-s\), \(t=v-s\), \(w_m=w-s\):
\[
(w-q-s)+(v-s)=w-s\iff q=v-s=t.
\]
Therefore
\[
\boxed{\ r+t=w_m\iff q=t\ }.
\]

**What v1 got wrong.** V1 wrote: "the relevant rank is \(h-s\), and \(h-s=w_m\) exactly when \(q=t\)."
Both halves need correction:

- \(h-s=\dim(H/S)=m\) is the dimension of the **parameter space** in which \(U\) lives; it is **not** the rank of
  \(Q_U\). The rank is \(r+t\).
- \(h-s=w_m\iff h=w\), which is unrelated to \(q=t\). The letter \(h\) in v1 was used once for \(\dim H\) and once for
  \(\dim(V+Z)\); the correct quantity for the full pencil is
  \[
  h_\Theta:=\dim(V+Z)=v+r=s+r+t,
  \]
  and then \(h_\Theta-s=r+t\). The quotient rank is \(h_\Theta-s\), not \(h-s\) with \(h=\dim H\).

This is not cosmetic: it decides which matrix (and which minors) the criterion uses. The corrected table is:

| symbol | meaning | formula |
|---|---|---|
| \(w\) | \(\dim W\) | \(n-p\) |
| \(h\) | \(\dim H\) | |
| \(v\) | \(\dim V\) | |
| \(s\) | \(\dim S\) | |
| \(d\) | \(\dim Z\) | \(w-q\) |
| \(r\) | \(\dim(Z/S)\) | \(d-s\) |
| \(t\) | \(\dim(V/S)\) | \(v-s\) |
| \(m\) | \(\dim(H/S)\) | \(h-s\) |
| \(w_m\) | \(\dim(W/S)\) | \(w-s\) |
| \(h_\Theta\) | \(\dim(V+Z)\) | \(v+r=s+r+t\) |
| \(Q_U\) | quotient pencil | \(w_m\times(r+t)\) |
| required rank | | \(r+t=h_\Theta-s\) |
| square | | \(r+t=w_m\iff q=t\) |

### 1.3 Two examples

| instance | \(n,p\) | \(h\) | \(v\) | \(s\) | \(m\) | \(w_m\) | \(r\) | \(t\) | \(r+t\) | \(q\) | \(q=t\)? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R17, \(q=3\) | 8,2 | 5 | 4 | 2 | 3 | 4 | 1 | 2 | 3 | 3 | no |
| c282, \(q=4\) | 8,2 | 5 | 4 | 1 | 4 | 5 | 1 | 3 | 4 | 4 | no |
| R17, \(q=2\) | 8,2 | 5 | 4 | 2 | 3 | 4 | 2 | 2 | 4 | 2 | yes |
| second, \(q=2\) | 6,1 | 4 | 4 | 2 | 2 | 3 | 1 | 2 | 3 | 2 | yes |

In the square rows \(r+t=w_m\); in the rectangular rows \(r+t\ne w_m\). This separates the two objects cleanly.

---

## 2. Quotient equivalence theorem

**Theorem.** Let \(Z\subseteq H\), \(S=Z\cap V\), \(U=Z/S\), and let \(P(\lambda):V/S\to W/S\) be induced by
\(\lambda I-A\). Assume \(A(S)\subseteq Z\). Then for every \(\lambda\in\mathbb C\),
\[
\operatorname{rank}\big[(\lambda I-A)V\ \big|\ Z\big]=\dim(V+Z)
\quad\Longleftrightarrow\quad
\operatorname{rank}\big[U\mid P(\lambda)\big]=r+t.
\]

**Proof.**

1. Put \(M(\lambda)=[(\lambda I-A)V\mid Z]\), an \(n\times(v+d)\) matrix. Since \(S\subseteq Z\), the columns of \(Z\)
   contain a basis of \(S\); hence \(S\subseteq\operatorname{col}M(\lambda)\), and
   \[
   \operatorname{rank}M(\lambda)=s+\dim\big(\operatorname{col}M(\lambda)/S\big).
   \]

2. Modulo \(S\), the \(Z\)-columns span \(Z/S=U\). The \(V\)-columns, modulo \(S\), span the image of \(P(\lambda)\).
   The lift ambiguity in \(V/S\) is \(v\mapsto v+s\) with \(s\in S\); it changes \((\lambda I-A)v\) by
   \((\lambda I-A)s\). Since \(\lambda S\subseteq S\) and \(A(S)\subseteq Z\), we have
   \((\lambda I-A)s\in S+Z\), whose class modulo \(S\) lies in \(U\). Therefore the class of the \(V\)-columns
   modulo \(S\) is defined only up to columns in \(U\), and the **column space** of \([U\mid P(\lambda)]\) is
   well-defined (independent of the lift). We have
   \[
   \operatorname{col}M(\lambda)/S=\operatorname{col}\big[U\mid P(\lambda)\big].
   \]

3. Because \(V\cap Z=S\), the quotient subspaces \(V/S\) and \(Z/S\) are disjoint, so
   \[
   \dim(V+Z)=\dim S+\dim(V/S)+\dim(Z/S)=s+t+r.
   \]

4. Combining 1–3:
   \[
   \operatorname{rank}M(\lambda)=\dim(V+Z)
   \iff s+\operatorname{rank}[U\mid P(\lambda)]=s+r+t
   \iff \operatorname{rank}[U\mid P(\lambda)]=r+t.
   \]
   \(\square\)

**Corollary (square case).** If \(r+t=w_m\) (equivalently \(q=t\)), then \(Q_U(\lambda)\) is square and the
condition is \(\det Q_U(\lambda)\ne0\) for all \(\lambda\); since \(\det Q_U\) is a polynomial, this is
equivalent to \(\det Q_U\) being a nonzero constant.

**Remark (the letter \(h\)).** The full pencil's rank is \(h_\Theta=\dim(V+Z)=s+r+t\). The quotient rank is
\(h_\Theta-s=r+t\). The parameter-space dimension is \(m=h-s\) with \(h=\dim H\). V1 used \(h\) for both
\(h_\Theta\) and \(\dim H\); the theorem and the table above fix the notation.

---

## 3. Exact and relaxed criteria (C0, C1, C2; C3 removed)

### 3.1 Definitions

Let
\[
K=\bigcap_{j\ge1}\ker a_j\subseteq\Lambda^r E
\]
be the linear space defined by the \(\lambda\)-coefficients of the determinant, and let
\[
X_S=\{p_U:\ U\in\operatorname{Gr}(r,E),\ T_S\subseteq U,\ U\cap B=0\}
\]
be the admissible **decomposable** Plücker locus. Put
\[
D_{\rm adm}(K)=\operatorname{span}\big(X_S\cap K\big).
\]
(For a linear functional \(a_0\), \(a_0\) vanishes on the span iff it vanishes on the set, so the span is only a
convenience.)

### 3.2 The three well-defined objects

| # | criterion | domain | relation to \((S)\) |
|---|---|---|---|
| **C0** | \(\gcd\) of **all** \((r+t)\)-minors of \(Q_U(\lambda)\) is a nonzero constant | any \(q\) with \(r+t\le w_m\); if \(r+t>w_m\), infeasible | **iff** |
| **C1** | \(X_S\cap K\cap\{a_0\ne0\}\ne\varnothing\), equivalently \(a_0|_{D_{\rm adm}(K)}\ne0\) | \(q=t\) | **iff** |
| **C1′** | one \((r+t)\)-minor of \(Q_U\) is a nonzero constant at an admissible decomposable \(U\) (\(r+t\le w_m\)) | \(q\ne t\) | **sufficient, not necessary** |
| **C2** | \(a_0\notin\operatorname{span}\{a_j\}\), equivalently \(a_0|_K\ne0\) | any \(q\) | **necessary for C1; not sufficient**; for \(q\ne t\) not necessary for \((S)\) |

**Why C1 is iff for \(q=t\).** In the square case \(Q_U\) is \(w_m\times w_m\); \((S)\) is
\(\det Q_U(\lambda)\ne0\) for all \(\lambda\), i.e. \(\det Q_U\) is a nonzero constant. Expanding the determinant in
the \(U\)-columns gives
\[
\det Q_U(\lambda)=\sum_j\lambda^j\langle a_j,p_U\rangle,
\]
so \(\det Q_U\) constant nonzero is exactly \(p_U\in K\) and \(a_0(p_U)\ne0\). Adding admissibility gives C1.

**Why C2 is necessary and not sufficient.** \(K^\perp=\operatorname{span}\{a_j:j\ge1\}\), so
\[
a_0|_K\ne0\iff a_0\notin\operatorname{span}\{a_j\}.
\]
If C1 holds, its witness \(p_U\in K\) has \(a_0(p_U)\ne0\), hence C2. Conversely, C2 produces a vector \(p\in K\)
with \(a_0(p)\ne0\), but for \(r\ge2\) a generic element of \(\Lambda^r E\) is not decomposable, and even a
decomposable one may fail admissibility. Hence C2 does not imply C1.

**The precise equivalence for a particular \(a_0\).** C1 and C2 are equivalent for a given \(a_0\) iff
\[
a_0|_{D_{\rm adm}(K)}\ne0\iff a_0|_K\ne0.
\]
The stronger condition \(D_{\rm adm}(K)=K\) is sufficient for **every** \(a_0\), but it is not necessary for a
particular one. (This is the reviewer's refinement; v1 stated only the uniform condition.)

### 3.3 Why C3 is removed

V1's C3 was "admissibility checked, decomposability omitted", written as \(X_S\cap K\cap\{a_0\ne0\}\).
This is not well-defined: \(X_S\) is by definition a set of **decomposable** Plücker points; removing
decomposability leaves a subset of \(\Lambda^r E\) on which the conditions \(T_S\subseteq U\) and \(U\cap B=0\)
have no meaning (there is no \(U\)). The only meaningful linear shadow is \(T_S\subseteq U\), which is linear in
\(p_U\); \(U\cap B=0\) is an open condition and needs \(U\). We therefore keep only C0, C1, C1′, C2, and use
\(D_{\rm adm}(K)\) as the exact admissible-decomposable object.

### 3.4 The 58 cases, restated correctly

The 58 branch-5 pairs satisfy \(m=r+t\) (the **parameter-space balance**), not \(w_m=r+t\) (the square condition).
The square condition is \(w_m=r+t\), which is \(q=t\). All 58 have \(q\ne t\); therefore they are in the
**rectangular** domain and cannot test C1. Their \(K_S\) was computed with the \(m\)-row truncated object, not the
\(w_m\)-row full object. The conclusion "\(D_{\rm adm}\subsetneq K\) occurs" stands for the truncated object; the
corresponding statement for the exact square criterion with \(r\ge2\) is **unverified**.

---

## 4. Retraction of \(q_{\min}=5\)

### 4.1 The fact

The second instance (\(n=6,p=1,C=e_0^{\mathsf T},L_0=e_1^{\mathsf T},Ae_5=e_0,Ae_i=e_i\) for \(i=1..4\)) has
\[
e_1,\dots,e_4\in V,\qquad (I-A)e_i=0\quad(i=1..4).
\]
For every \(\mathcal L=[L_0;R]\), these four independent vectors lie in
\(\ker[\mathcal L-\mathcal LA;CA;C]\), so the left rank is at most \(2\); the right side contains the independent
rows \(e_1,e_5,e_0\), so its rank is at least \(3\). Hence \((5b)\) fails at \(\lambda=1\) for every \(\mathcal L\),
and \(q_{\min}=\infty\). The exact certificate is in
`workspace/review_2026-11-01/check_qmin5.py` (ranks, gcd \((x-1)^4\), rank-barrier values).

### 4.2 The boundary \(d=0\) (reviewer's characterization)

At \(d=0\), \(q=w=n-p\), \(Z=0\), \(S=0\), and (A) is automatic. The spectral condition becomes
\[
\operatorname{rank}[(\lambda I-A)V]=\dim V\quad\forall\lambda
\iff
V\cap\ker(\lambda I-A)=0\quad\forall\lambda,
\]
i.e. **no eigenvector of \(A\) lies in \(V\)**. Together with the full-row-rank extension condition
\(\operatorname{rank}[C;L_0]=p+r_0\), this characterizes the \(d=0\) boundary. The second instance violates it
(the four eigenvectors \(e_1..e_4\in V\)).

### 4.3 Documents and experiments to mark

The retraction is added to the current documents (STATUS, A2 §32.5, 支1, 项目梳理, TASKS, A3_basefamily README) and to
the two 2026-11-01 handover files. The older archive files (QA24/QA25, attack/attempt logs) are historical records; the
canonical correction note is this section plus the notes in the current documents. Experiments using the second instance
as a **finite-order validation** (the \(q\le4\) sweep in A2 §32.4, `a3_joint_feasible` on the second instance, the
`c296` sweep) are valid only as "no solution found in the tested range"; they are **invalid** as evidence for
\(q_{\min}=5\). The instance is now a **no-solution certificate**.

---

## 5. The fixed-\(U\) spectral test is polynomial

For a fixed admissible \(U\), \(Q_U(\lambda)\in\mathbb F[\lambda]^{w_m\times(r+t)}\). Define the determinantal divisor
\[
\Delta_{r+t}(\lambda)=\gcd\{\det Q_{U,I}(\lambda):\ |I|=r+t\}.
\]
Then
\[
\operatorname{rank}Q_U(\lambda)=r+t\ \forall\lambda
\iff \Delta_{r+t}\in\mathbb F^\times.
\]
Over a Euclidean coefficient field (e.g. \(\mathbb Q\)), the Smith normal form gives
\(\Delta_{r+t}=d_1\cdots d_{r+t}\) (up to a nonzero scalar), so the test is a polynomial-matrix computation, not a
minor enumeration. Standard references: Kaltofen–Krishnamoorthy–Saunders (fast parallel Hermite/Smith forms) and
Storjohann–Labahn (Las Vegas Smith form of polynomial matrices).

**Caveat (from the review).** The phrase "polynomial time" requires an input representation: rational input matrices
admit exact bit-complexity statements; algebraic coefficients need an effective representation and coefficient-growth
bounds; arbitrary complex numbers without a finite representation have no Turing-machine complexity. We will state the
result in the rational/exact-arithmetic model.

**Implementation.** Replace the enumeration of maximal minors by a Smith/determinantal-divisor routine; keep the
explicit-minor version as a cross-check on small instances. This also gives an independent verification path for the
coefficient code.

---

## 6. The remaining problem: \(\exists U\), not the fixed-\(U\) test

With the fixed-\(U\) test polynomial, the complexity of fixed-order observer existence is entirely in the quantifier
\[
\exists U\in\operatorname{Gr}(r,E):\quad T_S\subseteq U,\quad U\cap B=0,\quad p_U\in K,\quad a_0(p_U)\ne0
\]
(for \(q=t\); for \(q\ne t\), replace the last two conditions by C0). This is a linear section of a Grassmannian
meeting a linear subspace in a decomposable tensor, with admissibility and a nonvanishing condition.

- \(r=1\): every nonzero vector is decomposable; the problem is linear algebra.
- \(r=2\): a bivector is decomposable iff its skew matrix has rank \(\le2\); for \(E=\mathbb C^N\) the Plücker
  relations are \(\binom N4\) quadrics (\(p_{ij}p_{kl}-p_{ik}p_{jl}+p_{il}p_{jk}=0\)). For \(N\ge5\) this is a
  **system** of quadrics, not a single quadric. We do not assume polynomial solvability; this is the first
  genuinely nonlinear target.
- \(r\ge3\): more Plücker relations; no automatic hardness.

**Problem G vs Problem O.** Problem G: an arbitrary linear subspace \(K\subseteq\Lambda^r E\). Problem O: the
\(K\) induced by the observer pencil. Hardness of G does not imply hardness of O unless arbitrary G-instances can be
encoded into observer instances; conversely, the special structure of O may permit an algorithm. We will investigate
both, starting with G for \(r=2\).

**\(q=t\) vs \(q\ne t\).** \(q=t\) is the square laboratory: one determinant, direct Plücker formulation. The general
order has \(q\ne t\) and needs C0 (gcd of all \((r+t)\)-minors). The minimum feasible order need not satisfy \(q=t\);
the project must eventually address C0. We will not treat \(q=t\) as a replacement for the general problem.

---

## 7. Roadmap (the review's five tasks, adopted)

1. **Quotient equivalence theorem** (done in §2; next: formalize it, and align the code with the \(r+t\)/\(w_m\)
   dimensions).
2. **Rebuild the coefficient implementation**: remove duplicated definitions; add dimension guards
   (\(w_m\) rows, \(r+t\) columns); make the object explicit in the function name
   (`full_row_coeff_forms`, `square_det_coeff_forms`, `rectangular_minor_forms`); compare against direct determinant,
   coefficient expansion, Smith divisor, and direct rank tests.
3. **Rerun G3 with the correct object**, using the controlled matrix:

   | experiment | purpose |
   |---|---|
   | \(r=2,\ q=t\) | the actual square criterion |
   | \(r=2,\ q\ne t\) | the rectangular criterion |
   | \(T_S=0\) | remove the inclusion constraint |
   | \(B=0\) | remove the disjointness obstruction |
   | both \(T_S=0,\ B=0\) | isolate decomposability |
   | full admissibility | the original problem |

   Record separately: \(K\ne0\), \(a_0|_K\ne0\), \(D_{\rm adm}(K)\ne0\), \(a_0|_{D_{\rm adm}(K)}\ne0\), and the
   direct pencil test. Do not collapse these into one Boolean.
4. **The \(r=2\) bivector problem**: does a linear subspace of \(\Lambda^2\mathbb C^N\) contain a nonzero decomposable
   bivector? Add admissibility and nonvanishing afterwards. This is the first place where a genuine complexity result
   (algorithm or hardness) could be obtained.
5. **Complexity reductions**: only after 1–3. Sources to explore: quadratic feasibility, determinantal assignment,
   universality/realization results, and the \(\exists\mathbb R\)-complete problem landscape. Do not claim
   \(\exists\mathbb R\)-hardness from the Plücker representation alone.

**No more random examples before 1–3.** The review's priority is accepted: a hardness reduction before the object is
fixed would risk proving hardness for the wrong problem.

---

## 8. Remaining questions to the reviewer

1. Is the quotient equivalence theorem (§2) correct as stated, in particular the treatment of the lift ambiguity
   \(v\mapsto v+s\) and the use of \(A(S)\subseteq Z\)? If a hypothesis is missing, which one?
2. Is the \(r=2\) bivector problem (linear subspace of \(\Lambda^2\mathbb C^N\) containing a decomposable element)
   known to be polynomial, NP-hard, or \(\exists\mathbb R\)-hard for \(N\ge5\)? Any pointer to a decision procedure or
   a hardness result would directly change the plan.
3. Is there any structural property of the observer-induced \(K\) (a recurrence among the \(a_j\), invariance under an
   induced operator, a small quotient) that could separate Problem O from Problem G?
4. Is the \(d=0\) boundary characterization of §4.2 complete, or are there further rank conditions from the
   extension of \(L_0\) to a full row basis?

---

## 9. Immediate next actions (this cycle)

1. **Retraction notes of §4.3 — done in this cycle**: STATUS, A2 §32.5/§34/§37, 支1, 项目梳理, TASKS,
   A3_basefamily README, and the two 2026-11-01 handover files; v1 now points to this v2.
2. Rewrite `coeff_forms_of_S` with dimension guards and the full-row object; add the Smith/determinantal-divisor
   cross-check.
3. Implement the controlled G3 matrix of §7.3; report the five Booleans separately.
4. Write a short note on the \(r=2\) bivector problem (definitions, known cases, what the observer structure adds).
5. Do **not** start a hardness reduction until 1–3 are complete.

---

## 10. References (by name; no links)

- T. Fernando, P1 arXiv:2609.33615; P2 arXiv:2609.37992 (2026).
- E. Kaltofen, M. S. Krishnamoorthy, B. D. Saunders, fast parallel computation of Hermite and Smith forms of
  polynomial matrices.
- A. Storjohann, G. Labahn, a fast Las Vegas algorithm for the Smith normal form of a polynomial matrix (1997).
- The linear-section-of-Grassmannian / decomposable-subspace literature cited in the review; the determinantal
  assignment problem; the 2026 survey on \(\exists\mathbb R\)-complete problems (Schaefer, Cardinal, Miltzow).
- The project's P1/P2 comparison note and the 2026-11-01 audit certificates.

---

*This v2 is the specification requested by the review. It accepts the dimension correction and the C2/C3 revision,
proves the quotient equivalence theorem, and makes the \(q_{\min}=5\) retraction permanent. The next cycle should be
spent on the five tasks of §7, not on new random experiments.*
