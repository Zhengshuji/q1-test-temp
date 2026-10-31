import Mathlib

/-!
# 商之商：$(M/S)/(G/S)\cong M/G$（$S\le G$）

这是 A3 语义恒等式 $\dim(T_S\cap B_S)=k-\ell$ 的最后一块拼图：
把 $T_S$ 的"第二像" $(T_S+B_S)/B_S$ 与 $\phi(S)=(A(S)+G)/G$ 识别起来。
-/

variable {K M : Type*} [Field K] [AddCommGroup M] [Module K M]

/-- 商之商到商的自然映射。 -/
def quotQuotToQuot (S G : Submodule K M) (h : S ≤ G) :
    ((M ⧸ S) ⧸ Submodule.map (Submodule.mkQ S) G) →ₗ[K] (M ⧸ G) :=
  Submodule.liftQ (Submodule.map (Submodule.mkQ S) G)
    (Submodule.liftQ S (Submodule.mkQ G)
      (by
        intro x hx
        exact (Submodule.Quotient.mk_eq_zero G).mpr (h hx)))
    (by
      rintro x ⟨y, hy, rfl⟩
      show Submodule.liftQ S (Submodule.mkQ G) _ (Submodule.mkQ S y) = 0
      simp only [Submodule.liftQ_apply_mk]
      exact (Submodule.Quotient.mk_eq_zero G).mpr hy)
