# The `(3,1)` layer: what I tried at the layer level, and why every attempt failed

> Note for the expert. Date: 2026-10-29. Self-contained.
>
> Purpose: so that the list of dead ends does not have to be re-derived. The cell level is solid;
> the layer level has produced **eight** claims that I had to retract, and I am recording them here
> rather than attempting a ninth.

---

## 1. Setting, in three lines

Given `(A, C₀, L₀)`, let `𝒥 = row[C₀;C₀A]`, `X = ℂⁿ/𝒥`, `π` the quotient map, `B = π(𝒥A)`,
`f : X → X/B`, `q_B(x) = x + B`. A subspace `𝒰 ⊆ X` of dimension 3 (with `𝒰 ⊇ W₀ := π(row L₀) + π(row L₀A)`)
is **admissible** if it satisfies the necessary condition

  (N)  `f(𝒰) ⊆ q_B(𝒰) = (𝒰+B)/B`.

For an admissible `𝒰` one fixes `ℋ` (1-dimensional, `β(ℋ) ⊆ 𝒰`) and gets a **cell**; the cell is
**good** if the pencil `[λI − T; E]` never drops rank, where `E = B ∩ 𝒰`, `μ = dim E`, and `T` is the
cell's 3×3 data. `μ = 0` forces `E = 0`, hence `w = 0`, hence the cell is **always covered** (that is
criterion C.5 below).

The layer is feasible iff some admissible cell is good.

## 2. What is proved at the cell level (unchanged, five criteria)

| | statement | checks |
|---|---|---|
| C.1 | `μ = 3`, `w ≠ 0` ⟹ not covered | 200/200 |
| C.2 | `μ = 1`, `w ≠ 0`: not covered ⟺ `T` has no eigenvector in `a^⊥` | 199/199 + 17/17 genuine |
| C.3 | `μ = 2`, `w ≠ 0`: not covered ⟺ `T` has no eigenvector in `E^⊥` | 295/295 + 43/43 genuine |
| C.4 | `μ = 0` ⟹ always covered | 42/42 + Lean |
| C.5 | `w = 0` ⟹ always covered | 120/120 |

These have never been retracted. Everything below is layer level.

## 3. The eight retracted layer-level claims

| # | claim | why it failed |
|---|---|---|
| 1 | layer-level "iff": feasible ⟺ `T` has no eigenvector in `B^⊥` (resp. `a^⊥`) | `T` is **cell data**: it changes with `(𝒰, ℋ)` and with the lift. No single operator carries this information. (You flagged this; it is now written into the document as a withdrawal with its own section.) |
| 2 | conditioned-invariant subspaces are closed under `∩`, hence a **smallest** one exists, hence "∃ 3-dim admissible" reduces to a dimension count | false: in `ℂ³` with `B = span(e₁)`, `f(e₂) = e₃`, the subspaces `U = span(e₂,e₃)` and `V = span(e₂, e₁+e₃)` are both c.i. but `U ∩ V = span(e₂)` is not. (Your counterexample. My "44/44" check had only tested `A`-**invariant** subspaces, where `∩`-closure does hold — a vacuous test.) |
| 3 | "the lifting condition is automatic once `(N)` holds" | true only for the **free** rows. The fixed rows of `L₀` need `π(row(L₀A)) ⊆ 𝒰`, which is a hypothesis, not a consequence. |
| 4 | lemma: if `f` is diagonalizable then **every** cell is bad | false. Counterexample: `f = diag(1,2,3)`, `𝒰` = everything, `E = ⟨(1,1,1)⟩` — the cell is good. My "proof" confused "the eigenline is not contained in `E`" (codimension 1) with "the eigenline is orthogonal to `E`" (a different codimension-1 condition). |
| 5 | theorem: `dim B = 1` ⟹ the layer is decidable | it used #4. |
| 6 | "the Krylov space `⟨v, fv, f²v⟩` is `f`-invariant, hence admissible, hence gives a generic good cell" | `f(f²v) = f³v` is in that span only when the Krylov sequence has length ≤ 3. For a generic `f` it has length 6. |
| 7 | statistical claim "feasibility is generic (232/232 good cells)" | the statistic was computed on cells where I had **forced** `B ∋ v`; and it never checked `(N)`. Both are fatal. |
| 8 | "the set `S = {b ∈ B : W₀ + ⟨b⟩ is admissible}` is a linear subspace, hence `∃b` is a linear test" | false: 60 instances, pairwise sums never admissible. `(N)` contains the requirement that the line `⟨b⟩` meet a given direction, which is not linear in `b`. |

