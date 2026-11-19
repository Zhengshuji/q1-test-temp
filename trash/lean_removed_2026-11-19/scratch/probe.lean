import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

variable {K V W : Type*} [Field K] [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W]
variable [FiniteDimensional K V]

#check @Module.finrank
#check @LinearMap.finrank_range_add_finrank_ker

example (f : V →ₗ[K] W) : Module.finrank K (LinearMap.range f) = Module.finrank K (LinearMap.range f) := rfl

example (f : V →ₗ[K] W) (g : V →ₗ[K] W) :
    Module.finrank K (LinearMap.range f ⊓ LinearMap.ker g) = 0 := by sorry
