# Index for the expert: four documents, and the three questions I need answered

> Date: 2026-10-29. This page is only an index; each linked item is self-contained.

> **Newest (2026-10-30)**: `COUNTEREXAMPLE_2026-10-30_EN.md` — a concrete counterexample to the dichotomy.
>
> **Newest**: `PROGRESS_AND_PLAN_2026-10-30_EN.md` (progress since the last report + the plan).
>
> **Single-document version**: `REPORT_FOR_EXPERT_2026-10-29_EN.md` merges all four documents below
> into one self-contained report (236 lines). If you only read one file, read that one.

## 1. Reading order

| # | file | what it is | why read it |
|---|---|---|---|
| 1 | `STATUS_FOR_EXPERT_2026-10-29_EN.md` | the problem, the layer/cell reduction, the five **proved cell criteria** `C.1`–`C.5`, **plus an addendum** with the ten-condition checker, the `μ = 2` end-to-end result and the `μ = 1` genuine instance | this is what currently stands |
| 2 | `LAYER_ATTEMPTS_2026-10-29_EN.md` | the **eight** layer-level claims I had to retract, each with its counterexample or reason, plus the five layer-level findings that survived | this is what does *not* stand, and why |
| 3 | `ERROR_PATTERN_2026-10-29_EN.md` | a self-audit: the retractions share one shape (a dropped necessary condition during a construction step) | so the failure mode is not repeated |
| 4 | `../paper_drafts/LAYER_31_REPORT_2026-10-29.md` | the long Chinese stage report (same content, more detail, with reproduction commands) | optional; for the record |

Two of the retractions in (2) were outright mathematical errors, not just gaps: the claim that
conditioned-invariant subspaces are closed under intersection (your counterexample), and the claim
that a diagonalizable `f` forces every cell to be bad (counterexample: `f = diag(1,2,3)`,
`E = ⟨(1,1,1)⟩`).

## 2. What is actually solid

- **Cell level, `(3,1)`:** five criteria, all with paper proofs:
  `μ = 3` (not covered), `μ = 2` (if and only if `T` has no eigenvector in `E^⊥`), `μ = 1` (same with
  `a^⊥`), `μ = 0` (always covered), and `w = 0` (always covered, any `μ`).
- **Verification for `μ = 2`** is the strongest: paper proof + Lean (the rank-one/two perturbation
  lemmas and the quadratic `a²s + a(u−c)y − by²` of your construction) + abstract models 295/295 +
  genuine `(A,C₀,L₀)` instances 43/43 + **end-to-end 12/12 with ten conditions checked one by one**
  (`dim U = 3`, `W₀ ⊆ U`, `w ≠ 0`, `(N)`, `μ ≥ 1`, `row(L₀) ⊆ V`, `dim V = 4`, type `(3,1)`, `(5a)`, `(5b)`).
- **Layer level, surviving:** `(N)` is exactly classical conditioned invariance w.r.t. `(A, 𝒥+𝒥A)`
  (28/28 exact check); the admissible family is closed under `+` (so a largest member exists); the
  dimension count `dim = 3(dim B − μ)`; one "always bad" lemma (a 2-dimensional scalar piece plus
  `μ ≤ 2` forces covering).
- **Layer level, not achieved:** any decision procedure. See the eight retractions.

## 3. The three questions

**Q1.** Given the retraction list, is the sensible deliverable of this project now
"the cell-level theory + the structural results, with the layer question as an explicit open problem"?
Or is there a formulation of the layer problem that avoids the pitfalls I kept falling into?

**Q2.** The one measurement that seems robust: for `dim B = 2`, `n = 6` and random `B`, in **28 of 40**
instances *every* admissible subspace had `μ = 0`, hence every cell was covered by `C.5`, hence the
layer was infeasible for a trivial reason. So the binding constraint looks like "does any admissible
`𝒰` meet `B` at all", not the spectral condition. Is that the right way to see it, and is that
question known to be tractable?

**Q3.** If the answer to Q1 is "continue", what is the *first* thing that must be done properly?
My own reading of my failures is that it is the following, and I would like confirmation:
write down all necessary conditions, build a constructive tool that produces admissible `𝒰`
(solving `(N)` directly, or restricting to generalized eigenspaces where `f`-invariance is automatic),
and only then make statements about the family — in that order.

## 4. My own position

I would close the layer level as an open problem and hand over what is proved. The cell-level
material is checked at four independent levels and has survived every audit so far; the layer level
has produced eight retractions and no theorem, and the retractions share a single cause that is
about my process rather than about the mathematics.
