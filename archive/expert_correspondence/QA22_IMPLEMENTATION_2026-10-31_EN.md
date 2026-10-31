# QA22 implementation report (2026-10-31, late evening)

**Audience:** the reviewer. Self-contained. This reports what was implemented from your QA22 review, with the
verification status of each item.

---

## 1. Status against your QA22 deliverables

| your item | what exists now | verification |
|---|---|---|
| §4.3 **coefficient-space experiment** (your "central computational module") | `tools/verification/coeff_space.py` + `proof/layer_program/c285` | 3 instances, criterion vs direct enumeration, **0 mismatches** |
| Priority 1 **Theorem A** (affine rational-curve theorem) | A2 §27: A1 (ℙ¹), A2 (𝔸¹), A3 (structure of `F`) | `c287`, two curves × 6240 `W`, **0 violations** |
| Priority 2 **skew-form pencils** | A2 §28 + `c286` | 30 pencils at `n=4`; **honest negative**: no new information |
| Priority 4 **PCC** | `proof/PCC/README.md` | definitions + ∃ℝ encoding + three open questions |
| G4 promoted to a named theorem | A2 §21 renamed, cross-referenced | also **Lean-verified** (below) |
| your §1.2 final semantic Lean theorem | partially: the dimension bridge is now Lean | see §3 |

---

## 2. The coefficient-space module (your §4.3)

For fixed `S` with a polynomial basis `B(λ)` of `I_λ`, the module computes

`q_U(λ) = det[U | B(λ)] = Σ_j λ^j ⟨a_j, p_U⟩`, the linear data (`rank{a_j}_{j≥1}`, `dim K`, `dim ker a₀`),
and the criterion `feasible ⟺ Gr ∩ ℙ(K) ⊄ ℙ(ker a₀)`.

| instance | `m` | `r` | `deg q_U` | `rank{a_j}_{j≥1}` | `dim K` | criterion | direct enumeration |
|---|---|---|---|---|---|---|---|
| A (`c282` instance) | 4 | 1 | 3 | 3 | 1 | feasible | feasible (4 of 624 lines) ✓ |
| B (conic) | 4 | 2 | 2 | 2 | 4 | feasible | feasible (73 `W`) ✓ |
| **C (negative)** | 3 | 1 | 4 | 2 | 1 | **infeasible** | infeasible ✓ |

**Instance C matters**: `a₀ = a₁ + a₂`, so `a₀` vanishes on `K` while `K ≠ 0`. This is a concrete case where
`Gr ∩ ℙ(K)` is nonempty but lies entirely in `ℙ(ker a₀)` — i.e. exactly the situation that forced the
`⊄ {q₀ = 0}` clause. The criterion must carry it; a "dimension count + nonemptiness" test would answer wrongly.

Two of my own errors were caught while building this: I first mislabelled a feasible family as infeasible
(`v = (1,λ,λ²)`, where `u = e₁` gives the constant `1`), and the substitution then required a genuine
`a₀ ∈ span{a_j}` construction with no common root.

---

## 3. Lean: the two outstanding items are closed

### 3.1 G4 counterexample

`tools/lean/MyProof/G4.lean` (exit code 0):

```lean
theorem g4_real_zero (x y z : ℝ) (h : x^2 + y^2 + z^2 = 0) : x = 0 ∧ y = 0 ∧ z = 0
theorem g4_counterexample :
    (∀ x y z : ℝ, x^2 + y^2 + z^2 = 0 → x = 0 ∧ y = 0 ∧ z = 0) ∧
    (∃ x y z : ℂ, x^2 + y^2 + z^2 = 0 ∧ x ≠ 0)
```

### 3.2 Quotient-of-quotient: dimension instead of isomorphism

I could not find a quotient-of-quotient `LinearEquiv` in Mathlib (`quotQuotEquivQuotOfLe`,
`quotientQuotientEquiv`, `quotQuotEquiv` do not exist; the `liftQ` rewrite lemmas also resisted). **So I proved
the dimension statement instead**, by two applications of rank–nullity:

