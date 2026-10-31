# Bottleneck report: the polynomial frame of `I_λ` (2026-10-31, late)

**Audience:** the reviewer. Self-contained. This is not a results report — it is a request for a
mathematical/algorithmic decision on one specific obstacle that blocks A3-1 and, downstream, A3-3 and A3-4.

---

## 1. Where we are in A3

Recall the main line: `q1 = A2 (fixed S) + A3 (∃S)`. Since A2's criterion collapses to linear algebra for `r = 2`
(A2 §29–31), the complexity of `q1` rests entirely on A3.

| item | goal | status |
|---|---|---|
| A3-1 | explicit `a_j(S)`, so that feasibility is `a₀ ∉ span{a₁,…,a_d}` | **blocked** (this report) |
| A3-2 | dominance of `π_S` | first data point only |
| A3-3 | shape of `∃S` (linear? semialgebraic?) | not started |
| A3-4 | restate `q1` as `∃S` + linear conditions | not started |

**A3-2's data point** (from the previous round): for the second instance (`n=6, p=1`, `D = G`, `dim 3`), sweeping
`S ∈ Gr(s,D)` and all admissible `U` gives **no feasible `S` at `q = 1,2,3,4`**; at `q = 4` the sweep is
**complete** (`d = 1` so `s ∈ {0,1}`, both with `r ≤ 1`). Since `q = 5` (`d = 0`, `Z = 0`) is trivially feasible,

> the second instance has `q_min = 5`.

That result used the **direct** test (`spectral_gcd` on `Z`), not the coefficient form, so it is unaffected by the
bottleneck below.

---

## 2. What we tried

`I_λ = im P(λ) ∩ (H/S)`. To get `a_j` we need a **polynomial frame** of `I_λ`, i.e. a polynomial matrix `B(λ)`
with `dim I_λ` columns whose columns span `I_λ` for **every** `λ` (including where the rank is constant and where
it may jump).

**Attempt: rational-function elimination.** We implemented exact arithmetic over `C(λ)` (numerator/denominator
pairs) and computed a basis of `I_λ` as a `C(λ)`-subspace:

1. build the pencil `P(λ) = A − λ·I` on `V/S`, in `W/S` coordinates;
2. compute the intersection `im P(λ) ∩ (H/S)` over `C(λ)` via the nullspace of `[P | −H]`;
3. clear denominators to get polynomials.

**Steps 1–2 are correct** — we checked the defining relation `P·a = H·b` explicitly on the c282 instance.
**Step 3 is where it fails.**

---

## 3. The failure, concretely

On the c282 instance (`n = 8`, `p = 2`, `r = 1`, `m = 4`), in the `H/S` basis `(e₄,e₆,e₇,e₈)`, the **true**
family is

$$I_\lambda=\operatorname{span}\{\,e_4-\lambda e_6,\ e_6-\lambda e_7,\ e_7-\lambda e_8\,\},$$

which has rank 3 for **every** `λ` (including `λ = 0`).

The frame produced by clearing denominators is

$$w_1=(-1,\ \lambda,\ 0,\ 0),\quad w_2=(-1,\ 0,\ \lambda^2,\ 0),\quad w_3=(-1,\ 0,\ 0,\ \lambda^3),$$

which has rank **3 for `λ ≠ 0` but rank 1 at `λ = 0`**.

So it is a `C(λ)`-basis but **not** a polynomial frame: the rank drops at `λ = 0`.

**Consequence.** The criterion "`det[U | B(λ)]` is a nonzero constant" is what we use to test
`U ∩ I_λ = 0 ∀λ`. It is valid only when the frames are related by a **unimodular** matrix over `C[λ]`
(our A2 §29.3, Proposition 3). The two frames above differ by a matrix with determinant `λ^{-6}` (up to a
constant), so the computed determinant acquires a spurious factor and the verdict is wrong. We observed exactly
this: the naive frame gives `a₀ = 0` and misplaced coefficients.

---

## 4. What we do have (and it is enough for A3-2)

