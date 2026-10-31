# Where the project stands: results, understanding, and the road ahead (2026-10-31, evening)

**Audience:** the reviewer. Self-contained. This is a checkpoint after implementing your QA21 roadmap
(milestones 1–3) and reading the literature you pointed to.

---

## 1. Results since the last report

### 1.1 The joint incidence space (your milestone 1)

`proof/global_incidence/README.md` now defines

`X_{s,k,ℓ} = {(S,U) : S ∈ Gr(s,D), dim T_S = k, rank(φ|_S) = ℓ, U ∈ Gr(r, H/S), T_S ⊆ U, U ∩ B_S = 0, U ∩ I_λ = 0 ∀λ}`

with `U ∩ B_S = 0` included as you insisted (without it `Z ∩ V = S` is not guaranteed), and derives

> the algebraic fiber has dimension `(r − k)(m − r)`, non-empty iff `r − k ≤ dim N − dim B'`, i.e.
> `r ≤ h − b + ℓ − k` (which, with `ℓ = k`, becomes `r ≤ h − b`).

A machine check (`c277`) confirms the chart dimension `(r−k)(m−r)` on three instances. **One correction I
made along the way:** the chart dimension is *not* `dim(N/B')` — that quantity is only the room needed for
non-emptiness.

### 1.2 A3 semantics now complete in Lean (your milestone 2, item 1)

`A3sem.lean` now contains the **modular law** `(P ⊔ S) ⊓ G = (P ⊓ G) ⊔ S` for `S ≤ G`, the earlier
`finrank_map_mkQ`, and the composite identity `dim(T_S ∩ B_S) + dim(image) = dim T_S`.
Regression: 14 files, all exit code 0.

### 1.3 G3 for `(r,m) = (2,4)` is settled (your milestone 2, item 3)

`Gr(2,4) ⊂ P⁵` has a single Plücker quadric `Q`. Then `span(X)` for `X = L ∩ Gr` is determined by the rank of
the restricted symmetric matrix `Q|_L`:

| rank `Q|_L` | `X` | `span(X)` |
|---|---|---|
| 0 | `X = L` | `L` |
| 1 | `Q|_L = ℓ²`, so `X = {ℓ = 0}` | `ker ℓ ⊊ L` |
| ≥ 2 | a genuine quadric hypersurface | `L` |

