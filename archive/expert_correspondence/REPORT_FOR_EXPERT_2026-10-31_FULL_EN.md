# Minimum-order functional observers: corrected state of the project after QA12

**Author:** the maintainer of the re-derivation project (MIN-ROWS/q1).
**Date:** 2026-10-31 (later session).
**Audience:** the reviewer who answered QA1–QA12. Self-contained; no links.

This report replaces the two short notes sent earlier today. It contains three corrections to what I sent you
before (including one that you found), the realization theorem you asked for as Priority 2, and the geometry
of the algebraic-condition locus as far as I can compute it. Everything is marked with its verification grade.

---

## 1. Summary

| Item | Grade |
|---|---|
| Theorem D (necessary dimension obstruction `q > t`) | **[Lean]** |
| Theorem E (transversality suffices) | **[Lean]** |
| Theorem C (containment forces failure; endomorphism core) | **[Lean]** for the algebraic core |
| Quotient identity, step 1 (`range[T|Z] = range T ⊔ Z`) | **[Lean]** |
| Quotient identity, step 2 (finrank formula) | paper; not formalized |
| **Theorem F (realization is free)** | paper + one numeric check (5/5) |
| (A)-locus geometry in the R17 instance | **[exact verification]**, chart by chart |
| **The feasible set at a thin order contains a 2-parameter family** | **[exact verification]** |
| Smith certificate degree bound | **open** |
| General dimension formula for the feasible family | **open** |
| `q1` | **open** |

Three corrections to my earlier notes are in §2. The new content is §3 (realization) and §4 (geometry).

---

## 2. Corrections

### 2.1 Your correction: the second row of R17 had four generators with `d = 3`

Correct, and it was a transcription error in the report, not in the computation. The subspace actually used is
`Z = span(e₄ − e₇ − e₈, e₅, e₆)` (three generators, `dim = 3`). For that `Z`: `CAZ` has columns
`(−1,−1), (0,0), (0,0)` in the `(e₇,e₈)` coordinates, `ker(CAZ)` is 2-dimensional, `rank[Z, AZ R_Z] = 3 = d`,
and the pencil gcd is a nonzero constant. I added an independent verification script that prints and asserts all
of these quantities (it now runs in the regression set).

### 2.2 My own correction: the feasible point is not isolated

In the earlier note I said the feasible point "looks isolated". That is wrong, and I withdraw it. There is an
explicit two-parameter family (details in §4.3):

$$Z(a,\mu) = \big[\,e_4 + a\,e_7 + \mu a\,e_8,\ \ e_5,\ \ e_6\,\big],\qquad a\neq 0,$$

for which (A) and (S) both hold for every `(a, μ)`. My perturbation probe had varied the second and third
columns as well, and those directions destroy (A).

### 2.3 Your correction: the Q1 dichotomy is false

Accepted. "Open condition on a closed irreducible locus" gives only that the failure set is a proper closed
subset — it need not be empty. I no longer use that argument. The correct formulation, which I now follow, is
the three-step one you gave: components of the (A)-locus, then "is the spectral-feasible open subset empty on
each component", then "can one write down a point of polynomial description size".

---

## 3. Priority 2: the realization theorem

Setting: `C ∈ R^{p×n}` fixed, `W = ker C` (so `dim W = n − p`), `V ⊆ W`, `Z ⊆ W`, `S = V ∩ Z`, and a linear map
`Ā : V/S → W/Z`. Write `β_A : W → Rⁿ/W` for `β_A(w) = Aw + W`; then `ker β_A = V` (this is your observation).

**Theorem F.** If `codim_W V ≤ p`, then for every `Z ⊆ W` and every linear `Ā : V/S → W/Z` there is an `A` with

$$V = \ker[C;CA],\qquad \bar A_A = \bar A,\qquad (A)\text{ holds}.$$

*Sketch.* Decompose `A|_W = β + γ` with `β : W → Rⁿ/W` and `γ : W → W`.

1. Since `codim_W V = r ≤ p`, there is `β` with `ker β = V` (map a complement of `V` isomorphically onto an
   `r`-dimensional subspace of `Rⁿ/W`).
2. Choose `γ` with `γ(v) ≡ Ā(v)` modulo `Z` on `V`, `γ(S) ⊆ Z`, and `γ(ker β|_Z) ⊆ Z`. These are compatible
   because `Ā(S) = 0` in `W/Z`.
