# Notes on the claims and their residual risks

This note accompanies the paper *Parameterized algorithms for functional observer
feasibility*. It records, claim by claim, where the author is least confident, so that a
reader can spend attention where it matters. It is not part of the paper and carries no
independent claims; the numbering below refers to the paper.

## 0. Status after the referee report

A first referee report was returned on the version that carried this note. Its verdicts
are folded in here.

| Risk | After review |
|---|---|
| 2.1 parameter | \(\kappa_{\rm obs}\) **is** the exact dimension of the free-pair space (natural); **optimality still open** — the three quotient levels of §10.2 are the research line |
| 2.2 compression | identity is **classical** (exterior-power Gram); the contribution is the compression, and §6.3 now says so |
| 2.3 fixed-order constants | count confirmed; construction cost now tabulated in §7; coefficient-size constants still paper-level |
| 2.4 \(r=0\) degree bound | **confirmed correct** for rectangular pencils; general \(d\) form added |
| 2.5 encoding | **both directions checked** by the referee; presentation split into soundness/completeness |
| 2.6 Renegar step | acknowledged as needing a fuller account (strict inequalities, disjunctions, bit growth); partly addressed, still the weakest presentation |
| — | two hard errors found by the referee (the \(\operatorname{diag}(1,1+\lambda)\) example and the \((GU)_iB\) dimension) are fixed in the current version |

## 1. What the paper claims, and what it does not

| Item | Statement | Status in the paper |
|---|---|---|
| Theorem 1 | fixed order \(q\): \(q1\in\mathrm P\), \(\mathcal L^{O(q^2)}\) | proved; constants flagged |
| Theorem 2 | fixed \(\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]\): FPT, all \(r\ge0\) | proved; bit model via Renegar |
| Corollary 2a | real-RAM form of Theorem 2 | immediate |
| Theorem 3 | \(q1\in\exists\mathbb R\) | proved; encoding in Appendix B |
| Proposition 3c | \(r=0\): deterministic exact polynomial test | proved; the finite linear system (R0) |
| Corollary 4 | \(T\le\min\{\mathcal L^{O(q^2)},f(\kappa)\operatorname{poly}(\mathcal L)\}\) | immediate |

The paper does **not** claim a new characterization (Fernando 2026a, 2026b settle that),
does **not** claim any hardness, and does **not** resolve the unrestricted complexity of
\(q1\). The new content is a polynomial-time reduction of the decision problem to a
finite-dimensional real-algebraic one, two parameterized consequences, and the
zero-free-row algorithm.

## 2. Residual risks, ranked

### 2.1 The parameter may not be the "right" one (highest concern)

\(\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]\le 2rn\) can be quadratic in \(n\). When it
is, \(f(\kappa_{\rm obs})\) is not a useful bound, and Theorem 2 is best read as a
*reduction* statement: \(q1\) reduces, in time \(f(\kappa)\operatorname{poly}(\mathcal L)\),
to a real problem with \(rd_0\) variables. The paper says this explicitly in §10.2 and
gives a family where \(n\to\infty\) while \(\kappa_{\rm obs}\le2\) (so the parameter is not
vacuous), but there is **no lower bound and no quotient argument**: one may hope to
divide \([N\ AN]\) by directions invisible to the spectral condition and obtain a smaller
parameter. If such a quotient exists, Theorem 2 weakens but does not break.

*What would settle it:* a family with large \(\kappa_{\rm obs}\) that is provably hard
for every small parameter, or an identification of the quotient.

### 2.2 The Cauchy–Binet aggregation may exist in the polynomial-matrix literature

§6.3 computes the Bézout Gram matrix of all maximal minors from
\(O(\binom{k}{\omega})\) determinants, using Cauchy–Binet twice, instead of enumerating
\(\binom q\omega\binom k\omega\) minors. We have not found this exact compression in the
literature we searched, but it is the kind of construction that can exist in the
resultant/Bézout-matrix literature (e.g. for resultant matrices of polynomial matrices),
and our search was by shape, not exhaustive. If it is known, the contribution of §6.3
shifts from "new" to "an application", and Theorem 2's novelty rests on the reduction and
the parameter instead.

