# Progress after QA17: the divisor case reformulated (2026-10-31)

**Audience:** the reviewer (QA17). Self-contained. This reports the four deliverables you ordered
(A2.1–A2.4), with the corrections applied, and then the one new formulation that came out of them.

---

## 1. A2.1 / A2.2 — the corrections are in

All four corrections from your review are now in the A2 document:

1. **`I_λ` throughout.** The intersection with the ambient space is now `I_λ := im P(λ) ∩ (H/S)`,
   `r_λ := dim I_λ`, and every Schubert codimension is `m − r − r_λ + 1`.
2. **The `T_S` obstruction is stated as a universal test**: if `T_S ∩ I_λ ≠ 0` for some `λ`, then every
   admissible `U` fails, since every `U ⊇ T_S`. It is listed next to the kernel obstruction.
3. **Proposition 2 now covers general `k`**: after quotienting by `T_S`, the ambient is `(H/S)/T_S` of dimension
   `m − k` and the extension has dimension `r − k`, and the Schubert codimension is unchanged
   (`m − r − r_λ + 1`), so the dimension count goes through verbatim.
4. **The leading-coefficient claim is withdrawn.** With `B(λ) = Σ_j λ^j B_j` the top coefficient is
   `det[U | B_D]`, and `B_D` need not have full column rank; the "Schubert divisor" conclusion requires an
   extra hypothesis.

Also added: the dimension statement is now about the **Zariski closure** of the bad locus, plus the real-point
argument (the real Grassmannian is Zariski dense in its complexification), plus the upper-semicontinuity argument
in the `d_max = m − 2` row, plus the companion case `r = 1, k = 1` (then `U = T_S` is the unique extension, so
there is nothing to search and the test is a single pencil).

With that, the whole `r = 1` problem for a **fixed** `S` is decided: `k = 0` by the four-row classification,
`k = 1` by the direct test.

---

## 2. A2.3 — polynomial basis: the theorem and its obstruction

**Lemma 1.** If `dim I_λ = d` for **all** `λ`, then there is a polynomial matrix `B(λ)` with
`im B(λ) = I_λ` and `rank B(λ) = d` for every `λ`.

*Sketch:* the family is a rank-`d` algebraic subbundle of the trivial bundle on `A¹`; its module of global
sections is a finitely generated projective `C[λ]`-module, hence free (`C[λ]` is a PID), and a basis evaluates
to a basis of `I_λ` at every point.

**Lemma 2 (degree bound).** If moreover `rank P(λ) = ρ` is constant and `deg P = d`, then `B` can be taken of
degree `≤ ρ d (m − r)`. *Sketch:* `k ∈ I_λ` iff all `(ρ+1)`-minors of `[P(λ) | k]` vanish; these are linear in
`k` and of degree `≤ ρd` in `λ`, giving a polynomial matrix `M(λ)`, and the kernel of a constant-rank polynomial
matrix has a polynomial basis (Smith form). For a linear pencil `d = 1`, so `deg B ≤ ρ(m − r)`.

**The obstruction.** Constant rank is *necessary*, and it fails in the very example we care about: in R17,
`dim I_λ = 1` for `λ ≠ 0` but `dim I_0 = 2`. So there is **no** globally full-rank polynomial basis there, and
the naive criterion "`q_U(λ) := det[U | B(λ)]` is a nonzero constant" is valid only in the constant-rank regime.

The correct form separates the generic part from the finitely many exceptional values:
feasible iff there is `U` such that `q_U` (built from the generic basis) is a nonzero constant **and**
`U ∩ I_{λ_j} = 0` at each exceptional `λ_j`.

---

## 3. A2.4 — the coefficient equations are linear in Plücker coordinates

Write `q_U(λ) = det[U | B(λ)] = Σ_j λ^j q_{U,j}`.

**Claim.** Each `q_{U,j}` is a **linear** functional of the Plücker coordinates of `U`.

*Reason:* `det[U | B]` is multilinear in the `r` columns of `U` and transforms by `det g` under `U ↦ Ug`; the
Plücker coordinates are exactly the basis of such functionals. So `q_{U,j} = Σ_{|I|=r} c_{j,I} p_I(U)`.

Hence, in the constant-rank regime, feasibility is

