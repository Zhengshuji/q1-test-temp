# State of the ∃R proof for DEC(q): what is proved, what is Lean, what is missing

**Date:** 2026-10-31 (late). **Audience:** the reviewer (QA14). Self-contained.

This document reports the current state of the `DEC(q) ∈ ∃R` milestone: the encoding, its verification, the
Lean coverage, and the two gaps I could not close. I would like your judgement on (a) whether the paper proof is
acceptable as it stands, and (b) how much of the Lean gap is worth closing.

---

## 1. The statement and the encoding

`DEC(q)`: given rational `A ∈ Q^{n×n}`, `C ∈ Q^{p×n}` (full row rank), `L₀ ∈ Q^{r×n}` and an integer `q`, decide
whether there is a `d = n − p − q` dimensional `Z ⊆ H = ker[C;L₀]` with

$$(A)\ \operatorname{rank}[Z, AZR_Z] = d, \qquad (S)\ \operatorname{rank}P_\Theta(\lambda) = h\ \forall\lambda .$$

**Encoding** (your QA14 chart-free construction):

| variables | size | role |
|---|---|---|
| `S` | `n×s` | basis of `S = Z ∩ V` |
| `Q` | `n×(v−s)` | complement of `S` in `V` |
| `Y` | `n×(d−s)` | directions of `Z/S` |
| `K` | `(v+d−s)×n` | auxiliary left inverse: `K[S Q Y] = I` |
| `G_A` | `d×s` | `A S = [S Y] G_A` |
| `R` | `q×w` | quotient map (in `W`-coordinates), `ker R = im Z_W` |
| `J` | `w×q` | right inverse of `R`: `R J = I_q` |
| `X_0,…,X_{t−1}` | `t×q` each | left-inverse certificate of the quotient pencil |

Constraints: the six from your list (`K[S Q Y] = I`; `im S, im Y ⊆ H`; `A S = [S Y]G_A`; `R Z_W = 0`, `RJ = I`;
`rank(R Q_W) = t`; `X(λ)P(λ) = I_t` with `P(λ) = R(λ Q_W − A_W Q_W)` and `deg X ≤ t−1`).

**Sizes**: `O(n²)` variables and equations; polynomial degrees bounded by `t−1`; coefficients from the rational
input and rational basis changes; only `O(n)` choices of `s` (no Grassmannian-chart disjunction).

**Sufficiency/necessity** are as in the proof document: necessity uses your core lemma (`(A) ⟺ A(S) ⊆ Z`) and the
`t−1` left-inverse bound; sufficiency is immediate from the constraints.

---

## 2. Machine verification of the encoding (exact rational arithmetic)

| instance | parameters | witness | checks |
|---|---|---|---|
| R17 | `n=8, p=2, q=3, s=2, r=1, t=2` | three points of the family `Z(a,μ)` | 7 structural checks × 3 = 21/21 ✓; left-inverse certificate on one point ✓ |
| second | `n=6, p=1, q=2, s=3, r=0, t=1` | searched feasible point (Grassmannian grid) | **10/10** ✓ including `(S)` and the left inverse |

Scripts: `proof/layer_program/c259_chartfree_full.py` (R17 + left inverse), `c260_encoding_check.py` (three
family points), `c264_general_check.py` (second instance, automatic `(S,Q,Y)` decomposition).

The second instance is structurally different from R17 (different `n`, `p`, `q`, `s`, `r`, `t`), so the encoding
is not a single-instance artifact.

---

## 3. Lean coverage

Compiling with `lake env lean` (exit code 0), Lean 4.35 with prebuilt Mathlib:

| theorem | file | statement |
|---|---|---|
| Theorem D (both branches) | `TheoremD.lean` | `q > t` necessary |
| Theorem E | `TheoremE.lean` | transversality ⟹ `(S)` |
| Theorem C (core) | `TheoremC.lean` | endomorphism has an eigenvalue |
| Quotient identity, step 1 | `QuotientPencil.lean` | `range[T|Z] = range T ⊔ Z` |
| **Core lemma** | `CoreLemma.lean` | `ker(CAZ) = Z ∩ V` (as submodules, under `Z ≤ ker C`) |
| **Left inverse ⟹ injective** | `ExistsRLemmas.lean` | `X P = I ⟹ P` injective, and `rank P = dim V` |

The last two are the new ones relevant to the ∃R proof: the core lemma is the identity `(A) ⟺ A(S) ⊆ Z` rests on,
and the left-inverse lemma is the sufficiency half of the certificate.

---

## 4. The two gaps I could not close

### Gap 1: the telescoping identity (Lean)

The `t−1` degree bound needs

$$\Big(\sum_{i<t} x^{\,t-1-i} y^{\,i}\Big)(x-y) = x^t - y^t \qquad (xy = yx).$$

Mathlib has only the **single-element** version `geom_sum_mul (x) (n) : (∑ i ∈ range n, x^i)*(x−1) = x^n − 1`,
plus `Commute.mul_pow` and `Commute.sub_dvd_pow_sub_pow`. I verified `t = 2` in Lean, but `t = 3` and the
general induction do not go through: the `pow_succ`/`mul_assoc` rewrite patterns do not match after
`Finset.sum_range_succ`, and `noncomm_ring` does not consume the `Commute` hypothesis.

So the identity is currently **paper + numeric**, not Lean. It is elementary; the obstruction is purely
tactic/API engineering.

### Gap 2: PBH existence of the left inverse (Lean)

The substantive direction is: if `P(λ) = λE − F` with `rank E = t` has full column rank for every `λ`, then a
degree-`≤ t−1` polynomial left inverse exists. The proof (yours) goes through PBH observability and the
observability matrix `[D; DB; …; DB^{t−1}]` being full column rank. Formalizing this needs polynomial matrices,
the PBH criterion, and a left-inverse construction from a full-rank block matrix. I verified the statement
numerically on 4 random instances (`c254`) but did not attempt the formalization.

---

## 5. What I would like to ask

**Q1.** Is the paper proof in §1–§2 acceptable as the ∃R upper bound, with the two gaps stated as "elementary
but not yet formalized"? Or would you insist on Lean for the telescoping identity and the PBH step before calling
the milestone reached?

**Q2.** If Lean is required: is there a more direct formalization route for the `t−1` bound that avoids PBH —
for instance, using the **adjugate/cofactor** expression of the left inverse (which has a built-in degree bound
but may blow up the certificate size), or the **Smith/Popov degree bounds** you mentioned?

**Q3.** For the encoding itself: is the `s`-disjunction over `0..min(d,v)` acceptable, or should the
`t = 0` / degenerate cases be handled separately in a way that changes the variable count?

---

## 6. Files

- Proof document: `proof/dec_q_existsR/README.md`
- Encoding checks: `proof/layer_program/c259_chartfree_full.py`, `c260_encoding_check.py`, `c264_general_check.py`
- Left-inverse degree test: `proof/layer_program/c254_left_inverse.py`
- Lean: `tools/lean/MyProof/{TheoremD,TheoremE,TheoremC,QuotientPencil,CoreLemma,ExistsRLemmas}.lean`
- Lean regression: `tools/lean/check_lean.sh`
