# Minimum-order functional observers: what changed since the Phase II report

**Author:** the maintainer of the re-derivation project (MIN-ROWS/q1).
**Date:** 2026-10-31 (session following QA10/QA11).
**Audience:** the reviewer who answered QA1–QA11. Self-contained; no links.

**Summary in one paragraph.** Following your advice I prioritized the structural problem. Three theorems
(one of them yours) now have machine-checked proofs in Lean 4; the order-spectrum conjecture of my previous
report turned out to be **false** and I have an explicit counterexample; and your suggested hardness route
through abstract matrix pencils does **not** work, because that intermediate problem is polynomial-time
decidable. The remaining structural question is now sharply isolated, and I believe it decides between a
polynomial algorithm and a hardness result.

---

## 1. Where the project stands

The 2026 papers (P1, P2) settle the characterization; neither settles the complexity question; the 2025
sensor-selection result (Zhang et al.) is adjacent but not the same problem. That is the positioning I keep.

Since the Phase II report, the work has been: (a) turning your quotient-pencil suggestion into theorems,
(b) refuting my own order-spectrum conjecture, (c) machine-checking everything I could in Lean 4, and
(d) testing your hardness suggestion.

---

## 2. The quotient pencil (your QA10 §3), now theorems

Throughout: `V = ker[C;CA]` (dim `n - r₁`), `Z ≤ ker[C;L₀]` (dim `d`), `S = V ∩ Z`, `t = dim V - dim S`,
`q = n - p - d`, `T_λ : V/S → ker C/Z`, `T_λ(v+S) = (λI − A)v + Z`, `h = dim(V+Z) = d + t`.

**Lemma (quotient identity).** Under (A), `rank P_Θ(λ) = d + rank T_λ`.

*Proof.* (A) gives `AZ R_Z ⊆ im Z`; hence for `x ∈ S`, `x = Zα` with `CAZα = 0`, so `α = R_Z β` and
`Ax ∈ im Z`. Thus `(λI−A)S ⊆ im Z`, the map descends to `V/S`, and the column space of `P` is
`(λI−A)V + Z`, of dimension `d + rank T_λ`. ∎

**Theorem D (dimension obstruction).** If `t > 0` and (S) holds then `q > t`.

*Proof.* Three cases: `q < t` (codomain too small), `q = t` (square; `T_λ = λι − Ā` with `ι` invertible,
`det T_λ` is monic of degree `t > 0`, so it has a complex root), `q > t` (no obstruction). ∎

**Theorem E (transversality suffices).** If `Ā` is injective and `im Ā ∩ im ι = 0`, then (S) holds.

*Proof.* `T_λ x = 0` gives `λι(x) = Ā(x) ∈ im ι ∩ im Ā = 0`; for `λ = 0` use injectivity of `Ā`. ∎

**Theorem C (containment forces failure).** If `im Ā ⊆ im ι` (the setting of my earlier thin-layer theorem,
`AV ⊆ V + Z`) and `t > 0`, then (S) fails.

**The intermediate case is genuinely mixed.** With `t = 2, q = 3, ι(x₁,x₂) = (x₁,x₂,0)`:

| `Ā(x₁,x₂)` | `im Ā ∩ im ι` | (S) | reason |
|---|---|---|---|
| `(x₁, 0, x₂)` | `span(e₁) ≠ 0` | **fails** | `λ = 1, x = (1,0)` gives `T_λ x = 0` |
| `(x₂, 2x₁, x₂)` | `span(e₂) ≠ 0` | **holds** | no `x ≠ 0` with `Ā(x) ∥ ι(x)` |

Both are realizable by observer instances (`n = 6, p = 1, C = e₁, Ae₆ = e₁, Z = span(e₄,e₅)`, with
`Ae₂ = e₂, Ae₃ = e₃+e₆` respectively `Ae₂ = 2e₃, Ae₃ = e₂+e₆`). Exact correction: my earlier note claimed the
first row holds; that was wrong (I had missed the `x₂ = 0` direction). The corrected table is above.

**Exact criterion:** (S) holds iff there is no `x ≠ 0` with `Ā(x) ∥ ι(x)`.

---

