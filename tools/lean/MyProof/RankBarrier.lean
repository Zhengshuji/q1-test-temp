import Mathlib

/-!
# 秩屏障（rank barrier）—— Lean 化（2026-11-01）

纸面（`proof/rank_barrier/README.md`）：设 $V=\operatorname{row}\mathcal L$、$J=\operatorname{row}[C;CA]$、
$M=\lambda_0 I-A$。则

$$\operatorname{rank}[\lambda_0\mathcal L-\mathcal LA;\ CA;\ C]
=\dim\big(V M+J\big)\le j+\dim\pi(\operatorname{range}M)=j+r(\lambda_0).$$

$(5b)$ 在 $\lambda_0$ 处成立要求左端 $=j+\rho$，故 $\rho\le r(\lambda_0)$。

本文件机器化的是它的**纯线性代数内核**：

```text
finrank (V.map M ⊔ J) ≤ finrank J + finrank (π_J (range M))
```

$(5b)$ 那一步（"左端 $=j+\rho$"）需要 $(5a)/(5b)$ 的行空间语义，属纸面（见 README 的"覆盖范围"）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 局部引理：$\dim(T\sqcap B)+\dim(T/B)=\dim T$（自包含复制，避免 `.olean` 依赖）。 -/
lemma rb_finrank_inter_add (T B : Submodule K E) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  have hr : LinearMap.range (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.map (Submodule.mkQ B) T := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : E), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hf : Module.finrank K ↥(Submodule.comap (Submodule.subtype T) B)
      = Module.finrank K ↥(T ⊓ B) := by
    have e : ↥(Submodule.comap (Submodule.subtype T) B) ≃ₗ[K] ↥(T ⊓ B) :=
      { toFun := fun x => ⟨(x.1 : E), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : E), y.2.1⟩, y.2.2⟩
        map_add' := by intro x y; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- **秩屏障**：$\dim(VM+J)\le j+\dim\pi_J(\operatorname{range}M)$。

注意这只是**线性代数**部分：它没有用到 $\rho$ 或 $(5b)$，那一步在纸面里。 -/
theorem rank_barrier (V J : Submodule K E) (M : E →ₗ[K] E) :
    Module.finrank K ↥(Submodule.map M V ⊔ J)
      ≤ Module.finrank K ↥J
        + Module.finrank K ↥(Submodule.map (Submodule.mkQ J) (LinearMap.range M)) := by
  have hVM : Submodule.map M V ≤ LinearMap.range M := by
    rintro y ⟨x, _hx, rfl⟩
    exact ⟨x, rfl⟩
  have hmono : Submodule.map M V ⊔ J ≤ LinearMap.range M ⊔ J := sup_le_sup hVM le_rfl
  have h1 : Module.finrank K ↥(Submodule.map M V ⊔ J)
      ≤ Module.finrank K ↥(LinearMap.range M ⊔ J) :=
    Submodule.finrank_mono hmono
  have hT := rb_finrank_inter_add (LinearMap.range M) J
  have hS := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range M) J
  omega
