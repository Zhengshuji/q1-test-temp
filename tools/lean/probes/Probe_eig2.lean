module

public import Mathlib

open LinearMap

variable {K V W : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W]

-- 打印签名
#check @Module.End.exists_eigenvalue
#check @Module.End.HasEigenvalue
#check @Module.End.eigenspace
#check @Module.End.mem_eigenspace_iff
#check @Module.End.hasEigenvalue_iff
#check @LinearMap.codRestrict
#check @LinearMap.codRestrict_apply
#check @Submodule.nontrivial_iff_ne_bot
#check @Submodule.ne_bot_iff
#check @LinearMap.range_eq_bot
