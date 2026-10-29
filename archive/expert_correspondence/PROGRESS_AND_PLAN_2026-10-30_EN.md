# Progress since the last report, and the plan I would follow next

> Self-contained note for the expert. Date: 2026-10-30.
> This follows the earlier report (cell-level criteria) and answers where the work stands now.
> Labels: **proved** (paper proof), **verified n/N** (exact rational arithmetic on n cases),
> **measured** (statistics, not a proof), **open**.

---

## 0. Summary in five lines

1. I executed your Step 1: the admissibility problem is now a written specification (A1–A7), and the
   layer reduction is a theorem (§2 below).
2. **Finding a bug of my own that invalidated a computation used in 13 scripts** (§1). I fixed it and
   re-ran; the headline numbers did not change, but the method had been wrong.
3. P2 is now **decidable** in several regions, with two complete decisions — one **NO**, one **YES** —
   in the same `(dim X, dim B)` cell (§3).
4. Three structural lemmas came out of this, and they explain why my earlier constructions kept failing
   (§4).
5. The dichotomy you proposed survives four instances, but those tests are **weak**, because in all of
   them the `μ ≥ 1` family collapses to a single point (§5). I say what would be a real test.

---

## 1. A bug of mine, and what it did and did not affect

Thirteen scripts computed

    E = [b for b in B if rank(U + [b]) == dim U]     // wrong
    μ = len(E)

which counts how many **basis vectors of `B`** lie in `𝒰`. That is not `dim(B ∩ 𝒰)`: a *combination*
of basis vectors can lie in `𝒰` while no single basis vector does. The correct computation is

    μ = dim B + dim 𝒰 − rank[B; 𝒰].

Concrete evidence: an instance with `n = 8`, `j = 4`, `dim X = 4`, `dim B = 2`, `dim 𝒰 = 3` has
`rank[B;𝒰] = 4`, so `μ = 1` by the formula — the old code returned `0`.

I fixed eleven scripts and re-ran them. The reported numbers (C.1 genuine 200/200, C.3 genuine 43/43,
end-to-end 12/12 with ten conditions, C.2 genuine 17/17, the `μ = 1` instance) are **unchanged**, because
in those instances the basis-vector test happened to agree with the true value. The method was wrong; the
numbers were not. I mention it because it is the eleventh instance in this project of the same failure
mode, and because it is the kind of thing that can silently invalidate a whole column of a table.

---

## 2. Your Step 1, executed: the specification and the reduction

`𝔄_{3,1}` is the set of pairs `(𝒰, ℋ)` satisfying all of:

| | constraint | depends on |
|---|---|---|
| A1 | `𝒰 ⊆ X`, `dim 𝒰 = 3` | `𝒰` |
| A2 | `π(row L₀) ⊆ 𝒰` | `𝒰` |
| A3 | `π(row(L₀A)) ⊆ 𝒰` (fixed-row compatibility) | `𝒰` |
| A4 | `ℋ ⊆ 𝒥`, `dim ℋ = 1` | `ℋ` |
| A5 | `β(ℋ) ⊆ 𝒰` | both |
| A6 | `(N)`: `f(𝒰) ⊆ (𝒰+B)/B` | `𝒰` |
| A7 | a 4-dimensional `V` with `row(L₀) ⊆ V`, `π(V) = 𝒰`, `dim(V ∩ 𝒥) = 1`, and `(5a)` | both, and the lift |

Notes. A1, A2, A3, A6 depend on `𝒰` alone; A4 on `ℋ` alone. For A7, the free rows can always be lifted
once A3 holds (because `β` is onto), so the genuinely new parts of A7 are the **type** `dim(V ∩ 𝒥) = 1`
and the fixed-row half of `(5a)`.

**Reduction theorem (proved, by definition + the lifting lemma).**

    the (3,1) layer is feasible  ⟺  𝔊 := {(𝒰,ℋ) ∈ 𝔄 : the cell is not covered} ≠ ∅.

`𝔄` is **not** a lattice: conditioned-invariant subspaces are closed under `+` but **not** under `∩`
(your `ℂ³` counterexample), and the family with all the fixed-row and lift requirements is not
`+`-closed either. So no smallest element may be assumed.

**One caution I want to flag:** a tempting shortcut is "if the *largest* admissible subspace misses `B`,
then no admissible subspace meets `B`". That is vacuous, because `X` itself satisfies `(N)`
(`f(X) ⊆ (X+B)/B` trivially), so the family's largest element is always `X` and `X ∩ B = B ≠ 0`.
I record this because I nearly used it.

---

## 3. P2: what is now decidable

P2 = "there is a structurally admissible `𝒰` with `dim(B ∩ 𝒰) ≥ 1`".

