import Mathlib

-- API 探测：哪些引理存在（不存在的会报 unknown identifier，其余照常打印）
#check @Submodule.finrank_sup_add_finrank_inf
#check @Submodule.finrank_sup_add_finrank_inf_eq
#check @Submodule.finrank_sup
#check @Submodule.finrank_add_finrank_inf
#check @Submodule.finrank_quotient_add_finrank
#check @LinearMap.finrank_range_add_finrank_ker
#check @LinearMap.domRestrict
#check @LinearMap.range_domRestrict
#check @LinearMap.ker_domRestrict
#check @Submodule.ker_mkQ
#check @Submodule.map_mkQ_eq_top
#check @Submodule.comap_mkQ_eq_top
#check @Submodule.mem_map
#check @Submodule.map_le_iff_le_comap
#check @Submodule.quotientEquivOfEq
#check @Submodule.finrank_map_le
#check @LinearMap.finrank_le_finrank_of_injective
#check @Submodule.finrank_mono
