# The `(3,1)` layer of MIN-ROWS/q1: results, verification, retractions, and three questions

> Self-contained report for an expert. Date: 2026-10-29.
>
> Nothing below requires reading any other file. Labels used throughout:
> **proved** (paper proof), **machine-checked** (Lean, exit code 0), **verified n/N**
> (exact rational arithmetic on n instances, no rounding), **measurement** (statistics, not a proof),
> **open**.

---

## 0. Executive summary

- The problem is to compute the minimal number of rows `q` of a matrix `L = [L₀; R]` satisfying two rank
  conditions `(5a)` and `(5b)` (these are the existence conditions for a minimal-order linear functional
  observer). Write `q_min` for that minimum, and `q1` for the question of its complexity.
- Decomposing by `q = ρ + c` leaves `O(n²)` **layers**; the whole difficulty is in deciding **one layer**.
- For the layer `(ρ, c) = (3,1)` the **cell level is complete**: five criteria, all proved, each verified
  at three or four independent levels, one of them with a full end-to-end reconstruction.
- The **layer level is not solved**. I made eight or nine layer-level claims in this session and had to
  withdraw every one of them; the retraction list, with counterexamples, is in §5.
- The retractions share a single cause, and it is about my process rather than the mathematics (§6).
- I now have two automatic gates in the repository that mechanically prevent the recurrence of two of the
  error classes (§7).
- Three questions for you are in §8.

---

## 1. Notation and the two facts that must be kept straight

`A ∈ ℂ^{n×n}`, `C₀ ∈ ℂ^{p×n}`, `L₀ ∈ ℂ^{r×n}` are given. One looks for `R` such that
`L = [L₀; R]` has full row rank `q` and

```
(5a)  rank[LA; L; C₀A; C₀] = rank[L; C₀A; C₀]
(5b)  rank[λL − LA; C₀A; C₀] = rank[L; C₀A; C₀]   for all λ ∈ ℂ
```

Set `𝒥 = row[C₀; C₀A]`, `j = dim 𝒥`, `X = ℂⁿ/𝒥`, `π : ℂⁿ → X` the quotient map,
`B = π(𝒥A)`, `V = row L`, `ρ = dim π(V)`, `c = dim(V ∩ 𝒥)`. Then `q = ρ + c`, and

```
β : 𝒥 → B,   β(h) = π(hA)     (surjective, by definition of B)
```

**Fact 1.** `(5a) ⟺ π(VA) ⊆ π(V)`. But `π(xA)` is **not** well defined on `X`, because `A(𝒥) ⊄ 𝒥`;
the obstruction is exactly `B`. Hence there is **no** endomorphism of `X` induced by `A`.
The only well-defined object is

```
f : X → X/B,    f(πx) = π(xA) mod B,
```

