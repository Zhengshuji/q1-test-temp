# A2 — what is machine-checked, what is paper-only, and what is still open

> **ERRATA (added 2026-10-31, after QA20).**
> **(1) B.5 is withdrawn.** The two "feasible ⟺ `J_λ` constant" claims are **false**: they conflated the
> projective closure with the actual image. Counterexamples: `m = 2`, `J_λ = span(e₁+λe₂)` is nonconstant yet
> `W = span(e₂)` avoids every finite `J_λ`; `m = 3`, `J_λ = [1:λ:λ²]` has the line `x = 0` meeting only the
> closure at the unattained point `[0:0:1]`.
> **Replacement (the reviewer's criterion).** With a polynomial lift `v(λ) = Σ λ^j v_j` that is nowhere zero,
> feasibility ⟺ `v₀ ∉ span{v₁,…,v_D}`. This is exact and depends on the coefficient vectors, not the degree.
> **(2) B.2 row 2 needs `rank P` constant.** Upper semicontinuity fails without it; counterexample
> `P(λ) = [f+λe₁ | f+λe₂]`, `H = span(e₁,e₂)`: generic `I_λ = span(e₁−e₂)`, but `I_0 = 0`.
> **(3) Lemma 10.1′ is confirmed** with the reviewer's bundle proof (`φ : E → (W/H)×A¹`, constant rank ⟹ kernel
> subbundle ⟹ free section module over `C[λ]`).
> **(4) G.3** is better phrased as: feasible ⟺ `q₀ ∉ I(X)₁` where `X = Gr(r,m) ∩ L`.
> **(5) G.6**: Zariski density does **not** pass to the constrained section `X`; real and complex feasibility must
> be treated separately.
> **(6) G.7**: the inequality is right but needs `T_S ∩ B_S = 0` as well.

**Audience:** the reviewer. This note records the current state of A2: the Lean coverage (with the exact
statements), the paper proofs that are **not** machine-checked (so they can be audited), and every remaining gap
with a concrete question.

---

## Part A — Lean-checked (11 files, all exit code 0)

Regression: `tools/lean/check_lean.sh`, all 11 files compile with `lake env lean`, exit code 0.

| File | Theorem(s) | What it establishes |
|---|---|---|
| `A2.lean` | `mapQ_not_injective` | if `v ∉ S` and `T v ∈ Z` then the induced `mapQ` is not injective — the kernel obstruction (Prop. 1) |
| `A2dim.lean` | `inf_ne_bot_of_finrank_add` | `dim U + dim I > dim W ⟹ U ∩ I ≠ 0` — the dimension core of Prop. 2 |
| `A2root.lean` | `exists_eval_eq_zero` | a polynomial of degree `≥ 1` over an algebraically closed field has a root |
| `A2prop3.lean` | `polyOf_of_vanishing` | if `f_j(u) = 0` for `1 ≤ j ≤ D` then `p_u(λ) = Σ λ^j f_j(u)` is the constant `f_0(u)` |
| | `polyOf_natDegree_pos` | if some `f_j(u) ≠ 0` with `j ≥ 1` then `deg p_u ≥ 1` |
| `R17Cert.lean` | `cert_t2`, `cert_t1` | the two R17 left-inverse certificates `X(λ)T(λ) = I` (degree 1 and degree 0) |
| `TheoremC.lean`, `TheoremD.lean`, `TheoremE.lean` | (earlier) | the structural theorems C, D, E |
| `QuotientPencil.lean` | (earlier) | first step of the quotient identity |
| `CoreLemma.lean` | (earlier) | `ker(CAZ) = Z ∩ V` |
| `ExistsRLemmas.lean` | (earlier) | left inverse ⟹ injective; `rank P = dim V` |

**What is therefore machine-checked for A2:** the two universal obstructions (kernel and `T_S`-type kernel),
the dimension lemma behind Prop. 2, the two algebraic steps behind Prop. 3, and the two R17 certificates.

---

## Part B — Paper-only statements (please audit these)

### B.1 Proposition 3 (all-hyperplane case) — complete statement

Assume `k = 0`, `r = 1`, and `I_λ` is a hyperplane of `H/S` for **every** `λ`. Write `I_λ = ker f_λ` with
`f_λ = Σ_{j=0}^{D} λ^j f_j`, a **polynomial** family of nonzero linear forms, and put `L = ⋂_{j≥1} ker f_j`.
Then

> feasible ⟺ `f_0|_L ≠ 0`.

*Proof.* For `u ∈ L`: `p_u(λ) = f_λ(u) = f_0(u)` is constant, so `u` is bad iff `f_0(u) = 0`.
For `u ∉ L`: some `f_j(u) ≠ 0` with `j ≥ 1`, so `p_u` has degree `≥ 1` and hence a complex root, so `u` is bad. ∎

