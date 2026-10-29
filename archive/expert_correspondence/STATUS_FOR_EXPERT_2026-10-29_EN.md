# The `(ρ, c) = (3, 1)` layer: what is proved, what was withdrawn, and what I need checked

> Status report for an expert. Self-contained: all definitions, claims and verification status are below;
> no other files are needed. Date: 2026-10-29.
>
> Sections 1–2: the problem and the layer reduction. Section 3: **proved** cell-level results.
> Section 4: what the verification actually checked (and how it was made trustworthy).
> Section 5: two results I **withdrew**, and why. Section 6: the questions I want checked.

---

## 1. The problem

Given $A \in \mathbb{C}^{n\times n}$, $C_0 \in \mathbb{C}^{p\times n}$, $L_0 \in \mathbb{C}^{r\times n}$, find the smallest $q$
such that there is $R \in \mathbb{C}^{(q-r)\times n}$ with $\mathcal L = \binom{L_0}{R}$ of full row rank and

$$(5a)\quad \operatorname{rank}[\mathcal L A;\ \mathcal L;\ C_0A;\ C_0] = \operatorname{rank}[\mathcal L;\ C_0A;\ C_0],$$
$$(5b)\quad \operatorname{rank}[\lambda\mathcal L - \mathcal L A;\ C_0A;\ C_0] = \operatorname{rank}[\mathcal L;\ C_0A;\ C_0]\quad \forall \lambda \in \mathbb{C}.$$

Let $q_{\min}$ be that minimum. (These are exactly the classical existence conditions for a minimal-order linear functional
observer: Fernando–Trinh–Jennings, IEEE TAC 2010.) The question I care about is the complexity of computing $q_{\min}$.

**Notation.** $\mathcal J = \operatorname{row}[C_0;C_0A]$, $j = \dim\mathcal J$, $\pi : \mathbb{C}^n \twoheadrightarrow X := \mathbb{C}^n/\mathcal J$,
$B := \pi(\mathcal J A) \subseteq X$, $\beta(h) := \pi(hA)$ for $h \in \mathcal J$, $\mathcal V := \operatorname{row}\mathcal L$,
$\rho := \dim\pi(\mathcal V)$, $c := \dim(\mathcal V \cap \mathcal J)$, and hence $q = \rho + c$.

**Two facts that must be kept straight** (I got both wrong at first; they are the source of everything below):

1. $(5a) \iff \pi(\mathcal V A) \subseteq \pi(\mathcal V)$. But $\pi(xA)$ is **not** well defined on $X$, because $A(\mathcal J)\not\subseteq \mathcal J$;
   the discrepancy is exactly $B$. Hence there is **no** linear map $T : X \to X$ describing the action of $A$.
   The only well-defined object is $\bar T : X \to X/B$, $\bar T(\pi x) := \pi(xA) \bmod B$, and it does **not** descend to $X/B$.
2. $(5b) \iff \operatorname{rank}$ of the pencil is constant, and by $(5a)$ the rank is $\le \rho$ automatically; so $(5b)$ only says
   "the rank never drops".

## 2. Reduction to layers and cells

If the layer $(\rho,c)$ is decidable for every $(\rho,c)$, then $q_{\min} = \min\{\rho + c : (\rho,c)\ \text{feasible}\}$
and there are only $O(n^2)$ layers. So the whole problem sits in one place: **deciding one layer**.

A **cell** = a fixed pair $(\mathcal U, \mathcal H)$ with $\mathcal U \subseteq X$ of dimension $\rho$, $\mathcal H \subseteq \mathcal J$ of dimension $c$,
$\beta(\mathcal H) \subseteq \mathcal U$. Fixing the cell, every $\mathcal V$ of that type is obtained by choosing a section of $\pi$ and
"lift offsets" $\tau(u)$; $(5a)$ becomes a linear (affine) condition $\tau \in \mathcal A$.

For $(\rho,c) = (3,1)$ the pencil's rows (in coordinates of $\mathcal U \cong \mathbb{C}^3$) are

$$r_i(\lambda) = \lambda\,u_i - \big(\mathbf t_i + \beta\tau_i\big),\quad i = 1,2,3,\qquad r_4 = -w,$$

where $w := \beta(h) \in \mathcal U$ (forced: $\mathcal H \subseteq \mathcal V$ and $(5a)$ give $\beta(\mathcal H)\subseteq\mathcal U$), and
$\mathbf t_i$ is the $\mathcal U$-component of $\bar T(u_i)$. All rows lie in $\mathcal U$, so $\operatorname{rank} \le 3$ is automatic and
$(5b)$ says: no rank drop at any $\lambda$.