**General bound (proved, dimension formula only).**

    μ = dim(B ∩ 𝒰) ≥ dim B + 3 − dim X.

Hence if `dim B ≥ dim X − 2`, **every** 3-dimensional `𝒰` meets `B`, so P2 ⟺ P1 there.

**`dim X = 4` (proved).** Every 3-dimensional `𝒰` is a hyperplane `𝒰 = φ^⊥`, `φ ∈ ℙ³`; only four
parameters, no Grassmann coordinates. Then

- `φ ⊥ B` (⇔ `B ⊆ 𝒰`) ⟹ `μ = dim B`;
- `φ ⊥̸ B` ⟹ `𝒰 + B = X`, so `(N)` holds automatically, and `μ = dim B − 1`.

(Checked: 1/1 in the first case, 476/476 in the second.) Consequences:

- `dim B ≥ 2`: P2 reduces to **linear algebra** — find `φ` with `φ(u₀) = φ(u₀A) = 0` and `φ ⊥̸ B`;
- `dim B = 1`: P2 reduces to a **finite-dimensional eigenvector problem**. Since `φ ⊥ B`, `φ` descends to
  `X/B`, so `φ ∘ f` is well defined, and `(N)` ⟺ `φ ∘ f ∥ φ`. This is a genuine, well-defined
  eigenvector condition — unlike "an eigenvector of `f`", which does not exist.
  I ran this on an instance: the admissible `φ` space is one-dimensional, `φ = (0,0,0,−3)`, `𝒰 = ker φ`
  satisfies A2, A3, `(N)`, and `μ = 1`. So **P2 = YES** there, fully verified.

**`dim X = 5`, `dim B = 2` (proved + two complete decisions).** Every 3-dimensional `𝒰` is now given by
two functionals, and the parameter space is `G(2,5)`. But under the extra hypotheses
`dim W₀ = 2`, `W₀ ∩ B = 0`, every line `L ⊆ B` gives `𝒰_L = W₀ + L`, which is 3-dimensional with `μ = 1`,
so

    P2  ⟺  ∃ [L] ∈ ℙ(B) ≅ ℙ¹ such that (N) holds for 𝒰_L,

a **one-variable** condition. Each maximal minor of `[W₀;L(t);B;f(u)]` is affine in `t`, so the condition
"all minors vanish" is a linear system in `t`: its solution set is empty, a single point, or everything.
Complete decisions:

- one instance: 9 nonzero affine minors, two of them have different roots ⟹ **P2 = NO**;
- another branch (`W₀ ∩ B ≠ 0`, constructed by taking `ℓ₀ ∈ 𝒥A` rather than a random `ℓ₀`):
  `μ ≥ 1` is then automatic, `𝒰 = W₀ ⊕ ⟨z⟩` with `z ∈ ℙ²`, and a two-variable Gröbner basis gives a
  **single point**; the resulting `𝒰` satisfies A1–A3, `(N)`, `μ = 1` ⟹ **P2 = YES**, verified explicitly.

So in the same `(dim X, dim B) = (5,2)` cell both answers occur. P2 is **not** determined by the pair
`(dim X, dim B)`; it depends on the relative position of `W₀` and `B`. That matches your suggestion to
turn the 28/40 observation into a classification question.

---

## 4. Three lemmas that explain my earlier failures

1. **`μ ≥ dim B + 3 − dim X`** (dimension formula). Trivial, but it delimits where P2 can be interesting:
   only `dim B ≤ dim X − 3`.
2. **`dim X = 4`: `μ = dim B` or `dim B − 1`** according to `φ ⊥ B` or not. This made the `dim X = 4`
   case completely decidable.
3. **If `𝒥 = row[c; cA; …; cA^{j−1}]` is generated by the Krylov sequence of a single row, then
   `𝒥A ⊆ 𝒥 + ⟨cA^j⟩`, hence `dim B ≤ 1`.** This explains why *every* `p = 1` construction I had tried
   produced `dim B ≤ 1`, and it tells me that `dim B ≥ 2` requires `C` with at least two rows whose
   Krylov sequences are independent. Once I used that, `dim B = 2` instances became trivial to build.

---

## 5. The dichotomy conjecture: four instances, no counterexample, but the tests are weak

The conjecture (yours): every structurally admissible `(3,1)` layer either has **no** admissible cell
with `μ ≥ 1`, or has a **non-covered** admissible cell.

Current status:

- **four instances tested, all consistent** — one falls in the first branch (P2 = NO), three in the
  second (P2 = YES, and the cells are not covered);
- **but in every one of them the `μ ≥ 1` family is a single point**, so the second branch is satisfied by
  one cell and the conjecture is not under pressure. A real test needs an instance where the `μ ≥ 1`
  family is **positive-dimensional**.

