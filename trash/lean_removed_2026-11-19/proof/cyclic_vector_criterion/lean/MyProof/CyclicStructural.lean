import Mathlib
import MyProof.Prelude
import MyProof.ProjW
import MyProof.CyclicVector

/-!
# B.5 的结构步骤：$(5b)$ 失败 $\Rightarrow$ $v_W$ 不循环

纸面（`docs/02` B.5）：设 $E=W\oplus J$、$j_0\in J$、$W\le V$、$j_0\in V$，
且 $(5b)$ 在 $\lambda$ 处失败，即存在 $0\ne\psi\in J^{\perp}$ 使

$$\psi(\lambda\ell-\ell A)=0\qquad\forall\ell\in V .$$

则 $v_W:=\pi_W(j_0A)$ 不是 $T_W=\pi_W\circ A|_W$ 的循环向量。

证明（用 `ProjW` 的桥梁与 `CyclicVector` 的判据）：

1. $\psi|_W\ne0$（否则 $\psi$ 在 $W$ 与 $J$ 上都为零，从而 $\psi=0$）；
2. $\psi(v_W)=\psi(j_0A)=\lambda\psi(j_0)=0$（桥梁 1 + $j_0\in J=\ker\psi$）；
3. $\psi|_W\circ T_W=\lambda\,\psi|_W$（桥梁 2 + $(5b)$ 失败）；
4. 由 `not_cyclic_of_left_eigen` 得结论。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **B.5 的结构步骤**：$(5b)$ 在 $\lambda$ 处失败 $\Rightarrow$ $\pi_W(j_0A)$ 不循环。 -/
theorem b5_structural (A : E →ₗ[K] E) (W J V : Submodule K E) (h : IsCompl W J)
    (j0 : E) (hj0J : j0 ∈ J) (hWV : W ≤ V) (hj0V : j0 ∈ V)
    (ψ : Module.Dual K E) (hψJ : ψ ∈ Submodule.dualAnnihilator J) (hψ0 : ψ ≠ 0)
    (lam : K) (hV : ∀ ℓ ∈ V, ψ (lam • ℓ - A ℓ) = 0) :
    cyclicSpan (compression A W J h) (projW W J h (A j0)) ≠ ⊤ := by
  let ψ' : Module.Dual K W := ψ.comp W.subtype
  have hψ'0 : ψ' ≠ 0 := by
    intro hzero
    apply hψ0
    ext x
    have hW0 : ψ (projW W J h x : E) = 0 := by
      have h1 : ψ' (projW W J h x) = 0 := by rw [hzero]; simp
      simpa [ψ'] using h1
    have hJ0 : ψ (projJ W J h x : E) = 0 :=
      (Submodule.mem_dualAnnihilator ψ).mp hψJ _ (projJ W J h x).2
    calc ψ x = ψ ((projW W J h x : E) + (projJ W J h x : E)) := by rw [projW_add_projJ W J h x]
      _ = ψ (projW W J h x : E) + ψ (projJ W J h x : E) := by rw [map_add]
      _ = 0 := by simp [hW0, hJ0]
  have hvW0 : ψ' (projW W J h (A j0)) = 0 := by
    have h1 : ψ (A j0) = ψ (projW W J h (A j0) : E) :=
      dualAnnihilator_apply_eq_projW W J h ψ hψJ (A j0)
    have h2 : ψ (A j0) = lam • ψ j0 := by
      have h3 := hV j0 hj0V
      rw [map_sub, map_smul] at h3
      exact (sub_eq_zero.mp h3).symm
    have h4 : ψ j0 = 0 := (Submodule.mem_dualAnnihilator ψ).mp hψJ j0 hj0J
    have h5 : ψ' (projW W J h (A j0)) = ψ (projW W J h (A j0) : E) := rfl
    rw [h5, ← h1, h2, h4, smul_zero]
  have heig : ψ'.comp (compression A W J h) = lam • ψ' := by
    ext w
    have h1 : ψ (A (w : E)) = ψ (compression A W J h w : E) :=
      dualAnnihilator_compression A W J h ψ hψJ w
    have h2 := hV (w : E) (hWV w.2)
    rw [map_sub, map_smul] at h2
    have h3 : ψ (A (w : E)) = lam • ψ (w : E) := (sub_eq_zero.mp h2).symm
    have h5 : ψ' (compression A W J h w) = ψ (compression A W J h w : E) := rfl
    have h6 : (lam • ψ') w = lam • ψ (w : E) := rfl
    rw [LinearMap.comp_apply, h5, h6, ← h1, h3]
  exact not_cyclic_of_left_eigen (compression A W J h) (projW W J h (A j0)) lam ψ' hψ'0 hvW0 heig

/-- **秩降 ⟹ 存在见证泛函**：$\dim(M_\lambda V+J)<\dim(V+J)$ 时，存在 $0
e\psi\in J^{\perp}$
使 $\psi(\lambda\ell-\ell A)=0$ 对一切 $\ell\in V$ 成立。 -/
theorem exists_functional_of_rank_drop (A : E →ₗ[K] E) (V J : Submodule K E) (lam : K)
    (h : Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J)
        < Module.finrank K ↥(V ⊔ J)) :
    ∃ ψ : Module.Dual K E, ψ ≠ 0 ∧ ψ ∈ Submodule.dualAnnihilator J ∧
      ∀ ℓ ∈ V, ψ (lam • ℓ - A ℓ) = 0 := by
  set U : Submodule K E := Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J with hU
  have hle : Module.finrank K ↥U ≤ Module.finrank K E := Submodule.finrank_le _
  have hlt : Module.finrank K ↥U < Module.finrank K E := lt_of_lt_of_le h (Submodule.finrank_le _)
  have hdim := Subspace.finrank_add_finrank_dualAnnihilator_eq U
  have hpos : 0 < Module.finrank K ↥U.dualAnnihilator := by omega
  haveI : Nontrivial ↥U.dualAnnihilator := Module.nontrivial_of_finrank_pos hpos
  obtain ⟨φ, hφ0⟩ := exists_ne (0 : ↥U.dualAnnihilator)
  refine ⟨φ.1, ?_, ?_, ?_⟩
  · intro hzero
    exact hφ0 (Subtype.ext hzero)
  · -- ψ ∈ J^⊥：J ≤ U
    refine (Submodule.mem_dualAnnihilator φ.1).mpr ?_
    intro j hj
    exact (Submodule.mem_dualAnnihilator φ.1).mp φ.2 j (hU ▸ Submodule.mem_sup_right hj)
  · -- ∀ ℓ ∈ V：ψ((λI−A)ℓ) = 0
    intro ℓ hℓ
    have hmem : (lam • (1 : E →ₗ[K] E) - A) ℓ ∈ U := by
      rw [hU]
      exact Submodule.mem_sup_left ⟨ℓ, hℓ, rfl⟩
    have h0 := (Submodule.mem_dualAnnihilator φ.1).mp φ.2 _ hmem
    have hval : (lam • (1 : E →ₗ[K] E) - A) ℓ = lam • ℓ - A ℓ := by simp
    rwa [hval] at h0

/-- **B.5（"$\Longleftarrow$" 的完整形式）**：若 $(5b)$ 在 $\lambda$ 处失败（秩降），
则 $v_W=\pi_W(j_0A)$ **不循环**。 -/
theorem b5_five_b_fails_imp_not_cyclic (A : E →ₗ[K] E) (W J V : Submodule K E)
    (h : IsCompl W J) (j0 : E) (hj0J : j0 ∈ J) (hWV : W ≤ V) (hj0V : j0 ∈ V) (lam : K)
    (hlt : Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J)
        < Module.finrank K ↥(V ⊔ J)) :
    cyclicSpan (compression A W J h) (projW W J h (A j0)) ≠ ⊤ := by
  obtain ⟨ψ, hψ0, hψJ, hV⟩ := exists_functional_of_rank_drop A V J lam hlt
  exact b5_structural A W J V h j0 hj0J hWV hj0V ψ hψJ hψ0 lam hV
