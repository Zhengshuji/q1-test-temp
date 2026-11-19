import Mathlib

open Module LinearMap

set_option pp.fullNames false in
#print Submodule.mem_prod
#check @Submodule.finrank_prod
#check @Submodule.finrank_le_finrank_prod
#check @LinearMap.finrank_le_finrank_of_injective
#check @LinearEquiv.finrank_eq
set_option pp.fullNames false in
#print Submodule.prodEquiv