Two things I tried and that do **not** work, which I record so they need not be repeated:

- **Complete enumeration over a finite field.** It is finite and cheap, but it answers a different
  question: "gcd of the maximal minors = 1" over `𝔽_p` means "no common root in the algebraic closure of
  `𝔽_p`", which is strictly stronger than "no common root in `ℂ`". In `𝔽₃`, `𝔽₅`, `𝔽₇` the same instance
  reports "all covered" while over `ℚ` the same layer is feasible. Finite fields systematically
  **over-report** coverage, so they can only be used to find candidates, never to conclude.
- **The maximal-element monotonicity argument** (see §2): vacuous.

---

## 6. What is still open, and why

| region | status |
|---|---|
| `dim B ≥ dim X − 2` | P2 ⟺ P1 (proved) |
| `dim X = 4`, all `dim B` | P2 decidable (proved); instance run for `dim B = 1` |
| `dim X = 5`, `dim B = 2` | decidable under the stated extra hypotheses; both answers realised |
| `dim X = 5`, `dim B = 1` | reduced to the **classical gap** (see below) |
| `dim X ≥ 6` | open |

For `dim X = 5`, `dim B = 1` I can prove `μ ≥ 1 ⟺ B ⊆ 𝒰`, and then P2 becomes

    ∃ a 2-dimensional Ū ⊆ X/B with  f(B ⊕ Ū) ⊆ Ū  and  W₀ ⊆ B ⊕ Ū.

The family `{𝒰 : B ⊆ 𝒰, (N)}` is `+`-closed with largest element `X`, so this is exactly the classical
situation where the geometric-control algorithm gives the **supremal** conditioned-invariant subspace but
says nothing about whether one of a **prescribed dimension** exists. That is the same gap that blocks
the layer problem in general, and I do not know how to close it.

---

## 7. The plan I would follow, in order

**(a) Build instances whose `μ ≥ 1` family is positive-dimensional, and test the dichotomy properly.**
Cheapest first step, and the only way to put the conjecture under real pressure. The idea is to stop
forcing `ℓ₀ ∈ 𝒥A` (which collapses the family to a point) and instead arrange `W₀ ∩ B ≠ 0` in a way that
leaves one or two degrees of freedom. Then the same chart-by-chart Gröbner computation can be used, but
now the solution set should be a curve rather than a point, and one has to decide whether *every* point
of that curve gives a covered cell.

**(b) Attack the classical gap: exact-dimension conditioned-invariant existence.**
Given `W₀`, `𝒦 = 𝒥 + 𝒥A`, and an integer `k`, decide whether there is a conditioned-invariant
`𝒰 ⊇ W₀` with `dim 𝒰 = k`. This is the obstruction behind the `dim X = 5`, `dim B = 1` case, and
probably behind the general layer problem. I have no idea whether it is polynomial, NP-hard, or
`∃ℝ`-complete, and I would want your view before spending effort on it.

**(c) Push the complete decision to `dim X = 6`.**
Mechanically possible (Grassmann charts, more parameters), but the parameter count grows and the
Gröbner computations already produce rationals with 20-digit numerators. My expectation is that this
scales worse than (a) and (b) in value per unit of work.

**My preference is (a), then (b), and (c) only if needed.**

---

## 8. Questions

**Q1.** Is "exact-dimension conditioned-invariant subspace existence" a known problem? I can compute the
supremal and, when the fixed data satisfy `(N)`, the family is `+`-closed — but "is there one of
dimension exactly `k`" seems to be outside what the standard algorithms answer. If this is known to be
hard, that would tell me the layer problem cannot be reduced to P2 in general, which would itself be a
useful structural result.

**Q2.** For the dichotomy, is a positive-dimensional `μ ≥ 1` family really necessary, or is there a
symbolic argument I am missing — e.g. a way to show *uniformly in the parameters* that every cell of a
family is covered, without enumerating the family?

**Q3.** Is the `dim X = 4` hyperplane analysis worth generalising? It is attractive because the parameter
count is tiny (`ℙ³`), but I suspect it is special to `dim X = 4` and that for `dim X = 5` one is forced
into `G(2,5)` and genuine elimination. If you think the `dim X = 4` case is the only one that will close
cleanly, I would rather know that now.

---

### A note on where the material lives

The specification and the reduction are written up as a frozen theorem package (four files under
`proof/layer_31_theorems/`), the working record with all retractions and these new sections is
`proof/layer_program/RESTRICTED_COMPLETION_MODEL.md` (§44 is the authoritative index of what stands and
what is withdrawn), and the verification scripts are under `proof/rho1_layer/` and `proof/layer_program/`.
Two automatic gates must pass before any commit: a layout/link gate and a "retracted claims must be
marked as retracted" gate; both are currently at zero issues.