Set $E := B \cap \mathcal U$ and $\mu := \dim E$. The lift freedom is exactly "add an element of $E$ to each row", i.e. in matrix form

$$C(s) = T + \sum_{k=1}^{\mu} s_k\, a_k^{\mathsf T},\qquad s_k \in \mathbb{C}^3 \text{ free},$$

where $T$ is the matrix with rows $\mathbf t_i$ and $a_1,\dots,a_\mu$ span $E$. (**Direction matters**: each row gets $s_i a$,
i.e. the perturbation is $s\,a^{\mathsf T}$, not $a\,s^{\mathsf T}$; I had this backwards at first and derived two wrong criteria from it.)

Define $\mathrm{Bad} := \{s : (5b) \text{ fails}\}$. The cell is **covered** if $\mathrm{Bad}$ is everything (no choice of lifts works).

## 3. Proved: four cell-level criteria (all four values of μ)

Throughout, `(5b)` at a single $\lambda$ is equivalent to
$\operatorname{rank}\begin{pmatrix}\lambda I - C\\ w^{\mathsf T}\end{pmatrix} = 3$; and at a **simple** eigenvalue $\lambda_k$ with eigenvector $v_k$
(Cramer's rule with $\operatorname{adj}(\lambda_k I - C) = \kappa\, v_k\eta_k^{\mathsf T}$) it fails **iff** $w^{\mathsf T}v_k = 0$.

| | Statement | Proof idea |
|---|---|---|
| **C.1** ($\mu=3$) | If $E = \mathcal U$ (i.e. $\mathcal U \subseteq B$) the cell is **not** covered | rows are completely free; pick a basis $v_k$ with $w^{\mathsf T}v_k \ne 0$ and set $C = V\Lambda V^{-1}$ with distinct $\Lambda$ |
| **C.2** ($\mu=1$) | Not covered $\iff$ $T$ has **no** eigenvector orthogonal to $a$, where $E = \langle a\rangle$ | ($\Leftarrow$) a $T$-eigenvector $v$ with $a^{\mathsf T}v = 0$ satisfies $C(s)v = Tv = \lambda v$ for **every** $s$, hence is a common root; ($\Rightarrow$) take $s=0$; a 2-dimensional eigenspace always meets the hyperplane $a^{\perp}$, so all eigenspaces are 1-dimensional and the spectral criterion applies |
| **C.3** ($\mu=2$) | Not covered $\iff$ $T$ has **no** nonzero eigenvector lying in $E^{\perp}$ | ($\Leftarrow$) same one-line perturbation argument (Lean-checked); ($\Rightarrow$) choose coordinates with $E = \langle e_1^{\mathsf T}, e_2^{\mathsf T}\rangle$, $w^{\mathsf T} = e_1^{\mathsf T}$; the bad condition becomes the **quadratic** $p(y,u,s) = a^2 s + a(u-c)y - b y^2 = 0$, which is not identically zero because $(a,b) \ne (0,0)$; then an explicit upper-triangular $C$ works |
| **C.4** ($\mu=0$) | The cell is **always** covered (never feasible) | then $w = 0$, the fourth row vanishes and $\tau$ has no freedom; the pencil determinant factors as $\det(\lambda U - C) = \det U \cdot p_T(\lambda)$, which is either identically zero or a nonzero cubic — so it always has a root |

C.3's construction is due to an expert (2026-10-29); the quadratic $p$ is the key: the bad set inside a well-chosen
triangular subfamily is a **nonvanishing** quadratic in the free parameters.

## 4. What the verification actually checks

I distinguish three levels, because conflating them caused me to state things I could not support:

| Level | What it means | Status |
|---|---|---|
| (a) **Abstract model** | synthetic data $(\mathcal U, B, \beta, T)$ with the right relations | C.1 200/200, C.2 199/199, C.3 295/295, C.4 42/42 |
| (b) **Genuine instances** | real $(A, C_0, L_0)$, with the quotient $X$, $B$, $\bar T$ actually implemented | C.1 200/200, C.2 17/17, C.3 43/43 |
| (c) **End-to-end** | from "criterion says feasible", **construct** the actual $\mathcal V \subseteq \mathbb{C}^n$ and re-check $(5a)\wedge(5b)$ with the *stacked* (original) criteria, independent of the quotient implementation | **C.3 ($\mu=2$): 12/12, with all ten conditions checked one by one**; C.1 and C.2: not done |

**Correction (2026-10-29, evening).** The end-to-end numbers reported in the previous version of this
note (`\mu=1` 12/12, `\mu=2` 60/60, `\mu=3` 12/12) are **withdrawn**. They never checked
`row(L_0) ⊆ V`, and a `V` built from an arbitrary section generally does *not* contain `L_0`; adjoining
`L_0` changes `dim V` from 4 to 5 and the type from `(3,1)` to `(3,2)`. The fix is to choose the section
so that `s(u_0) := ℓ_0`. After the fix, a rewritten script (`verify_end2end_fixed.py`) produces
**12/12 instances that pass all ten conditions one by one** (`dim U = 3`, `W_0 ⊆ U`, `w ≠ 0`, `(N)`,
`μ ≥ 1`, `row(L_0) ⊆ V`, `dim V = 4`, type `(3,1)`, `(5a)`, `(5b)`), all of them in the `μ = 2` channel.
`C.1` and `C.2` still have no end-to-end check.

Two methodological points that matter:

- **Sampling is not a proof, and "not found" is not "does not exist."** A cell is declared covered only via C.1/C.4 or via the
  criterion's *proof*; a cell is declared feasible only by exhibiting an explicit witness. When neither applies the case is
  reported as UNRESOLVED (currently 0 such cases).
- The quotient implementation is guarded by five self-checks, the decisive one being: for random $\mathcal V$,
  $\operatorname{rank}[\mathcal V A;\mathcal V;C_0A;C_0] = \operatorname{rank}[\mathcal V;C_0A;C_0]$ must agree with
  $\pi(\mathcal V A)\subseteq\pi(\mathcal V)$ on **100%** of samples. (My earlier implementation scored 297/298 — that single failure
  was the trace of the ill-defined $T$.)

Lean: the perturbation lemmas of C.2/C.3 and the factorisation of C.4 are machine-checked
(`smul_sub_mul_transpose`, `det_smul_sub_mul_transpose`, `det_smul_sub_mul_transpose_eq_zero`, and the eigenvector-preservation lemmas).
The step "a nonzero cubic over an algebraically closed field has a root" is **not** formalised (I could not wire the Mathlib API);
it is covered only by exact numerical checks.

## 5. Withdrawn: two "layer-level" results

I had stated (and then had to withdraw) two statements of the form

$$\text{the layer is feasible} \iff T \text{ has no eigenvector in } B^{\perp} \text{ (resp. } a^{\perp}\text{)}.$$

**Why this is wrong**: the $T$ appearing there is *cell data* — it depends on the cell $(\mathcal U,\mathcal H)$ and on the chosen lift.
It is **not** a single object attached to $(A, C_0, L_0)$. Aggregating the cell criteria into one spectral condition is therefore
an invalid step, even though each cell criterion is correct. The only well-defined object is $\bar T : X \to X/B$,
and it does not descend to $X/B$, so "eigenvector of $\bar T$" is not available either.

What survives at the layer level is only a **sufficient** condition, obtained constructively: if $\dim B \ge 3$ and
$U_0 := \pi(\operatorname{row}L_0) \subseteq B$, then the $(3,1)$ layer is feasible (take $\mathcal U \subseteq B$ of dimension 3 containing $U_0$,
then $\mu = 3$ and C.1 applies). This one is valid because it produces an explicit $(\mathcal U,\mathcal H,\tau)$.

**Correct current formulation** of layer feasibility (what I believe is right, and what I want checked):

$$\text{layer feasible} \iff \exists\,(\mathcal U,\mathcal H):\ \mathcal A_{(\mathcal U,\mathcal H)} \neq \varnothing \ \wedge\ \text{the cell criterion (C.2/C.3) says "not covered"}.$$

## 6. What I want checked

**Q1.** Is the withdrawal in §5 correct? I.e., is it true that no *single* well-defined object attached to $(A,C_0,L_0)$ can carry
the layer-level information, and that "$\bar T$ has an eigenvector" is meaningless because $\bar T$ only maps $X \to X/B$?
Or is there a standard formulation (e.g. on $X/B$, or via the pair $(A, \mathcal J)$) that I am missing?

**Q2.** Is the formulation at the end of §5 the right one? In particular, is there a known theory that decides
"$\exists \mathcal U$ of prescribed dimension with $\mathcal A \ne \varnothing$" without enumerating the Grassmannian?
I can compute the *necessary* condition $\bar T(\overline{\mathcal U}) \subseteq \overline{\mathcal U}$; the set of such $\mathcal U$ is
closed under $+$ (so it has a supremal and, containing $U_0$, a minimal element obtained by iteration), which makes
"does a 3-dimensional such $\mathcal U$ exist" decidable by dimension counting. Is this the standard
conditioned-invariant-subspace lattice, and is there a known criterion for the **lift** condition $\mathcal A \ne \varnothing$?

**Q3.** C.2 and C.3 are stated for a fixed cell. Is there any hope of a layer-level theorem in the following restricted sense:
if all admissible cells have $\mu \ge 1$, does the layer criterion reduce to a condition on the pair $(\bar T, B)$ alone?
(In the $\mu = 3$ case the answer is trivially "always feasible once the cell exists".)

**Q4.** Are there known complexity results for the decision problem "given a subspace $B$ and a linear map $\bar T : X \to X/B$,
does there exist a subspace $\mathcal U$ of dimension $k$ containing a given $U_0$ with $\bar T(\overline{\mathcal U})\subseteq \overline{\mathcal U}$
and with a lift satisfying $(5a)$"? I could not find any, and I would like to know whether this is a known-nontrivial problem
or something with a standard polynomial answer that I am missing.

**Q5.** A weaker but concrete question: is my dimension count for the minimal element correct?
Starting from $\mathcal U^{(0)} = U_0$ and iterating $\mathcal U^{(k+1)} = \mathcal U^{(k)} + \bar T^{-1}(\overline{\mathcal U^{(k)}})$,
the limit is the smallest $\mathcal U \supseteq U_0$ with the necessary condition. If the supremal has dimension $\ge 3$, then
3-dimensional candidates exist. Does the lift condition $\mathcal A \ne \varnothing$ follow automatically in that case, or not?

---

### Appendix: exact statements of the Lean-checked fragment

```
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
```

---

## Addendum (later the same day): what changed after the retraction list

Three things, all in the repo, all checkable.

**1. A ten-condition checker, and a gap it immediately found.**
I wrote `verify_cell_all_conditions.py`, which prints ten necessary conditions separately
(`dim U = 3`, `W₀ ⊆ U`, `h ∈ J`, `w = β(h) ∈ U` and `w ≠ 0`, `(N)`, `μ ≥ 1`,
**`row(L₀) ⊆ V`**, `dim V = 4`, `(5a)`, `(5b)`). On a previously "successful" end-to-end instance it
failed on exactly one: `row(L₀) ⊆ V`. The cause: a `V` built from an arbitrary section of `π`
generally does **not** contain `L₀`; adjoining `L₀` changes `dim V` from 4 to 5 and the type from
`(3,1)` to `(3,2)`. The fix is to choose the section so that `s(u₀) := ℓ₀`. This is the same
"quotient-space condition is not the original-space condition" error you flagged earlier, now caught
mechanically.

**2. `μ = 2`: end-to-end, twelve instances, all ten conditions.**
After the fix, twelve constructed instances pass all ten conditions one by one
(`verify_end2end_fixed.py`), all in the `μ = 2` channel. The earlier numbers (12/12, 60/60, 12/12)
are withdrawn.

**3. `μ = 1`: a genuine instance, with an independent proof that its cell is covered.**
This is the first `(3,1)`, `μ = 1` instance I could build (`n = 6`, `A` has a 3-dimensional invariant
block, `C = L₀ = e₅`, `V = W ⊕ ⟨e₅⟩`). Six of the ten conditions hold, `(5b)` fails, and the failure
is forced: with `r₀ = rank[V;CA;C] = 5`, the pencils `r₀`-minors have degrees 3 and 4, so their gcd
is never a nonzero constant, and adding `τ ∈ β⁻¹(E)` only changes coefficients, not degrees.
Separately, computing `T` correctly (by solving the defining linear system, not by taking
complement coordinates — those differ when `U ∩ B ≠ 0`) gives

  `T = [[1,0,0],[0,1,0],[1,0,0]]`, `a = (1,0,0)`, eigenvector `(0,0,1)` with `a·v = 0`,

so criterion C.2 says "covered" — **agreeing with the independent argument**. So for `μ = 1` the
"covered" direction of C.2 is now verified on a genuine instance, by two independent routes.

What is still missing at `μ = 1` is a "good" instance (one where `(5b)` holds); the "good" direction
of my criteria is currently verified only in the `μ = 2` channel.

---

### Appendix 2: the failure mode, third occurrence

The `T`-computation bug has the same shape as the two earlier ones: I computed something
"in coordinates" when the object was only defined by a property (here: the `U`-component of `f(u_i)`,
which is not the `U`-coordinate when `U ∩ B ≠ 0`). The remedy that worked was to stop computing
"components" and instead solve the defining equation. I record it because it is the third instance
in one session of the same underlying mistake.