**Lean status:** both steps are Lean (`polyOf_of_vanishing`, `polyOf_natDegree_pos`, `exists_eval_eq_zero`).
The **paper** part is the existence of the polynomial family `f_λ`: a constant-rank family of hyperplanes over
`A¹` has a free annihilator module over `C[λ]` (PID), so a polynomial choice exists. **This step is not
machine-checked** — please check that it is the right hypothesis (constant rank of the hyperplane family, not
just of `P`).

### B.2 Proposition 4 (`r = 1`, `k = 0`) — the four-row classification

With `d_max = max_λ dim_ℙ ℙ(I_λ)` and `dim ℙ(H/S) = m − 1`:

| condition | conclusion |
|---|---|
| `d_max ≤ m − 3` | feasible |
| `d_max = m − 2` and generic `λ` gives a hyperplane | Prop. 3 criterion |
| `d_max = m − 2` attained only at finitely many `λ` | feasible |
| `d_max = m − 1` | infeasible |

*Proof sketch.* The incidence variety `{(λ, u) : u ⊆ I_λ}` has dimension `≤ 1 + d_max`, so its projection (the
Zariski closure of the bad locus) has dimension `≤ d_max + 1`. Row 1: `d_max + 1 ≤ m − 2 < m − 1` ⟹ proper.
Row 3: the generic part contributes `≤ m − 2`, and each exceptional value contributes a single proper subspace,
so the closure has dimension `≤ m − 2`. Row 4: `I_λ = H/S` for some `λ` makes every line bad. Row 2: upper
semicontinuity of `λ ↦ dim I_λ` means that if the generic value is already the maximum `m − 1` (vector
dimension), it cannot drop at exceptional values, so `I_λ` is a hyperplane for every `λ` and Prop. 3 applies.
∎

**Not machine-checked** (needs projective dimension theory and upper semicontinuity).

### B.3 Lemma 10.1′ (polynomial basis) — and its counterexample

**Statement.** If `rank P(λ) ≡ ρ` and `dim I_λ ≡ d`, then there is a polynomial matrix `B(λ)` with
`im B(λ) = I_λ` and `rank B(λ) = d` for every `λ`.

*Proof.* `im P(λ)` is a rank-`ρ` algebraic subbundle of the trivial bundle on `A¹`; a constant-dimensional
intersection with the fixed subspace `H/S` is a rank-`d` subbundle. Its module of global sections is a finitely
generated projective `C[λ]`-module, hence free (PID), and a basis evaluates to a basis at every point. ∎

**Both hypotheses are necessary.** With `P(λ) = [e₁ + λf | λe₂]`, `H = span(e₁, e₂)`:
- `λ ≠ 0`: `im P = span(e₁ + λf, e₂)`, so `I_λ = span(e₂)`;
- `λ = 0`: `im P(0) = span(e₁)`, so `I_0 = span(e₁)`.

`dim I_λ ≡ 1` while the subspace jumps, so no polynomial basis exists. **Note:** in this example `rank P` also
jumps (2 → 1), so it is excluded by the *first* hypothesis; R17, by contrast, has `rank P ≡ 2` and `dim I_λ`
jumping (`1 → 2`), so it is excluded only by the *second*. The two hypotheses are independent.

**Not machine-checked** (module theory over `C[λ]`).

### B.4 The exact criterion for the divisor case

In the constant-rank divisor regime, for `U ∈ L := {q_j = 0, j ≥ 1}` one has `q_U ≡ q_0(U)`, hence

> feasible ⟺ `∃U ∈ Gr ∩ L` with `q_0(U) ≠ 0` ⟺ `Gr ∩ L ⊄ {q_0 = 0}`.

**This cannot be turned into a dimension count.** The alternative `Gr ∩ L ⊆ {q_0 = 0}` is exactly the
infeasible case (if `q_0(U) = 0` then `q_U ≡ 0`, so `U` meets `I_λ` for *every* `λ`), not a null set. So the
earlier sufficient condition `E < r(m−r)` is withdrawn, and I believe no dimension-theoretic repair exists.

### B.5 The two complete sub-cases of the divisor problem (`r = 1`, `m = 2, 3`)

- `m = 2`, `r = 1`: `W` and `J_λ` are lines; `W ∩ J_λ = 0 ⟺ W ≠ J_λ`; `λ ↦ J_λ` is a rational map to `P¹`, so
  it is constant or surjective. Hence **feasible ⟺ `J_λ` constant.**