/-- **B.5 的反向**：$v_W$ 不循环 $\Rightarrow$ $(5b)$ 在某 $\lambda$ 处失败（秩降）。 -/
theorem b5_converse (A : E →ₗ[K] E) (W J V : Submodule K E) (h : IsCompl W J)
    (j0 : E) (hj0J : j0 ∈ J) (hVeq : V = W ⊔ Submodule.span K {j0})
    (h5a : Submodule.map A V ≤ V ⊔ J) [IsAlgClosed K]
    (hnot : cyclicSpan (compression A W J h) (projW W J h (A j0)) ≠ ⊤) :
    ∃ lam : K, Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J)
      < Module.finrank K ↥(V ⊔ J) := by
  obtain ⟨lam, ψ, hψ0, hvW, heig⟩ :=
    exists_left_eigen_of_not_cyclic (compression A W J h) (projW W J h (A j0)) hnot
  let ψt : Module.Dual K E := ψ.comp (projW W J h)
  have hcoe : ∀ x : W, ψt (x : E) = ψ x := by
    intro x
    have hsub : (projW W J h) (x : E) = x := Subtype.ext (projW_of_mem_W W J h x.2)
    simp [ψt, hsub]
  have hW : ∀ w : W, ψt (lam • (w : E) - A (w : E)) = 0 := by
    intro w
    have h2 : ψt (A (w : E)) = lam • ψ w := by
      have he := congrArg (fun f : Module.Dual K W => f w) heig
      simp only [LinearMap.comp_apply, LinearMap.smul_apply] at he
      calc ψt (A (w : E)) = ψ (compression A W J h w) := rfl
        _ = lam • ψ w := he
    rw [map_sub, map_smul, hcoe w, h2, sub_self]
  have hj0 : ψt (lam • j0 - A j0) = 0 := by
    have h1 : ψt j0 = 0 := by
      have hsub : (projW W J h) j0 = 0 := by
        have := projW_of_mem_J W J h hj0J
        exact Subtype.ext this
      simp [ψt, hsub]
    have h2 : ψt (A j0) = 0 := by
      simp [ψt, hvW]
    rw [map_sub, map_smul, h1, h2, smul_zero, sub_zero]
  have hvan : ∀ ℓ ∈ V, ψt (lam • ℓ - A ℓ) = 0 := by
    intro ℓ hℓ
    have hℓ' : ℓ ∈ W ⊔ Submodule.span K {j0} := by rw [← hVeq]; exact hℓ
    obtain ⟨w, hw, y, hy, rfl⟩ := Submodule.mem_sup.mp hℓ'
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hy
    have hsplit : ψt (lam • ((w : E) + c • j0) - A ((w : E) + c • j0))
        = ψt (lam • (w : E) - A (w : E)) + c • ψt (lam • j0 - A j0) := by
      simp only [map_sub, map_add, map_smul, smul_add]
      module
    rw [hsplit, hW ⟨w, hw⟩, hj0, smul_zero, add_zero]
  have hψt0 : ψt ≠ 0 := by
    intro hzero
    apply hψ0
    ext x
    have : ψt (x : E) = 0 := by rw [hzero]; simp
    rwa [hcoe x] at this
  set U : Submodule K E := Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J with hU
  have hUV : U ≤ V ⊔ J := by
    intro x hx
    obtain ⟨u, hu, j, hj, rfl⟩ := Submodule.mem_sup.mp hx
    have hu' : u ∈ V ⊔ J := by
      obtain ⟨ℓ, hℓ, rfl⟩ := Submodule.mem_map.mp hu
      have h1 : (lam • (1 : E →ₗ[K] E) - A) ℓ = lam • ℓ - A ℓ := by simp
      rw [h1]
      exact (V ⊔ J).sub_mem ((V ⊔ J).smul_mem lam (Submodule.mem_sup_left hℓ))
        (h5a (Submodule.mem_map.mpr ⟨ℓ, hℓ, rfl⟩))
    exact (V ⊔ J).add_mem hu' (Submodule.mem_sup_right hj)
  have hker : U ≤ LinearMap.ker ψt := by
    intro x hx
    obtain ⟨u, hu, j, hj, rfl⟩ := Submodule.mem_sup.mp hx
    refine LinearMap.mem_ker.mpr ?_
    rw [map_add]
    have hu0 : ψt u = 0 := by
      obtain ⟨ℓ, hℓ, rfl⟩ := Submodule.mem_map.mp hu
      exact hvan ℓ hℓ
    have hj' : ψt j = 0 := by
      have hsub : (projW W J h) j = 0 := Subtype.ext (projW_of_mem_J W J h hj)
      simp [ψt, hsub]
    rw [hu0, hj', add_zero]
  have hne : U ≠ V ⊔ J := by
    intro heq
    have hwV : ∃ w : W, ψ w ≠ 0 := by
      by_contra hcon
      push_neg at hcon
      exact hψ0 (by ext x; exact hcon x)
    obtain ⟨w, hw⟩ := hwV
    have hwmem : (w : E) ∈ V ⊔ J := by
      rw [hVeq]
      exact Submodule.mem_sup_left (Submodule.mem_sup_left w.2)
    rw [heq] at hker
    have h0 : ψt (w : E) = 0 := LinearMap.mem_ker.mp (hker hwmem)
    rw [hcoe w] at h0
    exact hw h0
  exact ⟨lam, Submodule.finrank_lt_finrank_of_lt (lt_of_le_of_ne hUV hne)⟩
