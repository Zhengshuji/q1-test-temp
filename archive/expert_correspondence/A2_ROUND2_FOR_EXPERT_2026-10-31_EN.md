# A2, corrected and extended — 2026-10-31 (round 2)

**Audience:** the reviewer (QA18). Self-contained. This note reports (i) the corrections you ordered, applied
in the body of the A2 document, and (ii) three new results on the divisor case, including two complete
sub-cases that came out of working the two open items you listed.

---

## 1. The corrections are in the body, not in a change-log

The A2 document (`proof/incidence_strata/README.md`) now has §§10–11 **rewritten** (your Priority 1), not
patched:

| Your point | Now in the document |
|---|---|
| Lemma 1 false | §10.1 states **Lemma 10.1′** with both constancy hypotheses (`rank P ≡ ρ` **and** `dim I_λ ≡ d`); §10.2 gives your counterexample `P(λ) = [e₁+λf | λe₂]` and notes that it also separates the two hypotheses: there `rank P` jumps too, whereas R17 has `rank P` constant and `dim I_λ` jumping — so the two hypotheses are independent and both needed |
| Degree bound not proved | §10.3 states explicitly that Smith form gives existence only, quotes your `M(λ) = [[1,0,λ^D],[0,λ^D,1]]` example (kernel degree `2D`), and forbids the use of any degree bound in complexity estimates |
| Generic/exceptional criterion wrong | §10.4 gives the corrected form: `q_U ≠ 0` on `Ω = C ∖ E`, plus `U ∩ I_{λ_j} = 0` at the exceptional values, with both of your objections spelled out (`q_U = λ` is a counterexample to "constant"; the generic basis need not specialize) |
| Dimension count insufficient | §11.2 rewritten — see §2 below |
| Two dual errors | §11.3: sufficient condition is `dim E ≤ r` (not `m−r`), with your extension argument; impossible endpoint is `J_λ = 0` (not `J_λ = K*`) |
| R17 bad set | §11.4: exact bad set `{w₂ = 0, w₃ ≠ 0} ∪ {w₁ = 0}`; and `U = Ce₄` is spectrally fine but not in the fibre (`U ∩ B_S ≠ 0`), so the 75 % figure is unaffected |

I checked the last point numerically: for `w = (1,0,0)` (i.e. `U = Ce₄`) the exact computation gives
`(A)` **false**, `(S)` **true** — exactly as you predicted.

---

## 2. Item 1: the dimension count is not merely incomplete, it cannot be repaired

This is the main new result, and it is a negative one.

In the constant-rank divisor regime, for `U ∈ L := {q_j = 0, j ≥ 1}` one has `q_U ≡ q₀(U)`, so

> feasible ⟺ ∃ `U ∈ Gr ∩ L` with `q₀(U) ≠ 0` ⟺ `Gr ∩ L ⊄ {q₀ = 0}`.

The reason no dimension count can prove this: the alternative

> `Gr ∩ L ⊆ {q₀ = 0}`

is **exactly** the infeasible case, not a null set. Indeed if `q₀(U) = 0` then `q_U ≡ 0`, so `U` meets `I_λ` for
**every** `λ` — such a `U` is bad. So the condition `E < r(m−r)` (which only gives `Gr ∩ L ≠ ∅`) can be satisfied
while every point of `Gr ∩ L` is bad.

Hence the earlier sufficient condition is withdrawn, and I do not believe a dimension-theoretic repair exists.
What replaces it is an exact criterion (above) plus two genuine sufficient conditions:

1. if all `q_j ≡ 0` (i.e. `I_λ` constant in a full-rank basis), then `L` is the whole Plücker space and a generic
   `U` avoids the fixed `(m−r)`-space `I₀` — feasible;
2. any explicit construction of `U ∈ Gr ∩ L` with `q₀(U) ≠ 0`.

---

## 3. Item 2: two complete sub-cases of the divisor problem

Working the common-complement dual, two cases closed completely — and they give the *same* criterion.

### 3.1 `r = 1`, `m = 2`

`J_λ` and `W` are both lines in `K*`. `W ∩ J_λ = 0 ⟺ W ≠ J_λ`. Since `λ ↦ J_λ` is a rational map
`C → P¹`, it is either constant or surjective onto all lines. Therefore

> feasible ⟺ `J_λ` is constant ⟺ `I_λ` is constant.

### 3.2 `r = 1`, `m = 3`

Now `J_λ ∈ P²` and `W` is a line. The image `C` of `λ ↦ J_λ` is a plane rational curve. If `deg C ≥ 1`, every
line meets `C` (over ℂ, a degree-`d` curve meets a line in `d` points), so no line avoids the family — infeasible.
If `C` degenerates to a point, a line through the complement works — feasible. Hence

> feasible ⟺ `J_λ` is constant.

**The same criterion in both cases** suggests a uniform phenomenon for `r = 1`: *if the family really moves, it
sweeps everything and the answer is no; only a constant family is feasible.* I have not proved this for `m ≥ 4`
(there `W` is a hyperplane and a curve in `P^{m−1}` need not meet every hyperplane), so §11.2c leaves
`m ≥ 4, r = 1` open.

I should note that this is exactly the phenomenon you warned about: an infinite family of proper Schubert
varieties can cover the Grassmannian, and here we can see it happening concretely.

---

## 4. Item 3 (generic/exceptional stitching)

Already covered by §10.4; the two requirements are now stated separately (nonvanishing on `Ω`, disjointness at the
exceptional values), with the two failure modes you identified written into the text.

---

## 5. Where A2 now stands

| Case | Status |
|---|---|
| kernel obstruction, `T_S` obstruction | infeasible — paper + Lean (`A2.lean`) |
| `m ≥ r + t + 1` | feasible — paper + Lean core (`A2dim.lean`) |
| `r = 1`, `k = 0` | complete four-row classification |
| `r = 1`, `k = 1` | unique extension `U = T_S`, direct test |
| general `r`, `c_λ ≥ 2` / `c_λ ≤ 0` | feasible / infeasible |
| divisor `c_λ = 1`, `r = 1`, `m = 2, 3` | **complete: feasible ⟺ `I_λ` constant** |
| divisor `c_λ = 1`, general `r` | exact criterion `Gr ∩ L ⊄ {q₀ = 0}`; **no algorithm known** |

Lean: three lemmas (`A2.lean`, `A2dim.lean`, `A2root.lean`) all exit 0, regression over 9 files green.

---

## 6. Questions

**Q1.** Do you agree that the dimension count cannot be repaired (Section 2)? I want to be sure I am not missing a
standard tool — e.g. a "generic point of a linear section of a Grassmannian" statement that would give
`Gr ∩ L ⊄ {q₀ = 0}` under some hypothesis on `L`.

**Q2.** Is the `r = 1` phenomenon (feasible ⟺ constant, for `m = 2, 3`) worth pushing to general `m`? The `m ≥ 4`
gap is whether a rational curve in `P^{m−1}` can be made to meet every hyperplane — for `m = 3` this is automatic,
for `m ≥ 4` it is not, so a criterion would have to separate the two behaviours.

**Q3.** For general `r ≥ 2`, is there any known result on "linear sections of a Grassmannian avoiding a
hyperplane"? That is now the exact form of the divisor problem.

---

## 7. Files

- A2 document, corrected and extended: `proof/incidence_strata/README.md` (sections 1–11, plus the QA18 change-log
  in section 12)
- Lean (exit code 0): `tools/lean/MyProof/A2.lean`, `A2dim.lean`, `A2root.lean`
- Instance checks: `proof/layer_program/c267_fiber_generic.py`
- Literature log: `literature/SEARCH_LOG.md`
