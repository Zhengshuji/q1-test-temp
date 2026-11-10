# Two parameterized algorithms for minimum-order functional observer design

**Draft — proofs are being completed. This file is not yet a submission.**

## Abstract

For a linear system \((A,C)\) and a fixed row block \(L_0\), the minimum-order functional
observer problem asks for the smallest \(q\) such that there exists \(L=[L_0;R]\) satisfying
the two rank conditions \((5a)\) and \((5b)\). The existence and order spectrum of such
observers are characterized in recent work of Fernando; the decision complexity, denoted
\(q1\), is open.

We prove two parameterized upper bounds. First, for every fixed observer order \(q\), the
decision problem is in deterministic polynomial time, with a coarse bound
\(\mathcal L^{O(q^2)}\), where \(\mathcal L\) is the input bit length. Second, with
\[
\kappa_{\rm obs}=r\operatorname{rank}[N\ AN],
\]
where \(N\) is a basis of \(\ker[C;CA]\) and \(r\) is the number of free observer rows,
the problem is fixed-parameter tractable, for \(r\ge1\), with bound
\(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\) bit operations.
We also record
\(q1\in\exists\mathbb R\) and the combined bound
\[
T\le \min\{\mathcal L^{O(q^2)},\ f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\}.
\]
Neither bound resolves the unrestricted complexity of \(q1\); both are parameterized
statements, and the paper makes no hardness claim.

**Keywords:** functional observer; minimum order; parameterized complexity; real
algebraic geometry; polynomial matrix; fixed-parameter tractability.

## 1. Introduction

### 1.1 The problem

Let \(A\in\mathbb R^{n\times n}\), \(C\in\mathbb R^{p\times n}\), and
\(L_0\in\mathbb R^{r_0\times n}\) be given. For an integer \(q\ge r_0\), let
\[
L=\begin{bmatrix}L_0\\ R\end{bmatrix}\in\mathbb R^{q\times n}
\]
and impose
\[
(5a)\quad \operatorname{rank}\begin{bmatrix}LA\\ L\\ CA\\ C\end{bmatrix}
=\operatorname{rank}\begin{bmatrix}L\\ CA\\ C\end{bmatrix},
\]
\[
(5b)\quad \operatorname{rank}\begin{bmatrix}\lambda L-LA\\ CA\\ C\end{bmatrix}
=\operatorname{rank}\begin{bmatrix}L\\ CA\\ C\end{bmatrix}
\quad\forall\lambda\in\mathbb C.
\]
These are the Fernando--Trinh--Jennings conditions for a \(q\)-order functional observer
[Fernando et al. 2010]. The decision version \(\mathrm{DEC}(q)\) asks whether such an \(R\)
exists for a given \(q\); the optimization version asks for the minimum feasible \(q\),
denoted \(q_{\min}\), and \(q1\) asks for the complexity of this computation.

The characterization problem is settled: Fernando [2026a, 2026b] gives the order spectrum,
per-order necessary and sufficient conditions, the minimum order, and a construction.
The complexity of the resulting existential problem remains open. The present paper does
not settle it; it identifies two structural parameters under which the problem is tractable.

### 1.2 Contributions

1. **Compression and pencil criterion.** We reduce \((5a)(5b)\) to a pair of matrices
   \(H=LN\), \(H_A=LAN\), with \(N\) a basis of \(\ker[C;CA]\); \((5a)\) becomes a row-space
   inclusion and \((5b)\) becomes the non-vanishing of the maximal minors of the pencil
   \(\lambda H-H_A\).
2. **Fixed observer order.** For every fixed \(q\), we give a polynomial-time decision
   algorithm, with a bound \(\mathcal L^{O(q^2)}\). The algorithm uses a rank factorization
   \(H=XB\), the substitution \(G=FX\), a parametric linear system in the remaining entries
   of \(B\), rank-consistency elimination, and a \(2\omega\)-variable spectral certificate.
3. **Fixed effective dimension.** We give an FPT algorithm parameterized by
   \(\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]\), with bound
   \(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\).
4. **Real-algebraic upper bound and combination.** We record \(q1\in\exists\mathbb R\) and
   the combined bound of Theorems 2 and 3.

The two algorithms control different sources of complexity:

| Feature | Fixed \(q\) | Fixed \(\kappa_{\rm obs}\) |
|---|---|---|
| Parameter | \(q\) | \(\kappa_{\rm obs}=r\,d_0\) |
| Main reduction | pivot factorization \(H=XB\) | direct free-row parametrization |
| Advantage | polynomial time for fixed order | polynomial exponent independent of the parameter |
| Limitation | exponent depends on \(q\) | relies on real-feasibility bounds |
| Key structural fact | low-dimensional pencil variables | low-dimensional free-row space |

The second algorithm is the principal contribution; the first is a secondary
XP-type result.

### 1.3 What is not claimed

We do not claim that \(q1\in\mathrm P\), nor that it is \(\exists\mathbb R\)-complete, nor
any hardness result. The two upper bounds are compatible with all three outcomes: a
polynomial algorithm, \(\exists\mathbb R\)-completeness, or an intermediate parameterized
classification. Hardness and gadget constructions are outside the scope of this paper.

## 2. Setting and notation

### 2.1 Input, output, and complexity conventions

The input \(A,C,L_0\) has rational entries encoded in binary; \(\mathcal L\) denotes
the total bit length. We use the real observer-design convention:
\[
A,C,L_0\in\mathbb Q,\qquad L=[L_0;R]\in\mathbb R^{q\times n},\qquad
\lambda\in\mathbb C.
\]
Ranks are computed over \(\mathbb C\) (for real matrices this agrees with the rank
over \(\mathbb R\)). The spectral variable \(\lambda\) remains complex. If one allows a
complex \(R\), realification doubles the free coordinates and replaces every transpose
by the conjugate transpose; the FPT statement is unchanged because
\(f(2\kappa_{\rm obs})=\widetilde f(\kappa_{\rm obs})\). \(q\le n\) throughout.

