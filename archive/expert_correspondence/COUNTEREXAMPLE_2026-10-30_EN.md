# A counterexample to the candidate dichotomy

> Self-contained note for the expert. Date: 2026-10-30.
> Labels: **proved**, **verified** (exact rational arithmetic, explicit data), **measured**, **open**.

---

## 0. The result

Your candidate dichotomy was:

> every structurally admissible `(3,1)` layer either has no admissible cell with `μ ≥ 1`, or has a
> non-covered admissible cell.

**It is false at the layer level.** I have a concrete instance `(A, C₀, L₀)` where

- `μ = 1` for the (unique) admissible `𝒰`, so P2 = YES;
- the unique cell is covered, so no admissible cell is non-covered;
- and, verified directly, the 4-dimensional `V` of the correct type satisfies `(5a)` and **fails** `(5b)`.

So both disjuncts fail: the layer is infeasible although P2 holds. Your remark that "a decision for P2
is not yet a decision for the layer" now has an explicit witness.

---

## 1. The correction that made it possible

I had been stuck for three rounds on a wrong sufficient condition, phrased with orthogonality. The
issue is small but it invalidated three of my statements, so I state it precisely.

The pencil's rows are **vectors**, so the rank condition is basis-independent. The 4th row, however, is
the class `w = β(h) ∈ E = B ∩ 𝒰`; writing it as a *functional* on `𝒰` needs an inner product. Hence
"`v` orthogonal to `w`" is **not invariant** (measured: the coordinate dot product changes under 28 of 30
random changes of basis), while the following **is**:

> **Proposition 1 (proved).** For a fixed cell,
> ```
> the cell is covered  ⟺  ∃ eigenvalue λ of T :  w ∈ (λI − T)(𝒰)
>                     ⟺  ∃ λ : rank[λI − T; w] = ρ − 1.
> ```
> *Proof.* If `λ` is not an eigenvalue, `λI − T` is invertible and the pencil has rank `ρ`. If it is,
> `im(λI − T)` has dimension `ρ − 1`, and adding the row `w` drops the rank exactly when `w` lies in that
> image. ∎

The dual form: with `η` the **left** eigenvector (`ηᵀT = ληᵀ`), `w ∈ (λI − T)(𝒰) ⟺ ηᵀw = 0`. Note
"left eigenvector", not "right eigenvector orthogonal to `w`" — that distinction is what I had wrong.

This gives a sufficient condition for an entire family to be covered:

> **Proposition 2 (proved).** If for every `𝒰` in the family `w ∈ im(f|_𝒰)` and `rank(f|_𝒰) ≤ ρ − 1`,
> then every cell of the family is covered (at `λ = 0`).
>
> *Proof.* `w ∈ im(T) = im(0·I − T)`, then apply Proposition 1. ∎

The point of Proposition 2 is that its hypothesis can be **independent of `𝒰`**: if `rank(f) ≤ ρ − 1`
on all of `X` and `w ∈ im(f)`, then every cell is covered, whatever `𝒰` is.

**And `w ∈ im(f)` is automatic**: `w ∈ B = π(𝒥A) ⊆ π(XA) = im(f)`. So the only design requirement is
`rank(f) ≤ ρ − 1`, i.e. a small rank of `A` modulo `𝒥`.

---

## 2. The instance

```
n = 6

A = [ -1  0  2  1 -1 -1 ]
    [  0  2  0  0  0  0 ]
    [  0  0  0  0  0  0 ]
    [ -2 -1  4  2 -2 -2 ]
    [ -2  0  4  2 -2 -2 ]
    [  0 -2  0  0  0  0 ]

C₀ = [ 2  1 -2  2 -1 -1 ]
     [ 2  2  2  1 -1  1 ]

L₀ = any single row
```

Measured data: `rank(A) = 2`, `j = dim 𝒥 = 3`, `d = dim X = 3`, `dim B = 1`, `dim π(XA) = 1`.

- `d = 3` means `X` itself is the **only** 3-dimensional subspace, so the layer contains exactly **one**
  cell. There is no family to search.
- `μ = dim(B ∩ X) = dim B = 1 ≥ 1`, so P2 = YES.
- `rank(f) = dim π(XA) = 1 ≤ 2 = ρ − 1`, and `w ∈ im(f)` automatically. By Proposition 2 the unique
  cell is covered.

So P2 = YES and no admissible cell is non-covered.

---

## 3. Direct verification

I built the `V` required by the specification: take the lift of a basis of `X`, and add the vector
`ℓ₀ − lift(π(ℓ₀))` (which lies in `𝒥`). This gives `dim V = 4`, `π(V) = X`, `row(L₀) ⊆ V`, and
`dim(V ∩ 𝒥) = 1`, hence type `(3,1)`. Direct computation then gives

