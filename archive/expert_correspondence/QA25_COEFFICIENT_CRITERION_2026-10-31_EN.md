# QA25: the coefficient criterion for fixed-`S` feasibility is still unverified (2026-10-31)

**Audience:** the reviewer. This report states exactly where A3 stands, what fails, and what we need decided.
It supersedes the optimistic claim in §33 of the A2 document.

---

## 1. What A3 is and where it stands

A3 is the `∃S` half of `q1`. Its four sub-goals and their **actual** status:

| item | goal | status |
|---|---|---|
| A3-1 | an explicit `a_j(S)` so that fixed-`S` feasibility is a rank test | **the algorithm is written but NOT validated** (this report) |
| A3-2 | dominance of `π_S` | one data point, produced by **direct enumeration** (reliable) |
| A3-3 | shape of the feasible `S`-set | argued to be Zariski open — but it rests on A3-1 |
| A3-4 | a finite encoding of `q1` | formulated; rests on A3-1 |

**The only conclusion we currently trust** is A3-2's: for the second instance (`n=6, p=1`), sweeping `S ∈ Gr(s,D)`
and all admissible `U` — with the direct test (`spectral_gcd` on each `Z`) — gives **no feasible `S` at
`q = 1,2,3,4`**; at `q=4` the sweep is complete, so that instance has `q_min = 5`.

Everything based on the coefficient criterion is currently **suspect**.

---

## 2. The criterion we want (the mathematics)

Let `U ⊆ H/S`, `dim U = r`, `P(λ): V/S → W/S` the pencil. Because `U ⊆ H/S`,

$$U\cap I_\lambda = U\cap\big(\operatorname{im}P(\lambda)\cap H/S\big) = U\cap\operatorname{im}P(\lambda),
\qquad I_\lambda=\operatorname{im}P(\lambda)\cap H/S .$$

Hence fixed-`S` feasibility (ignoring the admissibility conditions `T_S ⊆ U`, `U ∩ G = S` for a moment) is

$$\exists U:\ \operatorname{rank}[\,U \mid P(\lambda)\,]=r+t\ \ \forall\lambda
\iff \det[\,U\mid P(\lambda)\,]\ \text{has no finite root}.$$

With `t = m − r` (the "balanced" case; here `m = dim H/S`, and the relation is `q = w − h + v − s`), the
determinant expands as

$$\det[\,U\mid P(\lambda)\,]=\sum_j\lambda^j\langle a_j,p_U\rangle ,$$

**linear in the Plücker coordinates of `U`** — that is the coefficient criterion
`a₀ ∉ span{a_j : j ≥ 1}` (A2 §25).

**This mathematics we still believe.** What fails is its implementation.

---

## 3. What fails, concretely

We test the criterion against a completely independent procedure:

> **direct test**: enumerate admissible `U` (i.e. `S ⊆ U ⊆ H`, `A(S) ⊆ U`, `U ∩ G = S`, `dim U = d`), build
> `Z = U`, and check `(A)` `rank[Z, AZR] = d` and `(S)` via the gcd of the maximal minors of
> `[(λI−A)V | Z]` (`spectral_gcd`).

Results:

| instance | coefficient criterion | direct test | agreement |
|---|---|---|---|
| c282 (`n=8,p=2,r=1`), 80 grid points `U` | 2 feasible | 2 feasible | **✓ 0 mismatch** |
| random instances (`n=6,7,8`), 4 checked `S` | 4 "feasible" | 1 feasible | **✗ 3 false positives** |

So the criterion reproduces the direct test on **one** instance and fails on others.

---

## 4. What we have already found and fixed (three rounds of debugging)

1. **Missing admissibility.** `a₀ ∉ span{a_j}` only says a *constant* `q_U` exists; it does not impose
   `U ∩ G = S`. Added: `K ⊄ G/S` where `K = ⋂_{j≥1} ker a_j`.
2. **Wrong subspace arithmetic.** Two places computed `G` and `D` by taking the **basis** of a subspace where
   the **annihilator** was needed (`G = (V^⊥ + H^⊥)^⊥`, `D = {x : G^⊥x = 0, H^⊥Ax = 0}`). This alone
   invalidated every random-instance conclusion (the `S` were taken from a wrong `D`).
3. **Projection instead of change of basis.** To use "only the `H/S` rows of `P`", one must first **change
   basis** so that `H/S` becomes a coordinate subspace; simply deleting rows changes the determinant by a
   factor that need not be constant. In c282, `H/S` *is* spanned by standard basis vectors, which is exactly
   why c282 agreed and the random instances did not.

After fix 3 we still observe false positives, but our `U`-reconstruction in the test harness was not updated to
the new basis, so **we cannot yet tell** whether the criterion is right and the harness is wrong, or both are
wrong.

---

## 5. The honest question

**Q1.** Is the "balanced-case" formulation
`det[U | P(λ)] = Σ_j λ^j ⟨a_j, p_U⟩`, `feasible ⟺ a₀ ∉ span{a_j}`, together with the admissibility clauses
`U ⊆ H/S`, `T_S ⊆ U`, `U ∩ G = S`, a *complete and correct* characterization of fixed-`S` feasibility? We
believe the determinant identity, but after three failed implementations we would like an independent check of
the **statement**, not the code.

**Q2.** Is there a **basis-free** way to write the coefficient forms (e.g. as a map between the fixed spaces
`H`, `G`, `V` rather than in coordinates of `H/S`)? Our difficulties all come from coordinate bookkeeping;
a basis-free statement would remove this entire class of error.

**Q3.** In the unbalanced cases (`t ≠ m − r`), is the correct statement simply "infeasible" (the columns cannot
be independent), or is there a genuine criterion (e.g. with `r` replaced by the rank of the image)?

**Q4.** Given that the direct enumeration is **correct but exponential in `r`**, and the coefficient criterion
is **cheap but unvalidated**, what is the right engineering priority? Our own reading: validate the criterion
against exhaustive enumeration on small `r` (r=1, tiny `m`) before using it anywhere.

---

## 6. What we are NOT claiming

- We do **not** claim the Zariski-openness result (A3-3) is verified; it rests on A3-1.
- We do **not** claim any random-instance conclusion from `c296`/`c297`; those used a wrong `D`.
- We do **not** claim the "mixed instance" (3 of 4 feasible `S`) is real; it was produced by the flawed criterion.

---

## 7. Files

- criterion implementation: `tools/verification/coeff_of_S.py` (`coeff_forms_of_S`, `adapted_basis`)
- end-to-end test: `proof/layer_program/c299_corrected_criterion.py`
- direct test: `proof/layer_program/c293_base_sweep.py`, `tools/verification/base_sweep.py`
- A2 document: §33 (criterion, now marked unvalidated), §37 (correction), §34 (openness, conditional)
- task page: `workspace/A3_basefamily/README.md`