Formally, the decision language is
\[
\mathrm{DEC}(q)=\left\{(A,C,L_0,q):
\exists R\in\mathbb R^{(q-r_0)\times n}\text{ such that }(5a),(5b)\text{ hold}
\right\}.
\]
The optimization problem \(\mathrm{OPT}\) asks for the least \(q\) with
\((A,C,L_0,q)\in\mathrm{DEC}(q)\); \(\mathrm{FIND}\) asks for a witness \(R\)
at the optimum. This paper studies \(\mathrm{DEC}(q)\); the minimum-order
complexity \(q1\) is the complexity of \(\mathrm{OPT}\). We do not use
monotonicity of \(\mathrm{DEC}(q)\) in \(q\), and we do not claim that
\(\mathrm{OPT}\) and \(\mathrm{FIND}\) have the same complexity.

### 2.2 Observer compression

Let
\[
K_0=\ker\begin{bmatrix}C\\ CA\end{bmatrix},\qquad k=\dim K_0,
\]
and let \(N\in\mathbb R^{n\times k}\) be a basis. Define
\[
H=LN\in\mathbb R^{q\times k},\qquad H_A=LAN\in\mathbb R^{q\times k},\qquad
\omega=\operatorname{rank}H.
\]

### 2.3 The free-row space

For a free row \(r_i\in\mathbb R^{1\times n}\),
\[
(H_i,(H_A)_i)=r_i[N\ AN].
\]
Hence all free row pairs lie in
\[
\mathcal T=\operatorname{row}[N\ AN]\subseteq\mathbb R^{2k},
\qquad d_0=\dim\mathcal T=\operatorname{rank}[N\ AN].
\]

### 2.4 Rank conventions

For a matrix \(M\), \(\operatorname{rank}M\) is the dimension of its row space. For a
pencil \(P(\lambda)\), its \(\omega\times\omega\) minors are the maximal minors when
\(\operatorname{rank}P(\lambda)=\omega\).

## 3. Lemma A: compression and pencil criterion

**Lemma A.** Let \(N\) be a basis of \(K_0\), \(H=LN\), \(H_A=LAN\), and
\(\omega=\operatorname{rank}H\).

(i) \((5a)\) holds if and only if
\[
\operatorname{row}H_A\subseteq\operatorname{row}H.
\]

(ii) If \((5a)\) holds, there exists \(F\in\mathbb R^{q\times q}\) such that
\[
H_A=FH.
\]

(iii) \((5b)\) holds if and only if the \(\omega\times\omega\) maximal minors of
\[
P(\lambda)=\lambda H-H_A
\]
have no common complex root; equivalently, their gcd in \(\mathbb C[\lambda]\) is a
nonzero constant.

(iv) If \((5a)\) and \((5b)\) hold, then
\[
\operatorname{rank}H_A=\operatorname{rank}H.
\]

*Proof.* (i) is the row-space form of the rank equality defining \((5a)\):
\(\operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C]\) is equivalent to
\(\operatorname{row}(LA)\subseteq\operatorname{row}[L;CA;C]\). Right multiplication by \(N\)
kills \(CA\) and \(C\), so \(\operatorname{row}H_A\subseteq\operatorname{row}H\).
Conversely, if \(H_A=\Lambda H\), then \((LA-\Lambda L)N=0\), so every row of
\(LA-\Lambda L\) lies in \(K_0^{\perp}=\operatorname{row}[C;CA]\), which is contained in
\(\operatorname{row}[L;CA;C]\); hence \((5a)\). (ii) expresses each row of \(H_A\) as a
linear combination of the rows of \(H\); collect the coefficients in \(F\). (iii) is the standard maximal-minor criterion for
a rectangular pencil to have constant rank \(\omega\): a common root of all maximal minors is
exactly a \(\lambda\) at which the rank drops. (iv) follows from (iii) at \(\lambda=0\):
\(\operatorname{rank}H_A=\operatorname{rank}H\).

*Status.* The abstract compression criterion is Lean-verified in `Q1Paper.ker_compressed_iff`
(`Compression.lean`). The matrix-level pencil/gcd bridge remains paper-level and is part of Appendix A.

## 4. Lemma B: free-row parametrization

**Lemma B.** With \(\mathcal T=\operatorname{row}[N\ AN]\) and
\(d_0=\operatorname{rank}[N\ AN]\), every free row pair lies in \(\mathcal T\). Choosing a
rational basis of \(\mathcal T\), each free row is represented by exactly \(d_0\) real
coordinates, and all free rows by
\[
\kappa_{\rm obs}=r d_0
\]
coordinates. Moreover,
\[
k\le d_0\le\kappa_{\rm obs}
\]
when \(r\ge1\).

*Proof.* The identity \((H_i,(H_A)_i)=r_i[N\ AN]\) gives membership. The dimension count is
the rank-nullity theorem for \(r_i\mapsto(r_iN,r_iAN)\), whose image is \(\mathcal T\).
Since \(N\) has full column rank, its columns are independent in \([N\ AN]\), hence
\(k\le d_0\); and \(d_0\le rd_0=\kappa_{\rm obs}\) for \(r\ge1\).

*Lean status.* The free-pair space and dimension count are verified in `Q1Paper.FreeRows`
(`freePairSpace`, `finrank_freePairSpace_add_ker`, `kappaObs_eq_mul_freePairSpace`);
the matrix-level \(\mathcal T\) identification with \(\operatorname{row}[N\ AN]\) is paper-level.

## 5. Lemma C: rank factorization and consistency

### 5.1 Pivot factorization

Let \(\omega>0\). For a rank-\(\omega\) matrix \(H\), choose a pivot set
\(J\subseteq[k]\), \(|J|=\omega\), such that
\[
X=H_{:,J}\in\mathbb R^{q\times\omega}
\]
has full column rank. Then
\[
H=XB,\qquad B\in\mathbb C^{\omega\times k},\qquad B_{:,J}=I_\omega.
\]

### 5.2 The \(G=FX\) substitution

*Lean status.* The algebraic substitution is verified in `Q1Paper.G_form_iff`:
if \(X\) has a left inverse, then \(H_A=F(XB)\) for some \(F\) iff
\(H_A=GB\) for some unconstrained \(G\).

If \(H_A=FH\), put
\[
G=FX\in\mathbb R^{q\times\omega}.
\]
Then
\[
H_A=GB,\qquad P(\lambda)=(\lambda X-G)B.
\]
Conversely, if \(H_A=GB\) and \(X_LX=I_\omega\), then \(F=GX_L\) satisfies \(FH=H_A\).

### 5.3 Parametric linear system

