module

public import Mathlib

open LinearMap

variable {K V X Y : Type*} [Field K]
  [AddCommGroup V] [Module K V]
  [AddCommGroup X] [Module K X]
  [AddCommGroup Y] [Module K Y]

#check @Submodule.liftQ
#check @Submodule.liftQ_mkQ
#check @Submodule.mkQ
#check @LinearMap.quotKerEquivRange
#check @LinearMap.quotKerEquivRange_apply_mk
#check @LinearEquiv.symm_apply_eq
#check @LinearEquiv.apply_symm_apply
#check @LinearMap.coprod
#check @LinearMap.coprod_apply
#check @Submodule.prodEquivOfIsCompl
#check @Submodule.prodEquivOfIsCompl_symm_apply_left
#check @Submodule.exists_isCompl
#check @Submodule.mem_inf
#check @LinearMap.mem_ker
#check @Submodule.mem_range_self
#check @LinearMap.mem_range_self
