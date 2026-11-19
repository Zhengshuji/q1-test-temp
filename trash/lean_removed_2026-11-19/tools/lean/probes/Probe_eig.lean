module

public import Mathlib

open LinearMap

variable {K V W : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W]

#check @Module.End.exists_eigenvalue
#check @LinearMap.exists_eigenvalue
#check @Module.End.HasEigenvalue
#check @Module.End.eigenspace
#check @Module.End.hasEigenvalue_iff
#check @Module.End.mem_eigenspace_iff
#check @IsAlgClosed.exists_root
#check @LinearMap.charpoly
#check @Module.End.exists_eigenvector
#check @Submodule.exists_le_of_finrank_pos
#check @LinearMap.exists_eigenvalue_of_isAlgClosed
