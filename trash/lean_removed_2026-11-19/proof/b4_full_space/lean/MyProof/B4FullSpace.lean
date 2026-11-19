import Mathlib
import MyProof.Prelude

/-!
# B.4：$\mathcal V=\mathbb C^n$ 时 $(5b)$ 的判据（Lean 化，2026-11-01）

纸面（`docs/02` B.4）：若 $\mathcal V=\mathbb C^n$（即 $V=E$），则

$$(5b)\iff A^{\mathsf T}\ \text{在}\ K=\ker[C;CA]\ \text{里没有特征向量}.$$

推导只用两步对偶线性代数（$M=\lambda I-A$、$J=\operatorname{row}[C;CA]$、$K=J^{\perp}$）：

1. $(M E+J)^{\perp}=\ker M^{\mathsf T}\cap J^{\perp}$；
2. $\dim W=n-\dim W^{\perp}$，故 $\dim(ME+J)=n\iff(ME+J)^{\perp}=0$。

合起来：$(5b)$ 在 $\lambda$ 处成立 $\iff\ker M^{\mathsf T}\cap K=0$，而
$M^{\mathsf T}\varphi=0\iff A^{\mathsf T}\varphi=\lambda\varphi$。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **B.4 的核**：$\dim(ME+J)=n\iff\ker M^{\mathsf T}\cap J^{\perp}=0$。 -/
theorem b4_finrank_iff (A : E →ₗ[K] E) (J : Submodule K E) (lam : K) :
    Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) ⊤ ⊔ J) = Module.finrank K E
      ↔ LinearMap.ker ((lam • (1 : E →ₗ[K] E) - A).dualMap) ⊓ J.dualAnnihilator = ⊥ := by
  set M : E →ₗ[K] E := lam • (1 : E →ₗ[K] E) - A with hM
  have h1 : (Submodule.map M ⊤ ⊔ J).dualAnnihilator
      = LinearMap.ker M.dualMap ⊓ J.dualAnnihilator := by
    rw [Submodule.dualAnnihilator_sup_eq, Submodule.map_top,
      LinearMap.ker_dualMap_eq_dualAnnihilator_range]
  have hdim := Subspace.finrank_add_finrank_dualAnnihilator_eq (Submodule.map M ⊤ ⊔ J)
  constructor
  · intro h
    have h2 : Module.finrank K ↥((Submodule.map M ⊤ ⊔ J).dualAnnihilator) = 0 := by
      omega
    rw [h1] at h2
    exact Submodule.finrank_eq_zero.mp h2
  · intro h
    have h2 : Module.finrank K ↥((Submodule.map M ⊤ ⊔ J).dualAnnihilator) = 0 := by
      rw [h1, h]
      simp
    omega

/-- **B.4（陈述）**：$(5b)$ 在 $\lambda$ 处成立 $\iff$ 不存在 $0\ne\varphi\in J^{\perp}$
使 $\varphi\circ(\lambda I-A)=0$（即 $\varphi$ 是 $A^{\mathsf T}$ 的、落在 $K$ 里的 $\lambda$-左特征向量）。 -/
theorem b4_iff_no_eigenvector (A : E →ₗ[K] E) (J : Submodule K E) (lam : K) :
    Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) ⊤ ⊔ J) = Module.finrank K E
      ↔ ¬ ∃ φ : Module.Dual K E, φ ≠ 0 ∧ φ ∈ J.dualAnnihilator ∧
          ((lam • (1 : E →ₗ[K] E) - A).dualMap) φ = 0 := by
  rw [b4_finrank_iff]
  constructor
  · rintro hbot ⟨φ, hφ0, hφJ, hφker⟩
    have hmem : φ ∈ LinearMap.ker ((lam • (1 : E →ₗ[K] E) - A).dualMap) ⊓ J.dualAnnihilator :=
      ⟨LinearMap.mem_ker.mpr hφker, hφJ⟩
    rw [hbot] at hmem
    exact hφ0 (by simpa using hmem)
  · intro hno
    rw [eq_bot_iff]
    rintro φ ⟨hφker, hφJ⟩
    by_contra hφ0
    exact hno ⟨φ, hφ0, hφJ, LinearMap.mem_ker.mp hφker⟩