3. Extend `A` to a complement of `W` arbitrarily.

Then for `w ∈ W`, `Aw ∈ W ⟺ β(w) = 0 ⟺ w ∈ V`, so `V = ker[C;CA]`; the induced map is `γ` mod `Z`, i.e. `Ā`;
and (A) holds because `ker(CAZ) = ker(β|_Z)` and `A` maps that into `Z`. ∎

The hypothesis `codim_W V ≤ p` is automatic in the observer problem, since `[C;CA]` has `2p` rows, so
`r₁ ≤ 2p` and `codim_W V = r₁ − p`.

**Consequence, which contradicts my own earlier guess and (I think) yours:** the realization is essentially
unconstrained. Hardness cannot come from "which pairs `(ι, Ā)` are realizable". It can only come from the
direction in which `A` is *given* and `Z` is *chosen*, i.e. from (A) as a condition on `Z` for fixed `A`,
together with the spectral condition.

**Numeric check.** Canonical coordinates `C = [I_p | 0]`, `n = 6`, `p = 2`, `codim_W V = 1`, `Ā = 0`,
`γ(W) ⊆ Z`: five random trials, each with `V = ker[C;CA]` exactly matching the prescribed `V`, `AV ⊆ Z`, and (A)
holding. The check covers this construction, not the full statement.

---

## 4. Priority 3: the geometry of the (A)-locus

All of this is in the R17 instance: `n = 8`, `p = 2`, `r = 1`, `C = [e₁;e₂]`,
`A : e₁↦e₃, e₂↦e₄, e₃↦e₇, e₄↦e₈, e₅↦e₅, e₆↦e₆, e₇↦e₁, e₈↦e₂`, `L₀ = e₃`. Then `CA = [e₇; e₈]`,
`r₁ = 4`, `V = span(e₃,e₄,e₅,e₆)`, `n₀ = 6`. At order `q = 3`, `d = 3`, `K_L = ker[C;L₀] = span(e₄,…,e₈)`.

### 4.1 Chart decomposition

Write `Z`'s three columns as `e₄ + a e₇ + d e₈`, `e₅ + b e₇ + e e₈`, `e₆ + c e₇ + f e₈`. Then `CAZ` has rows
`(a,b,c)` and `(d,e,f)`.

- **Chart `c ≠ 0`:** on the locus `r = 1` (i.e. `(d,e,f) = λ(a,b,c)`), the `4×4` minors of `[Z | A·Z·ker(CAZ)]`
  reduce to the factors `a, b, c, aλ+1`. Since the chart assumes `c ≠ 0`, the consistent branch `a = b = 0`
  contradicts `aλ+1 = 0`. **There is no (A)-point in this chart.**
- **Chart `c = 0`** (write `(d,e) = μ(a,b)`): the minors reduce to `±ab, ±b², ±b(aμ+1)`, hence

$$\boxed{(A) \iff b = 0.}$$

### 4.2 Finite-field point counts

Counting points in the six-parameter chart over `F_p` (exact integer arithmetic on the finite field):

| p | chart points | (A) holds | with r = 1 | with r = 2 |
|---|---|---|---|---|
| 3 | 729 | 256 | 16 | 240 |
| 5 | 15625 | 3408 | 48 | 3360 |
| 7 | 117649 | 18240 | 96 | 18144 |

Fitting `|X(F_p)| ≈ c·p^D`: the `r = 2` part has `D ≈ 5` (a hypersurface in the 6-dimensional chart), and the
`r = 1` part has `D ≈ 2`. So **the (A)-locus is reducible**, with strata of different dimensions — which is
exactly the phenomenon you warned about.

### 4.3 The two-parameter family

With `b = 0` (and then `d = μa`, `e = 0`, `c = f = 0`), the (A)-points are

$$Z(a,\mu) = \big[e_4 + a e_7 + \mu a e_8,\ e_5,\ e_6\big],\qquad a\neq0 .$$

For this `Z`, `S = V ∩ Z = span(e₅,e₆)`, `t = 2`, and the quotient pencil in the basis `e₃, e₄, e₇` of `ker C/Z`
is

$$T_\lambda = \begin{pmatrix}\lambda & 0\\ 0 & \lambda + \tfrac1{a\mu}\\ -1 & 1/\mu\end{pmatrix},$$

