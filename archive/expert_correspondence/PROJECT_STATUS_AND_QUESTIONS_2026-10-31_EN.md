# Project status at this node, and questions for the reviewer (2026-10-31)

**Audience:** the reviewer. Self-contained. This is a checkpoint document: it states where the project
actually stands (with grades), and then asks four questions plus several of my own.

---

## 1. Where the project stands

### 1.1 Framing

The **characterization** problem was settled in the literature (Fernando 2026, arXiv:2609.33615 and
arXiv:2609.37992): order spectrum, per-order necessary and sufficient conditions, minimal order, construction.
The project therefore targets only the **complexity** question `q1`:

> given `(A, C, L₀)` and an integer `q`, decide whether an admissible `Z` (of dimension `d = n − p − q`, inside
> `H = ker[C; L₀]`) exists satisfying the algebraic condition `(A)` and the spectral condition `(S)`.

Call this `DEC(q)`. `q1` asks for the complexity of `DEC(q)`; both "polynomial" and "∃ℝ-hard (hence NP-hard)"
would count as an answer.

### 1.2 What is established

**Upper bound.** `DEC(q) ∈ ∃ℝ` by a chart-free encoding: variables `S, Q, Y, K, G_A, R, J, A_Q^W` plus the
left-inverse certificate `X₀,…,X_{t−1}`; seven constraint groups; `O(n³)` variables and equations; degrees
`≤ t ≤ n`; only `O(n)` choices of `s`; no Grassmannian-chart disjunction; `t = 0` handled separately.
Grade: **paper**, plus exact-arithmetic checks on two structurally different instances, plus Lean for two of the
supporting lemmas (`ker(CAZ) = Z ∩ V`, and "left inverse ⟹ injective").
**Not formalized**: the PBH existence of the left inverse and its `t−1` degree bound.

**Structure.** The complement obstruction, the top-stratum law, `q > t` (Theorem D), the transversality
sufficient condition (Theorem E), the endomorphism core of Theorem C: all **Lean**, exit code 0.
The order-spectrum conjecture is **refuted** (R17), with an exact certificate.

**Boundary facts.** `q < t` is impossible (`s ≥ v − q`, a dimension argument); `q = t` is pruned by the
square-pencil determinant argument. Both **paper**.

**A2 (fixed-`S` fiber).** Fifteen results are recorded (§1–16 of the A2 document), the main ones:

| result | grade |
|---|---|
| kernel obstruction (a `P(λ)`-kernel vector kills every `U`) | **Lean** + 120/120 instances |
| `T_S` obstruction (`T_S ∩ I_λ ≠ 0` kills every `U`) | paper |
| `m ≥ r + t + 1` ⟹ feasible | paper + **Lean** dimension core |
| all-hyperplane criterion `feasible ⟺ f₀|_L ≠ 0` | paper + **Lean** (algebraic core) |
| `r = 1, k = 0` four-case classification by `d_max` | paper + two instances |
| general `r` trichotomy (`c_λ ≥ 2` / `≤ 0` / `= 1`) | paper |
| Plücker linearization: the coefficient equations are **linear** in `U`'s Plücker coordinates | paper |
| exact criterion: feasible ⟺ `Gr(r, m) ∩ L ⊄ {q₀ = 0}` | paper |
| explicit left-inverse certificates for two R17 examples | **Lean** (`R17Cert`) + Python |
| positive and negative instances (42 all-fail; 3 succeeding) | exact arithmetic |

**A3 (base family).** `D = G ∩ A⁻¹(H)`, `φ : D → H/G`; the `(k, ℓ)` stratification with
`ℓ = rank(φ|_S)` and the identity `dim(T_S ∩ B_S) = k − ℓ`; the two-stage pruning `k ≤ r` and `ℓ = k`;
the `k = s = r` theorem (`T_S ∩ B_S = 0 ⟺ φ|_S` injective, so the layer is empty if `rank φ < s` and nonempty
open dense otherwise); the `r = 2` decomposition; and a **negative** result — the quotient reduction
`U ↦ U/T_S` produces a family that is no longer pencil-shaped, so it does not yield an induction on `r`.

The identity `dim(T ∩ B) + dim(image in W/B) = dim T` is **Lean-verified** (`A3id.lean`), including the two
identifications of the composite map's range and kernel. **What is not Lean-verified** is the *semantic* step
identifying `T`, `B` with `T_S`, `B_S` and the image with `φ(S)`.

### 1.3 Lean inventory

Thirteen files, all exit code 0, driven by `tools/lean/check_lean.sh`:
`TheoremC`, `TheoremD`, `TheoremE`, `QuotientPencil`, `CoreLemma`, `ExistsRLemmas`, `A2`, `A2dim`, `A2root`,
`A2prop3`, `R17Cert`, `A3`, `A3id`.

### 1.4 Honest gaps

1. **G3 (the one genuine mathematical gap in A2).** The exact criterion "feasible ⟺ `Gr ∩ L ⊄ {q₀ = 0}`" is
   only usable when the linear section is non-degenerate, i.e. when `span(Gr ∩ L) = L`. If
   `span(Gr ∩ L) ⊊ L`, then `q₀` can vanish on the span without vanishing on `L`, and the criterion misfires.
   This can only happen for `D ≥ m − r` (the thin parameter range). Settling it requires computing the linear
   span of a linear section of a Grassmannian (Gröbner / ideal membership).
2. **`r ≥ 2` is under-verified.** Every verified instance has `r = 1`. The `r ≥ 2` and `k ≥ 1` divisor case has
   no independent check.
3. **The semantic layer** of the `(k, ℓ)` identity is paper only (see 1.2).
4. **No hardness reduction exists.** The abstract-pencil route is polynomial-time decidable and the realization
   route is free (Theorem F); the only remaining degree of freedom is "fix `A`, vary `Z`", for which I have no
   construction.

