import Mathlib

/-!
# Theorem Q（商等价）的代数核心（2026-11-01）

纸面定理（`proof/quotient_equivalence/README.md`）：

$$\operatorname{rank}\big[(\lambda I-A)V\mid Z\big]=\dim(V+Z)
\iff \operatorname{rank}\big[U\mid P(\lambda)\big]=r+t,$$

其中 $U=Z/S$、$P(\lambda)=(A-\lambda I)|_{V/S}$、$S=V\cap Z$、$(A)$ 即 $A(S)\subseteq Z$。

本文件把它的**线性代数内核**机器化（不涉及多项式矩阵/gcd）：

1. `qe_colspace`：$(TV+Z)/S = TV/S + Z/S$（纯 `map_sup`）；
2. `qe_finrank`：$\dim(TV+Z)=\dim S+\dim\big((TV+Z)/S\big)$（$S\le Z$）；
3. `qe_well_defined`：$T(S)\le Z$ ⟹ 改变 $V$ 的代表元只把 $T(v)$ 改动一个 $Z$ 的元素
   ——这正是 $(A)$ 让商铅笔**良定义**的那一步。

本文件**自包含**（不 `import MyProof.A3sem`）：`check_lean.sh` 逐文件 `lake env lean`，不产生 `.olean`。
-/

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

/-- 局部引理：$\dim(T\sqcap B)+\dim(T/B)=\dim T$（与 `A3sem` 的同名结果独立复制，保持本文件自包含）。 -/
lemma qe_finrank_inter_add (T B : Submodule K W) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  have hr : LinearMap.range (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.map (Submodule.mkQ B) T := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : W), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hf : Module.finrank K ↥(Submodule.comap (Submodule.subtype T) B)
      = Module.finrank K ↥(T ⊓ B) := by
    have e : ↥(Submodule.comap (Submodule.subtype T) B) ≃ₗ[K] ↥(T ⊓ B) :=
      { toFun := fun x => ⟨(x.1 : W), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : W), y.2.1⟩, y.2.2⟩
        map_add' := by intro x y; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- (1) 商铅笔的列空间：把 $TV+Z$ 商掉 $S$，等于 $TV/S+Z/S$。**不需要任何假设**。 -/
theorem qe_colspace (T : W →ₗ[K] W) (V Z S : Submodule K W) :
    Submodule.map (Submodule.mkQ S) (Submodule.map T V ⊔ Z)
      = Submodule.map (Submodule.mkQ S) (Submodule.map T V)
        ⊔ Submodule.map (Submodule.mkQ S) Z :=
  Submodule.map_sup _ _ _

/-- (2) **维数形式**：$\dim(TV+Z)=\dim S+\dim\big((TV+Z)/S\big)$（$S\le Z$）。
这就是 $h_\Theta=s+r+t$ 与"商铅笔秩 $=r+t$"的桥梁。 -/
theorem qe_finrank (T : W →ₗ[K] W) (V Z S : Submodule K W) (hSZ : S ≤ Z) :
    Module.finrank K ↥(Submodule.map T V ⊔ Z)
      = Module.finrank K ↥S
        + Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (Submodule.map T V ⊔ Z)) := by
  have hSle : S ≤ Submodule.map T V ⊔ Z := le_sup_of_le_right hSZ
  have h := qe_finrank_inter_add (Submodule.map T V ⊔ Z) S
  have hinter : (Submodule.map T V ⊔ Z) ⊓ S = S := inf_eq_right.mpr hSle
  rw [hinter] at h
  omega

/-- (3) **良定义**：若 $T(S)\le Z$，则把 $v\in V$ 换成 $v+s$（$s\in S$）时，$T(v)$ 只改动一个 $Z$ 的元素。
这正是 $(A)$ 的作用（没有它，$[U\mid P(\lambda)]$ 的列空间依赖提升）。 -/
theorem qe_well_defined (T : W →ₗ[K] W) (V Z S : Submodule K W)
    (hT : Submodule.map T S ≤ Z) :
    ∀ v ∈ V, ∀ s ∈ S, T (v + s) - T v ∈ Z := by
  intro v hv s hs
  have hEq : T (v + s) - T v = T s := by
    rw [map_add]
    abel
  rw [hEq]
  exact hT ⟨s, hs, rfl⟩

/-- **Theorem Q（陈述级）**：$\dim(TV+Z)=\dim(V+Z)$（左边是 $\lambda I-A$ 时的铅笔秩条件）
$\iff$ 商铅笔的秩条件 $\dim\big((TV+Z)/S\big)=\dim\big((V+Z)/S\big)$（$=r+t$）。
假设 $S\le V$、$S\le Z$（即 $S=V\cap Z$ 的必要条件）。 -/
theorem qe_full (T : W →ₗ[K] W) (V Z S : Submodule K W) (hSZ : S ≤ Z) (hSV : S ≤ V) :
    Module.finrank K ↥(Submodule.map T V ⊔ Z) = Module.finrank K ↥(V ⊔ Z)
      ↔ Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (Submodule.map T V ⊔ Z))
        = Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (V ⊔ Z)) := by
  have h1 := qe_finrank T V Z S hSZ
  have h2 : Module.finrank K ↥(V ⊔ Z)
      = Module.finrank K ↥S
        + Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (V ⊔ Z)) := by
    have h := qe_finrank_inter_add (V ⊔ Z) S
    have hS : (V ⊔ Z) ⊓ S = S := inf_eq_right.mpr (le_trans hSV le_sup_left)
    rw [hS] at h
    omega
  omega