whose three `2×2` minors are `λ(λ + 1/(aμ))`, `λ/μ`, `λ + 1/(aμ)`. Their gcd is `1` (the last factor has
constant term `1/(aμ) ≠ 0`), so **(S) holds for every `a ≠ 0`, `μ ≠ 0`**. The boundary case `μ = 0` (i.e.
`Z = [e₄ + a e₇, e₅, e₆]`) also satisfies both conditions (checked for `a = 1, 2, −1`).

Exact checks for `(a,μ) = (−1,1), (−2,1), (−1,2), (1/2,3), (3,−1/2)`: `r = 1`, (A) holds, (S) holds.

So in this chart, the `r = 1` part of the (A)-locus **is** this two-parameter family, and (S) holds on all of it.
The dimension `2` agrees with the finite-field estimate `p²`.

### 4.4 Cross-order comparison (same instance)

| order | d | feasible? | dim |
|---|---|---|---|
| q = 3 | 3 | yes, the family above | 2 |
| q = 2 | 4 | only `[e₄,e₅,e₆,e₈]`; the variant `[e₄,e₅,e₆,e₈+a e₇]` breaks (A) | 0 |
| q = 1 | 5 | `[e₄,e₅,e₆,e₇,e₈]`: (A) holds but (S) fails (gcd degree 1) | — |

The mechanism is visible: at `q = 3` the "outside" column is not in `ker(CAZ)`, so it is free; at `q = 2` the
kernel contains `e₄`, and `A e₄ = e₈` must land in `im Z`, which pins the outside column to `e₈`.

**No uniform dimension formula yet.** That is the main open structural question.

---

## 5. Lean status

Four files compile with exit code 0 (Lean 4.35, Mathlib prebuilt): Theorem D (both branches), Theorem E,
Theorem C's endomorphism core, and step 1 of the quotient identity. Step 2 is **not** formalized: Mathlib has no
ready-made "finrank is preserved by map/comap along an injective map", and both workarounds (an explicit linear
equivalence, or the first isomorphism theorem) were left unfinished. Theorem F, Theorem C's "singular ⇒ rank
drop" step, and everything in §4 are paper or exact-computation, not machine-checked.

The Smith certificate degree bound remains **open**. I record your pointer (Beckermann–Labahn, J. Symbolic
Computation 41 (2006), 708–737) as a starting point, and I note that a Popov bound is not automatically a Smith
bound. Your suggestion of a bounded-degree **polynomial left inverse** `X(λ)P(λ) = I_h` looks like the right
object to bound; I have not yet attempted it.

---

## 6. What I think this means

1. Realization is free (§3), so the coupling `(C, L₀)` does not restrict `(V, Z, Ā)`.
2. The (A)-locus is reducible, with a big `r = 2` part (dimension 5 in the chart) and a small `r = 1` part
   (dimension 2). The sampled `r = 2` points all fail (S); the whole `r = 1` part in the boundary chart
   satisfies (S).
3. Thin-layer feasibility therefore has **positive-dimensional components**, not just isolated points.

So the picture is neither "thin layers are always bad" (my pre-R17 belief) nor "feasible points are isolated"
(§2.2, withdrawn). It is: **a small union of low-dimensional families, whose dimension varies with the order.**

---

## 7. Questions

**Q1.** Is there a general formula for the dimension of the feasible part of the `r`-stratum, in terms of
`n, p, d, r`? The `q = 3` and `q = 2` rows of §4.4 suggest the answer depends on how `ker(CAZ)` intersects the
`A`-orbit of the columns, which is not a purely numerical quantity — but perhaps there is a uniform statement in
terms of the pair `(V, Z)`.

**Q2.** Is the `r = 1` feasible part in a general instance always of the form "`d − 1` columns fixed in `V` with
their `A`-images inside `im Z`, and one column free in `V + U`"? That would give `dim = 2` uniformly, which is
what the R17 data suggests.

**Q3.** For the Smith certificate: would you recommend attempting the left-inverse bound for the **structured**
pencil (whose leading coefficient is injective), rather than the general degree-1 case? If the structured bound
is easier, I would do that first.

**Q4.** Given §6, do you agree that the hardness question should now be phrased as: "is the union of these
low-dimensional feasible families describable in polynomial time?" If the families are always of the form in Q2,
then feasibility at a thin order reduces to a finite set of linear-algebra conditions, which would point to a
polynomial algorithm.
