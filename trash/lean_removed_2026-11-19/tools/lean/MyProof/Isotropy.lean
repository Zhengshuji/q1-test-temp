import Mathlib

/-!
# K.2：代数闭域上的二次型必有非零零点（各向同性）

纸面（`proof/bivector_r2/README.md` §3）：$m=4$ 时 $\mathrm{Gr}(2,4)$ 是 Klein 二次超曲面 $q$；
若 $\dim K\ge2$，则 $q|_K$ 是 $\ge2$ 元二次型，**代数闭域上必有非零零点**，故 $K$ 含可分解元。

本文件机器化：

1. `exists_root_quadratic`：$a\ne0$ 时 $a t^2+bt+c=0$ 在代数闭域上有解（平方根 + 二次公式）；
2. `exists_ne_zero_quadraticMap_eq_zero`：$\dim V\ge2$ 的二次型必有非零零点；
3. `K2_isotropic`：它的**子空间版本**（这就是 K.2）。

**假设 $2\ne0$**：只为二次公式；$\mathbb C$ 满足。
-/

variable {K V : Type*} [Field K] [IsAlgClosed K] [NeZero (2 : K)]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- **一元二次式必有根**（代数闭域、首项系数非零）：$4a\cdot(at^2+bt+c)=(2at+b)^2-s^2$，取 $s^2=b^2-4ac$。 -/
lemma exists_root_quadratic (a b c : K) (ha : a ≠ 0) :
    ∃ t : K, a * t ^ 2 + b * t + c = 0 := by
  have h2 : (2 : K) ≠ 0 := NeZero.ne 2
  have h4 : (4 : K) ≠ 0 := by
    have h22 : (4 : K) = 2 * 2 := by norm_num
    rw [h22]
    exact mul_ne_zero h2 h2
  obtain ⟨s, hs⟩ := IsAlgClosed.exists_pow_nat_eq (b ^ 2 - 4 * a * c) (by norm_num : 0 < 2)
  refine ⟨(s - b) / (2 * a), ?_⟩
  have h2a : (2 : K) * a ≠ 0 := mul_ne_zero h2 ha
  have h4a : (4 : K) * a ≠ 0 := mul_ne_zero h4 ha
  have h2at : 2 * a * ((s - b) / (2 * a)) = s - b := by
    field_simp
  have hexp : (4 : K) * a * (a * ((s - b) / (2 * a)) ^ 2 + b * ((s - b) / (2 * a)) + c)
      = (2 * a * ((s - b) / (2 * a)) + b) ^ 2 - s ^ 2 := by
    rw [hs]
    ring
  have hzero : (4 : K) * a * (a * ((s - b) / (2 * a)) ^ 2 + b * ((s - b) / (2 * a)) + c) = 0 := by
    rw [hexp, h2at]
    ring
  exact (mul_eq_zero.mp hzero).resolve_left h4a

/-- **各向同性**：$\dim V\ge2$ 时，代数闭域上的二次型有非零零点。 -/
theorem exists_ne_zero_quadraticMap_eq_zero (Q : QuadraticMap K V K)
    (hV : 2 ≤ Module.finrank K V) :
    ∃ v : V, v ≠ 0 ∧ Q v = 0 := by
  by_cases h : ∃ v : V, Q v ≠ 0
  · obtain ⟨v, hv⟩ := h
    have hv0 : v ≠ 0 := by
      rintro rfl
      exact hv (QuadraticMap.map_zero Q)
    have hspan1 : Module.finrank K ↥(Submodule.span K ({v} : Set V)) = 1 :=
      finrank_span_singleton hv0
    have hproper : Submodule.span K ({v} : Set V) ≠ ⊤ := by
      intro htop
      have h1 : Module.finrank K V = 1 := by
        have htop' : Module.finrank K ↥(⊤ : Submodule K V) = 1 := by
          rw [← htop]
          exact hspan1
        simpa using htop'
      omega
    obtain ⟨u, hu⟩ : ∃ u : V, u ∉ Submodule.span K ({v} : Set V) := by
      by_contra hcon
      push_neg at hcon
      exact hproper (Submodule.eq_top_iff'.mpr hcon)
    obtain ⟨t, ht⟩ := exists_root_quadratic (Q v) (QuadraticMap.polar Q u v) (Q u) hv
    refine ⟨u + t • v, ?_, ?_⟩
    · intro hzero
      apply hu
      have hneg : u = -(t • v) := (eq_neg_iff_add_eq_zero).mpr hzero
      rw [hneg]
      exact Submodule.neg_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
    · have hval : Q (u + t • v) = Q u + t * (t * Q v) + t * QuadraticMap.polar Q u v := by
        rw [QuadraticMap.map_add Q u (t • v), QuadraticMap.map_smul (Q := Q) t v,
          QuadraticMap.polar_smul_right (Q := Q) t u v]
        simp only [smul_eq_mul]
        ring
      rw [hval]
      linear_combination ht
  · push_neg at h
    have hpos : 0 < Module.finrank K V := by omega
    haveI : Nontrivial V := Module.nontrivial_of_finrank_pos hpos
    obtain ⟨v, hv⟩ := exists_ne (0 : V)
    exact ⟨v, hv, h v⟩

/-- **K.2（子空间形式）**：二次型限制到 $\ge2$ 维子空间上仍有非零零点。
（$m=4$ 时取 $Q=$ Klein 二次型、$W=K\subseteq\Lambda^2\mathbb C^4$ 即得"$K$ 含可分解元"。） -/
theorem K2_isotropic (Q : QuadraticMap K V K) (W : Submodule K V)
    (hW : 2 ≤ Module.finrank K ↥W) :
    ∃ w : W, w ≠ 0 ∧ Q (w : V) = 0 := by
  obtain ⟨w, hw, h0⟩ := exists_ne_zero_quadraticMap_eq_zero (Q.comp W.subtype) hW
  exact ⟨w, hw, h0⟩
