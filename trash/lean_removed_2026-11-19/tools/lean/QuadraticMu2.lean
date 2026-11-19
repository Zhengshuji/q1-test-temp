import Mathlib

/-!
# The `μ = 2` quadratic of the `(3,1)` layer (Theorem C.3 / Theorem 11)

Formalises the algebraic core of the triangular construction (expert's argument, 2026-10-29).

Setting (in coordinates where `E = span(e₁ᵀ, e₂ᵀ)` and `wᵀ = e₁ᵀ`):

  `T`'s third column is `(a, b, c)ᵀ` (fixed, because rows of `C - T` lie in `E`),
  `D = [(u, b), (s, c)]` (the bottom-right 2×2 block of `C`),
  `gᵀ = (y, a)` (the first row's last two entries).

A vector `v = (0, z₁, z₂)` is an eigenvector of `C` iff `z = (z₁,z₂)` is an eigenvector of `D` **and**
`gᵀ z = y z₁ + a z₂ = 0`.  Since `z = (a, -y)` spans `ker gᵀ` (when `g ≠ 0`), the bad condition is
`det [z, Dz] = 0`, and expanding gives the quadratic

  `p(y,u,s) = a² s + a(u - c) y - b y²`.

The two theorems below are: (i) the expansion, (ii) `p` is not identically zero as soon as
`(a,b) ≠ (0,0)` — which is precisely the hypothesis "`T` has no nonzero eigenvector in `E^⊥`".
-/

namespace PRec

variable {K : Type*} [Field K]

/-- The bad condition `det [z, Dz]` with `z = (a, -y)` and `D = [(u,b),(s,c)]` expands to the
quadratic `a² s + a(u−c)y − b y²`. -/
theorem quad_det (a b c u s y : K) :
    a * (s * a - c * y) - (-y) * (u * a - b * y)
      = a ^ 2 * s + a * (u - c) * y - b * y ^ 2 := by
  ring

/-- **The quadratic is not identically zero.**  If `(a,b) ≠ (0,0)` then there are parameters
`(y,u,s)` with `p ≠ 0` — this is the step that makes the triangular construction produce a
witness (hence "the cell is not covered" in the `μ = 2` channel). -/
theorem quad_exists_ne_zero (a b c : K) (h : a ≠ 0 ∨ b ≠ 0) :
    ∃ y u s : K, a ^ 2 * s + a * (u - c) * y - b * y ^ 2 ≠ 0 := by
  by_cases ha : a = 0
  · have hb : b ≠ 0 := by
      rcases h with h' | h'
      · exact (h' ha).elim
      · exact h'
    refine ⟨1, c, 0, ?_⟩
    simp [ha, hb]
  · refine ⟨0, c, 1, ?_⟩
    have h2 : a ^ 2 ≠ 0 := pow_ne_zero 2 ha
    simpa using h2

end PRec
