# Paper → Lean coverage map

## Project

- WSL source: `/home/zsj/WorkSpace/lean4/Q1Paper`
- Mirror: `paper/lean/Q1Paper/`
- Toolchain: `leanprover/lean4:v4.35.0`, Mathlib `56a0058` (tag v4.35.0)
- Namespace: `Q1Paper`
- Build: `lake build Q1Paper` → 9076 jobs, 0 errors
- Axiom audit: every declaration below passes `#print axioms` with only
  `propext`, `Classical.choice`, `Quot.sound`

Paper item numbers refer to the current `paper/current/q1_parametric_algorithms.tex`.

## A. Matrix-level statements (the paper's own formulations)

| Paper item | Lean declaration | File | Coverage |
|---|---|---|---|
| Lemma 1 (rank identity) | `Q1Paper.rank_vstack_add_rank_mul` | `G4RankIdentity.lean` | **literal, matrix form** |
| Lemma 1, vector form | `Q1Paper.rank_fromRows_add_map` | `G4RankIdentity.lean` | literal: rank = rank P + dim M(ker P) |
| Lemma 4 (rank consistency) | `Q1Paper.exists_mulVec_eq_iff_rank_gram` | `G5GramRank.lean` | **literal, matrix form** |
| Lemma 4, augmented step | `Q1Paper.rank_augment_eq_iff` | `G5GramRank.lean` | literal |
| Lemma 4, Gram identity | `Q1Paper.augment_mul_transpose` | `G5GramRank.lean` | literal |
| Lemma 6 (iv) ⇒ (v) material | `Q1Paper.coeff_mul_apply` | `G3Coeff.lean` | coefficient of a matrix product |
| Lemma 6 (v) ⇒ (iv) | `Q1Paper.spoly_mul_pencil_eq_one` | `G3Coeff.lean` | literal |
| Lemma 6 (v) ⇒ (iv), ω = 1 | `Q1Paper.spoly_mul_pencil_zero` | `G3Coeff.lean` | special case |
| Lemma 6, product expansion | `Q1Paper.spoly_mul_pencil` | `G3Coeff.lean` | literal |
| Lemma 5 (Bézout, degree bound) | `Q1Paper.exists_bezout_family` | `G2Assembly.lean` | literal |
| Proposition 13 ($r=0$ construction) | `Q1Paper.exists_leftInverse_linear` | `G3LeftInverse.lean` | literal: $SQ=1$, $\deg S\le 2\omega-2$ |

## B. Abstract (linear-map level) statements

These are correct but are *not* the paper's matrix statements; they are the abstract cores
from which the matrix forms in §A are derived.

| Paper item | Lean declaration | File | Coverage |
|---|---|---|---|
| Lemma 1, abstract core | `Q1Paper.finrank_range_prod` | `RankIdentity.lean` | abstract |
| Lemma 2 (i), (5a) ⟺ row inclusion | `Q1Paper.ker_compressed_iff` | `Compression.lean` | abstract |
| Lemma 2 (ii), $H_A=FH$ | `Q1Paper.G_form_iff` | `FixedOrder.lean` | abstract |
| Lemma 2, pair map | `Q1Paper.pairMap_apply`, `Q1Paper.ker_pairMap` | `Basic.lean` | definition + kernel |
| Lemma 2, rank–nullity | `Q1Paper.finrank_range_pairMap`, `..._common` | `Basic.lean` | abstract |
| Lemma 3 (row pairs) | `Q1Paper.mem_freePairSpace_iff`, `Q1Paper.finrank_freePairSpace_add_ker` | `FreeRows.lean` | abstract |
| Lemma 3 (effective dimension) | `Q1Paper.kappaObs_eq_mul_freePairSpace` | `FreeRows.lean` | abstract |
| Lemma 3 (bounds) | `Q1Paper.finrank_domain_le_freePairSpace`, `freePairDim_le_kappaObs`, `kappaObs_zero` | `FreeRows.lean` | abstract |
| Lemma 4, range forms | `Q1Paper.exists_solution_iff_mem_range`, `..._span_le_range`, `..._range_eq_sup_span` | `RankConsistency.lean` | abstract |
| Lemma 6 (v) ⇒ (iv), algebraic | `Q1Paper.natDegree_det_le_sum`, `natDegree_det_le` | `DegreeBounds.lean` | degree of a determinant |
| Lemma 6, adjugate degree | `Q1Paper.natDegree_adjugate_le` | `DegreeBounds.lean` | literal |
| Lemma 6, block degree | `Q1Paper.natDegree_adjRowInverse_le` | `G3LeftInverse.lean` | literal |
| Lemma 6, adjugate identity | `Q1Paper.adjRowInverse_mul` | `G3Adjugate.lean` | literal, any `CommRing` |
| Lemma 5, two-polynomial case | `Q1Paper.exists_bezout_deg_lt`, `bezout_of_gcd_eq_one` | `BezoutDeg.lean` | literal |
| Lemma 5, coprimality | `Q1Paper.isCoprime_of_no_common_root` | `BezoutDeg.lean` | literal |
| Lemma 5, hyperplane avoidance | `Q1Paper.exists_forall_apply_ne_zero` | `HyperplaneAvoid.lean` | literal |
| Lemma 5, nonzero combination + roots | `Q1Paper.exists_ne_zero_linearCombination`, `exists_ne_zero_with_finite_roots` | `BezoutDeg.lean` | literal |
| Proposition 7, kernel identity | `Q1Paper.sum_sq_eq_zero_iff` | `SpectralCertificate.lean` | one step only |

## C. Not formalized (paper-level by decision)

| Paper item | Why |
|---|---|
| Lemma 2 (iii), pencil criterion at matrix level | needs the matrix block bookkeeping; abstract core exists |
| Lemma 3, matrix form of $\mathcal T$ | abstract dimension count exists |
| Lemma 6 (i) ⇔ (ii) ⇔ (iii), (iv) ⇒ (v), (v) ⇒ (i) | (iv) ⇒ (v) material is available (`coeff_mul_apply`); the rest is paper-level |
| Proposition 7 in full (the window certificate) | the statement (the matrix $Z$) is not yet fixed; see `for_expert/91_lean_followup.md` |
| Cauchy–Binet compression | Mathlib has no Cauchy–Binet; port plan under discussion with the expert |
| Theorems 1, 2, 3, Corollaries 1, 2 | bit complexity and $\exists\mathbb R$; no Mathlib infrastructure |

## D. Legacy

`Legacy/B24Phi.lean`, `Legacy/KappaObs.lean` carry declarations (`b24_factor`,
`b24_factor_unique`, `KappaObs.kappaObs_eq_row_count`) from an earlier paper version. They
compile and are axiom-clean, but they do not correspond to a statement of the current
paper; they are kept for traceability only.
