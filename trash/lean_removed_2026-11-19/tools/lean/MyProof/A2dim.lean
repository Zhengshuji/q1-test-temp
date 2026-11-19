import Mathlib

open Submodule

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]


example (U I : Submodule K W) (h : Module.finrank K W < Module.finrank K ↥U + Module.finrank K ↥I) :
    U ⊓ I ≠ ⊥ := by
  intro hbot
  have h1 : Module.finrank K ↥(U ⊔ I) ≤ Module.finrank K W := by
    simpa using Submodule.finrank_mono (le_top : U ⊔ I ≤ ⊤)
  have h2 : Module.finrank K ↥(U ⊔ I) = Module.finrank K ↥U + Module.finrank K ↥I := by
    have := Submodule.finrank_sup_add_finrank_inf_eq U I
    rw [hbot] at this
    simpa using this
  omega
