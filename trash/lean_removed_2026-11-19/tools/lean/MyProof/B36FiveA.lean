import Mathlib
import MyProof.Prelude

/-!
# B36FiveA：专家第九轮的恒等式 $(5a)\iff\ker H\subseteq\ker H_A$

设定：$L,T:E\to F$ 线性（$L=\mathcal L$、$T=\mathcal LA$）、$K\le E$（$K=\ker[C;CA]$）、
$H:=L|_K$、$H_A:=T|_K$。则

$$(5a)\ \bigl(\ker[L;CA;C]\subseteq\ker T\bigr)\iff\bigl(\ker H\subseteq\ker H_A\bigr).$$

因为 $\ker[L;CA;C]=K\cap\ker L$（$K=\ker(C,CA)$），故两边都等价于 $K\cap\ker L\subseteq\ker T$。
本文件把这个"共同的中介条件"形式化，并给出：$H$ 满列秩 $\Rightarrow$ $(5a)$ 自动成立。
-/

variable {K : Type*} [Field K]

section FiveA
variable {E F : Type*} [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

/-- **中介条件**：$K\cap\ker L\subseteq\ker T$ 等价于 $\ker(L|_K)\subseteq\ker(T|_K)$。 -/
theorem ker_inf_le_iff_restrict (L T : E →ₗ[K] F) (Ksub : Submodule K E) :
    (Ksub ⊓ LinearMap.ker L ≤ LinearMap.ker T)
      ↔ (LinearMap.ker (L.domRestrict Ksub) ≤ LinearMap.ker (T.domRestrict Ksub)) := by
  constructor
  · intro h x hx
    have hx' : (x : E) ∈ Ksub ⊓ LinearMap.ker L := by
      refine ⟨x.2, ?_⟩
      have : (L.domRestrict Ksub) x = 0 := hx
      simpa using this
    have hT : T (x : E) = 0 := h hx'
    have : (T.domRestrict Ksub) x = 0 := by simpa using hT
    exact this
  · rintro h x ⟨hxK, hxker⟩
    have hx : (⟨x, hxK⟩ : Ksub) ∈ LinearMap.ker (L.domRestrict Ksub) := by
      have : (L.domRestrict Ksub) ⟨x, hxK⟩ = 0 := by simpa using hxker
      exact this
    have := h hx
    have : (T.domRestrict Ksub) ⟨x, hxK⟩ = 0 := this
    simpa using this

/-- **推论（$H$ 满列秩 ⟹ $(5a)$ 自动成立）**：若 $L|_K$ 单射，则中介条件自动成立。 -/
theorem ker_inf_le_of_injective (L T : E →ₗ[K] F) (Ksub : Submodule K E)
    (hinj : Function.Injective (L.domRestrict Ksub)) :
    Ksub ⊓ LinearMap.ker L ≤ LinearMap.ker T := by
  rw [ker_inf_le_iff_restrict]
  intro x hx
  have h0 : x = 0 := hinj (by simpa using hx)
  subst h0
  simp

end FiveA
