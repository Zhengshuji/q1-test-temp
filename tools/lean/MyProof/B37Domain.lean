import Mathlib
import MyProof.Prelude

/-!
# 专家第五轮的 Lean 里程碑 L2/L3/L6（$W_K=\mathcal L K$ 的域）

记号（列约定）：$E=\mathbb C^n$、$F=\mathbb C^q$、$K\le E$（$K=\ker[C;CA]$）、
$L:E\to F$（$\mathcal L$）、$T:E\to F$（$\mathcal LA$，作用在 $K$ 上）。

* **L2（良定义）**：若 $L$ 在 $K$ 上为零 ⟹ $T$ 在 $K$ 上为零（即
  $K\cap\ker L\le K\cap\ker T$），则 $T|_K$ 沿 $L|_K$ 因子化：存在
  $\Phi:K/\ker(L|_K)\to F$ 使 $\Phi([v])=Tv$。
  这就是 $\Phi_K:\mathcal LK\to\mathbb C^q$ 的良定义性（商形式）。
* **L3（内在性）**：因子化在商上唯一，故与 $\Lambda$ 的选法无关（由 L2 的唯一性给出）。
* **L6（维数）**：$\dim\mathcal LK=\dim K-\dim(K\cap\ker L)$。
-/

variable {K : Type*} [Field K]

section L2
variable {E F : Type*} [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

/-- **L2（商形式）**：$T|_K$ 沿 $L|_K$ 因子化，条件是 $L$ 在 $K$ 上的核含于 $T$ 在 $K$ 上的核。 -/
theorem l2_factor (L T : E →ₗ[K] F) (Ksub : Submodule K E)
    (h : LinearMap.ker (L.domRestrict Ksub) ≤ LinearMap.ker (T.domRestrict Ksub)) :
    ∃ Φ : (Ksub ⧸ LinearMap.ker (L.domRestrict Ksub)) →ₗ[K] F,
      ∀ v : Ksub, Φ (Submodule.Quotient.mk v) = T (v : E) :=
  ⟨Submodule.liftQ _ (T.domRestrict Ksub) h, fun v => by simp⟩

/-- **L3（唯一性）**：满足上述方程的 $\Phi$ 唯一。 -/
theorem l3_unique (L T : E →ₗ[K] F) (Ksub : Submodule K E)
    (Φ Ψ : (Ksub ⧸ LinearMap.ker (L.domRestrict Ksub)) →ₗ[K] F)
    (hΦ : ∀ v : Ksub, Φ (Submodule.Quotient.mk v) = T (v : E))
    (hΨ : ∀ v : Ksub, Ψ (Submodule.Quotient.mk v) = T (v : E)) : Φ = Ψ := by
  refine LinearMap.ext fun u => ?_
  obtain ⟨v, rfl⟩ := Quotient.exists_rep u
  exact (hΦ v).trans (hΨ v).symm

end L2

section L6
variable {E F : Type*} [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]
  [FiniteDimensional K E] [FiniteDimensional K F]

/-- **L6（维数公式）**：$\dim(LK)=\dim K-\dim(K\cap\ker L)$。 -/
theorem l6_finrank (L : E →ₗ[K] F) (Ksub : Submodule K E) :
    Module.finrank K ↥(Submodule.map L Ksub)
      = Module.finrank K ↥Ksub
        - Module.finrank K ↥(LinearMap.ker (L.domRestrict Ksub)) := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (L.domRestrict Ksub)
  have hrange : LinearMap.range (L.domRestrict Ksub) = Submodule.map L Ksub := by
    refine SetLike.ext fun y => ?_
    constructor
    · rintro ⟨x, hx⟩
      exact ⟨x, x.2, hx⟩
    · rintro ⟨x, hx, hxy⟩
      exact ⟨⟨x, hx⟩, hxy⟩
  rw [hrange] at hrn
  omega

end L6
