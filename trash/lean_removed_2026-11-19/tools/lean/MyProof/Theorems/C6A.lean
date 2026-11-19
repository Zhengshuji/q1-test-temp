module

public import Mathlib
public import MyProof.Theorems.C6
public import MyProof.Theorems.ABridge

/-!
# c6′：以 **(A)** 为唯一结构假设 + 秩亏机制

## 背景

- `Theorems/C6.lean` 的 `c6'_conditional`：假设 (A) 的**分解**（需显式构造 $\Lambda,G_0,G_1$）
- `Theorems/ABridge.lean`：**(A) 的秩形式 $\iff$ 分解**（秩-零化度，无对偶理论）
- 本文：把 c6′ 的**结构假设降到 (A)**，并给出**秩亏**版本的机制

## 秩亏机制

$$(\text{A})\ \Longrightarrow\ F=\Lambda\circ H\qquad(F=\mathcal LA N,\ H=\mathcal L N)$$

若 $\operatorname{rank}F<\operatorname{rank}H$，则 $\Lambda$ 在 $\operatorname{im}H$ 上降秩
⟹ $\operatorname{im}H\cap\ker\Lambda\ne0$ ⟹ **(S) 失败** ✓

（这比 $F=0$ 弱：$F=0$ 只是 $\operatorname{rank}F=0$ 的特例）
-/

namespace QProof

open Matrix LinearMap

/-- **秩亏 ⟹ (S) 失败**：若 $\operatorname{rank}(\Lambda\circ H)<\operatorname{rank}H$，
    则条件 (S) 失败（在 $\lambda=0$ 处）。 -/
public theorem S_fails_of_rank_lt
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W)
    (h : Module.finrank K ↥(Lam.comp H).range < Module.finrank K ↥H.range) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp H).range
          = Module.finrank K ↥H.range) := by
  intro hS
  have h0 := hS 0
  have hsub : ((0 : K) • (1 : W →ₗ[K] W) - Lam) = -Lam := by simp
  rw [hsub] at h0
  have hrange : ((-Lam).comp H).range = (Lam.comp H).range := by
    apply le_antisymm
    · rintro _ ⟨x, rfl⟩
      exact ⟨-x, by simp⟩
    · rintro _ ⟨x, rfl⟩
      exact ⟨-x, by simp⟩
  rw [hrange] at h0
  omega

/-- **c6′（以 (A) 的秩形式为唯一结构假设）**。 -/
public theorem c6'_of_A
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (hA : Module.finrank K ↥(QProofFactor.big L C A).range
        = Module.finrank K ↥(QProofFactor.tuple L C A).range)
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hpi : L.comp (A.comp Nmap) = 0) (hne : (L.comp Nmap).range ≠ ⊥) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  obtain ⟨Lam, G0, G1, hdecomp⟩ := (QProofFactor.decomp_iff_rank L C A).mp hA
  have hFH := F_eq_Lam_comp_H (K := K) L A C Nmap Lam G0 G1 hdecomp hN hN2
  have hzero : Lam.comp (L.comp Nmap) = 0 := hFH ▸ hpi
  exact ⟨Lam, hFH, S_fails_of_comp_eq_zero (K := K) (L.comp Nmap) Lam hzero hne⟩

/-- **c6′ 的秩亏版本**：把 `F = 0` 换成弱得多的 `rank F < rank H`。 -/
public theorem c6'_of_A_rank_lt
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (hA : Module.finrank K ↥(QProofFactor.big L C A).range
        = Module.finrank K ↥(QProofFactor.tuple L C A).range)
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hrk : Module.finrank K ↥((L.comp (A.comp Nmap)).range)
        < Module.finrank K ↥((L.comp Nmap).range)) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  obtain ⟨Lam, G0, G1, hdecomp⟩ := (QProofFactor.decomp_iff_rank L C A).mp hA
  have hFH := F_eq_Lam_comp_H (K := K) L A C Nmap Lam G0 G1 hdecomp hN hN2
  rw [hFH] at hrk
  exact ⟨Lam, hFH, S_fails_of_rank_lt (L.comp Nmap) Lam hrk⟩

/-- **c6′ 的核条件版本**：把 `hA` 换成核条件（与 (A) 等价）。 -/
public theorem c6'_of_ker
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (hker : (QProofFactor.tuple L C A).ker ≤ (L.comp A).ker)
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hpi : L.comp (A.comp Nmap) = 0) (hne : (L.comp Nmap).range ≠ ⊥) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  obtain ⟨Lam, G0, G1, hdecomp⟩ := QProofFactor.decomp_of_ker_tuple_le L C A hker
  have hFH := F_eq_Lam_comp_H (K := K) L A C Nmap Lam G0 G1 hdecomp hN hN2
  have hzero : Lam.comp (L.comp Nmap) = 0 := hFH ▸ hpi
  exact ⟨Lam, hFH, S_fails_of_comp_eq_zero (K := K) (L.comp Nmap) Lam hzero hne⟩

end QProof
