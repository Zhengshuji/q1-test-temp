# A3 progress: the base family B_{s,k} (2026-10-31)

**Audience:** the reviewer (QA18 §9 suggested this entry point). Self-contained.

---

## 1. The framework you suggested

$$D := G \cap A^{-1}(H) = \{x \in G : Ax \in H\},\qquad \phi : D \to H/G,\quad \phi(x) = Ax + G,$$

with `G = V ∩ H`. Everything below is for a fixed admissible `S ⊆ G` (`s = dim S`, `r = d − s`, `b = dim G`,
`h = dim H`, `m = dim(H/S)`).

**Fact 1.** Any admissible `S` satisfies `S ⊆ D`. (Because `A(S) ⊆ Z ⊆ H` forces `S ⊆ A^{-1}(H)`, and `S ⊆ G`.)

**Fact 2.** With `K := S ∩ ker φ`, one has `dim K ≥ s − k`. (`φ|_S` has kernel `K`, and `φ(S) ⊆ T_S` as subspaces
of `H/G`, so `k = dim T_S ≥ dim φ(S) = s − dim K`.)

**Fact 3.** `k = dim T_S = dim A(S) − dim(A(S) ∩ S)`. (`T_S = (A(S)+S)/S ≅ A(S)/(A(S) ∩ S)`.)

**Fact 4 (new pruning).** `k ≤ r`. (Every admissible `U` contains `T_S` and `dim U = r`.)

So the layers with `k > r` are infeasible without any geometry. In particular for `r = 1` only `k ∈ {0,1}` occur,
which is consistent with the `r = 1` classification.

**Fact 5.** `B_{s,k} = {S ∈ Gr(s,D) : dim(A(S)+S) = s+k}` is **locally closed**, not closed: `dim(A(S)+S)` is
upper semicontinuous, so `≤` is closed and `≥` is open.

---

## 2. The four layers, with data

I built instances covering `k = 0` (two regimes), `k = 1`, and `k = s = 2`, and computed exact-arithmetic
feasibility (the pencil gcd test) on each.

| layer | instance | algebraically feasible | spectrally feasible |
|---|---|---|---|
| `k = 0`, base family a single point | R17 (`n=8, p=2, q=3`) | 196 | **147 (75 %)** |
| `k = 0`, base family `Gr(2,3)` | second instance (`n=6, p=1, q=2`) | 24 | **0** |
| `k = 1` (unique extension, `U = T_S`) | third instance (`e₅ ↦ e₇`, `q=3`) | 1 | **0** |
| `k = s = 2`, `r = 2` | third instance, `q=2` | **3 of 147** | **0** |

The `k = 1` case is the one you predicted: `U = T_S` is forced, so there is no fiber to search and the test is a
single pencil evaluation. The `k = s` case required `r ≥ s`, which needs `q` small; I used `q = 2`, giving
`d = 4`, `s = 2`, `r = 2`.

**Observation about the `k = s` layer:** the algebraic condition `(A)` alone eliminates 144 of the 147 grid points.
That is a much stronger filter than in the `k = 0` layers, where `(A)` accepts most of the sample.

---

## 3. Two structural observations

### 3.1 A fixed-plane obstruction

In R17 the matrix `A` fixes the plane `P = span(e₅, e₆)` pointwise, and `G = P ⊕ span(e₄)` has dimension 3.
For `s = 2`, `dim S + dim P = 4 > dim G`, so `S ∩ P ≠ 0`; for `0 ≠ x ∈ S ∩ P` we get `Ax = x ∈ S`, hence
`A(S) ∩ S ≠ 0` and `k < 2`. So R17's base family can never reach `k = s`.

The third instance (`e₅ ↦ e₇`) avoids this: `A(G) = span(e₈, e₇, e₆)` meets `G` only in `e₆`, and indeed
`S = span(e₄, e₅)` gives `A(S) ∩ S = 0`, i.e. `k = s = 2`.

So reaching the generic layer is not automatic — it requires the absence of `A`-fixed directions inside `G`.

### 3.2 Sampling is the wrong tool here

`B_{s,k}` is an algebraic variety, so a grid sample can badly underestimate the feasible set (the project has
been bitten by this before: thin sets are systematically missed by sampling). The 3-of-147 figure and the
"0 spectrally feasible" in that layer should be read as **evidence about the grid**, not about the variety.

The correct next step there is a symbolic computation of the `(A)`-locus inside the fiber, not more grid points.

---

## 4. What I would like your view on

**Q1.** Is the `k ≤ r` pruning (Fact 4) the right way to organize the base family? It cuts out entire layers
cheaply, but I have not checked how much of the parameter space it removes in general.

**Q2.** In the `k = s` layer, `(A)` rejected 144 of 147 grid points. Is that an artifact of the grid, or does `(A)`
have a genuinely small solution set there? My guess is that `(A)` forces `A(S) ∩ S = 0` plus a rank condition on
a specific matrix, so the locus is codimension-positive — but I have not computed the codimension.

**Q3.** Fact 5 says `B_{s,k}` is locally closed. Does that match your expectation for the base family, or should we
expect it to be a union of components of different dimensions (as in the `A`-locus stratification we found
earlier in R17)?

**Q4.** With the `k ≤ r` pruning, `r = 1` is fully solved (A2). Should the next target be `r = 2` (two-dimensional
extensions), or is the base family (the `S`-selection) the more informative thing to study now?

---

## 5. Files

- A3 document (sections 1–16, including the three instances and the layer table): `proof/base_family/README.md`
- A2 document (the fixed-`S` analysis this builds on): `proof/incidence_strata/README.md`
- Instance computations: `proof/layer_program/c267_fiber_generic.py`, and the scripts recorded in the A3 document
