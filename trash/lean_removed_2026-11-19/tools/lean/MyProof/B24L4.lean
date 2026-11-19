import Mathlib
import MyProof.Prelude

/-!
# L4：核与部分特征向量（(12) 的集合层）

设定：$L,T:E\to F$ 线性（$L=\mathcal L$、$T=\mathcal L A$）、$\Phi:F\to F$ 线性、$K\le E$（$K=\ker[C;CA]$）、
且 $\Phi$ 在 $K$ 上与 $T$ 一致：$\Phi(Lv)=Tv$（$v\in K$）——这由 $(5a)$ 的分解给出（L1）。

结论（(12) 的集合层）：
$$\ker(T-\lambda L)\ \cap\ K\ =\ K\ \cap\ L^{-1}\bigl(\ker(\Phi-\lambda\,\mathrm{id})\bigr),$$
即"$v$ 在 $K$ 里且 $Tv=\lambda Lv$" $\iff$"$v$ 在 $K$ 里且 $Lv$ 是 $\Phi$ 的 $\lambda$-特征向量"。
-/

variable {K : Type*} [Field K]

section L4
variable {E F : Type*} [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

/-- **L4（集合层）**：$\ker(T-\lambda L)\cap K=K\cap L^{-1}(\ker(\Phi-\lambda\,\mathrm{id}))$。 -/
theorem l4_ker_fiber (L T : E →ₗ[K] F) (Φ : F →ₗ[K] F) (Ksub : Submodule K E) (lam : K)
    (hΦ : ∀ v ∈ Ksub, Φ (L v) = T v) :
    (LinearMap.ker (T - lam • L)) ⊓ Ksub
      = Ksub ⊓ Submodule.comap L
          (LinearMap.ker (Φ - lam • (LinearMap.id : F →ₗ[K] F))) := by
  ext v
  simp only [Submodule.mem_inf, Submodule.mem_comap, LinearMap.mem_ker,
    LinearMap.sub_apply, LinearMap.smul_apply, LinearMap.id_apply, sub_eq_zero]
  constructor
  · rintro ⟨hv, hK⟩
    exact ⟨hK, by rw [hΦ v hK, hv]⟩
  · rintro ⟨hK, hv⟩
    exact ⟨by rw [← hΦ v hK, hv], hK⟩

/-- **L4（维数层）**：两边维数相等（随集合层直接得到）。 -/
theorem l4_finrank (L T : E →ₗ[K] F) (Φ : F →ₗ[K] F) (Ksub : Submodule K E) (lam : K)
    (hΦ : ∀ v ∈ Ksub, Φ (L v) = T v) [FiniteDimensional K E] [FiniteDimensional K F] :
    Module.finrank K ↥((LinearMap.ker (T - lam • L)) ⊓ Ksub)
      = Module.finrank K ↥(Ksub ⊓ Submodule.comap L
          (LinearMap.ker (Φ - lam • (LinearMap.id : F →ₗ[K] F)))) := by
  rw [l4_ker_fiber L T Φ Ksub lam hΦ]

end L4
