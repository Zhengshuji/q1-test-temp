# Where the project stands, what is missing for q1, and the plan

**Author:** the maintainer of the re-derivation project (MIN-ROWS/q1).
**Date:** 2026-10-31 (end of session). **Audience:** the reviewer (QA1–QA13). Self-contained.

This is a status-and-roadmap document, not a results document. It states what is established (with grades),
what is missing before q1 can be settled either way, and the plan I intend to follow. I would value your
correction of the plan in particular.

---

## 1. Positioning (settled)

- The **characterization** of the minimum functional-observer order is settled by the 2026 papers
  (functional-observability indices, `q₀ = Ση_j`, per-order necessary-and-sufficient conditions, order spectrum,
  constructions). Neither paper states a complexity result.
- The 2025 sensor-selection NP-hardness result concerns a different problem (combinatorial sensor subsets),
  and does not transfer without a reduction.
- The project is therefore: **computational complexity of minimum-dimension functional-observer design**, with
  `DEC(q)` (does an observer of order `q` exist) as the intermediate problem and `MIN(k)` (`q_min ≤ k`) as the
  principal question.

---

## 2. What is established

### 2.1 Machine-checked (Lean 4.35, Mathlib prebuilt, `lake env lean` exit code 0)

| Result | Statement |
|---|---|
| Theorem D | `q > t` is necessary for (S), where `t = dim V − dim(V ∩ Z)`; both branches (`q < t`, `q = t`) |
| Theorem E | if `Ā` injective and `im Ā ∩ im ι = 0`, then (S) holds |
| Theorem C (core) | an endomorphism over an algebraically closed field has an eigenvalue, so `λ·id − B` is singular for some `λ` |
| Quotient identity, step 1 | `range[T | Z] = range T ⊔ Z` |

Not formalized: the quotient identity itself, the "singular ⇒ rank drop" step of Theorem C, Theorem F, and
everything in §2.2–§2.3.

### 2.2 Paper results

- **Quotient identity**: under (A), `rank P_Θ(λ) = d + rank T_λ`, with `T_λ : V/(V∩Z) → ker C/Z`.
- **Theorem F (realization is free)**: for `C` of full row rank, `W = ker C`, `V ⊆ W` with `codim_W V ≤ p`,
  and any `Z ⊆ W`, any linear `Ā : V/(V∩Z) → W/Z` can be realized by some `A` with `V = ker[C;CA]`, induced map
  `Ā`, and (A) holding. (5/5 numeric check of the construction.)
- **Core lemma** (yours, verified): since `Z ⊆ W = ker C`, `ker(CAZ) = Z ∩ V = S`, hence
  `rank(CAZ) = d − dim S` and **(A) ⟺ A(S) ⊆ Z**. This removes the auxiliary `R_Z` from the geometry.
- **Left-inverse certificate** (your PBH argument, verified 4/4): for the structured pencil
  `T_λ = λι − Ā` with `rank ι = t`, (S) ⟺ there is a polynomial left inverse `X(λ)T_λ = I_t` with
  `deg X ≤ t − 1`. Certificate size `O(qt²)`. This replaces the unproved Smith degree bound.
- **Incidence stratum formula** (yours): for fixed `S ⊆ V ∩ H` (`s = dim S`, `r = d − s`), with
  `T_S = (A(S)+S)/S`, `k = dim T_S`, `m = dim(H/S)`, the fiber of `Z` over `S` has dimension `(r−k)(m−r)`.
  Checked on both R17 branches: `k = 0` gives 2, `k = 1` gives 0.

### 2.3 Refuted (all with certificates)

- **Order-spectrum conjecture** (my Phase II claim) is **false**: R17 gives a thin-layer, non-terminal feasible
  point. Corrected subspace `Z = span(e₄−e₇−e₈, e₅, e₆)`; both rows independently re-verified.
- **"Thin layers are always bad"** — false (same counterexample).
- **"Feasible points are isolated"** — false: a two-parameter family `Z(a,μ) = [e₄ + a e₇ + μa e₈, e₅, e₆]`
  is feasible for all `a ≠ 0`, `μ` (quotient pencil gcd = 1).
- **"The rank-one (A)-locus is that family"** — false (your `Z_*` counterexample; the missing branch is
  `a = b = c = 0`, `(d,e,f) ≠ 0`, with (A) ⟺ `d ≠ 0, e(d+1) = 0, f(d+1) = 0`, all spectrally infeasible).