So in this case the criterion **is** linear algebra (compute a rank). Machine check `c278`: degeneracy appears
only for `E ≥ dim Gr = 4` (1 in 40 random cases at `E = 4`; never for `E ≤ 3`).
**`(2,5)` and beyond remain open** — recorded with the method (radical's degree-one part / Rabinowitsch) and
the reduction to sections lying in a `Gr(2,4)`.

### 1.4 Real points (G4) — confirmed as a genuine gap

Your warning was correct. I constructed an explicit counterexample: for `L = span{p₁₂+p₃₄, p₁₃−p₂₄, p₁₄+p₂₃}`
we have `Q|_L = ¼(x²+y²+z²)` (positive definite), hence

> `X(R) = ∅` while `X(C) ≠ ∅`.

So the Zariski-density argument does not transfer to linear sections, and any statement about **real** `U` must
carry the hypothesis explicitly. This is now §21 of the A2 document.

### 1.5 Degree bound: paper route plus machine check

Your Noferini–Van Dooren suggestion is now route A in the ∃ℝ document (apply to `P(λ)^T`, transpose, degree
`≤ t−1`), with PBH kept as route B. **I have not verified their Lemma 5.2 hypotheses** (finite eigenvalues,
left minimal indices) — recorded as an open check.

New machine check (`c283`): for three pencils, the *minimal* degree `D` for which `X P = I_t` is solvable is
exactly `t−1` in all three cases — so the bound is **tight** on these instances:

| instance | `t` | minimal `D` | bound `t−1` |
|---|---|---|---|
| R17 quotient pencil | 2 | 1 | 1 |
| `c282` instance | 3 | 2 | 2 |
| `t = 1` pencil | 1 | 0 | 0 |

### 1.6 Proposition 3 finally has an instance

This was the one result in A2 with **zero** instances. I built one: `n=8, p=2, q=4`, `C=[e₁;e₂]`, `L₀=e₃`,
`e₃↦e₁, e₄↦e₂, e₅↦e₅, e₆↦e₄, e₇↦e₆, e₈↦e₇`. Then `r=1`, `m=4`, `t=3=m−1`, and

`P(λ)e₆ = e₄−λe₆`, `P(λ)e₇ = e₆−λe₇`, `P(λ)e₈ = e₇−λe₈`

are independent for every `λ`, so **`I_λ` is a hyperplane for every `λ`** — the hypothesis holds.
The computation gives `f_λ = −λ³e₄* − λ²e₆* − λe₇* − e₈*`, `L = span(e₈)`, `f₀(e₈) = −1 ≠ 0`: feasible.
Independent check over 624 lines of `H/S`: 4 feasible (exactly the multiples of `e₈`), 620 infeasible,
**0 mismatches** with the criterion. Both directions are exercised.

### 1.7 The `ℙ¹` theorem, instantiated

On the conic `f(λ) = span{(1,0,0,λ), (0,1,λ,0)} ⊂ Gr(2,4)` (Plücker degree 2), among 2000 candidate `W`:
**73** have `s_W` a nonzero constant (so they complement every finite `λ`), and **none** of those 73 still
complements `f(∞)`. So every `W` fails somewhere on `ℙ¹`, exactly as the theorem predicts, with all failures
pushed to `λ = ∞`.

---

## 2. What I now understand (the conceptual part)

**2.1 The obstruction has exactly two universal parts plus a geometric one.**
Every failure comes from (i) a kernel vector of `P(λ)`, (ii) `T_S ∩ I_λ ≠ 0` (because every `U` contains `T_S`),
or (iii) `U` meeting `I_λ` for some `λ`. Only (iii) depends on the choice of `U`. This is what makes the problem
a *subspace-avoidance* problem rather than an arbitrary polynomial system.

**2.2 The correct stratification is `(k, ℓ)`, not `k`.**
`k = dim T_S` is the forced part; `ℓ = rank(φ|_S)` is the part that escapes `G/S`; the difference is exactly
`dim(T_S ∩ B_S)`. The two filters `k ≤ r` and `ℓ = k` are cheap and correct, and the identity behind them is
now Lean.

**2.3 The fixed-`S` problem is a rational curve of subspaces, and `ℙ¹` versus `𝔸¹` is the whole content.**
Over `ℙ¹` no common complement exists; over `𝔸¹` it exists exactly when the determinant section is a nonzero
constant, i.e. when all zeros are pushed to `∞`. The dichotomy "transversal vs non-transversal" is the standard
name for what I had been calling "non-degenerate vs degenerate" — Aprodu–Spiridon use exactly this term for
linear sections of `Gr₂`.

**2.4 Prop 2 cannot certify `r ≥ 2`.** The threshold `m ≥ r+t+1` implies `q ≥ w−h+v−s+1`, hence
`r ≤ h−v−1 ≤ p−r_{L₀}−1 ≤ p−1`. So for `p = 2` the sufficient condition can only ever cover `r ≤ 1`. This
explains — rather than merely observes — the absence of `r ≥ 2` positive examples. **It does not prove `r ≥ 2`
infeasible.**

**2.5 The quotient reduction is a dead end for induction.** `U ↦ U/T_S` produces a family that is no longer
pencil-shaped, so the reduced problem is not of the same type. The reduction is still useful (it lowers `r` to
`r−k`), but it cannot be iterated as an induction.

**2.6 Most of my errors in this phase were of one kind:** using a statement outside its exact logical domain
(generic hyperplane vs all `λ`; projective closure vs image; chart dimension vs room; grid sampling vs algebraic
condition). Your "hypothesis ledger" advice would have caught all four; I have adopted it in the incidence
document.

---

## 3. Literature: what it does and does not give

Read properly: Kim–de Mesmay–Miltzow (∃ℝ-completeness of matroid realizability, rank 3, via von Staudt +
Distinct-ETR) and Aprodu–Spiridon (resonance of bundles on *transversal* linear sections of `Gr₂`). The other
three I could only obtain through your summary or abstracts (Clark–Shekhtman, Abdelkerim–Coskun, and
Noferini–Van Dooren's Lemma 5.2 statement).

- **No criterion for G3** exists in what I could read. Aprodu–Spiridon's "transversal" is the right word for the
  non-degenerate case, and their framework (resonance varieties on linear sections) is where a general answer
  would live.
- **Matroid hardness** is the closest template for a reduction, but it needs arbitrary many vectors and
  incidences; we have one fixed pencil. That mismatch is the whole difficulty.
- Clark–Shekhtman's finite-covering result is a useful contrast: **finite families always have a common
  complement**, so any hardness must exploit the one-parameter family.

---

## 4. What remains for `q1`

$$\underbrace{\text{fixed-}S\text{ spectral feasibility}}_{\text{(a) divisor case, general }(r,m)}+\underbrace{\text{base-family selection}}_{\text{(b) }\pi_S\text{ dominance}}=\text{?}$$

- **(a)** is settled for `r = 1` and for `(r,m) = (2,4)`; open from `(2,5)` on.
- **(b)** is untouched: `X_{s,k,ℓ}` is defined and its fibers have known dimension, but the projection's
  dominance is not studied.
- **Hardness**: no candidate reduction; the pencil restriction is the obstruction.

---

## 5. What I would do next, and where I want your judgement

**Q1.** For (a): is the transversal/non-transversal dichotomy the right frame, and is there a known result on the
dimension of the linear span of a linear section of `Gr₂(C^n)`? Aprodu–Spiridon study exactly transversal
sections; I could not tell whether the non-transversal case has been classified.

**Q2.** For `r ≥ 2`: do you see any reason to expect spectral feasibility to be *possible*? I have none — Prop 2
cannot certify it (Section 2.4), and 18 configurations produced no positive example. If you suspect `r ≥ 2` is
impossible in general, that would be a strong theorem worth aiming at; if not, the search must be restructured.

**Q3.** For (b): what is the most economical way to test dominance of `π_S` without a full Gröbner engine?
Two candidate routes: (i) compute the fiber dimension over a generic `S` by linear algebra (we know it should be
`(r−k)(m−r)`), and show it is attained; (ii) exhibit a section of `π_S` over an open subset of the base.

**Q4.** For hardness: given the single-pencil restriction, is the intermediate problem PCC (parameterized common
complement) worth formalizing as a target in its own right, or is it too weak to be hard?

**Q5.** Have I missed a way to use the matroid result? The gap I see is that matroid instances prescribe
arbitrary incidence patterns among many vectors, while `DEC(q)` prescribes one subspace family; I do not see how
to encode matroid independence in a single pencil.

---

## 6. Files

- Joint incidence: `proof/global_incidence/README.md`; check `proof/layer_program/c277`
- A2 (fixed-`S`): `proof/incidence_strata/README.md` — §5 (Prop 3 + instance), §19 (G3 `(2,4)`), §20 (divisor
  geometry + conic instance), §21 (G4), §22 (`r ≤ p−1`)
- A3 (base family): `proof/base_family/README.md` — §18 (`(k,ℓ)`), §24 (Lean semantics), §25 (campaign)
- ∃ℝ: `proof/dec_q_existsR/README.md` — lemma 2, routes A/B, degree check
- Lean: `tools/lean/MyProof/` (14 files, all exit code 0; runner `tools/lean/check_lean.sh`)
- New checks: `proof/layer_program/c277`–`c284`
- Literature notes: `literature/notes/LIT_REVIEW_2026-10-31_QA21_refs.md`
