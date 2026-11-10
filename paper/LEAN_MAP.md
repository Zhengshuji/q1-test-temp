# Paper ↔ Lean coverage map

## Project

- WSL source: `/home/zsj/WorkSpace/lean4/Q1Paper`
- Mirror: `paper/lean/Q1Paper/`
- Toolchain: `leanprover/lean4:v4.35.0`
- Namespace: `Q1Paper`

## Verified declarations

| Paper item | Lean declaration | File | Status | Coverage |
|---|---|---|---|---|
| Lemma A (compression kernel criterion) | `Q1Paper.ker_compressed_iff` | `Compression.lean` | Lean | literal |
| Lemma B (pair-map rank core) | `Q1Paper.pairMap_apply` | `Basic.lean` | Lean | definition |
| Lemma B (common kernel) | `Q1Paper.ker_pairMap` | `Basic.lean` | Lean | literal |
| Lemma B (rank-nullity) | `Q1Paper.finrank_range_pairMap` | `Basic.lean` | Lean | literal |
| Lemma B (common-kernel form) | `Q1Paper.finrank_range_pairMap_common` | `Basic.lean` | Lean | literal, common-kernel form |
| Lemma B (free-pair space) | `Q1Paper.mem_freePairSpace_iff` | `FreeRows.lean` | Lean | literal |
| Lemma B (dimension count) | `Q1Paper.finrank_freePairSpace_add_ker` | `FreeRows.lean` | Lean | literal |
| Lemma B (k ≤ d0) | `Q1Paper.finrank_domain_le_freePairSpace` | `FreeRows.lean` | Lean | literal for injective f |
| Lemma B (effective dimension) | `Q1Paper.kappaObs_eq_mul_freePairSpace` | `FreeRows.lean` | Lean | literal |
| Lemma C (consistency) | `Q1Paper.exists_solution_iff_span_le_range` | `RankConsistency.lean` | Lean | literal |
| Lemma C (range form) | `Q1Paper.exists_solution_iff_range_eq_sup_span` | `RankConsistency.lean` | Lean | literal |
| Lemma C (G=FX substitution) | `Q1Paper.G_form_iff` | `FixedOrder.lean` | Lean | literal, X left-invertible |
| Lemma F (left inverse => injective) | `Q1Paper.injective_of_leftInverse` | `FPT.lean` | Lean | literal |
| Lemma F (dimension bound) | `Q1Paper.finrank_le_of_leftInverse` | `FPT.lean` | Lean | literal |
| Lemma F (r=0 parameter) | `Q1Paper.kappaObs_zero` | `FPT.lean` | Lean | literal |
| Lemma F (d0 ≤ κ) | `Q1Paper.freePairDim_le_kappaObs` | `FPT.lean` | Lean | literal, r≥1 |
| Lemma D (two-polynomial Bezout) | `Q1Paper.bezout_of_gcd_eq_one` | `SpectralCertificate.lean` | Lean | literal for Euclidean gcd one |
| Lemma D (Gram positivity) | `Q1Paper.sum_sq_eq_zero_iff` | `SpectralCertificate.lean` | Lean | literal |

Reused from the previous Lean tree (rebuilt inside `Q1Paper`, not imported from `MyProof`):

| Paper item | Lean declaration | File | Coverage |
|---|---|---|---|
| Lemma A(ii), quotient factor | `b24_factor` | `Legacy/B24Phi.lean` | literal |
| Lemma A(ii), uniqueness | `b24_factor_unique` | `Legacy/B24Phi.lean` | literal |
| Lemma B, effective dimension | `KappaObs.kappaObs_eq_row_count` | `Legacy/KappaObs.lean` | literal |

Axiom audit (2026-11-10): every declaration listed above depends only on
`propext`, `Classical.choice`, `Quot.sound`; no `sorryAx` or custom axiom occurs.

## Planned modules and gaps

| Paper item | Planned Lean module | Expected coverage | Known gap |
|---|---|---|---|
| Lemma A | `Compression.lean` | `ker_compressed_iff`: compressed kernel inclusion ↔ `ker L ⊓ K0 ≤ ker(LA) ⊓ K0` | full pencil-gcd and matrix bridge still paper/planned |
| Lemma B | `FreeRows.lean` | `freePairSpace`, `mem_freePairSpace_iff`, `finrank_freePairSpace_add_ker`, `kappaObs_eq_mul_freePairSpace` | matrix row-space infrastructure |
| Lemma C | `RankConsistency.lean` | \(G=FX\), \(Mb=c\), rank consistency | rank of rectangular matrices; PSD Gram |
| Lemma D | `SpectralCertificate.lean` | two-polynomial Bezout from Euclidean gcd; Gram certificate/shifted index still paper-level | Cauchy–Binet in Mathlib is not available; must be proved or left as paper gap |
| Lemma E | `FixedOrder.lean` | `G=FX` substitution | full reduction equivalence and real-feasibility step not Lean |
| Lemma F | `FPT.lean` | `injective_of_leftInverse`, `finrank_le_of_leftInverse`, `kappaObs_zero`; full reduction equivalence still paper-level | bit complexity and QE not Lean |
| Lemma G (pencil test, §8.1) | — | paper only | needs polynomial-matrix Bézout over \(\mathbb Q[\lambda]\) (Mathlib has no univariate Bézout object for matrices); the identity \(S(\lambda)Q(\lambda)=I_\omega\) itself is elementary. Exact checks: `c318` |
| Theorem 1 | — | paper only | `ExistsR.lean` is not implemented; the direct encoding is paper-level |
| Theorems 1–3, Corollary 4 | — | paper only | Renegar/QE bounds and runtime |

## Rule

A paper statement may be labelled `[Lean]` **only** when:

1. its literal statement is a Lean declaration in this table;
2. `lake build Q1Paper` succeeds;
3. `#print axioms` shows only the three allowed axioms;
4. no `sorry`, `admit`, custom `axiom`, or `unsafe` occurs.

Otherwise the paper uses `[Paper]` and gives a complete paper proof or a precise citation.