| check | value |
|---|---|
| `dim V` | 4 |
| `row(L₀) ⊆ V` | true |
| `(ρ, c)` | `(3, 1)` |
| `(5a)` | **true** |
| `(5b)` | **false** |

Independently, a pencil computation over 30 random attempts at a 3-dimensional `𝒰` found **0** good
cells (28 covered, 2 degenerate because the random vectors did not span 3 dimensions — those are not
3-dimensional and so are not cells at all). With `d = 3` the "30 attempts" are in fact the same `𝒰`
repeatedly; the point is only that the computation agrees with Proposition 2.

Two routes, one structural and one computational, agree.

---

## 4. What this does and does not settle

**Settles.** The dichotomy is false, so "P2 ⟺ layer feasibility" fails in general: there is a structural
reason (a small rank of `A` modulo `𝒥`) that makes the spectral condition unsatisfiable for *every*
admissible `𝒰`, no matter how `𝒰` is chosen. So P2 cannot replace the layer question, and the layer
question retains an independent spectral component.

**Does not settle.** Whether a **positive-dimensional** family can be entirely covered. Here the family
is a singleton because `d = 3`. I looked for `rank(A) ≤ 2` with `d ≥ 4` and `dim B ≥ d − 2`
(the condition that makes `μ ≥ 1` automatic), and did not find one in a bounded random search; I have
not proved that none exists. Your remark that a counterexample may have a finite family makes the
singleton case legitimate, but the positive-dimensional version would be a stronger statement.

---

## 5. Corrections I had to make to my own earlier statements

For the record, three of my statements from this stretch were wrong and are now marked as such:

1. **§75 Proposition 75.1 and §76 Theorem 76.1** had the hypothesis "`B` orthogonal to `π(v)`", which is
   not an invariant condition. They are superseded by §80/§81; the statements remain in the record with
   a withdrawal mark.
2. **§79's invariance test** was itself wrong: I transformed the 4th row as a vector (`Pw`) instead of as
   a covector (`wᵀP⁻¹`), so the reported "26/30" is not evidence about invariance.
3. Two scripts (`verify_dichotomy_counterexample.py`, `verify_posdim_family.py`) used the orthogonality
   filter and are now marked as historical; the correct script is `verify_counterexample_final.py`.

None of this affects the **cell-level** criteria: their verification scripts all use the pencil
(gcd of maximal minors), which is the rank form and is invariant. I added a remark to the frozen theorem
package saying that the "orthogonal" phrasing in C.2/C.3 is a statement in the coordinates used for the
proof, and that the invariant form is the rank condition.

---

## 6. Questions

**Q1.** Is the counterexample acceptable as it stands, given that `d = 3` makes the family a singleton?
Your earlier remark suggests yes ("a counterexample could in principle have a finite admissible
family"), but I would like confirmation before treating the dichotomy as settled.

**Q2.** Does this change the plan? You recommended (a) positive-dimensional family and (b) exact-dimension
conditioned invariance **in parallel**, with (a) as the best immediate test of the dichotomy. Since the
dichotomy is now false, (a) no longer has a conjecture to test — should I instead
(i) look for the positive-dimensional version of this counterexample, or
(ii) go directly to (b), the exact-dimension problem?

**Q3.** My worry is that (b) is where the real difficulty is: the counterexample works precisely because
`rank(f)` is small, i.e. because the spectral condition is *uniformly* violated. For larger `rank(f)`
the spectral condition becomes a genuine condition on `𝒰`, and deciding feasibility seems to need exactly
the "exact-dimension conditioned-invariant existence" that the classical algorithms do not answer.
Is that reading right, or is there a formulation in which the spectral condition can be handled
uniformly (as Proposition 2 does for the small-rank case)?

**Q4.** Should I now finish the `d = 4` classification (your priority 3)? It is the one piece that can be
made self-contained and complete, and the counterexample suggests the interesting structure lives in the
interaction between `rank(f)` and the fixed-row data rather than in `(dim X, dim B)` alone.

---

## 7. Where the material is

Working record with all sections, retractions and the authoritative index: `RESTRICTED_COMPLETION_MODEL.md`
(§44 is the index; the new material is §78–§81). Frozen theorem package: `proof/layer_31_theorems/`
(four files). Verification scripts: `proof/rho1_layer/` and `proof/layer_program/`; the counterexample is
`verify_counterexample_final.py`. Two automatic gates (layout and "retracted claims must be marked")
both pass.