Because `U ⊆ H/S` and `I_λ = im P(λ) ∩ (H/S)`, one has

$$U\cap I_\lambda \;=\; U\cap\operatorname{im}P(\lambda).$$

Hence

$$\boxed{\ U\cap I_\lambda=0\ \forall\lambda\ \iff\ \text{the gcd of the }(r+t)\text{-minors of }[\,U\mid P(\lambda)\,]\ \text{is a nonzero constant}\ }$$

This needs **no frame at all**. We implemented it (`feasible_by_minors`) and verified it on the c282 instance:
among the four `H/S` basis directions exactly **one** is feasible, matching the recorded fact that the feasible
`U`'s are precisely the multiples of `e₈`.

So the *decision problem* for fixed `S` is solved; what is missing is the **linear-in-`U`** form of the
condition, which is what would make `∃S` a clean algebraic question.

---

## 5. The precise question

Let `M(λ)` be a polynomial matrix and `I_λ = im M(λ) ∩ K` a family of subspaces of constant dimension `ρ`. We want
a polynomial frame `B(λ)` (an `m × ρ` polynomial matrix of constant rank `ρ`, spanning `I_λ` for all `λ`).

**Q1.** What is the standard algorithm here, in a form implementable for small matrices (our sizes: `m ≤ 6`,
`deg ≤ 4`)? Is it the **unimodular column reduction** of `Q(λ) = π ∘ P(λ)` (where `π: W/S → W/H`), i.e. compute
`Q·V = [H | 0]` with `V` unimodular and take the last columns of `V` as the kernel frame? If so, is there a
reference that states the algorithm with the Bezout/extended-gcd construction spelled out?

**Q2.** In our setting `w − h = 1` for **all** instances so far (because `H = ker[C; L₀]` and `W = ker C`, with `L₀`
a single extra row), so `π` is a **single linear functional** and `Q(λ)` is a `1 × t` polynomial row. Is there a
simple explicit kernel frame for a single row `(q₁(λ),…,q_t(λ))` that is guaranteed polynomial **and saturated**
(i.e. not merely a generating set with a common factor)? Our worry: the naive frame
`{(q_i·e_j − q_j·e_i)}` is polynomial and spans, but may fail to be a basis, and if the frame is not primitive the
criterion is again corrupted by a factor.

**Q3.** Is the coefficient-space theorem (`feasible ⟺ a₀ ∉ span{a₁,…,a_d}`) valid for **any** polynomial frame, or
only for unimodular-related ones? We believe the latter (Proposition 3), but if there is a weaker sufficient
condition — e.g. "two frames whose transition matrix has constant determinant", or "any two **primitive** frames" —
that would immediately relax the algorithm.

**Q4.** Given that the basis-free criterion works, is the linear form actually **necessary** for the complexity
programme? If the answer is "not necessary", we would drop A3-1 and go straight to A3-3 using the gcd criterion.

**Q5.** If the polynomial frame is genuinely expensive, is the "generic part + exceptional values" split
(our A2 §10.2) the right way to combine the basis-free criterion (valid only on the constant-rank stratum) with a
finite check at the jump points?

---

## 6. Why this matters

- If the linear form is available, `∃S` becomes: *does there exist `S` such that a `0` does not lie in the span of
  a `j(S)`* — a **rank condition on a matrix of polynomial functions of `S`**, which is the cleanest possible
  formulation and the natural input for a complexity classification (PCC, Q-A/Q-B/Q-C in `proof/PCC`).
- Without it, A3-2 can still proceed (we have a correct decision procedure), but A3-3's "is the feasible set
  linear / semialgebraic / all / empty" would have to be answered case by case, without the structural form.

---

## 7. Files

- attempt (with the blocking point documented in the module header): `tools/verification/coeff_of_S.py`
- basis-free criterion (verified): `feasible_by_minors` in the same file
- the A3 task page: `workspace/A3_basefamily/README.md`
- the sweep that produced `q_min = 5`: `proof/layer_program/c293_base_sweep.py`, results in A2 §32
