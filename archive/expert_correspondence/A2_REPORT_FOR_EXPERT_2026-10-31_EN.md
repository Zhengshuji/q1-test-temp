# A2 report — spectral feasibility inside a fixed-`S` fiber (2026-10-31)

**Audience:** the reviewer. Self-contained. This reports what has been proved and machine-verified for
milestone A2, and isolates the one piece that is still open.

---

## 1. The question

Fix an admissible `S ⊆ G = V ∩ H` (`s = dim S`, `r = d − s`, `t = v − s`, `m = dim(H/S)`, `k = dim T_S`,
`B_S = G/S`). The algebraic-feasible extensions are

`Z = S ⊕ U`, `U ∈ Gr(r, H/S)`, `T_S ⊆ U`, `U ∩ B_S = 0`.

**A2 asks:** is there such a `U` for which the quotient pencil is full column rank for every `λ` (the spectral
condition `(S)`)?

Writing `π : W → W/S` and `P(λ) : V/S → W/S`, `P(λ)(v+S) = π(Av − λv)`, the failure condition is

> `(S)` fails at `λ`  ⟺  `ker P(λ)` contains a vector `v ∉ S` with `π(Av − λv) ∈ U`
> ⟺ (`U` meets `im P(λ)` **or** `P(λ)` itself already has such a kernel vector).

So the bad locus in the fiber is

`bad = { U : ∃λ, U ∩ im P(λ) ≠ 0 } ∪ { U : ∃λ, ker P(λ) ⊄ S }`,

and the second term is independent of `U`.

---

## 2. What is proved

### Proposition 1 (kernel vector ⟹ infeasible) — **also Lean-checked**

If there are `λ₀` and `v ∉ S` with `Av − λ₀v ∈ S`, then **every** `U` fails.

*Proof:* `T_{λ₀}(v+S) = 0` for every `Z ⊇ S`, so the induced map is never injective. ∎

Lean: `Submodule.mapQ` with a kernel vector is not injective (`A2.lean`, exit code 0).
Instance check: with `Ae₃ = e₅`, `Ae₄ = e₆` (so `A(V/S) ⊆ S`), all **120/120** algebraically feasible `U` fail.

### Proposition 2 (`m ≥ r + t + 1` ⟹ feasible)

For fixed `λ`, `Σ_λ = {U : U ∩ im P(λ) ≠ 0}` is the Schubert variety `Σ₁(im P(λ))` with
`codim = m − r − r_λ + 1 ≥ 2` (since `r_λ ≤ t`). A one-parameter family of such varieties has dimension at most
`dim Σ_λ + 1 < r(m − r)`, so the bad locus is a proper closed subset and a feasible `U` exists. ∎

Lean: the underlying dimension fact — `dim U + dim I > dim W ⟹ U ∩ I ≠ 0` — is machine-checked
(`A2dim.lean`, exit code 0, via `Submodule.finrank_sup_add_finrank_inf_eq`).

### Proposition 3 (the all-hyperplane case) — complete criterion

If for **every** `λ` the space `im P(λ) ∩ H/S` is a hyperplane, write it as the zero set of the linear form
`f_λ(u)`, with `f_λ = Σ_j λ^j f_j`. Put `L = ⋂_{j≥1} ker f_j`. Then

**feasible  ⟺  `f₀|_L ≠ 0`.**

*Proof:* `u ∈ L` gives `p_u(λ) := f_λ(u) ≡ f₀(u)` constant, so `u` is bad iff `f₀(u) = 0`. `u ∉ L` makes `p_u` a
non-constant polynomial, which has a complex root, so `u` is bad. ∎

Consequence: in this case the feasible set is a linear subspace minus a hyperplane — **decidable by linear
algebra**. Lean: the algebraic core (a polynomial of degree `≥ 1` over `ℂ` has a root) is machine-checked
(`A2root.lean`, exit code 0).

### Proposition 4 (`r = 1`, `k = 0`): complete classification

Let `d_max = max_λ dim_ℙ ℙ(im P(λ) ∩ H/S)`. The incidence variety
`{(λ,u) : u ⊆ im P(λ)}` has dimension `≤ 1 + d_max`, so `dim(bad) ≤ d_max + 1`, while `dim ℙ(H/S) = m − 1`.
Hence