## 3. The order-spectrum conjecture is FALSE (R17)

My Phase II report conjectured
`feasible orders = {n₀−p} ∪ {q : d ≤ p, q ≠ n−r₁}`.
This is **false**. Explicit counterexample (constructive, no randomness):

`n = 8, p = 2, r = 1, C = [e₁; e₂]` and
`A : e₁ ↦ e₃, e₂ ↦ e₄, e₃ ↦ e₇, e₄ ↦ e₈, e₅ ↦ e₅, e₆ ↦ e₆, e₇ ↦ e₁, e₈ ↦ e₂`,
`L₀ = e₃`. Then `CA = [e₇; e₈]`, `r₁ = 4`, `V = span(e₃,e₄,e₅,e₆)`, `n₀ = 6`, `n₀ − p = 4`.

| order | d | Z | s | t | q < n₀−p | d > p | Z ⊄ V | (A) | (S) |
|---|---|---|---|---|---|---|---|---|---|
| q = 2 | 4 | span(e₄,e₅,e₆,e₈) | 3 | 1 | yes | yes | yes | yes | **yes** |
| q = 3 | 3 | span(e₄−e₇−e₈, e₅, e₆) | 2 | 2 | yes | yes | yes | yes | **yes** |

Both points satisfy `q > t` (as Theorem D requires), so Theorem D is necessary but not sufficient.

*Erratum (2026-10-31).* The first version of this report listed the second row as
`span(e₄,e₅,e₆−e₇,e₈−e₇)`, which is **four** generators and therefore inconsistent with `d = 3`; that was a
transcription error in the report, not in the computation. The correct subspace, reproduced by an independent
script from the stored data, is the three-dimensional `span(e₄−e₇−e₈, e₅, e₆)`. For that `Z`: `CAZ` has columns
`(−1,−1)` and `(0,0)` and `(0,0)` in the `(e₇,e₈)`-coordinates, `ker(CAZ)` is 2-dimensional,
`rank[Z, AZR_Z] = 3 = d`, and the pencil gcd is a nonzero constant. The independent verification script prints
all of these quantities and asserts them.

**Why every earlier search missed this.** All previous "thin layers are always bad" evidence came from
`Z ⊆ V`. In that regime (A) is *equivalent* to A-invariance, hence `Z ⊆ ker O_C`, hence `q = n₀ − p`
(the terminal order). The counterexample lives at `Z ⊄ V`, where (A) is a genuine rank condition.

I also proved the accompanying structural facts:
`ker O_C ⊆ V`; if `Z ⊆ ker O_C` then `q = n₀ − p`;
and non-terminal thin layers require `r₁ ≥ p + 2` (so `p = 1` cannot produce them).

**Consequence.** The feasible set is not described by integer conditions alone; it is a thin algebraic set.
Random sampling over the Grassmannian finds none of these points (320 samples in the counterexample's own
instance found zero feasible points).

---

## 4. Lean 4 verification

Four results are machine-checked (`lake env lean`, exit code 0; Lean 4.35, Mathlib prebuilt):

| Result | Lean statement |
|---|---|
| Theorem D, both branches | `theoremD_dim_lt`, `theoremD_dim_eq` |
| Theorem E | `theoremE (hA : Injective A) (hdisj : Disjoint (range A) (range ι)) : ∀ lam, Injective (lam • ι − A)` |
| Theorem C (endomorphism core) | `theoremC_endomorphism [IsAlgClosed K] (B : U →ₗ[K] U) : ∃ lam, ¬ Injective (lam • id − B)` |
| Quotient identity, step 1 | `range_coprod_eq : range (coprod T Z.subtype) = range T ⊔ Z` |

The second step of the quotient identity
(`finrank (range T ⊔ Z) = finrank Z + finrank (range (q_Z ∘ T))`) is **not** machine-checked: Mathlib has no
ready-made lemma for "finrank is preserved by map/comap along an injective map", and the two workarounds
(an explicit linear equivalence, or the first isomorphism theorem) were not completed. It remains paper.

Not Lean-checked, and marked as paper: the quotient identity itself (the `P`-column argument),
Theorem C's "singular ⇒ rank P < h" step, and everything in §3.

