import io
p = r'C:\Temp\B37Domain.lean'
s = io.open(p, encoding='utf-8').read()
s = s.replace(r'''theorem l2_factor (L T : E →ₗ[K] F) (Ksub : Submodule K E)
    (h : Submodule.comap Ksub.subtype (LinearMap.ker L) ≤
         Submodule.comap Ksub.subtype (LinearMap.ker T)) :
    ∃ Φ : (Ksub ⧸ Submodule.comap Ksub.subtype (LinearMap.ker L)) →ₗ[K] F,
      ∀ v : Ksub, Φ (Submodule.Quotient.mk v) = T (v : E) :=
  ⟨Submodule.liftQ _ (T.domRestrict Ksub) h, fun v => by simp⟩''',
r'''theorem l2_factor (L T : E →ₗ[K] F) (Ksub : Submodule K E)
    (h : LinearMap.ker (L.domRestrict Ksub) ≤ LinearMap.ker (T.domRestrict Ksub)) :
    ∃ Φ : (Ksub ⧸ LinearMap.ker (L.domRestrict Ksub)) →ₗ[K] F,
      ∀ v : Ksub, Φ (Submodule.Quotient.mk v) = T (v : E) :=
  ⟨Submodule.liftQ _ (T.domRestrict Ksub) h, fun v => by simp⟩''')
s = s.replace(r'''    (Φ Ψ : (Ksub ⧸ Submodule.comap Ksub.subtype (LinearMap.ker L)) →ₗ[K] F)
    (hΦ : ∀ v : Ksub, Φ (Submodule.Quotient.mk v) = T (v : E))
    (hΨ : ∀ v : Ksub, Ψ (Submodule.Quotient.mk v) = T (v : E)) : Φ = Ψ := by
  refine LinearMap.ext fun u => ?_
  obtain ⟨v, rfl⟩ := Quotient.exists_rep u
  exact (hΦ v).trans (hΨ v).symm''',
r'''    (Φ Ψ : (Ksub ⧸ LinearMap.ker (L.domRestrict Ksub)) →ₗ[K] F)
    (hΦ : ∀ v : Ksub, Φ (Submodule.Quotient.mk v) = T (v : E))
    (hΨ : ∀ v : Ksub, Ψ (Submodule.Quotient.mk v) = T (v : E)) : Φ = Ψ := by
  refine LinearMap.ext fun u => ?_
  obtain ⟨v, rfl⟩ := Quotient.exists_rep u
  exact (hΦ v).trans (hΨ v).symm''')
s = s.replace(r'''  have hrn := LinearMap.finrank_range_add_finrank_ker (L.domRestrict Ksub)
  have hrange : LinearMap.range (L.domRestrict Ksub) = Submodule.map L Ksub :=
    Submodule.range_domRestrict L Ksub
  rw [hrange] at hrn
  omega''',
r'''  have hrn := LinearMap.finrank_range_add_finrank_ker (L.domRestrict Ksub)
  have hrange : LinearMap.range (L.domRestrict Ksub) = Submodule.map L Ksub := by
    refine SetLike.ext fun y => ?_
    constructor
    · rintro ⟨x, hx⟩
      exact ⟨x, x.2, hx⟩
    · rintro ⟨x, hx, hxy⟩
      exact ⟨⟨x, hx⟩, hxy⟩
  rw [hrange] at hrn
  omega''')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
