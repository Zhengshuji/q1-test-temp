import Mathlib

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

/-- 第三同构定理的维数形式. -/
theorem finrank_quotient_sup_add (P Q : Submodule K W) :
    Module.finrank K (↥(P ⊔ Q) ⧸ (Q.comap (P ⊔ Q).subtype))
      + Module.finrank K ↥(P ⊓ Q) = Module.finrank K ↥P := by
  have hQc : Q.comap (P ⊔ Q).subtype = Q := by
    ext x
    simp [Submodule.mem_comap]
  have h1 : Module.finrank K (↥(P ⊔ Q) ⧸ (Q.comap (P ⊔ Q).subtype))
      + Module.finrank K ↥(Q.comap (P ⊔ Q).subtype) = Module.finrank K ↥(P ⊔ Q) :=
    Submodule.finrank_quotient_add_finrank _
  rw [hQc] at h1 ⊢
  have h2 := Submodule.finrank_sup_add_finrank_inf_eq P Q
  omega
