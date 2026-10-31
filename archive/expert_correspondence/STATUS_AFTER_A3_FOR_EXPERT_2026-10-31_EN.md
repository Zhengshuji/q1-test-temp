# Status after A3: what is proved, what is Lean, what is open (2026-10-31)

**Audience:** the reviewer. Self-contained. This supersedes the earlier A3 report and records the state after
implementing your `(k, ℓ)` stratification, including an honest account of the Lean coverage.

---

## 1. What was implemented from your last review

**Your `(k, ℓ)` stratification is now the organizing principle of A3.** Concretely:

- `ℓ(S) = rank(φ|_S)` is now computed alongside `k(S) = dim T_S`, and the identity
  `dim(T_S ∩ B_S) = k − ℓ` is the load-bearing fact.
- The two-stage filter `k ≤ r` and `ℓ = k` is stated and used.
- The `k = s = r` theorem is recorded: `T_S ∩ B_S = 0 ⟺ φ|_S` is injective, and
  `rank φ < s` ⟹ the layer is empty, `rank φ ≥ s` ⟹ the admissible locus is nonempty open dense.
- The fixed-plane obstruction is generalized to eigenspaces `E_μ = ker(A − μI) ∩ G` and to arbitrary
  `A`-invariant subspaces of `G`.

## 2. The audit you asked for — and my error

You were right to be suspicious of the 3-of-147 figure. **The experiment was wrong.**

Your theorem says `k = r` forces `U = T_S`. In my grid I let `U` range over `Gr(2, H/S)` **without** imposing
`T_S ⊆ U`, so most grid points were not admissible `U` at all; that is why `(A)` rejected 144 of them.

Redone correctly (`S = span(e₄, e₅)`, third instance):

| quantity | value |
|---|---|
| `A(S)` | `span(e₈, e₇)` |
| `k = dim T_S` | 2 |
| `Z = S ⊕ T_S` | `span(e₄, e₅, e₇, e₈)` |
| `(A)`: `rank[Z, AZR] = 4/4` | **True** |
| `(S)`: maximal-minor gcd degree = 2 | **False** |

So that `S` **is** algebraically admissible (the unique `U` works) and spectrally infeasible. The 3/147 figure is
withdrawn.

Also checked: `rank φ = 2 ≥ s = 2` for the third instance, consistent with the "open dense" conclusion.

## 3. Verification status, item by item

### 3.1 Machine-verified (exact rational arithmetic, 9 (instance, `S`) pairs)

| statement | result |
|---|---|
| Fact 1 (`S ⊆ D`) | 9/9 True |
| `dim(T_S ∩ B_S) = k − ℓ` | 9/9 agreement |
| pruning `k ≤ r` | fires on the third instance at `q = 3` (`k = 2 > r = 1`) |

Plus the regression test on the constructed instance with `ℓ < k` (`k = 2`, `ℓ = 1`, `dim(T_S ∩ B_S) = 1`).

### 3.2 Lean (all exit code 0; regression over 10 files)

| statement | file |
|---|---|
| `T_S ⊆ U ⟹ dim T_S ≤ dim U` (Fact 4) | `A3.lean` (`finrank_le_of_le`) |
| `dim A(S) ≤ dim S` (half of Fact 3) | `A3.lean` (`finrank_map_le_finrank`) |
| earlier: core lemma `ker(CAZ) = Z ∩ V` | `CoreLemma.lean` |
| earlier: `mapQ` with a kernel vector is not injective | `A2.lean` |
| earlier: `dim U + dim I > dim W ⟹ U ∩ I ≠ 0` | `A2dim.lean` |
| earlier: degree `≥ 1` over `ℂ` has a root | `A2root.lean` |

### 3.3 Paper only

- Fact 2 (`dim K ≥ s − k`) and the full `k = dim A(S) − dim(A(S) ∩ S)` (the half `k ≤ s` is Lean).
- Fact 5 (`B_{s,k}` is locally closed).
- The `k = s = r` theorem (partially checked: `rank φ = 2 ≥ s` on one instance).
- The recursion lemma for `k < r` (see Section 4).

### 3.4 **Not** done in Lean: the identity `dim(T_S ∩ B_S) = k − ℓ`

I attempted the Lean form
```lean
theorem finrank_quotient_sup_add (P Q : Submodule K W) :
    Module.finrank K (↥(P ⊔ Q) ⧸ (Q.comap (P ⊔ Q).subtype))
      + Module.finrank K ↥(P ⊓ Q) = Module.finrank K ↥P
```
and got the statement to elaborate (`finrank_quotient_add_finrank` and
`finrank_sup_add_finrank_inf_eq` both exist and apply), but the auxiliary step
`Q.comap (P ⊔ Q).subtype = Q` is **ill-typed** — the two sides live in different ambient types.

The route I would take next is rank–nullity instead of a quotient isomorphism: the composite
`P ↪ W ↠ W/Q` has kernel `P ∩ Q` and image isomorphic to `(P+Q)/Q`, so `finrank_range_add_finrank_ker`
gives the identity once one has `P/(P∩Q) ≅ (P+Q)/Q` (second isomorphism theorem,
`LinearMap.quotKerEquivRange`). I did not get this through.

**So: the central identity of the `(k, ℓ)` stratification is paper + 9-instance verification, not Lean.**

## 4. A negative result worth recording

The recursion for `k < r` **does not** produce an induction. The structural lemma is true —

> if `T_S ⊆ U` and `T_S ∩ I_λ = 0`, then `U ∩ I_λ = 0 ⟺ π_T(U) ∩ π_T(I_λ) = 0`

— and reduces the problem to `dim (m−k)` with extension dimension `r−k`. But the new family
`{π_T(I_λ)}` has dimensions `dim I_λ − dim(I_λ ∩ T_S)`, which is **not** `r_λ`, and the new family need not be
the intersection of a pencil's image with a fixed subspace. So the reduced problem is not of the same type.

**Consequence:** all of A3's layers reduce to `k = 2` (solved), `k = 1` (A2's `r = 1` classification), or `k = 0`
(A2's divisor case), but they do **not** collapse to a single hard core via induction.

## 5. What I would like your view on

**Q1.** Given that the `(k, ℓ)` identity is the central formula but is not Lean-verified, is it worth one more
focused attempt with the rank–nullity route, or is paper + 9 instances acceptable for the present stage?

**Q2.** The recursion failure (Section 4) seems to close the "induct on `r`" approach. Do you see an alternative
organizing principle, or is the divisor case now the single remaining mathematical obstacle?

**Q3.** Is the `k = s = r` theorem (equivalence of `T_S ∩ B_S = 0` with injectivity of `φ|_S`) the right "clean
statement" to record as the main A3 result, or would you rather see the full `(k, ℓ)` stratification stated as a
theorem (with the locally closed caveat)?

**Q4.** For the divisor case: the `r = 2` decomposition shows the difficulty is unchanged from `r = 1`. Is there
any reason to expect the divisor case to be easier for larger `r`, e.g. because `U` has more room?

---

## 6. Files

- A3 document (sections 1–22, including all corrections and the verification table): `proof/base_family/README.md`
- A2 document: `proof/incidence_strata/README.md`
- Lean sources: `tools/lean/MyProof/` (`A3.lean`, `A2.lean`, `A2dim.lean`, `A2root.lean`, plus the earlier files);
  regression runner `tools/lean/check_lean.sh`
- Instance computations: recorded in the A3/A2 documents and under `proof/layer_program/`
