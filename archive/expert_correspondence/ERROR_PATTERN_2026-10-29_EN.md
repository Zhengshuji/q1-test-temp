# A pattern in my own errors: missing one necessary condition in construction steps

> Note for the expert. Date: 2026-10-29. This is a self-audit of the last few days of work on the
> `(3,1)` layer. It is not about the mathematics of the problem; it is about *how* I have been
> getting things wrong, because the failure mode is systematic and you have already caught two
> instances of it (the missing `w ≠ 0`, and the fixed-row part of the lifting argument).

## 1. What has survived, and what has not

**Survived (cell level, all proved):** the five cell criteria C.1–C.5 for the `(3,1)` layer
(`μ = 0,1,2,3` plus the `w = 0` case), each with a paper proof and three independent levels of
computational checking (abstract model, genuine instances, end-to-end reconstruction of `V` with
the original stacked rank criteria). Also survived: the identification of the necessary condition
`(N)` with classical conditioned invariance w.r.t. `(A, J + JA)` (28/28 exact check), the dimension
count `dim C = 3(dim B − μ)`, and one "always bad" lemma (a 2-dimensional scalar piece plus `μ ≤ 2`
forces the cell to be covered).

**Retracted (six times):**

| # | retracted claim | why it failed |
|---|---|---|
| 1 | layer-level "iff" theorems 8 and 13 | the `T` in the statement is *cell* data; it changes with the cell |
| 2 | conditioned-invariant subspaces are closed under intersection, hence a smallest element exists | counterexample in `C³` (`U = span(e₂,e₃)`, `V = span(e₂,e₁+e₃)` both c.i., intersection is not) |
| 3 | "the lifting condition is automatic" | true only for *free* rows; the fixed rows of `L₀` need `π(row(L₀A)) ⊆ U` |
| 4 | lemma: diagonalizable `f` implies every cell is bad | counterexample: `f = diag(1,2,3)`, `E = ⟨(1,1,1)⟩` gives a good cell |
| 5 | theorem: `dim B = 1` implies the layer is decidable | it used #4 |
| 6 | "Krylov spaces `⟨v, fv, f²v⟩` are `f`-invariant, hence admissible" | only when the Krylov length is ≤ 3; for a generic `f` it is 6 |

## 2. The common shape of the mistakes

Every one of #2–#6 has the same shape:

> I *construct* an object (a family of subspaces, a cell, a certificate), verify the property I am
> interested in (the spectral criterion), and **silently drop one of the other necessary
> conditions** — closure, invariance, admissibility, or a fixed-row constraint.

The verification then passes, because the part I did check was computed correctly. The claim looks
right, gets written down, and is only caught later by a different check or by you.

Two of these (intersection closure and the "diagonalizable" lemma) are additionally of the same
*mathematical* type: I confuse "the line is not contained in `E`" (codimension 1) with "the line is
orthogonal to `E`" (also codimension 1, but a *different* condition). I made that confusion twice.

## 3. What I have changed in the process

- Every construction step now has to print/verify **all** its hypotheses, not just the criterion
  (the scripts in the repository now assert `(N)`, invariance, `μ ≥ 1`, and the run of the criterion,
  each separately, and fail loudly if one is missing).
- No claim about a *family* goes into the documents without either a proof or an explicit
  counterexample search; in particular, "a good cell exists" is now always accompanied by an
  explicit certificate `(v, w, U, B)` that can be re-checked independently.
- The status table (`§44` of the layer document) is now the single authority: everything retracted
  is listed there with its counterexample, and older sections are marked as superseded.

## 4. The honest state of the layer problem

- **Cell level: complete** for `(3,1)`: five criteria, all proved and checked.
- **Layer level: open.** What is missing is exactly one question:

  > For `μ < dim B`, is the "bad" condition (some eigenline of the cell's `T` orthogonal to
  > `E = B ∩ U`) a *proper* closed subset of the admissible family, hence never covering it?

  I have no proof, and — after the retraction of #6 — I also have no reliable computational
  evidence, because the family I was sampling did not actually satisfy `(N)`.

  The only reliable way to produce admissible cells that I currently have is to solve the linear
  condition `(N)` directly, or to take `U` inside a generalized eigenspace of `f` (then `U` is
  invariant and `(N)` holds). Both are constructive and checkable; neither gives me the family in
  closed form.

## 5. What I would ask

Given the above, is it worth continuing on the layer problem at all, or is the honest conclusion
that the cell-level theory plus the structural results is what this project can currently deliver,
with the layer-level question left as an explicit open problem? I am inclined to the latter, but I
have been wrong about my own reliability before, so I would rather ask.
