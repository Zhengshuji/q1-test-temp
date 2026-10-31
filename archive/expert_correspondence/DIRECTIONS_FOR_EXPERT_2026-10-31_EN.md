# Achievements, directions, and the plan — 2026-10-31 (after QA15)

**Audience:** the reviewer (QA15). Self-contained; no links.

This note reports what changed since the ∃R status document, and then sets out three directions with my
assessment of cost, risk and payoff. I would like your judgement on the ordering, and specifically on the two
technical questions in §6.

---

## 1. What is now established

### 1.1 The ∃R upper bound is written as a theorem

`DEC(q) ∈ ∃R`, by the chart-free encoding (your QA14 construction, corrected per your QA15):

- 8 variable blocks `S, Q, Y, K, G_A, R, J, A_Q^W` plus `X_0,…,X_{t−1}`;
- 7 constraint groups (the two you asked me to make explicit — `im S, im Q ⊆ V` — are now in the display;
  the redundant `rank(R Q_W) = t` is removed and labelled a consequence; the `W`-coordinate equation
  `W_0 A_Q^W = AQ` is a separate constraint);
- **size**: `O(n³)` variables and equations (your correction — I had written `O(n²)`), polynomial degrees
  `≤ t ≤ n`, coefficients of polynomially bounded bit length;
- **only `O(n)` choices of `s`**, no Grassmannian-chart disjunction;
- `t = 0` handled separately (no `X_j`), `q ≤ t` branches pruned.

**Verification**: two structurally different instances pass all checks with exact rational arithmetic —
R17 (`n=8, p=2, q=3, s=2, r=1, t=2`, three points of the feasible family, plus the left-inverse certificate)
and a second instance (`n=6, p=1, q=2, s=3, r=0, t=1`, a searched feasible point, 10/10 checks including `(S)`).

**Lean** (exit code 0): the core lemma `ker(CAZ) = Z ∩ V` (under `Z ≤ ker C`), "left inverse ⟹ injective"
and `rank P = dim V`, plus the earlier Theorem C/D/E core and the first step of the quotient identity.
**Not** formalized: the PBH existence of the left inverse, and the telescoping identity `(Σ x^{t−1−i}y^i)(x−y) = x^t − y^t`
(Mathlib has only the one-variable version; `t = 2` is Lean-checked, `t ≥ 3` is not).

### 1.2 Two new structural facts about the boundary

**(i) `q < t` is empty.** Since `V, Z ⊆ W = ker C`,
`dim(V ∩ Z) ≥ dim V + dim Z − dim W = v − q`, hence `t = v − s ≤ q`. So the "`q < t`" branch cannot occur;
it is pruned automatically rather than needing separate treatment. (Checked on 60 random instances.)

**(ii) `q = t` is the degenerate terminal case** `s = v − q`. The instance `n = 5, p = 2` with `V ∩ H = 0`,
`s = 0`, `Z = H` realizes it: `(A)` holds and `(S)` fails, consistent with Theorem D.

Boundary catalogue now: `t = 0` ✓, `s = 0` ✓, `Z = H` ✓, `V ∩ H = 0` ✓, `q = t` ✓, `q < t` (empty, proved),
`q = 0` (reduces to `t = 0`).

### 1.3 A bookkeeping point that may be worth stating in the paper

`(5b)` splits into `rank P ≤ h` and `rank P ≥ h`. The first is **free** from `(5a)`
(`P(λ) = (λI − Λ)H ⟹ rank P ≤ rank H`) and is already Lean-formalized in the project's older `5b_upper_bound`
material. The second is the real spectral condition and is what the ∃R encoding addresses. So the upper bound
in §1.1 is entirely about the **lower** half of `(5b)`; the "≤" half contributes nothing to complexity.

---

## 2. Where the complexity question stands