- `m = 3`, `r = 1`: `J_λ ∈ P²`, `W` a line. If `deg C ≥ 1` every line meets the curve, so infeasible; if the
  curve degenerates to a point, feasible. Hence **feasible ⟺ `J_λ` constant.**

Both are **paper-only** (they use the fundamental theorem of algebra / that a plane curve meets every line).

### B.6 Proposition 5 (general `r`, `k = 0`)

With `c_λ = m − r − r_λ + 1` (`r_λ = dim I_λ`): all `c_λ ≥ 2` ⟹ feasible; some `c_λ ≤ 0` ⟹ infeasible;
some `c_λ = 1` ⟹ divisor case. The quotient-by-`T_S` reduction makes the same trichotomy hold for `k ≥ 1`,
because the codimension `m − r − r_λ + 1` is unchanged. **Paper-only.**

---

## Part C — Open problems (please advise)

**G1. The degree bound for the polynomial basis.** Lemma 10.2(b) is not proved. Smith form gives existence only:
for `M(λ) = [[1,0,λ^D],[0,λ^D,1]]` the kernel basis has degree `2D`. R17's actual degree is 1 while a naive
bound would be 4.
*Question:* is there a valid bound for the *specific* minors matrix coming from a linear pencil, using minimal
indices / Forney indices? Is it even needed for the complexity result (the `∃R` encoding uses the left inverse,
not the basis)?

**G2. Existence of the polynomial basis (Lemma 10.1′).** The proof passes through "constant rank ⟹ subbundle ⟹
projective module over `C[λ]` ⟹ free". I am not certain the middle step is fully justified.
*Question:* is "constant dimension of the intersections `I_λ`" enough to make `{I_λ}` an algebraic subbundle of
the trivial bundle on `A¹`? Our counterexample suggests the *right* hypothesis is constancy of both `rank P` and
`dim I_λ`, but I would like confirmation that these two together really do give a subbundle.

**G3. The divisor case for general `r ≥ 2`.** The exact criterion is `Gr ∩ L ⊄ {q_0 = 0}`, i.e. a linear space
meeting the Grassmannian off a hyperplane.
*Question:* is there a known result on linear sections of a Grassmannian avoiding a hyperplane? This is the
precise form of the remaining difficulty, and I could not find it in the literature (search log attached).

**G4. `r = 1`, `m ≥ 4`.** For `m = 2, 3` the answer is "feasible ⟺ constant". For `m ≥ 4`, `W` is a hyperplane
and a curve in `P^{m−1}` need not meet every hyperplane.
*Question:* what is the right criterion for a rational curve in `P^{m−1}` to meet every hyperplane? Is there a
degree condition (e.g. curves of degree `≥ m − 1` meet every hyperplane)?

**G5. The generic/exceptional stitch.** The paper criterion is: `q_U ≠ 0` on `Ω = C ∖ E`, plus
`U ∩ I_{λ_j} = 0` at the exceptional values. But the generic basis need not specialize correctly.
*Question:* what is the clean way to state this? Should one work with a *rational* basis and the sheaf-theoretic
statement "the section has no zeros on `A¹`", rather than a polynomial basis?

**G6. Real versus complex.** The decision problem is over real subspaces, while the criteria are over `C`.
We use "the real Grassmannian is Zariski dense" for existence statements, but for the *algorithms* the
distinction may matter (e.g. `q_U` may have non-real roots).
*Question:* for the divisor case, is feasibility over `ℝ` equivalent to feasibility over `ℂ`? I suspect not
automatically.

**G7. Parameter space non-emptiness.** The dimension count must not be applied to an empty parameter space: the
fiber `{U : T_S ⊆ U, U ∩ B_S = 0}` is nonempty only if `r − k ≤ (m − k) − dim(B_S/T_S)`.
*Question:* is this exactly the right condition, and should it be a hypothesis of Prop. 2 as stated?

---

## Part D — Suggested questions to answer first

1. **G3** (the divisor case) is the only genuinely open mathematical question in A2.
2. **G1/G2** (degree bound, basis existence) matter only if the paper wants a *quantitative* statement; the
   qualitative criterion does not need them.
3. **G4/G5/G6** are refinements that a referee would likely ask for.

## Part E — Files

- A2 document: `proof/incidence_strata/README.md` (sections 1–13)
- Lean: `tools/lean/MyProof/{A2,A2dim,A2root,A2prop3,R17Cert}.lean` + the earlier six
- Regression: `tools/lean/check_lean.sh` (11 files)
- Instance checks: `proof/layer_program/c267_fiber_generic.py`, `c268_left_inverse_cert.py`
- Literature search log: `literature/SEARCH_LOG.md`
