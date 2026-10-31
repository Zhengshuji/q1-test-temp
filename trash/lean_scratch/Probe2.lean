import Mathlib

open Submodule

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

example (P Q : Submodule K W) :
    Module.finrank K (↥(P ⊔ Q) ⧸ (Q.comap (P ⊔ Q).subtype)) + Module.finrank K ↥(P ⊓ Q)
      = Module.finrank K ↥P := by
  have h1 : Module.finrank K (↥(P ⊔ Q) ⧸ (Q.comap (P ⊔ Q).subtype))
      + Module.finrank K ↥(Q.comap (P ⊔ Q).subtype) = Module.finrank K ↥(P ⊔ Q) :=
    Submodule.finrank_quotient_add_finrank _
  have hQ : Module.finrank K ↥(Q.comap (P ⊔ Q).subtype) = Module.finrank K ↥Q := by
    rw [Submodule.comap_subtype_eq_top]  -- 试试
  sorry