- Upper bound: `DEC(q) ∈ ∃R` (§1.1).
- Hardness: no route. The abstract pencil question is polynomial-time decidable; realization is free
  (Theorem F: any `(V, Z, Ā)` with `codim_W V ≤ p` is realizable by some `A` with `(A)`).
- Polynomial: not established. The obstruction is the **base family** `B_{s,k}` — which `S` are admissible
  for the *fixed* `A`, and how the fiber varies.

The only remaining degree of freedom for a hardness reduction is: **`A` is fixed, `Z` varies**, and the induced
map `Ā_Z` changes with `Z` through the quotient `W/Z`.

---

## 3. Three directions

### Direction A — write the paper now

Package: `DEC(q) ∈ ∃R` + the structure theorems (complement obstruction, top-stratum law, `q > t`,
transversality) + R17 (the order-spectrum conjecture is false) + the incidence-stratum description as a
conjectural framework.

- Cost: 1–2 days. Risk: low. Payoff: locks in the result.
- Downside: `q1` stays open.

### Direction B — prove the incidence-stratum theorem, then try a polynomial algorithm

Your formula: for fixed `S ⊆ V ∩ H` (`s = dim S`, `r = d − s`, `b = dim((V ∩ H)/S)`, `k = dim T_S`,
`m = dim(H/S)`), the fiber of `Z` over `S` has dimension `(r−k)(m−r)`, nonempty iff `r ≤ m − b`.

- It is currently checked only on the two R17 branches. A proof would need the transversality condition
  `U ∩ B_S = 0` with `B_S = (V ∩ H)/S` (your QA14 correction) plus the Grassmannian bundle dimension count.
- If it holds, **and** `B_{s,k}` is enumerable, then `DEC(q)` reduces to finitely many linear-algebra
  conditions on Grassmannians ⟹ polynomial. That would settle `q1` in the negative.
- Cost: weeks. Risk: medium-high (the base family is a genuine subspace-selection problem).
- Payoff: the only route that can produce a `q1` answer in the affirmative (i.e. `q1` false).

### Direction C — attempt the hardness reduction

Fix `A` (constructed) and let `Z` vary; try to make `(S)` equivalent to "a polynomial system has a real
solution".

- The difficulty: `(S)` is a **rank condition for all λ**, and `Ā_Z` varies with `Z` only through `W/Z`.
  I do not currently have a construction, and I do not know a known hardness result for this shape.
- Cost: weeks–months. Risk: high. Payoff: `∃R`-completeness (or `∃R`-hardness at least).

---

## 4. My recommendation

**B first, then A, then C.** Reasons:

1. The incidence theorem is the shared foundation of B and C; proving it is progress either way.
2. If B's base families turn out enumerable, we get a genuine `q1` answer (polynomial) — the best outcome
   available.
3. If B's base families turn out to be wild, that is *evidence* for C (the wildness would be the hardness
   source), and we would then attempt C with a concrete target.
4. A can be written at any time once B's first half is settled, and writing it before B wastes the chance to
   include a stronger theorem.

Concretely, the next step I would take is to create `proof/incidence_strata/` with: the statement, the proof of
the fiber formula, and the two R17 checks as verification. That is a bounded piece of work.

---

## 5. What I would like your view on

**Q1.** Do you agree with the ordering B → A → C, or would you write the paper first to lock in the upper bound?

**Q2.** For Direction C: is there a known technique to encode a polynomial system into "a pencil has full column
rank for every λ" when the parameter enters only through the subspace `Z` (equivalently, through `W/Z`)?
The obstacle I see is that `Ā_Z` is not an independent parameter but is determined by `A` and `Z`.

**Q3.** For Direction B: is there a natural tractable subclass — for instance `p = O(1)`, or `r = 1` — where the
base family `B_{s,k}` can be enumerated in polynomial time? The R17 family suggests `k = 0` is the easy case
(the additional direction is free), while `k = 1` pins it. Perhaps the right theorem is a stratification of
`B_{s,k}` by `k`, with the `k = 0` part tractable.
