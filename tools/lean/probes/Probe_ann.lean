module

public import Mathlib

open LinearMap

variable {K V W : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W] [FiniteDimensional K W]

#check @LinearMap.range_dualMap
#check @LinearMap.ker_dualMap
#check @Submodule.dualAnnihilator
#check @Submodule.dualCoannihilator
#check @Submodule.dualAnnihilator_dualCoannihilator
#check @Submodule.dualCoannihilator_dualAnnihilator
#check @Submodule.mem_dualAnnihilator
#check @Submodule.dualAnnihilator_le_dualAnnihilator
#check @Submodule.dualAnnihilator_inf
#check @Submodule.dualAnnihilator_dualAnnihilator
#check @LinearMap.mem_ker
#check @LinearMap.range_dualMap_eq_dualAnnihilator_ker
#check @Submodule.eq_bot_iff
#check @Submodule.dualAnnihilator_eq_bot_iff
