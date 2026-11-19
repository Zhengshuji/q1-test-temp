module

public import Mathlib

/-!
# 两条被反复使用、但此前只在纸面上的引理

## 1. 原像的维数公式

$$\dim f^{-1}(W)=\dim\ker f+\dim(W\cap\operatorname{im}f)$$

## 2. lift 的矩阵恒等式

$$A\cdot N=N\cdot A'+R_0\ \Longrightarrow\ (LA)N=(LN)A'+L R_0$$
-/

open Module

namespace QProof

variable {K : Type*} [Field K]

/-! ### 1. 原像的维数公式 -/

variable {U V : Type*} [AddCommGroup U] [Module K U] [AddCommGroup V] [Module K V]
  [FiniteDimensional K U]

/-- **原像的维数公式**：$\dim f^{-1}(W)=\dim\ker f+\dim(W\cap\operatorname{im}f)$。 -/
public theorem finrank_comap_eq_add (f : U →ₗ[K] V) (W : Submodule K V) :
    Module.finrank K ↥(W.comap f)
      = Module.finrank K ↥(LinearMap.ker f) + Module.finrank K ↥(W ⊓ LinearMap.range f) := by
  classical
  -- φ := f ∘ subtype : f⁻¹(W) → V
  set φ : ↥(W.comap f) →ₗ[K] V := f.comp (W.comap f).subtype with hφ
  have hφapply : ∀ x : ↥(W.comap f), φ x = f x.1 := fun x => rfl
  have hrange : LinearMap.range φ = W ⊓ LinearMap.range f := by
    ext y
    constructor
    · rintro ⟨x, rfl⟩
      exact ⟨x.2, ⟨x.1, rfl⟩⟩
    · rintro ⟨hyW, hy⟩
      obtain ⟨x, rfl⟩ := hy
      exact ⟨⟨x, hyW⟩, rfl⟩
  have hrk := LinearMap.finrank_range_add_finrank_ker φ
  rw [hrange] at hrk
  -- ker φ ≅ ker f（用"单射下像的维数不变"）
  have hker : Module.finrank K ↥(LinearMap.ker φ) = Module.finrank K ↥(LinearMap.ker f) := by
    set ι : ↥(LinearMap.ker φ) →ₗ[K] U := (W.comap f).subtype.comp (LinearMap.ker φ).subtype with hι
    have hinj : Function.Injective ι :=
      (W.comap f).subtype_injective.comp (LinearMap.ker φ).subtype_injective
    have hfin := LinearMap.finrank_range_of_inj hinj
    have hran : LinearMap.range ι = LinearMap.ker f := by
      ext y
      constructor
      · rintro ⟨x, rfl⟩
        have hx : φ x.1 = 0 := x.2
        rw [hφapply] at hx
        exact hx
      · intro hy
        have hfy : f y = 0 := hy
        have hymem : y ∈ W.comap f := by
          show f y ∈ W
          rw [hfy]
          exact W.zero_mem
        refine ⟨⟨⟨y, hymem⟩, ?_⟩, rfl⟩
        rw [LinearMap.mem_ker]
        simpa [hφapply] using hfy
    rw [hran] at hfin
    exact hfin.symm
  omega

/-! ### 2. lift 的矩阵恒等式 -/

variable {n d q : Type*} [Fintype n] [Fintype d]

/-- **矩阵恒等式**：$A N=N A'+R_0\Rightarrow (LA)N=(LN)A'+L R_0$。 -/
public theorem mul_assoc_lift (L : Matrix q n K) (A : Matrix n n K) (N : Matrix n d K)
    (A' : Matrix d d K) (R0 : Matrix n d K) (h : A * N = N * A' + R0) :
    (L * A) * N = (L * N) * A' + L * R0 := by
  rw [Matrix.mul_assoc, h, Matrix.mul_add, ← Matrix.mul_assoc]

end QProof