| case | conclusion |
|---|---|
| `d_max ≤ m − 3` | **feasible** |
| `d_max = m − 2`, generic `λ` hyperplane | Proposition 3 criterion |
| `d_max = m − 2`, generic `λ` smaller | **feasible** (the generic part has dim `≤ m−2`, special `λ` are finitely many) |
| `d_max = m − 1` | **infeasible** (every `u` is bad) |

So A2 is **fully decided** for `r = 1`, `k = 0`.

**Verification on two instances:**

| instance | parameters | fiber sample | prediction |
|---|---|---|---|
| R17 | `m = 3`, `d_max = 1 = m − 2` | 196 feasible points, **147 satisfy `(S)` (75 %)**; bad = two lines | feasible ✓ |
| second | `m = 2`, `d_max = m − 1` | 24 points, **0 feasible** | infeasible ✓ |

For R17 the bad set was also computed by hand: `λ ≠ 0` gives the points `(−λ, 0, 1)`, i.e. the line `w₂ = 0`;
`λ = 0` gives `span(e₇, e₈)`, i.e. the line `w₁ = 0`. This matches the 49 failures in the sample exactly.

### Proposition 5 (general `r`, `k = 0`): the two extremes

With `c_λ = m − r − r_λ + 1`:

- `max_λ r_λ ≤ m − r − 1` (all `c_λ ≥ 2`) ⟹ **feasible**, by the same dimension count as Proposition 2;
- some `λ` has `r_λ ≥ m − r + 1` (`c_λ ≤ 0`) ⟹ `Σ_λ` is the whole Grassmannian ⟹ **infeasible**;
- `max_λ r_λ = m − r` (`c_λ = 1` for some `λ`) ⟹ **divisor case**, not settled in general.

For `r = 1`, `m − r = m − 1`, so "`c_λ = 1`" is exactly the hyperplane case (Proposition 3) and "`c_λ ≤ 0`" is
`im P ⊇ H/S` (the fourth row of Proposition 4) — consistent.

---

## 3. The open piece: the divisor case for `r ≥ 2`

When `c_λ = 1`, `Σ_λ` is defined by a single determinant:
`q_U(λ) = det[U | B(λ)]`, where `B(λ)` is a basis of `im P(λ)` with `m − r` columns. Then `U` is bad iff `q_U`
has a root, and feasibility is

> `∃U` such that `q_U(λ)` is a **nonzero constant**.

`q_U` is multilinear in the `r` columns of `U` (it is a `r × r`-minor-like expression) and polynomial in `λ`,
so this is a **polynomial system in the Plücker coordinates of `U`**. The top coefficient is `det[U | B₁] = 0`,
i.e. `U ∩ im B₁ ≠ 0` — a **Schubert divisor**, so the feasible set (if nonempty) sits inside a divisor.

For `r = 1` the form is linear and Proposition 3 decides it; for `r ≥ 2` I have no technique.

**I also have not treated `k ≥ 1` at all** (where `T_S ≠ 0` pins part of `U` and the fiber shrinks).

---

## 4. What would help

**Q1.** Is the dimension-count step in Proposition 2 acceptable as stated — that a one-parameter family of
Schubert varieties `Σ_λ` contains a union of dimension `≤ dim Σ_λ + 1`? I use this twice (Propositions 2 and 4)
and it is the load-bearing step of both.

**Q2.** For the divisor case with `r ≥ 2`: is there a known way to decide
"`∃U` with `det[U | B(λ)]` a nonzero constant"? Equivalently, a polynomial system on a Grassmannian with one
distinguished nonvanishing equation. This looks like the natural home of any hardness, but I have not built a
reduction.

**Q3.** Is `k ≥ 1` worth attacking now, or is the divisor case (`k = 0`) the more informative target? My guess is
that `k ≥ 1` only shrinks the fiber (it makes `U` contain a fixed subspace) and thus can only make feasibility
harder, but I have not checked this.

**Q4.** Given that Propositions 1–4 already decide `r = 1`, `k = 0` completely, is that the natural stopping point
for A2, with the divisor case handed to a separate milestone?

---

## 5. Files

- A2 document: `proof/incidence_strata/README.md` (§1–§8, including the delivery table and the Lean list)
- Lean (all exit code 0, regression over 9 files): `tools/lean/MyProof/A2.lean`, `A2dim.lean`, `A2root.lean`
- Instance checks: `proof/layer_program/c267_fiber_generic.py` (R17 fiber, 196 points),
  plus the second-instance run recorded in the A2 document