*What would settle it:* a pointer to a source that states the Gram/Bézout compression for
the maximal minors of a pencil.

### 2.3 Constants in the fixed-order count

§7 states \(N\le2q^2+2q\), \(s=O(k^2)\), \(D=O(k)\) and hence
\((sD)^{O(N)}=\mathcal L^{O(q^2)}\). The structural count is, we believe, right, but the
constants (the \(O(k)\) in the disjunction over \(t\), the \(O(k^2)\) in \(s\)) were not
audited line by line, and the coefficient-size lemma of Appendix A.5 is paper-level.

*What would settle it:* an independent recomputation of \(s\) and \(D\) for one chart,
and a check of the coefficient-size lemma's three items.

### 2.4 The \(r=0\) degree bound

Lemma 8.1 rests on \(\deg S\le2\omega-2\) for **rectangular** pencils. We prove it by the
adjugate construction (Appendix B, A.5.1) and the argument is short, but the algorithm
solves the linear system *with* \(d=2\omega-2\): if the bound failed for some rectangular
pencil, the test would be incomplete (sound but not complete). Expert 85 endorsed the
route; the exact checks (`c315`, `c318`) exercise instances, not the general bound.

*What would settle it:* a line-by-line check of the rectangular adjugate argument, or a
counterexample search at small \(\omega\) with \(\deg S>2\omega-2\).

### 2.5 Completeness of the \(\exists\mathbb R\) encoding

Appendix B imposes (B.1) fixed-row and (B.2) free-row data constraints. **These were
missing in an earlier draft**: without them the encoding accepts arbitrary feasible
pencils and does not depend on the input. They are now stated and the two directions are
argued, but the equivalence has only been checked by hand, plus one witness instance
(`c319`). The witness direction is constructive and easy to trust; the forward direction
(from a solution of the encoding to a feasible \(L\)) is where a careful reader should
look.

*What would settle it:* a line-by-line check of both directions, in particular that (B.2)
is exactly membership in \(\operatorname{row}[N\ AN]\) and that the \(\omega=0\) branch is
neither stronger nor weaker than the condition.

### 2.6 The real-feasibility step

Theorems 1 and 2 apply Renegar's bound to the formulas of §7 and §8. The formulas contain
a strict inequality \(e_\omega(G_H)>0\) and a disjunction over \(t\); we treat \(s\) and
\(D\) as the counts above and assume the bound applies to the resulting quantifier-free
formula in the standard form. This is standard usage, but we have not written the
conversion explicitly.

## 3. Three questions

1. **Parameter.** Is \(\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]\) the natural
   parameter for this problem, or is there a quotient that should be taken first? (We know
   of no lower bound.)
2. **Compression.** Is the Cauchy–Binet aggregation of the Bézout Gram matrix (§6.3) known
   in the polynomial-matrix literature in this form?
3. **Counting.** Is the fixed-order count acceptable as stated, or should the disjunction
   over \(t\) be folded into \(D\) rather than \(s\)?

## 4. What would change the paper's claims

| If ... | then ... |
|---|---|
| a much smaller parameter works | Theorem 2 weakens to the reduction statement of §10.2 (already stated there) |
| the C–B compression is known | contribution 3 downgrades to an application; the paper still stands on Theorems 1–2 |
| the fixed-order counting is wrong | the exponent of Theorem 1 changes; polynomiality for fixed \(q\) is unaffected |
| a rectangular pencil needs \(\deg S>2\omega-2\) | Proposition 3c becomes one-sided; the \(r=0\) branch reopens |

## 5. Verification status

All exact checks are listed in Appendix C and `verification_log.md`; they are finite
evidence, not proofs. The Lean kernel covers the algebraic core (compression criterion,
free-pair dimension, rank consistency, Bézout for two polynomials, left inverse implies
injective); the counting, the encoding, and the \(r=0\) linear system are paper-level.
