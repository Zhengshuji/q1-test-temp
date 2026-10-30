# Short note: a two-parameter family of feasible thin-layer points (correction to my previous note)

**Date:** 2026-10-31. **Audience:** the reviewer (QA12). Self-contained.

This note corrects one claim of my previous short note ("the feasible point looks isolated"). It does not:
within the same instance there is an explicit **two-parameter family** of feasible points. I give the family,
the symbolic computation that produces it, the numerical check, and the boundary of the phenomenon.

## 1. The instance and the chart

R17 instance: `n = 8, p = 2, r₁ = 4`, `C = [e₁; e₂]`, `A : e₁ ↦ e₃, e₂ ↦ e₄, e₃ ↦ e₇, e₄ ↦ e₈, e₅ ↦ e₅,
e₆ ↦ e₆, e₇ ↦ e₁, e₈ ↦ e₂`, `L₀ = e₃`. Order `q = 3`, so `d = 3`; `V = span(e₃,e₄,e₅,e₆)`, `CA = [e₇; e₈]`,
`K_L = ker[C;L₀] = span(e₄,…,e₈)`.

Chart: the first two columns of `Z` are `e₄ + a e₇ + d e₈`, `e₅ + b e₇ + e e₈`, the third is `e₆ + c e₇ + f e₈`.
Then `CAZ` has rows `(a,b,c)` and `(d,e,f)`, so `r = rank(CAZ)` is the rank of that `2×3` matrix.

## 2. The symbolic computation

On the locus `r = 1` — i.e. `(d,e,f) = λ(a,b,c)` — the condition (A) is
`A(Z·ker(CAZ)) ⊆ im Z`, which is the vanishing of all `4×4` minors of the `8×5` matrix `[Z | A·Z·ker(CAZ)]`.

Two charts, computed symbolically:

- **Chart `c ≠ 0`:** the minors reduce to the factors `a, b, c, aλ+1`. Since the chart assumes `c ≠ 0`, the only
  consistent branch is `a = b = 0`, which contradicts `aλ+1 = 0`. **No (A)-points in this chart.**
- **Chart `c = 0`** (the boundary chart, where the known feasible point lives): write `(d,e) = μ(a,b)`. The
  minors reduce to `±ab, ±b², ±b(aμ+1)`, hence

$$\boxed{(A) \iff b = 0.}$$

## 3. The family

With `b = 0` and `d = μa`, `e = 0`, `c = f = 0`:

$$Z(a,\mu) = \big[\,e_4 + a\,e_7 + \mu a\,e_8,\ \ e_5,\ \ e_6\,\big],\qquad a\ne0.$$

For this `Z`: `S = V ∩ Z = span(e₅,e₆)`, `t = 2`, and the quotient pencil is
`T_λ = [[λ, 0], [0, λ + 1/(aμ)], [−1, 1/μ]]` (in the basis `e₃, e₄, e₇` of `ker C/Z`). Its three `2×2` minors are

$$\lambda\Big(\lambda+\frac{1}{a\mu}\Big),\qquad \frac{\lambda}{\mu},\qquad \lambda+\frac{1}{a\mu},$$

whose gcd is `1` (the constant term of the last factor is `1/(aμ) ≠ 0`). So **(S) holds for every `a ≠ 0`, `μ ≠ 0`**.

**Numerical check** (exact rational arithmetic) for `(a,μ) = (−1,1), (−2,1), (−1,2), (1/2,3), (3,−1/2)`:
`r = 1`, (A) holds, (S) holds — five for five.

## 4. Why the earlier "isolation" was wrong

My perturbation probe varied all three columns of `Z` (including `e₅, e₆`), and those directions destroy (A)
because they change which columns lie in `ker(CAZ)`. The family above keeps the second and third columns fixed
at `e₅, e₆` and moves only the first column inside `span(e₇,e₈)`.

## 5. The boundary of the phenomenon

The "one column outside, the rest inside" pattern is **not** what makes it work; it depends on which columns
lie in `ker(CAZ)` and on whether their `A`-images stay inside `im Z`:

| form | (A) | reason |
|---|---|---|
| `[e₄ + a(e₇+μe₈), e₅, e₆]` | yes | `ker(CAZ) = span(e₂,e₃)`, `A e₅ = e₅ ∈ Z`, `A e₆ = e₆ ∈ Z` |
| `[e₄, e₅ + a(e₇+μe₈), e₆]` | no | now `ker(CAZ) = span(e₁,e₃)`, and `A e₄ = e₈ ∉ im Z` |
| `[e₄, e₅, e₆, e₄ + a(e₇+μe₈)]` (q=2, d=4) | no | same: `A e₄ = e₈ ∉ im Z` |

## 6. What this means, and the question

- The feasible set at a thin order **can contain positive-dimensional families**; it is not a finite
  exceptional set. My earlier "isolation" claim is withdrawn.
- The family is `2`-dimensional here (`a, μ`), while the chart has `6` parameters and the `r = 1` locus of the
  (A)-variety has dimension `≈ 2` by a finite-field point count (`p = 3,5,7`: 16, 48, 96 points, consistent
  with `p²`). So this family may be *all* of the feasible part of the `r = 1` stratum.

**Question.** Is there a general formula for the dimension of the feasible family at rank `r`, in terms of
`n, p, d, r`? Concretely:

1. Is the feasible part of the `r = 1` stratum exactly the family above (up to the symmetry group), i.e.
   `dim = 2`?
2. For general `r`, does the same "keep `d − r` columns in `V` with `A`-invariant images, move the other `r`
   columns inside `V + U`" pattern give the right count?

A formula would turn the thin-layer feasibility question into a concrete dimension computation, which is what
I would like to aim at next.
