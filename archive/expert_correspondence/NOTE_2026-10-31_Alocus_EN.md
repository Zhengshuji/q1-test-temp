# Short note: two observations on the (A)-locus, and one question

**Date:** 2026-10-31. **Audience:** the reviewer (QA12). Self-contained.

Following your Priority 2 and 3, I did two things: a realization theorem (reported separately) and two probes of
the (A)-locus in the R17 instance. This note records the probes, and ends with one question about how to
compute the components of that locus.

## 1. Setup

The R17 instance: `n = 8, p = 2, r = 1`, `C = [e₁; e₂]`, `A : e₁ ↦ e₃, e₂ ↦ e₄, e₃ ↦ e₇, e₄ ↦ e₈, e₅ ↦ e₅,
e₆ ↦ e₆, e₇ ↦ e₁, e₈ ↦ e₂`, `L₀ = e₃`. Then `r₁ = 4`, `V = span(e₃,e₄,e₅,e₆)`, `n₀ = 6`, `n₀ − p = 4`.
At order `q = 3` we have `d = 3`, and the Grassmannian is `Gr(3, K_L)` with `dim K_L = 5`.

## 2. Observation 1: the (A)-locus behaves differently on different rank strata

Stratifying by `r = rank(CAZ) ∈ {0,1,2}`, over 400 sampled `Z`:

| r | (A) holds | of which (S) holds |
|---|---|---|
| 1 | 0 (3 samples, all fail (A)) | — |
| 2 | **54** | **0** |

The known feasible point of R17 has `r = 1` and satisfies both (A) and (S). So the two strata behave
differently: the `r = 2` stratum that sampling reaches is uniformly bad, while the feasible point sits in the
`r = 1` stratum.

I do not claim this is a theorem; it is an exact-arithmetic observation over a sample. But it matches your
point that one cannot assume "nonempty open subset = whole component".

## 3. Observation 2: the feasible point looks isolated

Starting from the feasible `Z₀ = span(e₄ − e₇ − e₈, e₅, e₆)` and adding rational perturbations inside `K_L`
(coefficients in `{−2/7, …, 2/7}`), 60 perturbations:

| after perturbation | count | (A) | (S) |
|---|---|---|---|
| r = 1 | 2 | no | yes |
| r = 2 | 54 | no | no |
| r = 2 | 4 | yes | no |

No perturbation satisfied both (A) and (S), and `rank(CAZ)` jumps to 2 under essentially every perturbation.
Within this sample the feasible point is isolated, not part of a positive-dimensional family.

Caveat: this is a sampling statement with a fixed perturbation radius; a family could exist farther away, or in
directions I did not sample. It is evidence, not proof.

## 4. A discarded attempt (recorded for honesty)

I tried to reformulate (A) at rank `r` as `A(Z·ker(CAZ)) ⊆ Z`. On checking, that is **the same statement**
(`AZR_Z` is by definition `A` applied to `Z·ker(CAZ)`), so it is a tautology and I discarded it rather than
recording it as a result.

## 5. The question

To go beyond sampling I need the irreducible components of
`{Z ∈ Gr(d, K_L) : rank[Z, A Z R_Z] = d}` for fixed `(A, C, L₀, q)`.

- Is there a cheap structural description for this particular locus (it is defined by maximal minors of a
  matrix that is bilinear in `Z`), or does one have to run a Gröbner/resultant computation?
- If the latter, is there a recommended formulation (e.g. treat `Z` as a matrix of rank `d` and use the
  `(A)`-condition as a determinantal variety on the Stiefel coordinates)?

I ask because the project has no computer-algebra toolchain at the moment (only exact rational linear algebra),
and adding one is a substantial step that I would rather take with your guidance.

## 6. Where this leaves the complexity question

- Realization is free (separate note): the coupling does not restrict `(V, Z, Ā)`.
- Feasible thin-layer points appear isolated, and the "thick" `r = 2` part of the (A)-locus is uniformly bad.

If both observations hold in general, the feasible set at a thin order is a finite (or at least
low-dimensional) exceptional set, which points towards a decidable/polynomial outcome rather than hardness.
I would like your view before committing to either.
