# Claim ledger

Status values:

- **Proved**: complete proof in the paper (or a cited theorem), with no unproved gap.
- **Lean**: the literal statement is formalized and builds with allowed axioms.
- **Paper**: proof is written on paper, but not Lean-formalized.
- **In progress**: statement fixed, proof not complete.
- **Open**: not proved; cannot appear as a theorem.

## Lemmas

| ID | Statement (short) | Status | Proof / Lean |
|---|---|---|---|
| A | Compression and pencil criterion: \(K_0,N,H,H_A\); \((5a)\iff\operatorname{row}H_A\subseteq\operatorname{row}H\); \((5b)\iff\gcd\) of \(\omega\)-minors is constant; \(H_A=FH\) | Paper + Lean core | `Compression.lean` (`ker_compressed_iff`); `b24_factor`; paper §3/A.1 |
| B | Free-row parametrization: \(\mathcal T=\operatorname{row}[N\ AN]\), \(d_0\), \(\kappa_{\rm obs}=rd_0\), \(k\le d_0\le\kappa_{\rm obs}\) | Paper + Lean core | `FreeRows.lean` (`freePairSpace`, `finrank_domain_le_freePairSpace`); `FPT.lean` (`freePairDim_le_kappaObs`); paper §4/A.2 |
| C | Rank factorization and consistency: \(H=XB\), \(B_J=I\), \(G=FX\), \(H_A=GB\), \(Mb=c\), rectangular rank consistency, spectral reduction | Paper + Lean core | `FixedOrder.lean` (`G_form_iff`); `RankConsistency.lean`; paper §5/A.3 |
| D | Spectral certificate: Bezout degree bound, \(2\omega\)-Gram certificate, shifted index, Cauchy–Binet | Paper (Bezout/degree); Lean core | `SpectralCertificate.lean`; paper §6/Appendix A.4 |
| E | Fixed-order reduction and \(\mathcal L^{O(q^2)}\) theorem | Paper (conditional on Renegar `poly(B)`) | paper §8/A.5; `FixedOrder.lean`; `COMPLEXITY_AUDIT.md` |
| F | Fixed-\(\kappa_{\rm obs}\) reduction, \(r=0\) left-inverse branch, FPT theorem | Paper (conditional on Renegar `poly(B)`) | paper §9/A.5; `FPT.lean`; `COMPLEXITY_AUDIT.md` |

## Theorems

| ID | Statement (short) | Status | Depends on |
|---|---|---|---|
| 1 | \(q1\in\exists\mathbb R\) | Paper (Appendix B) | Lemma A + polynomial left-inverse certificate |
| 2 | Fixed \(q\): \(q1\in\mathrm P\), \(\mathcal L^{O(q^2)}\) | Paper + Lean core | Lemma C + Lemma E + real feasibility |
| 3 | Fixed \(\kappa_{\rm obs}\): \(q1\in\mathrm FPT\), \(f(\kappa)\operatorname{poly}(\mathcal L)\) | In progress | Lemma B + Lemma D + Lemma F + real feasibility |
| 4 | \(T\le\min\{\mathcal L^{O(q^2)},f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\}\) | Paper (real-RAM; bit under Cor 3b) | Theorems 2 and 3 |

## Lean-only verified so far

| Declaration | Statement | Axioms |
|---|---|---|
| `Q1Paper.pairMap_apply` | definitional unfolding of the pair map | allowed only |
| `Q1Paper.ker_pairMap` | kernel of the pair map = intersection of kernels | allowed only |
| `Q1Paper.finrank_range_pairMap` | rank-nullity for the pair map | allowed only |
| `Q1Paper.finrank_range_pairMap_common` | common-kernel form | allowed only |
| `Q1Paper.ker_compressed_iff` | compressed kernel inclusion criterion | allowed only |
| `Q1Paper.mem_freePairSpace_iff` | membership in free-pair space | allowed only |
| `Q1Paper.finrank_freePairSpace_add_ker` | dimension count | allowed only |
| `Q1Paper.kappaObs_eq_mul_freePairSpace` | effective dimension | allowed only |
| `Q1Paper.exists_solution_iff_span_le_range` | consistency via span containment | allowed only |
| `Q1Paper.exists_solution_iff_range_eq_sup_span` | consistency via range equality | allowed only |
| `Q1Paper.bezout_of_gcd_eq_one` | two-polynomial Bezout | allowed only |
| `Q1Paper.sum_sq_eq_zero_iff` | real sum of squares | allowed only |
| `Q1Paper.G_form_iff` | G=FX substitution | allowed only |
| `Q1Paper.injective_of_leftInverse` | left inverse => injective | allowed only |
| `Q1Paper.finrank_domain_le_freePairSpace` | k ≤ d0 | allowed only |
| `Q1Paper.freePairDim_le_kappaObs` | d0 ≤ κ | allowed only |
| `Q1Paper.finrank_le_of_leftInverse` | dimension bound | allowed only |
| `Q1Paper.kappaObs_zero` | r=0 parameter count | allowed only |
| `b24_factor` | quotient factorization | allowed only |
| `b24_factor_unique` | uniqueness of the quotient factor | allowed only |
| `KappaObs.kappaObs_eq_row_count` | effective dimension | allowed only |

"Allowed axioms" means `propext`, `Classical.choice`, `Quot.sound`; see `LEAN_MAP.md`.
