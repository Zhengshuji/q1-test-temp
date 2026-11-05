import Mathlib
import MyProof.PsiImage
import MyProof.Criterion
import MyProof.Dims
import MyProof.Logic

-- 公理审计：中心声明只应依赖 Lean/Mathlib 的标准公理
#print axioms PsiImage.recX_natDegree_and_ne
#print axioms PsiImage.natDegree_X_mul_add_of_lt
#print axioms PsiImage.exists_root_of_natDegree_eq_two
#print axioms Criterion.b16b_mapsTo
#print axioms Criterion.permanent_kernel
#print axioms Criterion.ker_eq_iff
#print axioms Criterion.b13c_factor
#print axioms Dims.b11c_modular
#print axioms Dims.b11c_add
#print axioms Dims.b18c_annihilate
#print axioms Logic.typeI_kills
#print axioms Logic.b11d_css
#print axioms Logic.b18e_family
