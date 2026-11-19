/-- Degree-bounded Bezout: the multipliers can be chosen with `natDegree` below any
`ω ≥ 1` that dominates both degrees. -/
theorem exists_bezout_deg_lt {F G : K[X]} {ω : ℕ}
    (hF : F ≠ 0) (hG : G ≠ 0) (hω : 1 ≤ ω)
    (hFd : F.natDegree ≤ ω) (hGd : G.natDegree ≤ ω)
    (h : IsCoprime F G) :
    ∃ u v : K[X], u * F + v * G = 1 ∧ u.natDegree < ω ∧ v.natDegree < ω := by
  classical
  by_cases hF0 : F.natDegree = 0
  · -- `F` is a nonzero constant
    obtain ⟨c, hc⟩ := Polynomial.natDegree_eq_zero.mp hF0
    have hc0 : c ≠ 0 := by
      intro h0
      rw [h0] at hc
      exact hF (by rw [hc]; simp)
    refine ⟨C c⁻¹, 0, ?_, ?_, ?_⟩
    · rw [← hc, ← C_mul, inv_mul_cancel₀ hc0, C_1]
      simp
    · rw [Polynomial.natDegree_C]
      exact hω
    · rw [Polynomial.natDegree_zero]
      exact hω
  · by_cases hG0 : G.natDegree = 0
    · -- `G` is a nonzero constant
      obtain ⟨c, hc⟩ := Polynomial.natDegree_eq_zero.mp hG0
      have hc0 : c ≠ 0 := by
        intro h0
        rw [h0] at hc
        exact hG (by rw [hc]; simp)
      refine ⟨0, C c⁻¹, ?_, ?_, ?_⟩
      · rw [← hc, ← C_mul, inv_mul_cancel₀ hc0, C_1]
        simp
      · rw [Polynomial.natDegree_zero]
        exact hω
      · rw [Polynomial.natDegree_C]
        exact hω
    · -- both are nonconstant
      obtain ⟨u₀, v₀, hbez⟩ := h
      set q : K[X] := u₀ / G with hq
      set r : K[X] := u₀ % G with hr
      have hdiv : r + q * G = u₀ := by
        have h1 := EuclideanDomain.mod_add_div u₀ G
        rw [← hr, ← hq, mul_comm] at h1
        exact h1
      have hrdeg : r.natDegree < G.natDegree := Polynomial.natDegree_mod_lt u₀ hG0
      have hrd : r.natDegree < ω := lt_of_lt_of_le hrdeg hGd
      have hkey : r * F + (v₀ + q * F) * G = 1 := by
        have hu : u₀ * F = r * F + q * G * F := by rw [← hdiv]; ring
        calc r * F + (v₀ + q * F) * G = (r * F + q * G * F) + v₀ * G := by ring
          _ = u₀ * F + v₀ * G := by rw [hu]
          _ = 1 := hbez
      refine ⟨r, v₀ + q * F, hkey, hrd, ?_⟩
      set v : K[X] := v₀ + q * F with hvdef
      by_cases hv : v = 0
      · rw [hv]
        exact hω
      · have hvG : v * G = 1 - r * F := by
          have h1 := hkey
          rw [hvdef] at h1
          rw [← h1]
          ring
        have hmul : (v * G).natDegree = v.natDegree + G.natDegree :=
          Polynomial.natDegree_mul hv hG
        have hupper : (1 - r * F).natDegree ≤ max 0 (r * F).natDegree := by
          have h1 : (1 - r * F) = (1 : K[X]) + (-(r * F)) := by ring
          rw [h1]
          calc ((1 : K[X]) + (-(r * F))).natDegree
              ≤ max (1 : K[X]).natDegree (-(r * F)).natDegree :=
                Polynomial.natDegree_add_le _ _
            _ ≤ max 0 (r * F).natDegree := by
                rw [Polynomial.natDegree_neg, Polynomial.natDegree_one]
        rw [← hvG, hmul] at hupper
        by_cases hr0 : r = 0
        · rw [hr0] at hupper
          simp only [zero_mul, Polynomial.natDegree_zero, max_eq_left (Nat.zero_le _)] at hupper
          omega
        · have hrF : (r * F).natDegree = r.natDegree + F.natDegree :=
            Polynomial.natDegree_mul hr0 hF
          rw [hrF] at hupper
          omega