Let \(D\) be a rational matrix with \(\ker D=\mathcal T\). The fixed rows satisfy
\[
X_iB=h_i^0,\qquad G_iB=g_i^0,
\]
and every free row satisfies
\[
D\begin{bmatrix}(X_iB)^{\mathsf T}\\ (G_iB)^{\mathsf T}\end{bmatrix}=0.
\]
After substituting \(B_{:,J}=I_\omega\), these equations are linear in the remaining
entries \(b\) of \(B\):
\[
M(X,G)b=c(X,G).
\]

### 5.4 Rank consistency

*Lean status.* The subspace form is verified in `Q1Paper.RankConsistency`:
consistency of `T b = c` is equivalent to
`span{c} ≤ range T`, equivalently `range T = range T ⊔ span{c}`.
The matrix Gram/rank identity is paper-level and checked by `c311`.

**Lemma C.** For real matrices \(M,c\),
\[
\exists b:\ Mb=c
\]
if and only if
\[
\operatorname{rank}(MM^{\mathsf T})
=\operatorname{rank}(MM^{\mathsf T}+cc^{\mathsf T}).
\]
Equivalently, with
\(\Gamma=MM^{\mathsf T}\), \(\Gamma'=MM^{\mathsf T}+cc^{\mathsf T}\),
\[
\bigvee_{t=0}^{d_1}
\left[e_t(\Gamma)>0\wedge e_{t+1}(\Gamma)=0\wedge e_{t+1}(\Gamma')=0\right],
\]
where \(d_1=\min(\text{rows},\text{cols})\) of \(M\) and \(e_j\) is the \(j\)-th elementary
symmetric polynomial of the eigenvalues.

*Proof.* \(Mb=c\) is consistent iff \(c\in\operatorname{im}M\). Since
\(\operatorname{im}\Gamma=\operatorname{im}M\) and
\(\operatorname{im}\Gamma'=\operatorname{im}[M\ c]\), this is equivalent to equality of the
two ranks. For a positive semidefinite matrix \(\Gamma\), \(e_t(\Gamma)>0\) and
\(e_{t+1}(\Gamma)=0\) exactly when \(\operatorname{rank}\Gamma=t\); the last condition
forces \(\operatorname{rank}\Gamma'\le t\), and \(\Gamma'\succeq\Gamma\) gives equality.

### 5.5 Spectral reduction

Because \(B\) has full row rank,
\[
\operatorname{rank}P(\lambda)=\operatorname{rank}((\lambda X-G)B)
=\operatorname{rank}(\lambda X-G).
\]
Thus \((5b)\) is equivalent to
\[
\operatorname{rank}(\lambda X-G)=\omega\quad\forall\lambda\in\mathbb C.
\]

## 6. Lemma D: spectral certificate

### 6.1 Bezout degree bound

**Lemma D1.** Let \(\omega\ge1\) and let \(f_1,\ldots,f_s\in\mathbb R[\lambda]\) have degree at most \(\omega\)
and no common complex root. Then there exist real polynomials \(g_i\) with
\(\deg g_i<\omega\) such that
\[
\sum_i g_i f_i=1.
\]

*Lean status.* The two-polynomial Euclidean-gcd form is verified in
`Q1Paper.bezout_of_gcd_eq_one`; the degree bound below is paper-level.

*Proof.* Choose a nonzero real combination \(g=\sum a_i f_i\). At each complex root
\(\alpha\) of \(g\), the condition \(h(\alpha)=0\) for \(h=\sum b_i f_i\) is a proper real
linear condition on \(b\); avoiding the finite union of these proper subspaces gives \(h\)
with no common root with \(g\). Then \(g,h\) are coprime and the two-polynomial Bezout
identity gives multipliers of degree less than \(\omega\); expanding gives the claim.

### 6.2 Gram certificate

Let \(f_i\) be the maximal minors of \(P(\lambda)\). Form a matrix \(B\) whose rows are
indexed by \((i,j)\), \(0\le j<\omega\), and whose columns are indexed by
\(t=0,\ldots,2\omega-1\), with
\[
B_{(i,j),t}=c_{i,t-j},
\]
where \(c_{i,a}\) is the coefficient of \(\lambda^a\) in \(f_i\). Then
\[
(5b)\iff e_0\in\operatorname{row}B
\iff\exists x\in\mathbb R^{2\omega}:\ B^{\mathsf T}Bx=e_0,
\]
with \(e_0=(1,0,\ldots,0)\).

*Proof.* The rows of \(B\) are the coefficient vectors of \(\lambda^j f_i\). Their row
space is exactly the set of coefficient vectors of \(\sum g_i f_i\) with
\(\deg g_i<\omega\). Lemma D1 gives a representation of \(1\) exactly when \((5b)\) holds.
For real \(B\), \(\operatorname{row}B=\operatorname{im}(B^{\mathsf T}B)\), giving the
equivalent linear system.

### 6.3 Cauchy–Binet compression

Define
\[
K(\lambda,\mu)=\sum_{|J|=\omega}
\det\left(P(\lambda)_{:,J}^{\mathsf T}P(\mu)_{:,J}\right).
\]
By Cauchy–Binet,
\[
K(\lambda,\mu)=\sum_i f_i(\lambda)f_i(\mu).
\]
If \(S_{a,b}\) is the coefficient of \(\lambda^a\mu^b\) in \(K\), then
\[
(B^{\mathsf T}B)_{t,t'}=\sum_{j=0}^{\omega-1}S_{t-j,t'-j}.
\]
Only \(\binom{k}{\omega}\le2^{\kappa_{\rm obs}}\) determinants of order \(\omega\) occur.

## 7. Theorem 2: fixed observer order

**Theorem 2.** For every fixed \(q\), \(q1\) is decidable in deterministic polynomial
time. More precisely, the algorithm described below runs in
\[
\mathcal L^{O(q^2)}
\]
bit operations.

*Algorithm.* Enumerate \(\omega=0,\ldots,q\) and the pivot sets
\(J\subseteq\{1,\dots,k\}\), \(|J|=\omega\). For each chart, form the
existential real formula \(\Phi_{\omega,J}(X,G,x)\) with the following
constraints:

1. \(X\in\mathbb R^{q\times\omega}\), \(G\in\mathbb R^{q\times\omega}\),
   \(x\in\mathbb R^{2\omega}\);
2. \(e_\omega(X^{\mathsf T}X)>0\) (equivalently \(UX=I_\omega\) for an
   auxiliary \(U\));
3. the rank-consistency formula of Lemma C for the parametric system
   \(M(X,G)b=c(X,G)\), with \(B_{:,J}=I_\omega\);
4. the fixed-row equations \(X_iB=h_i^0\), \(G_iB=g_i^0\) for \(i\le r_0\);
5. the free-row equations
   \(D[(X_iB)^{\mathsf T};((GU)_iB)^{\mathsf T}]=0\);
6. the spectral certificate \(B^{\mathsf T}Bx=e_0\), where \(B\) is built
   from the maximal minors of \(\lambda X-G\).

Run a real-feasibility algorithm on the finite disjunction
\(\bigvee_{\omega,J}\Phi_{\omega,J}\).

*Correctness.* Suppose a feasible \(L\) exists. Choose a pivot set \(J\) of
\(H\) and the factorization \(H=XB\) with \(B_{:,J}=I_\omega\). By Lemma A,
\(H_A=FH\); put \(G=FX\) and \(U\) a left inverse of \(X\). The fixed and
free row equations hold by construction of \(H=LN\), \(H_A=LAN\). Lemma C
gives the rank-consistency condition, and Lemma D gives the spectral
certificate. Hence the formula is true.

Conversely, suppose \(\Phi_{\omega,J}\) is true. Rank consistency gives
\(B\) with \(B_{:,J}=I_\omega\); set \(H=XB\), \(H_A=GB\). The fixed-row
equations identify the first \(r_0\) rows with \(L_0N,L_0AN\); the free-row
equations put each remaining row pair in \(\mathcal T\), so each has a
preimage \(r_i\) with \((H_i,(H_A)_i)=r_i[N\ AN]\). Let \(L=[L_0;R]\). Then
\(H=LN\), \(H_A=LAN\). Since \(G=GU X\) and \(UX=I\), \(H_A=GB=GU XB=FH\)
with \(F=GU\), so Lemma A gives \((5a)\). The spectral certificate and
Lemma D give \((5b)\). Thus the formula is equivalent to the existence of a
feasible \(L\).

*Complexity.* There are at most \((q+1)k^q\) charts. In one chart the
formula has \(O(q^2)\) variables, \(O(k)\) polynomial predicates, degree
\(O(k)\), and coefficient bit length \(\operatorname{poly}(n,\mathcal L)\);
the monomial count is at most \(k^{O(q^2)}\). Renegar's bound therefore
gives \(\mathcal L^{O(q^2)}\) bit operations, using the coefficient-size
lemma of Appendix A.5. The cases \(\omega=0\), \(k=0\), \(r=0\), and
\(q<r_0\) are handled separately; for fixed \(q\) the \(r=0\) check
enumerates only \(O(n^q)\) minors and is polynomial.

## 8. Theorem 3: fixed effective dimension

**Theorem 3 (bit model).** For rational input and \(r\ge1\), \(q1\) is decidable in
\[
f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)
\]
bit operations, where
\[
\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]
\]
and \(r\) is the number of free observer rows.

*Algorithm and correctness.* Use Lemma B to parametrize all free rows by
\(\kappa_{\rm obs}\) real variables \(t\). For each \(\omega=0,\dots,q\),
form the matrices \(H(t),H_A(t)\), and impose
\[
G_H=H^{\mathsf T}H,\qquad G_S=H^{\mathsf T}H+H_A^{\mathsf T}H_A,
\]
\[
e_\omega(G_H)>0,\qquad e_{\omega+1}(G_S)=0,
\]
together with the \(2\omega\)-variable certificate
\[
B^{\mathsf T}Bx=e_0
\]
of Lemma D, where \(B\) is built from the maximal minors of
\(P(\lambda)=\lambda H(t)-H_A(t)\) and \(B^{\mathsf T}B\) is computed from
\(K(\lambda,\mu)\) by Cauchy–Binet.

If a feasible \(L=[L_0;R]\) exists, let \(t\) be the coordinates of its free
rows. Then \(H=LN\), \(H_A=LAN\); the Gram conditions encode \((5a)\)
(Lemma B and the positivity of elementary symmetric functions), and the
certificate encodes \((5b)\) (Lemma D). Hence the formula is true.

Conversely, if the formula is true for some \(t\), define \(L\) by taking
\(L_0\) and, for each free row pair in \(\mathcal T\), a preimage under
\([N\ AN]\). Then \(H=LN\), \(H_A=LAN\). The two Gram conditions give
\(\operatorname{rank}H=\omega\) and \(\operatorname{row}H_A\subseteq
\operatorname{row}H\), hence \((5a)\) by Lemma A; the certificate gives
\((5b)\) by Lemma D. Thus the formula is equivalent to feasibility.

The quantified variables are
\[
N=\kappa_{\rm obs}+2\omega=f(\kappa_{\rm obs})
\]
(the discrete choice of \(\omega\) is a finite disjunction, not an existential
real variable). The number of polynomials, their degree, and their coefficient
bit length are all \(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\).

Renegar's Part II bit bound has the form
\[
B(\log B)(\log\log B)(sD)^{O(N)}
\]
for integer-coefficient input, where \(N,s,D,B\) are the variable count, the
number of polynomials, the maximum degree, and the maximum coefficient bit
length. Substituting the bounds above gives
\[
f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)
\]
bit operations. This makes the bit-model statement unconditional, subject to
the coefficient-size estimate in Appendix A.5.

**Corollary 3a (real-RAM).** The same algorithm uses
\(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\) arithmetic operations.

**Proposition 3c (\(r=0\)).** When \(r=0\), there are no free rows and
the instance is fixed by \(L_0\). The \((5a)\) check is a constant-rank test.
For \((5b)\), \(Q(\lambda)=\lambda X-G\) is a \(q\times\omega\) degree-one
pencil; it has full column rank for every finite \(\lambda\) iff its
Kronecker canonical form has neither a right singular block nor a regular
block. The Kronecker form of a pencil is computable in polynomial time
[Beelen–Van Dooren 1988]. This reduces \(r=0\) to an exact Kronecker-form computation.
The standard Kronecker algorithm is polynomial in the pencil dimensions, but
its exact rational bit cost has not been audited here; we therefore state
Proposition 3c as a conditional route and keep Theorem 3 for \(r\ge1\).


*Lean status.* The left-inverse/injectivity core and the zero-free-row
parameter count are verified in `Q1Paper.FPT`
(`injective_of_leftInverse`, `finrank_le_of_leftInverse`, `kappaObs_zero`);
the full r=0 polynomial test and the bit-complexity bound are paper-level.

## 9. Theorem 1 and the combined bound

**Theorem 1.** \(q1\in\exists\mathbb R\).

*Proof strategy.* Use the polynomial left-inverse certificate for the pencil
\(\lambda X-G\); the encoding has polynomial size in \(n\) and degree at most \(n\).
See Appendix B.

**Theorem 4.** For \(r\ge1\), the decision time in the bit model satisfies
\[
T\le\min\{\mathcal L^{O(q^2)},\ f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\}.
\]

## 10. Discussion and open problems

The two upper bounds are parameterized: the exponent in Theorem 2 depends on \(q\), and the
factor in Theorem 3 depends on \(\kappa_{\rm obs}\). Neither parameter is bounded in the
unrestricted problem, so the results do not imply \(q1\in\mathrm P\).

Three outcomes remain compatible with the present results: \(q1\in\mathrm P\);
\(q1\) is \(\exists\mathbb R\)-complete; or \(q1\) has an intermediate parameterized
classification. The paper makes no claim among them.

### 10.1 Limitations

1. **The \(r=0\) branch.** Theorem 3 is stated for \(r\ge1\). The \(r=0\)
   case reduces to the full-column-rank condition of the degree-one pencil
   \(\lambda X-G\). The adjugate construction proves the degree bound
   \(2\omega-2\), but a polynomial-time exact Kronecker/Smith algorithm with a
   controlled bit bound is not established here; Appendix A.5.1 records this
   as an open obligation.
2. **Coefficient bounds.** The coefficient-size lemma in Appendix A.5 is
   paper-level; its constants have not been independently audited.
3. **Hardness.** The paper contains no hardness reduction. The unrestricted
   complexity of \(q1\) remains open.

## References

[Fernando et al. 2010] J. A. Fernando, H. Trinh, L. Jennings. Functional observability and
the design of minimum order linear functional observers. *IEEE Trans. Automat. Control*
55(5):1268–1273, 2010.

[Fernando 2026a] J. A. Fernando. A minimum-order functional observer beyond the Darouach
and Luenberger constructions. arXiv:2609.33615, 2026.

[Fernando 2026b] J. A. Fernando. Complete characterization of minimum-order functional
observers from Darouach to Luenberger. arXiv:2609.37992, 2026.

[Renegar 1992] J. Renegar. On the computational complexity and geometry of the first-order
theory of the reals. Part II: The general decision problem. *J. Symbolic Comput.*
13(3):301–327, 1992.

[Beelen–Van Dooren 1988] Th. Beelen, P. Van Dooren. An improved algorithm for the
computation of Kronecker's canonical form of a singular pencil. *Linear Algebra Appl.*
105:9–65, 1988.

[Noferini–Van Dooren 2023] V. Noferini, P. Van Dooren. On the stability of polynomial
eigenvalue problems. *Linear Algebra Appl.* 658, 2023.

## Appendix A. Proof details

### A.1 Matrix-to-subspace bridge for Lemma A

Let \(K_0=\ker[C;CA]\), let \(N\) be a basis of \(K_0\), and let
\(H=LN\), \(H_A=LAN\). Write \(\mathcal J=\operatorname{row}[C;CA]\). The
annihilator identity
\[
K_0^{\perp}=\mathcal J
\]
holds for the standard bilinear form: a row vector vanishes on \(K_0\) exactly
when it is a linear combination of the rows of \([C;CA]\).

The rank equality \((5a)\) is equivalent to
\(\operatorname{row}(LA)\subseteq\operatorname{row}[L;CA;C]\). To pass to the
compressed matrices, use the identity
\[
\operatorname{rank}\begin{bmatrix}J\\ M\end{bmatrix}
=\operatorname{rank}J+\operatorname{rank}(MN),
\qquad N\text{ a basis of }\ker J,
\]
which holds because restriction of row functionals to \(\ker J\) has kernel
\(\operatorname{row}J\). Apply it with \(J=[C;CA]\) and with
\(M=[LA;L]\). Then
\[
\operatorname{rank}[LA;L;CA;C]
=\operatorname{rank}J+\operatorname{rank}[H_A;H],
\]
while
\[
\operatorname{rank}[L;CA;C]
=\operatorname{rank}J+\operatorname{rank}H.
\]
Hence \((5a)\) is equivalent to
\(\operatorname{rank}[H_A;H]=\operatorname{rank}H\), i.e. to
\(\operatorname{row}H_A\subseteq\operatorname{row}H\).

Conversely, assume \(H_A=FH\). Then
\[
(LA-FL)N=0.
\]
Hence every row of \(LA-FL\) annihilates \(K_0\), so every such row lies in
\(K_0^{\perp}=\mathcal J\subseteq\operatorname{row}[L;CA;C]\). Therefore
\(\operatorname{row}(LA)\subseteq\operatorname{row}[L;CA;C]\), which is
\((5a)\).

For \((5b)\), apply the same identity to the pencil
\(M(\lambda)=[\lambda L-LA;CA;C]\) and
\(R=[L;CA;C]\). Since \(N\) is a basis of the common kernel of \(CA,C\),
\[
\operatorname{rank}M(\lambda)
=\operatorname{rank}J+\operatorname{rank}(\lambda H-H_A),
\qquad
\operatorname{rank}R=\operatorname{rank}J+\operatorname{rank}H.
\]
Equivalently,
\[
\operatorname{rank}M(\lambda)=\operatorname{rank}R
\iff
\operatorname{rank}(\lambda H-H_A)=\operatorname{rank}H.
\]
Thus \((5b)\) is equivalent to the pencil \(P(\lambda)=\lambda H-H_A\)
having constant rank \(\omega=\operatorname{rank}H\). A rectangular pencil
has constant rank \(\omega\) on \(\mathbb C\) exactly when its
\(\omega\times\omega\) maximal minors have no common root, i.e. when their
gcd is a nonzero constant. This proves Lemma A(iii); Lemma A(iv) follows at
\(\lambda=0\).

### A.2 Lemma B: free-row parametrization

For a free row \(r_i\in\mathbb R^{1\times n}\),
\[
(H_i,(H_A)_i)=r_i[N\ AN].
\]
Thus every free row pair lies in
\(\mathcal T=\operatorname{row}[N\ AN]\). The linear map
\(r\mapsto r[N\ AN]\) has image \(\mathcal T\), so its rank is
\(d_0=\dim\mathcal T\). Choosing a basis of \(\mathcal T\), each free row is
described by exactly \(d_0\) coordinates, and \(r\) free rows by
\(rd_0=\kappa_{\rm obs}\) coordinates.

Because \(N\) has full column rank, its \(k\) columns are linearly independent
in the stacked matrix \([N\ AN]\); hence \(k\le d_0\). For \(r\ge1\),
\(d_0\le rd_0=\kappa_{\rm obs}\).

### A.3 Lemma C: rank factorization and consistency

Let \(\omega>0\) and choose a pivot set \(J\), \(|J|=\omega\), such that
\(X=H_{:,J}\) has full column rank. Then \(H=XB\) for a unique
\(B\in\mathbb C^{\omega\times k}\) with \(B_{:,J}=I_\omega\): the columns in
\(J\) determine the coordinates, and the remaining columns are the
coordinates of the corresponding columns of \(H\) in the basis \(X\).

If \(H_A=FH\), set \(G=FX\). Then \(H_A=GB\). Conversely, if
\(H_A=GB\) and \(X_LX=I_\omega\), then \(F=GX_L\) satisfies
\(FH=GX_LXB=GB=H_A\). This is the algebraic content of the substitution
\(G=FX\); it is Lean-verified in `Q1Paper.G_form_iff`.

Because \(B\) has full row rank (its columns \(J\) form \(I_\omega\)),
\[
\operatorname{rank}P(\lambda)
=\operatorname{rank}((\lambda X-G)B)
=\operatorname{rank}(\lambda X-G).
\]

For the linear system \(Mb=c\), consistency is equivalent to
\(c\in\operatorname{im}M\). Over the reals,
\[
\operatorname{im}M=\operatorname{im}(MM^{\mathsf T}),
\qquad
\operatorname{im}[M\ c]=\operatorname{im}(MM^{\mathsf T}+cc^{\mathsf T}).
\]
Hence
\[
\exists b:\ Mb=c
\iff
\operatorname{rank}(MM^{\mathsf T})
=\operatorname{rank}(MM^{\mathsf T}+cc^{\mathsf T}).
\]
For a positive semidefinite matrix \(\Gamma\), the \(t\)-th elementary
symmetric polynomial satisfies \(e_t(\Gamma)>0\) and
\(e_{t+1}(\Gamma)=0\) exactly when \(\operatorname{rank}\Gamma=t\). Applying
this to \(\Gamma=MM^{\mathsf T}\) and
\(\Gamma'=MM^{\mathsf T}+cc^{\mathsf T}\), and using
\(\Gamma'\succeq\Gamma\), gives the displayed disjunction in Lemma C.

### A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet

**Bezout.** Let \(f_1,\dots,f_s\in\mathbb R[\lambda]\) have degree at most
\(\omega\) and no common complex root. Choose a nonzero real combination
\(g=\sum a_i f_i\). If \(g\) is constant, then \(g^{-1}a_i\) are constant
multipliers. Otherwise \(g\) has finitely many complex roots. At every root
\(\alpha\) of \(g\), not all \(f_i(\alpha)\) vanish, so the condition
\(h(\alpha)=0\) for \(h=\sum b_i f_i\) is a proper real linear condition on
\(b\). Avoiding the finite union of these proper subspaces gives
\(h=\sum b_i f_i\) with no common root with \(g\). Then \(g,h\) are
coprime. The Euclidean Bezout identity gives \(ug+vh=1\) with
\(\deg u<\deg h\le\omega\) and \(\deg v<\deg g\le\omega\). Substituting
the definitions of \(g,h\),
\[
1=\sum_i (u a_i+v b_i) f_i,
\]
and each multiplier \(u a_i+v b_i\) has degree \(<\omega\), because
\(a_i,b_i\) are constants and \(\deg u,\deg v<\omega\). This is the
two-polynomial core verified in `Q1Paper.bezout_of_gcd_eq_one`; the degree
bookkeeping is paper-level.

**Gram certificate.** Let \(f_i\) be the maximal minors of
\(P(\lambda)\), indexed by \(i=(I,J)\); each has degree at most
\(\omega\). Let \(B\) have rows indexed by \((i,j)\), \(0\le j<\omega\),
columns indexed by \(t=0,\dots,2\omega-1\), and entries
\[
B_{(i,j),t}=c_{i,t-j},
\]
where \(c_{i,a}\) is the coefficient of \(\lambda^a\) in \(f_i\) and
\(c_{i,a}=0\) outside \(0\le a\le\omega\). Thus the number of rows is
\(\omega\binom{k}{\omega}\) and the number of columns is \(2\omega\).
The row indexed by \((i,j)\) is the coefficient vector of
\(\lambda^j f_i\), whose degree is at most
\(j+\deg f_i\le2\omega-1\). Consequently
\[
\operatorname{row}B
=\left\{\text{coefficient vector of }\sum_i g_i f_i:
\deg g_i<\omega\right\}.
\]
Therefore
\[
e_0\in\operatorname{row}B
\iff
\exists g_i,\ \deg g_i<\omega,\ \sum_i g_i f_i=1.
\]
By the Bezout lemma, the right-hand side is equivalent to \((5b)\). For real
\(B\), \(\operatorname{row}B=\operatorname{im}(B^{\mathsf T}B)\), so this is
further equivalent to the linear system
\(B^{\mathsf T}Bx=e_0\).

**Cauchy–Binet.** We use the rectangular identity
\[
\det(AC)=\sum_{|J|=\omega}\det(A_{:,J})\det(C_{J,:}),
\qquad A\in\mathbb R^{\omega\times k},\ C\in\mathbb R^{k\times\omega}.
\]
For each column set \(J\), apply it to
\(A=P(\lambda)_{:,J}^{\mathsf T}\) and \(C=P(\mu)_{:,J}\); the sum over
row sets \(I\) gives
\[
\det\left(P(\lambda)_{:,J}^{\mathsf T}P(\mu)_{:,J}\right)
=\sum_{|I|=\omega}
f_{I,J}(\lambda)f_{I,J}(\mu).
\]
Summing over \(J\),
\[
K(\lambda,\mu)=\sum_{|J|=\omega}
\det\left(P(\lambda)_{:,J}^{\mathsf T}P(\mu)_{:,J}\right)
=\sum_{I,J}f_{I,J}(\lambda)f_{I,J}(\mu)
=\sum_i f_i(\lambda)f_i(\mu).
\]
If \(S_{a,b}\) is the coefficient of \(\lambda^a\mu^b\) in \(K\), then
\[
(B^{\mathsf T}B)_{t,t'}=\sum_{j=0}^{\omega-1}S_{t-j,t'-j}.
\]
Only \(\binom{k}{\omega}\le2^{\kappa_{\rm obs}}\) minors of order
\(\omega\) occur. This is the content of `c313`; the general Cauchy–Binet
identity is paper-level because Mathlib currently has no rectangular
Cauchy–Binet theorem.

### A.5 Complexity estimates

We use the standard bit model: the input has rational entries of total bit
length \(\mathcal L\), and \(n,p,q\le n\le\mathcal L\). Renegar's Part II
bit bound [Renegar 1992] has the form
\[
B(\log B)(\log\log B)(sD)^{O(N)},
\]
where \(N\) is the number of real variables, \(s\) the number of polynomials,
\(D\) the maximum degree, and \(B\) the maximum coefficient bit length.
The exponential factor depends only on \(N\); the coefficient-length
contribution is polynomial in \(\log B\).

**Coefficient-size lemma.** Let the input entries have bit length at most
\(\mathcal L\), and let \(n\le\mathcal L\). Then:

1. the kernel basis \(N\), the matrix \(D\), and the entries of
   \(H,H_A,G_H,G_S\) have bit length \(\operatorname{poly}(n,\mathcal L)\);
2. every maximal minor \(f_i\) of \(P(\lambda)=\lambda H-H_A\), and every
   coefficient of \(f_i\), has bit length \(\operatorname{poly}(n,\mathcal L)\);
3. the entries of \(B^{\mathsf T}B\) and of \(e_j(G_H),e_j(G_S)\) for
   \(j\le\kappa_{\rm obs}+1\) have bit length
   \(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\).

*Proof.* Gaussian elimination on \([C;CA]\) writes \(N\) as ratios of minors
of the input; Cramer's rule and Hadamard's bound give
\(\operatorname{poly}(n,\mathcal L)\) bits. The same applies to \(D\).
Each entry of \(H=LN\) is a sum of \(n\) products, and each Gram entry is a
sum of \(q\) such products, so the bit length remains
\(\operatorname{poly}(n,\mathcal L)\). A maximal minor of \(P\) is a
determinant of an \(\omega\times\omega\) matrix whose entries are linear in
the entries of \(H,H_A\); Hadamard's bound gives
\(\operatorname{poly}(n,\mathcal L)\) bits for each coefficient. The matrix
\(B^{\mathsf T}B\) has at most \(2^{\kappa_{\rm obs}}\) determinant terms,
and \(e_j\) has at most \(k^{j}\le\kappa_{\rm obs}^{\kappa_{\rm obs}}\)
terms; summing gives \(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\).
\(\square\)

#### Fixed \(q\)

For fixed \(q\), the algorithm enumerates at most \((q+1)k^q\) pivot charts.
In one chart the quantified variables are the entries of \(X,G\), and the
spectral certificate:
\[
N=q\omega+q\omega+2\omega=O(q^2).
\]
The constraints are the rank-consistency disjunction and the Gram/spectral
certificates. Their number is \(O(k)\), their degree is \(O(k)\), and their
coefficients have bit length \(\operatorname{poly}(n,\mathcal L)\).
The number of monomials in \(N=O(q^2)\) variables of degree \(O(k)\) is at
most \(k^{O(q^2)}\). Since \(q\) is fixed, \(k^{O(q^2)}\le n^{O(q^2)}\le
\mathcal L^{O(q^2)}\), and the chart enumeration contributes another
\(k^q\le n^q\le\mathcal L^q\) factor. Renegar's bound therefore gives
\[
\mathcal L^{O(q^2)}
\]
bit operations. The cases \(\omega=0\), \(k=0\), \(r=0\), and \(q<r_0\) are
handled separately in polynomial time.

#### Fixed \(\kappa_{\rm obs}\)

Assume \(r\ge1\), so \(k\le d_0\le\kappa_{\rm obs}\); both inequalities are Lean-verified
(`finrank_domain_le_freePairSpace`, `freePairDim_le_kappaObs`). The Gram matrices
\(G_H=H^{\mathsf T}H\) and \(G_S=H^{\mathsf T}H+H_A^{\mathsf T}H_A\) are
\(k\times k\), hence of size at most \(\kappa_{\rm obs}\). Their elementary
symmetric polynomials \(e_j\) for \(j\le\omega+1\le\kappa_{\rm obs}+1\) can
be evaluated by determinant expansion in \(k^{O(j)}=f(\kappa_{\rm obs})\)
operations.

The matrix \(B^{\mathsf T}B\) is computed from the Cauchy–Binet kernel
\(K(\lambda,\mu)\). The sum has at most
\(\binom{k}{\omega}\le2^{\kappa_{\rm obs}}\) terms, each an \(\omega\times
\omega\) determinant; all coefficients are rational of bit length
\(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\). Thus the
preprocessing costs \(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\).

The real-feasibility problem has
\[
N=\kappa_{\rm obs}+2\omega=f(\kappa_{\rm obs})
\]
variables, at most \(2\omega+O(1)=f(\kappa_{\rm obs})\) equations, degree at
most \(\kappa_{\rm obs}+1\), and coefficient bit length
\(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\). Renegar's Part II
bound \(B(\log B)(\log\log B)(sD)^{O(N)}\) gives
\[
f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)
\]
bit operations. The case \(r=0\) is not covered by this counting; it is the
separate polynomial-matrix obligation recorded in Section 8. The cases
\(k=0\) and \(\omega=0\) are direct.

#### A.5.1 The \(r=0\) branch

When \(r=0\), \(L=L_0\) is fixed, \(\kappa_{\rm obs}=0\), and only the
spectral condition remains. Write \(Q(\lambda)=\lambda X-G\), a
\(q\times\omega\) pencil. The condition is
\[
\operatorname{rank}Q(\lambda)=\omega\quad\forall\lambda\in\mathbb C.
\]
Equivalently, the Kronecker canonical form of \(Q\) has neither a right
singular block nor a regular block. The adjugate construction of Appendix B
proves the degree bound \(2\omega-2\), but it enumerates all
\(\binom q\omega\) maximal minors and therefore does not give a
polynomial-time test.

Standard staircase/Kronecker algorithms compute the required structure in
polynomial time in the pencil dimensions; however, the exact rational bit
cost of these algorithms is not established in this paper. Consequently
Theorem 3 is stated for \(r\ge1\), and the extension to \(r=0\) is recorded
as an explicit open obligation rather than claimed.

## Appendix B. Real-algebraic certificate

For fixed \(q\), \((5b)\) is the condition that the \(q\times\omega\) pencil
\[
Q(\lambda)=\lambda X-G
\]
has rank \(\omega\) for every \(\lambda\in\mathbb C\). This is stronger than
having rank \(\omega\) over the fraction field \(\mathbb C(\lambda)\): for
example \(Q(\lambda)=\binom{\lambda}{\lambda}\) has fraction-field rank one
but drops rank at \(\lambda=0\).

By the univariate Quillen–Suslin/Bezout argument, \(Q\) has rank \(\omega\)
at every \(\lambda\) iff its maximal minors generate the unit ideal in
\(\mathbb C[\lambda]\), equivalently iff there is a polynomial left inverse
\[
S(\lambda)Q(\lambda)=I_\omega.
\]
The degree bound is \(2\omega-2\). For each \(\omega\)-element row set \(I\),
let \(Q_I\) be the corresponding \(\omega\times\omega\) submatrix and
\(f_I=\det Q_I\). If \(Q\) has rank \(\omega\) at every \(\lambda\), the
\(f_I\) have gcd one. Lemma D1 gives \(g_I\) with \(\deg g_I<\omega\) and
\(\sum_I g_I f_I=1\). Let \(S_I\) be the \(\omega\times q\) matrix whose
\(I\)-columns are \(\operatorname{adj}(Q_I)\) and whose other columns are
zero. Then
\[
S_I Q=f_I I_\omega,
\]
so \(S=\sum_I g_I S_I\) satisfies \(SQ=I_\omega\). Since
\(\deg\operatorname{adj}(Q_I)\le\omega-1\) and \(\deg g_I<\omega\),
\(\deg S\le2\omega-2\).

For the \(\exists\mathbb R\) encoding we do not enumerate the minors. For each
\(\omega=0,\dots,\min(q,k)\), introduce
\[
X\in\mathbb R^{q\times\omega},\quad
B\in\mathbb R^{\omega\times k},\quad
G\in\mathbb R^{q\times\omega},\quad
U\in\mathbb R^{\omega\times q},\quad
V\in\mathbb R^{k\times\omega},
\]
and the coefficients of \(S(\lambda)=\sum_{j=0}^{2\omega-2}S_j\lambda^j\),
where \(S_j\in\mathbb R^{\omega\times q}\). Impose
\[
H=XB,\qquad H_A=GB,\qquad UX=I_\omega,\qquad BV=I_\omega,
\]
and the polynomial identity
\[
S(\lambda)(\lambda X-G)=I_\omega.
\]
The last identity is linear in the coefficients \(S_j\). The rank conditions
\(UX=I_\omega\) and \(BV=I_\omega\) are polynomial equations; \(BV=I_\omega\)
makes \(B\) full row rank, hence
\[
\operatorname{rank}P(\lambda)=\operatorname{rank}((\lambda X-G)B)
=\operatorname{rank}(\lambda X-G)=\omega
\]
for all \(\lambda\). Also \(H_A=GB=(GU)XB=FH\) with \(F=GU\), so
\((5a)\) holds. Conversely, a feasible pair \((H,H_A)\) admits
\(X,B,U,V\) by rank factorization and \(S\) by the left-inverse construction.

The \(\omega=0\) case is handled by \(H=H_A=0\). The number of variables is
\[
O(q\omega+\omega k+q\omega+\omega q+k\omega+(2\omega-1)\omega q)
=O(n^3),
\]
the number of equations is polynomial, and the degrees are bounded by
\(2\omega-2\le2n\). The disjunction over \(\omega\) has at most \(n+1\)
branches. Hence the encoding has polynomial size. This proves
\(q1\in\exists\mathbb R\).

## Appendix C. Verification record

See `paper/verification_log.md`.

**Reproducibility.** The Lean sources are mirrored under `paper/lean/Q1Paper/`;
the WSL build command is `bash scripts/check.sh`. The exact Python checks are
under `tools/verification/` and are summarized in `paper/verification_log.md`.
These checks are finite evidence; they are not proofs and do not replace the
paper arguments or the Lean kernel.

Lean declarations currently covering the algebraic kernel:

- `Q1Paper.ker_compressed_iff` (Lemma A compression criterion);
- `Q1Paper.mem_freePairSpace_iff`, `finrank_freePairSpace_add_ker`, `kappaObs_eq_mul_freePairSpace` (Lemma B free-pair space);
- `Q1Paper.exists_solution_iff_span_le_range`, `exists_solution_iff_range_eq_sup_span` (Lemma C consistency);
- `Q1Paper.bezout_of_gcd_eq_one`, `Q1Paper.sum_sq_eq_zero_iff` (Lemma D Bezout/positivity core);
- `Q1Paper.G_form_iff` (Lemma C `G=FX` substitution);
- `Q1Paper.injective_of_leftInverse`, `finrank_le_of_leftInverse`, `kappaObs_zero` (Lemma F r=0 core);
- `Q1Paper.pairMap_apply`, `Q1Paper.ker_pairMap`,
  `Q1Paper.finrank_range_pairMap`, `Q1Paper.finrank_range_pairMap_common`;
- `b24_factor`, `b24_factor_unique`
  (reused B.24 quotient-factor lemmas, rebuilt in the new project);
- `KappaObs.kappaObs_eq_row_count` (reused effective-dimension lemma).

The complexity/QE steps are not Lean-formalized; see `LEAN_MAP.md`.

The r=0 rectangular-adjugate construction is checked on 300 random full-row-rank
linear pencils by `tools/verification/c315_r0_left_inverse.py`; the Gram
certificate (including negative controls with a common root) is checked on 500
random polynomial families by
`tools/verification/c316_gram_certificate_random.py`; Cauchy–Binet and the
shifted index are checked on 200 random pencils by
`tools/verification/c317_cauchy_binet_random.py`. These are finite exact
checks, not proofs.
