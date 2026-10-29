# Which direction is this project actually heading: proving hardness, or proving a polynomial algorithm?

> Self-contained note for an expert. Question: given what has actually been established, which of the two
> directions is the work de facto serving, and is that the right choice? Date: 2026-10-29.
>
> All claims below are labelled: **proved**, **verified computationally**, or **open**.

---

## 1. The two directions

The problem: given $(A, C_0, L_0)$, compute the minimal number of rows $q$ of a matrix $\mathcal L = \binom{L_0}{R}$
satisfying

$$(5a)\ \operatorname{rank}[\mathcal L A;\mathcal L;C_0A;C_0] = \operatorname{rank}[\mathcal L;C_0A;C_0],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal L A;C_0A;C_0] = \operatorname{rank}[\mathcal L;C_0A;C_0]\ \forall\lambda .$$

Write $\mathcal J = \operatorname{row}[C_0;C_0A]$, $X = \mathbb{C}^n/\mathcal J$, $\pi$ the quotient map,
$B = \pi(\mathcal J A)$, $\mathcal V = \operatorname{row}\mathcal L$, $\rho = \dim\pi(\mathcal V)$,
$c = \dim(\mathcal V\cap\mathcal J)$, so $q = \rho + c$. Then

$$q_{\min} = \min\{\rho + c : (\rho,c)\ \text{reachable}\},$$

and there are only $O(n^2)$ layers, so **deciding one layer decides the problem up to a polynomial scan**.

* Direction **A (hardness)**: show that deciding a layer (for some $(\rho,c)$) is NP-hard or $\exists\mathbb{R}$-hard.
* Direction **B (polynomial)**: exhibit a polynomial-time criterion for layer feasibility.

## 2. What the project has established

Everything below is at the level of a **cell**: fix $(\mathcal U,\mathcal H)$ with $\dim\mathcal U = \rho$, $\dim\mathcal H = c$,
$\beta(\mathcal H)\subseteq\mathcal U$; then the lifts of $\mathcal U$ give the freedom $C = T + \sum_{k=1}^{\mu}s_k a_k^{\mathsf T}$,
where $E = B\cap\mathcal U$, $\mu = \dim E$, and $T$ is the cell data.

For $(\rho,c) = (3,1)$ the cell-level problem is **completely solved** (all four values of $\mu$), by four criteria:

| | statement | status |
|---|---|---|
| C.1 | $\mu=3$, $w\ne0$: not covered | proved |
| C.2 | $\mu=1$, $w\ne0$: not covered $\iff$ $T$ has no eigenvector orthogonal to $a$ | proved |
| C.3 | $\mu=2$, $w\ne0$: not covered $\iff$ $T$ has no eigenvector in $E^{\perp}$ | proved |
| C.4 | $\mu=0$: always covered (never feasible) | proved |
| C.5 | any $\mu$, $w=0$: always covered | proved |

These were checked on three independent levels: abstract synthetic data; genuine $(A,C_0,L_0)$ with an implemented
quotient; and end-to-end (from "criterion says feasible", construct an actual $\mathcal V\subseteq\mathbb C^n$ and re-check
$(5a)\wedge(5b)$ with the original stacked criteria). The Lean fragment covers the perturbation lemmas, the quadratic of C.3,
and the factorisation of C.4.

## 3. What the layer level reduces to

Three structural results (all proved; the first verified on 28 random instances, the second on 44):

1. **The necessary condition is classical conditioned invariance.** With $\mathcal K := \mathcal J + \mathcal J A$, a subspace
   $\mathcal U\subseteq X$ satisfies $f(\mathcal U)\subseteq q_B(\mathcal U)$ (where $f : X\to X/B$, $q_B(x) = x+B$) iff its lift
   $\widetilde{\mathcal U}\subseteq\mathbb C^n$ satisfies $\widetilde{\mathcal U}A\subseteq\widetilde{\mathcal U}+\mathcal K$.
2. **Conditioned-invariant subspaces are closed under both $+$ and $\cap$** (hence form a lattice), so among the c.i. subspaces
   containing the fixed-row space $W_0 = \pi(\operatorname{row}L_0) + \pi(\operatorname{row}(L_0 A))$ there is a **smallest** one,
   computed by the standard closure iteration.
3. **The lifting condition is automatic**: if $(N)$ holds then one can always choose the lifts $j_i\in\mathcal J$ so that
   $\pi(\ell_i A)\in\mathcal U$; no separate hypothesis is needed. (Uses only that $\beta:\mathcal J\to B$ is onto.)

Hence layer feasibility becomes

$$\exists\,\mathcal U\ (\dim 3,\ \supseteq W_0,\ \text{c.i.}):\quad \exists\,\mathcal H\ (\beta(\mathcal H)\subseteq\mathcal U,\ w\ne0)\ \wedge\ \text{the criterion C.2/C.3 holds}.$$

