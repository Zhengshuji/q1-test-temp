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

## 3. Literature: now read in the original (this changes one status and one picture)

I have now obtained and read three of the five papers in full (PDFs supplied by the user); the matroid paper and
Aprodu–Spiridon remain read at abstract level.

**3.1 Noferini–Van Dooren, Lemma 5.2 — the hypotheses match (status upgrade).**
The lemma reads: a matrix pencil `L(λ) ∈ C[λ]^{m×n}` is **right invertible over C[λ] iff it has no finite
eigenvalues and no left minimal indices**; and then a right inverse of **degree ≤ m − 1** exists.
Applied to `L = P(λ)^T` (`t` rows, `q` columns, so `m = t`):
"no finite eigenvalues" = `rank P(λ) = t` at every finite `λ` = our hypothesis; "no left minimal indices" =
`rank P = t` over `C(λ)`, automatic. So the transposed route gives `X P = I_t` with `deg X ≤ t − 1`.
**Route A is no longer an unchecked citation.**

**3.2 Clark–Shekhtman II — the same object, in standard language, and a quantified finite/infinite boundary.**
Their theorem: the least number of `k`-subspaces whose complements cover all `(n−k)`-subspaces is
`γ = k(n−k) + 1`. Their machinery is exactly ours:
- `E_i = ⟨ε_i⟩ ∈ P(∧^k V)`, `φ_i : ∧^{n−k}V → ∧^n V`, `φ_i(ξ) = ε_i ∧ ξ`, and `K(E) = ⋂_i ker φ_i` a **linear
  subspace**;
- **Lemma 1**: the complements cover ⟺ `D ∩ K(E) = ∅` (decomposable cone), i.e. *a linear space disjoint from the
  Grassmannian* — the same "linear space ∩ Grassmannian" object I derived in A2 §11;
- **Lemma 3**: if `t ≤ k(n−k)` then `dim K ≥ C(n,k) − k(n−k)`, and a projective dimension count forces
  `K ∩ G ≠ ∅`.

The consequence I find most useful: their `B(F) = {E : E ∩ F ≠ 0}` has dimension `ν − 1` with `ν = k(n−k)`. A
**finite** family of bad sets has union dimension `≤ ν − 1 < dim G` — so a common complement always exists. A
**one-parameter** family has union dimension `≤ ν` — **exactly** `dim G`. That is the critical case, and it is
our divisor case.

> **So the difficulty of the divisor case is structural, not an artefact of my method**: one-parameter families
> sit precisely at the dimension threshold. Their paper solves only the finite case.

**3.3 Abdelkerim–Coskun — the type of a linear condition is linear-algebraic.**
For `G(2,n)`, a hyperplane `H ⊂ P(∧²V)` corresponds to a **skew-symmetric matrix** `Q_H`, and the
`PGL(n)`-orbits on the dual Plücker space are determined by **`dim ker Q_H`**; the orbits are
`S_r \ S_{r−1}`, where `S_r` means the singular locus of `G(2,n) ∩ H` contains a `Σ_{2r,2r}`. Their Example 1.1
for `G(2,4)`: a hyperplane section is **either smooth or exactly a codimension-one Schubert variety**
`Σ_1(V₂ ⊂ V₄)`.

This corroborates my `(2,4)` computation (§19: degeneracy ⟺ the restricted Plücker form has rank 1) and suggests
the right invariant for the general case: **the linear conditions should be encoded by their associated skew
forms and their kernels**, not by generic hyperplanes.

**3.4 What the literature still does not give**: no criterion for the one-parameter covering question, and no
hardness reduction for a single pencil.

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

**Q6.** Clark–Shekhtman's Lemma 1 turns our feasibility question into "does a linear subspace meet the
decomposable cone", and their Lemma 3 gives a dimension count for the *non*-meeting direction. For a
one-parameter family the dimension count is exactly critical. Is there a known refinement — e.g. a
**Bézout/degree** count for `(K, D)` in the critical dimension — that would decide the one-parameter case?

**Q7.** Abdelkerim–Coskun encode a hyperplane condition on `G(2,n)` by a skew matrix and classify orbits by
`dim ker Q_H`. For several conditions (our `L`), is the right object the **common kernel of the associated
2-forms**, i.e. should I be studying "2-planes isotropic for a pencil of alternating forms" rather than a
generic linear section?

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