---

## 2. Question 1 — is everything built on a proper foundation?

I would like an audit of the **premises**, not just the statements. Concretely:

**(a) The ∃ℝ encoding.** The equivalence argument (necessity and sufficiency of the seven constraint groups) is
paper. The two load-bearing lemmas are Lean-checked (`ker(CAZ) = Z ∩ V`; left inverse ⟹ injective), but the
**PBH existence + the `t − 1` degree bound** are only paper, and the encoding's **sufficiency** direction relies
on them. Is the paper proof adequate for the upper bound to be claimed, or should the PBH step be formalized
before claiming `DEC(q) ∈ ∃ℝ`?

**(b) A2's criterion.** The Plücker linearization and the reduction to `Gr(r,m) ∩ L` are paper, with the
dimension count retracted (the intersection can lie inside `{q₀ = 0}`). Is the corrected criterion (with the
`⊄ {q₀ = 0}` clause) on a sound footing, and is the G3 caveat the only degeneracy?

**(c) A3's `(k, ℓ)` identity.** The dimension identity is Lean-verified as a statement about submodules
`T, B ≤ W`. The identification with `T_S = (A(S)+S)/S` and `B_S = G/S`, and the claim that the image is `φ(S)`,
are paper. Is that the right formalization boundary, or should the identification be formalized too?

---

## 3. Question 2 — what should the next objective be?

The candidates I see, with my assessment:

| candidate | why | cost/risk |
|---|---|---|
| **A. Settle G3** (degenerate linear sections) | it is the only remaining gap in the A2 criterion | medium; computational algebraic geometry |
| **B. The joint `(S, U)` incidence space** `X_{s,k,ℓ}` | your QA20 recommendation; makes base/fiber division explicit and is the natural route to a global algebraic or ∃ℝ formulation | high; but the right conceptual target |
| **C. `r ≥ 2` instances** | closes the verification hole in 1.4(2) | low cost, low conceptual value |
| **D. Hardness attempt** | the only route to a definitive answer | very high; no construction known |
| **E. Formalize the semantic layer of A3** | makes A3 self-contained | low–medium; engineering |

My inclination is **B**, with **A** in parallel (A is bounded and decides whether A2 can be closed). I would not
start **D** yet.

---

## 4. Question 3 — other suggestions for the project

I would value your view on the project's *policies*, in particular:

- **Verification policy.** Currently every claim carries a grade ([Lean] / paper / exact-instance), and
  experiments are explicitly not proofs. But the Lean coverage is uneven: some lemmas are Lean, their immediate
  corollaries are paper. Is there a principled stopping rule you would recommend (e.g. "Lean only for lemmas that
  are reused more than once", or "Lean everything in the main theorem's dependency chain")?
- **Discipline.** This phase produced three self-corrections (a bad reduction in §4.1, a wrong leading-coefficient
  claim, an insufficient hypothesis in the polynomial-basis lemma) and two sampling traps (treating a linear
  condition as a rare event; confusing a projective closure with the actual image). Do you see a structural fix,
  or is this simply the cost of doing business?
- **Scope.** Should the project keep A2 and A3 as separate documents, or fold them into one "fixed-`S` vs
  base-family" document once G3 is settled?

---

## 5. Question 4 — literature

Could you point me to the right references for:

1. **Linear sections of Grassmannians** — when does a linear space `L` with `Gr(r,m) ∩ L ≠ ∅` have
   `span(Gr ∩ L) = L`? (this is exactly G3), and what is the standard computational approach (Gröbner bases,
   ideal membership)?
2. **Covering by Schubert varieties** — the divisor case asks whether a one-parameter family of Schubert
   divisors covers `Gr(r, m)`; is there a theory of "sweeping" or "covering" by such families?
3. **Common complements** — I found only finite-field/MRD-code versions and infinite-dimensional Banach/Hilbert
   versions; is there a finite-dimensional algebraic theory for a *rational curve* of subspaces?
4. **∃ℝ-hardness techniques** for problems whose feasible set is a rank condition on a Grassmannian (not an
   arbitrary polynomial system) — is there a known reduction template?
5. **Minimal bases / Forney indices** — for a valid degree bound on the polynomial basis of `I_λ`; I withdrew my
   bound because Smith form alone does not control the degree.

---

## 6. My own additional questions

**Q5.** Is G3 acceptable as a "thin set, note and move on", or must it be settled before A2 can be considered
complete? My reading of the A2 criterion is that the degenerate case can only occur for `D ≥ m − r`, but I have
not bounded how thin that is.

**Q6.** Should I invest in `r ≥ 2` instances before making any further claim about A2? Currently every verified
example is `r = 1`, which is a real weakness.

**Q7.** For the hardness direction: is there any known ∃ℝ-hard problem of the shape "does there exist a subspace
avoiding a given family of subspaces"? That is the shape the divisor case takes after the Plücker reformulation,
and a known hard problem of that shape would give a target.

**Q8.** The `r = 2` decomposition (solved for `k = r`, A2 for `k = 1`, divisor for `k = 0`) is only valid at
`r = 2`. Is there a natural way to phrase the general-`r` version that keeps the same three-way split, with
`r − k` as the "remaining extension dimension"?

---

## 7. Files

- A2: `proof/incidence_strata/README.md` (§1–16), synthesis in `workspace/review_A2_synthesis/README.md`
- A3: `proof/base_family/README.md` (§1–23)
- Lean: `tools/lean/MyProof/` (13 files), regression `tools/lean/check_lean.sh`
- Instance scripts: `proof/layer_program/c265`–`c276`
- Expert correspondence: `archive/expert_correspondence/QA17`–`QA20`