The third conjunct is an **open condition** on $\mathcal U$ (it is the complement of a determinantal condition:
"there exists an eigenvector in $E^{\perp}$"). The candidates form

$$\mathfrak C = \{\mathcal U : \dim\mathcal U = 3,\ C_{\min}\subseteq\mathcal U,\ (N)\},$$

which is a lattice interval $\{U : C_{\min}\subseteq U\}$, cf. §3.2, and is **generally infinite** (a piece of a Grassmannian).

## 4. The evidence asymmetry

| direction | what exists |
|---|---|
| **B (polynomial)** | complete cell-level theory (C.1–C.5, proved); the outer problem reduced to "does a lattice interval contain a point where an open condition holds"; the necessary condition reduced to a classical, algorithmically well-understood object (conditioned invariance); no instance where the reduction failed |
| **A (hardness)** | only the conditional statement "if the covering question over $\mathfrak C$ is hard then the layer problem is hard"; two attempts at a gadget, both abandoned on structural grounds (the rows are coupled by $(5a)$; $(5b)$ is an open condition, unlike Routh-type sign conditions; the finite-field constructions do not transfer to $\mathbb{Q}$) |

**In other words: all the accumulated evidence points toward B, and no evidence exists for A** other than the tautology
"if the residual question is hard, then the problem is hard".

## 5. Why the structure looks decidable (three reasons)

1. **Every cell is decidable**, by explicit criteria; there is no "hard cell".
2. **The residual condition is open.** If it holds at one point of $\mathfrak C$ it holds on a Zariski-open subset;
   a randomized algorithm can therefore certify feasibility with a witness.
3. **The candidate set is a lattice interval**, not an arbitrary constructible set: it has a smallest element $C_{\min}$
   and is closed under $+$ and $\cap$. Determining whether it contains a 3-dimensional element is a **dimension count** hmm
   — more precisely, it is decidable, because all 3-dimensional elements are exactly those between $C_{\min}$ and the supremal.

## 6. The counter-considerations (why B is not established)

- Openness plus a lattice interval does **not** imply polynomial decidability: the "bad" set (those $\mathcal U$ where
  the criterion fails) can be the **whole** interval. This is not hypothetical: a complete enumeration over $\mathbb{F}_3$
  produced such an instance (19 candidates of type $(3,1)$ satisfying $(5a)$, none satisfying $(5b)$; the decision chain,
  enumerating $\mathcal U$, independently returned INFEASIBLE on the same instance).
- Verifying infeasibility requires certifying that the bad set covers the whole interval, which is a $\forall\exists$
  statement over a Grassmannian piece; no method is known to me.
- The gap is exactly the question in §3's final display, i.e. "does an open condition hold somewhere in a lattice interval
  of conditioned-invariant subspaces". This is the whole difficulty, and it is neither resolved for the general case
  nor shown hard.

## 7. Questions

**Q1.** Is the residual question — "does a lattice interval of conditioned-invariant subspaces contain a point satisfying a
given open (non-vanishing) condition?" — a problem with a known answer in geometric control theory? Naively it looks like
"genericity over an interval", but the "covering" alternative is real. Is there a known algorithm, or a known hardness result?

**Q2.** Does the evidence asymmetry in §4 carry weight, in your judgement? Formally, it only says that no hardness
mechanism has been found; but is that informative, or is it what one always sees before discovering a gadget?

**Q3.** Which minimal instance should be tested next in order to discriminate between the two directions? My candidates, in
order of cost: (a) the $(3,1)$ layer at $\mu=2$ but at the **layer** level (the cell level is done); (b) the $(4,1)$ layer at
the cell level (one more $\mu$-channel, and containers are more numerous); (c) a structured family designed so that the bad
set plausibly covers the whole interval.

**Q4.** If you judge that the evidence favours B, what would a convincing polynomial criterion have to look like? At present
I can certify FEASIBLE (by a witness) but not INFEASIBLE, so a criterion for the covering case is the missing half.

**Q5.** Conversely, if you judge the evidence uninformative, is there any structural feature of this problem that makes a
hardness reduction *impossible* (which would settle B), e.g. the open-condition nature of $(5b)$, or the fact that every cell
is decidable by elementary linear algebra?

---

### Appendix: what is *not* claimed

- No complexity result in either direction is claimed, for $q_{\min}$ or for any single layer.
- The cell-level criteria C.1–C.5 are proved, but they are *cell*-level: they do not by themselves decide a layer.
- The finite-field computations are complete only over the field in question; they do not transfer to $\mathbb{Q}$ or $\mathbb{C}$.
- Four formalisation items are left unformalised (the coordinate reduction of C.3, the eigenvector–eigenvalue correspondence,
  the conclusion about the three eigenvectors, and the cubic-root step of C.4); their paper proofs are complete.
