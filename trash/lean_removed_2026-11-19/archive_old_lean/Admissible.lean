module

public import Mathlib
public import MyProof.Closure

/-!
# admissibility 的推论链（命题 B 的踏脚石）

设 $f=A'$、$S\subseteq V$、且 $\mathcal A$ 是 admissible 的：

$$\text{(adm)}\qquad \forall x\in\mathcal A,\quad f x\in\mathcal A+S .$$

本文件的结论：$\mathcal A+V$ 是 $f$-不变的
（因为 $V$ 是，而 $f(\mathcal A)\subseteq\mathcal A+S\subseteq\mathcal A+V$）。
-/

open Module

namespace QProof

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **admissibility 的单点形式**：$f$ 把 $\mathcal A$ 送进 $\mathcal A+S$。 -/
public def Admissible (f : V →ₗ[K] V) (A S : Submodule K V) : Prop :=
  ∀ x ∈ A, f x ∈ A ⊔ S

/-- **$\mathcal A+V$ 是 $f$-不变的**（只要 $S\le V$ 且 admissible）。 -/
public theorem map_sup_closure_le (f : V →ₗ[K] V) (A S : Submodule K V)
    (hadm : Admissible f A S) (hSV : S ≤ closure f S) :
    ∀ x ∈ A ⊔ closure f S, f x ∈ A ⊔ closure f S := by
  intro x hx
  obtain ⟨a, ha, v, hv, rfl⟩ := Submodule.mem_sup.mp hx
  have h1 : f a ∈ A ⊔ closure f S := sup_le_sup_left hSV A (hadm a ha)
  have h2 : f v ∈ A ⊔ closure f S := Submodule.mem_sup_right (closure_invariant f S v hv)
  have hsum : f a + f v ∈ A ⊔ closure f S := (A ⊔ closure f S).add_mem h1 h2
  simpa [map_add] using hsum

end QProof