and it does **not** descend to `X/B`. So "eigenvector of `f`" is meaningless, and any layer-level
statement phrased in terms of a single operator on `X` is invalid (this was retraction #1).

**Fact 2.** `(5b) ⟺` the pencil has constant rank. By `(5a)` that rank is `≤ ρ` automatically, so `(5b)`
only says "the rank never drops".

**A cell** = a fixed pair `(𝒰, ℋ)` with `𝒰 ⊆ X`, `dim 𝒰 = ρ`, `ℋ ⊆ 𝒥`, `dim ℋ = c`,
`β(ℋ) ⊆ 𝒰`. Fixing the cell, the lift freedom of the rows is exactly "add to each row an element of
`E := B ∩ 𝒰`", i.e. in `𝒰`-coordinates the pencil data is

```
C(s) = T + Σ_{k=1}^{μ} s_k a_kᵀ,   s_k ∈ ℂ^ρ free,   μ = dim E,   E = span(a_1,…,a_μ),
```

where `T` is the cell's `ρ × ρ` data. **The direction matters**: each row gets `s_i a` (`s aᵀ`, not `a sᵀ`);
I had this backwards at first and derived two wrong criteria from it.

The cell is **covered** if `(5b)` fails for every `s`; the layer is feasible iff some admissible cell is
not covered.

---

## 2. The five cell criteria (proved)

Throughout, `(5b)` at a single `λ` is equivalent to `rank[λI − C; wᵀ] = ρ`; at a **simple** eigenvalue
`λ_k` with eigenvector `v_k` (Cramer's rule with `adj(λ_k I − C) = κ v_k η_kᵀ`) it fails **iff**
`wᵀv_k = 0`.

| | statement | level |
|---|---|---|
| **C.1** | `μ = 3` and `w ≠ 0` ⟹ **not covered** | proved; verified 200/200 abstract, 200/200 genuine |
| **C.2** | `μ = 1`, `w ≠ 0`: not covered ⟺ `T` has **no** eigenvector orthogonal to `a` (`E = ⟨a⟩`) | proved; 199/199 abstract, 17/17 genuine, plus two genuine instances in §4 |
| **C.3** | `μ = 2`, `w ≠ 0`: not covered ⟺ `T` has **no** nonzero eigenvector in `E^⊥` | proved + machine-checked; 295/295 abstract, 43/43 genuine, **12/12 end-to-end** |
| **C.4** | `μ = 0` ⟹ **always covered** | proved + machine-checked; 42/42 |
| **C.5** | `w = 0` (any `μ`) ⟹ **always covered** | proved; 120/120 |

**Proof sketches.**

- *C.2/C.3, "⟸".* If `v ∈ E^⊥` is an eigenvector of `T`, then `a_kᵀ v = 0` for all `k`, so `C(s)v = Tv`
  for **every** `s`; that `v` is then a common root of all maximal minors of the pencil, so every `C(s)`
  is bad. (Machine-checked: the rank-one and rank-two perturbation lemmas.)
- *C.2, "⟹".* Take `s = 0`. Every eigenspace of `T` must be one-dimensional, because a subspace of
  dimension `≥ 2` meets the hyperplane `a^⊥` nontrivially; then the spectral criterion applies.
- *C.3, "⟹" (your construction).* In coordinates with `E = ⟨e₁ᵀ, e₂ᵀ⟩`, `wᵀ = e₁ᵀ`, the perturbation
  constraint fixes the third column; writing `C = [[x, gᵀ],[0, D]]`, the bad condition is
  `det[z, Dz] = 0` with `z = (a, −y)`, which expands to the quadratic

  ```
  p(y,u,s) = a² s + a(u − c) y − b y².
  ```

  `(a,b) ≠ (0,0)` is exactly the hypothesis, so `p` is not identically zero; choosing parameters with
  `p ≠ 0`, `u ≠ c`, `x ∉ {u,c}` gives a triangular `C` with simple spectrum and no eigenvector
  orthogonal to `w`. (Machine-checked: the expansion and the nonvanishing.)
- *C.4.* `w = 0` kills the fourth row, so `(5b) ⟺ det(λU − C) ≠ 0` for all `λ`; that determinant is a
  cubic (or identically zero), hence has a root. (Machine-checked: `det(λU − UTᵀ) = det U · det(λI − Tᵀ)`.)
  The step "a nonzero cubic over an algebraically closed field has a root" is **not** formalised (I could
  not wire the Mathlib API); it is covered only by exact computation.
- *C.5.* The fourth row vanishes identically; the argument of C.4 applies verbatim.

**An important qualification you supplied, and which I had missed:** C.1–C.3 need `w ≠ 0`. If `w = 0` the
fourth row vanishes and the cell is covered for every `μ`; that is C.5, and it is a separate statement,
not a consequence of C.1–C.3.

---

## 3. Verification: four levels

| level | what it is | scope |
|---|---|---|
| (a) **abstract model** | synthetic `(𝒰, B, β, T)` with the correct relations | all five criteria |
| (b) **genuine instances** | real `(A, C₀, L₀)` with `X`, `B`, `f` actually implemented over ℚ | C.1 200/200, C.2 17/17, C.3 43/43 |
| (c) **end-to-end** | from "criterion says feasible", **construct** the actual `V ⊆ ℂⁿ` and re-check `(5a) ∧ (5b)` with the *original stacked* criteria, independent of the quotient implementation | C.3 only |
| (d) **machine-checked** | Lean 4 + Mathlib, 32 declarations in 12 modules, all with exit code 0 | the perturbation lemmas, the C.3 quadratic, the C.4 factorisation |

**Two methodological points.**

- Sampling is not a proof, and "not found" is not "does not exist". A cell is declared *covered* only via
  C.1/C.4/C.5 or via the criterion's proof; a cell is declared *feasible* only by exhibiting an explicit
  witness. When neither applies the case is reported as UNRESOLVED (currently 0 such cases).
- The quotient implementation is guarded by five self-checks, the decisive one being: for random `V`,
  `rank[VA; V; C₀A; C₀] = rank[V; C₀A; C₀]` must agree with `π(VA) ⊆ π(V)` on **100%** of samples.
  An earlier implementation scored 297/298; that single failure was the trace of Fact 1.

---

## 4. End-to-end, and a gap that a checker found

**The checker.** I wrote a routine that takes a candidate `(𝒰, ℋ, τ)` and prints ten necessary conditions
**separately**: `dim 𝒰 = 3`, `W₀ ⊆ 𝒰`, `h ∈ 𝒥`, `β(h) ∈ 𝒰` and `β(h) ≠ 0`, `(N)`, `μ ≥ 1`,
**`row(L₀) ⊆ V`**, `dim V = 4`, type `(3,1)`, `(5a)`, `(5b)` — where
`W₀ = π(row L₀) + π(row L₀A)`.

**What it found.** On an instance that an earlier script had counted as a success, exactly one condition
failed: `row(L₀) ⊆ V`. A `V` built from an arbitrary section of `π` generally does **not** contain `L₀`;
adjoining `row L₀` changes `dim V` from 4 to 5 and the type from `(3,1)` to `(3,2)`. The fix is to choose
the section so that `s(u₀) := ℓ₀`, where `u₀ = π(ℓ₀)`.

**After the fix.** Twelve constructed instances pass all ten conditions one by one. All twelve are in the
`μ = 2` channel. (This is why the earlier "12/12, 60/60, 12/12" — which never checked `row(L₀) ⊆ V` — is
withdrawn even though its numbers happened to look right.)

**`μ = 1`: two genuine instances, both directions.**

- *Covered.* `n = 6`; `A` has a 3-dimensional invariant block `W = ⟨e₁,e₂,e₃⟩` with
  `A e₅ = e₆`, `A e₆ = e₁ + e₅`; `C = L₀ = e₅`; `V = ⟨e₁,e₂,e₃,e₅⟩`. Then `dim V = 4`, `row(L₀) ⊆ V`,
  `(ρ,c) = (3,1)`, `μ = 1`, `(N)` and `(5a)` hold, and `(5b)` **fails**. The failure is forced:
  `r₀ = rank[V; CA; C] = 5` and the pencil's `r₀`-minors have degrees 3 and 4, so their gcd is never a
  nonzero constant; adding `τ ∈ β⁻¹(E)` only changes coefficients, not degrees. Computing `T` correctly
  (by solving the defining linear system, **not** by taking complement coordinates — those differ when
  `𝒰 ∩ B ≠ 0`) gives `T = [[1,0,0],[0,1,0],[1,0,0]]`, `a = (1,0,0)`, and the eigenvector `(0,0,1)`
  satisfies `a·v = 0`; so C.2 says "covered", **agreeing with the independent argument**.
- *Good.* `n = 6`; `A`'s block on `W` is the companion matrix of the **irreducible** cubic
  `x³ − x² − 2x − 3`; `A e₄ = e₄`, `A e₅ = e₆`, `A e₆ = e₁ + e₅`;
  `C = (−1,−2,0,0,0,−1)`; `V = ⟨e₁,e₂,e₃,e₅⟩`. Then `dim V = 4`, `row(L₀) ⊆ V`, `(ρ,c) = (3,1)`,
  `μ = 1`, `w ≠ 0`, and **both `(5a)` and `(5b)` hold**. The reason is visible from C.2: a companion matrix
  of an irreducible cubic has a single eigenline (algebraic), and a generic rational `w` is not orthogonal
  to it.

**`μ = 3`: structural rigidity, end-to-end not done.**

`μ = 3` forces `𝒰 ⊆ B`, hence `dim B ≥ 3`, hence `j ≥ 3`; together with `dim 𝒰 = 3 ⊆ X` this gives
`d = 3`, `j = n − 3`, `𝒰 = X`, `B = X`. Then `r₀ = n` and `(5b)` says the `n × n` determinant is a
nonzero **constant**, while the `λ`-part of the pencil comes from `λV` (rank 4), so the top-degree terms
must cancel exactly. Two searches over designed and random instances (with the `τ` freedom enumerated
inside the cell) found no instance. Note that the `μ = 3` **criterion** is verified on 200 genuine
instances; what is missing is the end-to-end layer.

---

## 5. The layer level: nine retractions

| # | claim | why it failed |
|---|---|---|
| 1 | layer-level "iff": feasible ⟺ `T` has no eigenvector in `B^⊥` (resp. `a^⊥`) | `T` is **cell data**; it changes with `(𝒰, ℋ)` and with the lift. No single operator carries this information (Fact 1). |
| 2 | conditioned-invariant subspaces are closed under `∩`, hence a smallest one exists, hence "∃ 3-dimensional admissible `𝒰`" reduces to a dimension count | false. In `ℂ³` with `B = span(e₁)`, `f(e₂) = e₃`, the subspaces `U = span(e₂,e₃)` and `V = span(e₂, e₁+e₃)` are both conditioned-invariant, but `U ∩ V = span(e₂)` is not. (Your counterexample. My "44/44" check had only tested `A`-**invariant** subspaces, where `∩`-closure does hold — a vacuous test.) |
| 3 | "the lifting condition is automatic once `(N)` holds" | true only for the **free** rows. The fixed rows need `π(row L₀A) ⊆ 𝒰`, a hypothesis, not a consequence. |
| 4 | if `f` is diagonalizable then **every** cell is bad | false. `f = diag(1,2,3)`, `𝒰` = everything, `E = ⟨(1,1,1)⟩` gives a **good** cell. My "proof" confused "the eigenline is not contained in `E`" (dimension condition) with "the eigenline is orthogonal to `E`" (a different condition). |
| 5 | theorem: `dim B = 1` ⟹ the layer is decidable | it used #4. |
| 6 | the Krylov space `⟨v, fv, f²v⟩` is `f`-invariant, hence admissible | `f(f²v) = f³v` lies in that span only when the Krylov sequence has length ≤ 3; for a generic `f` it has length `n`. |
| 7 | "feasibility is generic (232/232 good cells)" | the statistic was computed on cells where I had forced `B ∋ v`, and it never checked `(N)`. Both are fatal. |
| 8 | `S = {b ∈ B : W₀ + ⟨b⟩ is admissible}` is a linear subspace, hence `∃b` is a linear test | false: 60 instances, pairwise sums were never admissible. `(N)` requires the *line* `⟨b⟩` to meet a given direction, which is not linear in `b`. |

**What survived at the layer level.**

- `(N)` is exactly classical conditioned invariance w.r.t. `(A, 𝒥 + 𝒥A)`, i.e.
  `ŨA ⊆ Ũ + 𝒥 + 𝒥A` for the lift `Ũ`. Proved; 28/28 exact check.
- The family of `(N)`-admissible subspaces is closed under `+`, so a **largest** member exists.
- Dimension count: `dim = 3(dim B − μ)` in general position.
- Lemma: if `𝒰` contains a 2-dimensional subspace on which `f` acts as a scalar, and `μ ≤ 2`, then the
  cell is **covered**. Proved (the only "always covered" lemma that survived).
- `j = 1` ⟹ `(5b)` fails on `V = ℚ⁴`: with `j = 1`, `CA = λ₀C`, so `C` is a left eigenvector and
  `(C, A)` is not observable; but `(5b)` at `V = ℚ⁴` is exactly observability.
- Measurement: for `dim B = 2`, `n = 6`, random `B`, in **28 of 40** instances every admissible subspace
  had `μ = 0`, hence every cell was covered by C.5, hence the layer was infeasible for a trivial reason.
  So the binding constraint looks like "does any admissible `𝒰` meet `B` at all", not the spectral
  condition. This is a measurement, not a theorem.

---

## 6. The failure mode, and what I changed

Every one of #2 – #8, and three more that I caught by running a checker before writing anything down, has
the same shape:

> I construct an object, verify the property I am interested in, and **silently drop one of the other
> necessary conditions** — closure, invariance, admissibility, a fixed-row constraint, or a component
> computed in coordinates that do not exist.

The verification then passes, because the part I did check was computed correctly. Two of them are the same
mathematical confusion: "not contained in `E`" versus "orthogonal to `E`".

Changes I made, which are now in the repository:

1. every construction step prints and asserts **all** its hypotheses, not just the criterion;
2. no claim about a *family* goes into the documents without either a proof or an explicit
   counterexample search; "a good cell exists" is always accompanied by an explicit certificate
   `(v, w, 𝒰, B)` that can be re-checked independently;
3. two automatic gates, described in §7.

---

## 7. Two automatic gates

The repository refuses to be committed unless both of these pass:

- a layout gate (0 issues): checks directory layout, that every internal link resolves, that `docs/` contains
  only proved statements, and that development logs have the required sections;
- a **retraction gate** (0 issues): for each retracted claim it scans `docs/` and `proof/` and fails if the
  claim appears anywhere without a nearby "withdrawn / superseded / false" marker, taking the enclosing
  section heading and the file header as context.

The second one exists because I twice re-cited my own retracted claims. It is the mechanical version of the
rule I failed to follow by hand.

---

## 8. Three questions

**Q1.** Given the retraction list, is the sensible deliverable of this project
"the cell-level theory plus the structural results, with the layer question as an explicit open problem"?
Or is there a formulation of the layer problem that avoids the pitfalls in §5?

**Q2.** The one measurement that seems robust: for `dim B = 2`, `n = 6`, random `B`, in 28 of 40 instances
*every* admissible subspace had `μ = 0`, hence every cell was covered by C.5, hence the layer was infeasible
for a trivial reason. So the binding constraint looks like "does any admissible `𝒰` meet `B` at all",
not the spectral condition. Is that the right way to see it, and is that question known to be tractable?

**Q3.** If continuing is worthwhile, what is the *first* thing that must be done properly? My own reading of
my failures is: write down all necessary conditions, build a constructive tool that produces admissible `𝒰`
(solving `(N)` directly, or restricting to generalized eigenspaces where `f`-invariance is automatic), and
only then make statements about the family — in that order. I would like confirmation, or a better order.

---

## 9. What is still missing

| item | status |
|---|---|
| `μ = 3` end-to-end | **open**; structural rigidity is understood (`n = j+3`, `𝒰 = B = X`, the determinant's `λ`-part must cancel exactly) but no instance found |
| `μ = 1` "good" direction at the *cell* level | **done** (§4) |
| layer-level decision procedure | **open**; nine retractions |
| `q1` | **open** |

## 10. Appendix: the machine-checked fragment (verbatim statements)

```lean
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- rank-one perturbation, `x ↦ T x + φ x • s` -/
def perturb (T : V →ₗ[K] V) (φ : V →ₗ[K] K) (s : V) : V →ₗ[K] V := T + φ.smulRight s

theorem perturb_eq_of_mem_ker (T) (φ) (s v) (hv : φ v = 0) : perturb T φ s v = T v
theorem perturb_eigen_of_mem_ker (T) (φ) (s v) (lam) (hv : φ v = 0) (hT : T v = lam • v) :
    perturb T φ s v = lam • v
theorem perturb2_eigen_of_mem_ker (T) (φ₁ φ₂) (s₁ s₂ v) (lam)
    (h₁ : φ₁ v = 0) (h₂ : φ₂ v = 0) (hT : T v = lam • v) :
    (T + φ₁.smulRight s₁ + φ₂.smulRight s₂) v = lam • v

/-- C.4's factorisation -/
theorem det_smul_sub_mul_transpose (U T : Matrix n n K) (lam : K) :
    (lam • U - U * Tᵀ).det = U.det * (lam • (1 : Matrix n n K) - Tᵀ).det

/-- C.3's quadratic, and its non-vanishing -/
theorem quad_det (a b c u s y : K) :
    a * (s * a - c * y) - (-y) * (u * a - b * y) = a^2 * s + a * (u - c) * y - b * y^2
theorem quad_exists_ne_zero (a b c : K) (h : a ≠ 0 ∨ b ≠ 0) :
    ∃ y u s : K, a^2 * s + a * (u - c) * y - b * y^2 ≠ 0
```

---

### A note on my reliability

Of the nine retractions, two were outright mathematical errors and seven were gaps in a construction step
that I then verified only partially. The cell-level material has survived every audit; the layer-level
material has not survived a single one. I would rather hand over a small, checked body of results and an
honest list of open problems than a larger, unchecked one.