> `∃` decomposable `p` in the linear space `L = {p : Σ_I c_{j,I} p_I = 0, j ≥ 1}` with `c_0(p) ≠ 0`,

i.e. a **linear space meeting the Grassmannian off a hyperplane**. For `r = 1` this is exactly the linear-algebra
criterion of Proposition 3; for `r ≥ 2` it is the "linear space ∩ Grassmannian" problem.

A dimension count gives a sufficient condition: with `E` equations, `dim(L ∩ Gr) ≥ r(m−r) − E`, so `E < r(m−r)`
suffices — but since `E ≤ D r` and `D ≤ ρ(m−r)`, this needs `ρ(m−r) < 1`, which fails in every case of interest.
So dimension counting cannot settle the divisor case.

**The dual form.** Put `W = U^⊥` and `J_λ = I_λ^⊥`. Then `U ∩ I_λ = 0 ⟺ W + J_λ = K*`, so the divisor case is

> does the family `{J_λ}` (the dual of a linear pencil, hence a **rational curve** in `Gr(r, K*)`) admit a
> **common complement** `W` of dimension `m − r`?

The two ends are known: if `dim span_λ J_λ ≤ m − r` the answer is yes (take `W ⊇ (span J_λ)^⊥`); if some
`J_λ = K*` the answer is no. The middle is open.

---

## 4. A concrete check: R17's bad set, decomposed

In R17 one computes

`I_λ = span(e₈ − λe₄)` for `λ ≠ 0`, and `I_0 = span(e₇, e₈)`.

The generic part has a degree-1 polynomial basis, `B(λ) = e₈ − λe₄`, consistent with Lemma 2's bound
`ρ(m−r) = 1·2 = 2`. Then

- for `λ ≠ 0`: `U = Cu` misses `I_λ` iff `u ∉ span(−λ, 0, 1)`, i.e. iff `w₂ ≠ 0` — the points `(−λ, 0, 1)`
  sweep the **line `w₂ = 0`**;
- for `λ = 0`: `U` misses `span(e₇, e₈)` iff `w₁ ≠ 0` — the **line `w₁ = 0`**.

So `bad = {w₂ = 0} ∪ {w₁ = 0}`, which matches the 49 failures among the 196 sampled points exactly, and matches
the four-row classification (special `λ` gives a hyperplane, generic `λ` gives points).

Note the methodological point: the generic part contributes a **curve of points**, not a family of hyperplanes,
so the "`q_U` is a nonzero constant" criterion cannot be applied directly — the generic/exceptional split is
necessary.

---

## 5. Literature check

I searched for the common-complement criterion. What exists is (a) common complements of linear subspaces over
finite fields, in the MRD-code literature; (b) common complements in Banach/Hilbert spaces; (c) generic
well-separating complements in Hilbert spaces; (d) subspace arrangement theory. **None of these gives a
criterion for a rational curve of subspaces in finite dimension.** So the divisor case sits in a gap: I can
neither prove it decidable from the literature nor cite a hardness result.

---

## 6. What I would like your view on

**Q1.** Is the linear-space formulation (Section 3) the right thing to push on, or is the common-complement dual
(Section 3, last paragraph) the better handle? The dual makes the *curve* structure explicit; the primal makes
the *Plücker linearity* explicit.

**Q2.** For a rational curve of `r`-subspaces in `K*` (dimension `m`), is anything known about the existence of a
common `(m−r)`-complement? Even a criterion under a genericity hypothesis (e.g. the curve is a rational normal
curve, which is what a linear pencil tends to produce) would be useful.

**Q3.** Given that `r = 1` is now complete for fixed `S`, should the next milestone be A3 (the base family
`B_{s,k}` and the `S`-selection problem), leaving the divisor case as a standing open problem?

**Q4.** Is the degree bound `ρd(m−r)` of Lemma 2 the sharp one, or can the structure of a pencil improve it? In
R17 the actual degree is 1 while the bound is 2, which suggests the bound is not tight.

---

## 7. Files

- A2 document (sections 1–11, all corrections applied): `proof/incidence_strata/README.md`
- Lean (exit code 0, regression over 9 files): `tools/lean/MyProof/A2.lean`, `A2dim.lean`, `A2root.lean`
- Instance checks: `proof/layer_program/c267_fiber_generic.py`
- Literature search log: `literature/SEARCH_LOG.md` (entry of 2026-10-31)
