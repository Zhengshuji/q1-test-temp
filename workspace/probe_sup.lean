import Mathlib

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

#check @Submodule.finrank_quotient_add_finrank
#check @Submodule.finrank_quotient_eq
#check @Submodule.finrank_sup_add_finrank_inf_eq
#check @Submodule.finrank_map_le
#check @Submodule.finrank_mono
#check @Submodule.finrank_comap_le