- **"The abstract pencil problem is a hardness source"** — false: it is polynomial-time decidable.
- **"Open condition on a closed locus gives a dichotomy"** — false (your counterexample).

---

## 3. What is missing for q1

### 3.1 To prove hardness: currently blocked, by three facts (two of them ours)

1. The abstract pencil question is polynomial-time decidable (§2.3), so it cannot be ∃R-hard.
2. Realization is free (§2.2, Theorem F), so the coupling does not constrain `(V, Z, Ā)`.
3. The only remaining source is the family of `Z`'s for **fixed** input `A` — and I have no candidate
   reduction from ETR to that family.

I want to be explicit that this is a statement about the current state, not a proof that hardness is impossible.

### 3.2 To prove polynomial-time decidability: needs the incidence geometry

Two ingredients:

1. a **proof** of the incidence-stratum description (the `S, T_S, k` framework and the `(r−k)(m−r)` fiber
   dimension), including all boundary cases;
2. the **base families** `B_{s,k}` (which `S` are admissible, and how the fiber varies) must be enumerable and
   decidable for fixed `(A, C, L₀)`.

If both hold, `DEC(q)` reduces to finitely many linear-algebra conditions on Grassmannians, and the answer is
polynomial. Right now this is a plausible route, not a theorem.

### 3.3 To get the ∃R upper bound: only bookkeeping

The technical obstacle (degree bound of the certificate) is removed by the left-inverse argument. What remains:

- choose quotient bases in each Grassmannian chart and express `ι, Ā` in chart variables;
- clear denominators while keeping the nonzero-pivot conditions;
- encode (A) and the exact kernel/intersection dimensions;
- count variables and equations, and bound coefficient bit lengths.

This is a concrete, bounded task.

---

## 4. The plan

### Near term (aim: one publishable theorem)

1. **Close `DEC(q) ∈ ∃R`**: left-inverse certificate + chart encoding + bit-length bound.
2. **Formalize the incidence stratification**: prove the `(r−k)(m−r)` formula and the structure of `B_{s,k}`;
   check numerically on the R17 family and on random instances.
3. **Lean**: finish the quotient identity's second step, and the core of Theorem F.

### Medium term (aim: decide the direction)

- **Polynomial branch**: if `B_{s,k}` is enumerable and the fibers are positive-dimensional, build the algorithm.
- **Hardness branch**: if `B_{s,k}` can encode arbitrary polynomial systems (with `A` fixed and `Z` varying),
  build the ETR reduction.

### Long term

- From `DEC(q)` to `MIN(k)` and to `q_min` itself.
- Reconcile with the P1/P2 order spectrum: our structural statements should explain the shape of `Σ_FO`.

---

## 5. My current judgement

1. The project is sound: the positioning is right, the results are verified, and every wrong turn is recorded.
2. **q1 probably will not end in NP-hardness.** Two of the three plausible hardness sources are already excluded
   by our own theorems (abstract pencil is decidable; realization is free). The third — the fixed-`A` family of
   `Z`'s — has no candidate encoding so far.
3. The most likely outcome is: `DEC(q) ∈ ∃R` plus a structural theorem on the feasible families; and if
   `B_{s,k}` is enumerable, a polynomial algorithm.
4. The main risk is that the incidence-stratification proof is harder than it looks (it involves intersections
   of Grassmannians under `A`), which is precisely the next thing I intend to attack.

---

## 6. Questions

**Q1.** Is the incidence-stratum framework the right foundation for the polynomial route, or is there a known
hardness result for "enumerating the base families of a subspace-intersection problem" that would kill it?

**Q2.** For the ∃R encoding, is a chart-by-chart encoding acceptable, or should I try to keep the chart-free
`Z`-formulation (a single existential block with rank constraints) and only use charts for the quotient bases?
The chart-free version avoids the `C(m_L, d)` disjunction but needs the quotient map expressed without charts.

**Q3.** Given Theorem F, do you agree that hardness can only come from the fixed-`A` family of `Z`'s? If so, is
there a known hardness source for problems of the form "does a fixed linear map `A` admit a `d`-dimensional
subspace `Z` inside a fixed `H` with `A(Z ∩ V) ⊆ Z` and a spectral condition"?