```lean
theorem finrank_quotQuot (S G : Submodule K W) (h : S ≤ G) :
    finrank ((W ⧸ S) ⧸ Submodule.map (Submodule.mkQ S) G) = finrank (W ⧸ G)
```

Combined with the previously formalized `dim_TS_inter_BS_sub`
(`dim (T ⊓ B) = dim T − dim ((T+B)/B)`) and the modular law, the semantic chain for
`dim(T_S ∩ B_S) = k − ℓ` is now machine-checked **up to the explicit type assembly** of `A(S)+S+G`
(routine, not formalized).

Regression: **15 files, all exit code 0**.

---

## 4. Theorem A (your priority 1)

A2 §27 now states and proves:

- **A1 (ℙ¹)**: `f` nonconstant of Plücker degree `d > 0` ⟹ every `W` fails somewhere on `ℙ¹`
  (the section `s_W` of `det(ℰ)^*` has `deg > 0`, so every section has a zero);
- **A2 (𝔸¹)**: `W` works for all finite `λ` ⟺ `s_W` is a nonzero constant ⟺ `div(s_W) = d[∞]`;
- **A3 (structure)**: `F = Gr ∩ ℙ(K) ∖ ℙ(ker a₀)`, **locally closed**.

Machine check `c287`, on the conic (`d = 2`) and a **cubic** (`d = 3`), 6240 `W` each:

| curve | feasible on 𝔸¹ | "no failure on ℙ¹" | affine-feasible but not failing at ∞ |
|---|---|---|---|
| conic | 368 | **0** | **0** |
| cubic | 240 | **0** | **0** |

What is **not** established: the dimension and irreducibility of `F`.

---

## 5. Skew-form pencils (your priority 2): an honest negative at `n = 4`

Formulation (A2 §28): with `A = L^⊥ = span{ω₀, ω₁}`, `ℙ(L) ∩ Gr(2,V)` is the set of 2-planes simultaneously
isotropic for every `ω ∈ A`. Experiment `c286`, 30 random integer pencils at `n = 4`:

- `rank(Q|_L)` was **2 or 4** in every case; **G3 degeneracy (rank 1) occurred 0 times**;
- the pencil invariants (`ρ_gen`, `dim K_A`, the singular parameters given by `pf(Q₀+tQ₁)`) showed **no
  correlation** with degeneracy.

The reason is structural: at `n = 4` there is only one Plücker quadric, so the skew-form framework is
*identical* to the `(2,4)` computation of §19 — no new information. **`n ≥ 5` is where the framework would
carry new content, and I did not do it** (the isotropic 2-planes of a pencil are hard to parametrize
explicitly, and `span(X)` is no longer governed by a single matrix rank).

---

## 6. What I would ask

**Q1.** Theorem A3 gives `F` as a locally closed subset. Is there a standard way to get `dim F` from the
linear data alone (e.g. `dim F = min(dim Gr ∩ ℙ(K), dim P(K))` minus the `ker a₀` part), or does it need the
actual intersection theory?

**Q2.** For `n ≥ 5` skew pencils: is the right object the **isotropic Grassmannian of a pencil** as studied in
the classical literature (e.g. via the Kronecker form of `Q₀ + tQ₁`), and is there a known description of its
linear span?

**Q3.** Your §4.3 asks also for `d_spec` and `d_image`. The module currently answers only existence. Is a
dimension computation for `Gr ∩ ℙ(K) ∖ ℙ(ker a₀)` worth doing now, or should it wait until the `n ≥ 5` case is
understood?

**Q4.** Given instance C (a genuine negative where `Gr ∩ ℙ(K) ⊆ ℙ(ker a₀)`), is there a **structural**
description of when this happens in terms of the pencil, rather than a case-by-case computation?

---

## 7. Files

- module: `tools/verification/coeff_space.py`; scan `proof/layer_program/c285`
- Theorem A: A2 §27; check `proof/layer_program/c287`
- skew pencils: A2 §28; check `proof/layer_program/c286`
- PCC: `proof/PCC/README.md`
- Lean: `tools/lean/MyProof/` (15 files, runner `tools/lean/check_lean.sh`) — new this round: `G4.lean`,
  and `finrank_quotQuot` in `A3sem.lean`