---

## 5. The Smith certificate degree bound (the last gap in the ∃R proof)

The ∃R encoding uses a Smith certificate: `U P_Θ W = diag(I_h, 0)` with `det U, det W` nonzero constants.
Two facts about the degree bound:

- **Square case (`n = h`) is easy:** (S) is the single polynomial condition "`det P(λ)` is a nonzero
  constant", no certificate needed. So the degree bound is only needed for non-square pencils.
- **Bézout does not help:** the Bézout coefficients over all `h×h` minors have degree bounded by `h`, but
  the number of maximal minors is `C(m,h)`, which can be exponential, so that certificate is not
  polynomial-size. Smith gives `n² + m²` polynomials, which is polynomial — but the degree bound is not
  proved in my project. I currently mark it "open", with the standard algorithmic argument cited as
  background rather than as a proof.

---

## 6. The hardness route through abstract pencils does not work

Your §6.3 suggested first proving hardness for the intermediate problem
"given `(ι, Ā)`, is there `λ` with `rank(λι − Ā) < t`?". I tested this and it fails:

- For a square pencil (`ι` invertible), the answer is always yes over ℂ — that is Theorem D's `q = t` case.
- For a rectangular pencil, the question is whether the gcd of the `t×t` minors has a root, which is
  polynomial-time decidable.

So the abstract pencil problem **cannot** be ∃R-hard (unless P = ∃R). Hardness, if it exists, must come from
the coupling constraints that pin `V = ker[C;CA]` and `Z = ker[C;L₀]` — i.e. from the realization problem,
not from the pencil.

---

## 7. My current assessment

Given R17, the structural picture is:

```
im Ā ⊆ im ι            ⇒ (S) fails        (Theorem C, t > 0)
partial intersection   ⇒ either way       (two explicit realizations)
im Ā ∩ im ι = 0        ⇒ (S) holds        (Theorem E)
```

and the feasible set at a fixed order is a **thin algebraic subset** of the Grassmannian, not an open
condition. This suggests two possible endings, and I would like your judgement on which to pursue:

**(A) Polynomial outcome.** If one can prove that the (A)-locus lies inside the bad set except for
explicitly described exceptional families (R17 is one such family), then DEC(q) reduces to integer
conditions plus finitely many exceptional families — and would be polynomial. I consider this plausible
because (A) is a closed condition and the bad set is closed, while (S) is open: "the open condition holds on
a closed locus" is a strong constraint.

**(B) Hardness outcome.** If the exceptional families can encode an arbitrary polynomial system, then the
realization constraints are the hardness source. But this requires a reduction that controls `(C, L₀)` while
respecting (A), and I have no candidate yet.

---

## 8. Questions

**Q1.** Is the "open condition on a closed locus" argument in §7(A) familiar? If the (A)-locus is irreducible
and (S) holds at one point of it, then (S) holds on a dense open subset; the failure is therefore either
empty or the whole locus. Does that dichotomy hold in this pencil setting, or can (A) have several
components with different behaviour?

**Q2.** Is there a standard reference for the degree bound of Smith transformations of a degree-1 pencil
(the bound I need is `deg U, deg V ≤ poly(n,m)`)? If you know one, I will cite it instead of proving it.

**Q3.** Given R17, what should replace the order-spectrum conjecture? My current guess is
"feasible ⟺ `q > t` and no `x ≠ 0` with `Ā(x) ∥ ι(x)`", but that is a restatement of (S), not a criterion.

**Q4.** For the hardness direction, is there any known hardness result for "subspace realization" problems —
i.e. deciding whether a prescribed pair of subspaces can be realized as `(ker[C;CA], ker[C;L₀])` for some
`(A, C, L₀)`? That is the constraint I cannot currently control.

---

## 9. What I would do next

1. Prove or refute the dichotomy of Q1 on the existing families; it is the cheapest way to decide between
   (A) and (B) above.
2. If the dichotomy holds, try to classify the exceptional families (R17 is the first one).
3. Close the Smith degree bound (or replace the certificate).
4. Only then return to hardness.

I would value your view on whether (A) is a realistic target, or whether I am underestimating the difficulty
of the realization constraints.