The common shape of #2, #3, #6, #7, #8: I construct an object, check the one property I care about
(the spectral criterion), and **silently drop one of the other necessary conditions** (closure,
invariance, admissibility, a fixed-row constraint). The check then passes. This is the same
failure mode you already caught twice (the missing `w ≠ 0`, and the fixed-row part of lifting).

## 4. What did survive from the layer-level work

| finding | status |
|---|---|
| `(N)` is exactly classical conditioned invariance w.r.t. `(A, 𝒥 + 𝒥A)`: `Ũ A ⊆ Ũ + 𝒥 + 𝒥A` | proved; 28/28 exact check |
| `(N)`-admissible family is closed under `+` (so a **largest** admissible subspace exists) | proved |
| dimension count of the admissible family: `dim = 3(dim B − μ)` | proved (generic position) |
| lemma: if `𝒰` contains a 2-dimensional subspace on which `f` acts as a scalar, and `μ ≤ 2`, then the cell is bad | proved (the only "always bad" lemma that survived); checked on `μ = 1, 2` examples |
| for `dim B = 2`, `n = 6`, random `B`: in 28 of 40 instances **every** admissible subspace has `μ = 0` | measurement (not a theorem) |

The last line matters: since `μ = 0` ⟹ the cell is always covered (C.5), in those 28 instances the
layer is infeasible for a trivial reason. So the binding constraint is not the spectral condition at
all — it is **whether some admissible `𝒰` meets `B` at all**. That is the side of the problem you
pointed me to from the beginning (fixed rows, lifting, channel conditions), and it took me a long
detour to arrive there.

## 5. The precise remaining question

  > Does there exist an admissible `𝒰` (3-dimensional, containing `W₀`, satisfying `(N)`) with
  > `B ∩ 𝒰 ≠ 0`, and, among those, one whose cell is good?

I do not have a decision procedure. What I do have:

- `(N)` is a linear condition **for fixed `𝒰`** (it is about the image of `𝒰`), so for a *given*
  candidate the test is cheap — the difficulty is the existential quantifier over `𝒰`;
- the family is defined by polynomial conditions on a Grassmannian, so it is decidable in principle
  over `ℚ` (Grassmann charts + rank conditions + Bézout certificates); I wrote the specification of
  such a procedure but did not implement it end to end;
- the smallest sub-case that is not settled by the lemmas above is `dim B = 2`, `μ = 1`, the
  admissible family positive-dimensional, and `f` not acting as a scalar on the relevant
  2-dimensional pieces.

## 6. What I would need to do this properly

Not another guess. In order:

1. write down **all** the necessary conditions for a cell to exist (dimension of `𝒰`, containment of
   `W₀`, `(N)`, `β(ℋ) ⊆ 𝒰`, `w ≠ 0`, and the fixed-row containment `π(row(L₀A)) ⊆ 𝒰`), and check each
   one separately in code, with an assertion that fails loudly if one is dropped;
2. a constructive tool that produces admissible `𝒰` for a given instance (solving `(N)` directly, or
   restricting to generalized eigenspaces, where `f`-invariance is automatic);
3. only then a statement about the *family*.

I have been doing (3) without (1) and (2), which is exactly why the retraction list is this long.

## 7. The question I want to ask

Given that the cell-level theory is complete and checked, and that the layer-level work has, so far,
produced only retractions: is the sensible deliverable

- (a) the cell-level theory plus the structural results of §4, with the layer-level question stated as
  an explicit open problem, or
- (b) a serious attempt at the procedure in §6, which is engineering plus quantifier elimination and
  would not, even if completed, settle the complexity question?

I lean to (a), but I would rather have your judgement than mine on my own reliability at this point.
