import Mathlib

/-!
# 核心引理的 Lean 片段：$\ker(CAZ)=Z\cap\mathcal V$

$C:E\to F$、$A:E\to E$、$Z\le E$ 且 $Z\le\ker C$（这是项目里 $Z\subseteq\ker C$ 的条件）。则
$$\ker\big((C\circ A)\circ Z.\mathrm{subtype}\big)=\operatorname{comap}Z.\mathrm{subtype}\big(\ker C\sqcap\ker(CA)\big).$$
即"$z\in Z$ 且 $CAz=0$"$\iff$"$z\in Z\cap\mathcal V$"，其中 $\mathcal V=\ker C\sqcap\ker(CA)$。

这是 $(A)\iff A(S)\subseteq Z$（$S=Z\cap\mathcal V$）的第一步：$\ker(CAZ)$ 的"像"恰是 $S$。
-/

variable {K E F : Type*}

variable [Field K] [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

/-- 核心引理：$Z\le\ker C$ 时 $\ker(CAZ)=Z\cap\mathcal V$。 -/
theorem ker_caz_eq (C : E →ₗ[K] F) (A : E →ₗ[K] E) (Z : Submodule K E)
    (hZ : Z ≤ LinearMap.ker C) :
    LinearMap.ker ((C.comp A).comp Z.subtype)
      = Submodule.comap Z.subtype (LinearMap.ker C ⊓ LinearMap.ker (C.comp A)) := by
  ext z
  constructor
  · intro hz
    refine Submodule.mem_inf.mpr ⟨?_, hz⟩
    have hz' : (z : E) ∈ LinearMap.ker C := hZ z.2
    simpa using hz'
  · intro hz
    have h2 : (z : E) ∈ LinearMap.ker (C.comp A) := (Submodule.mem_inf.mp hz).2
    simpa using h2
