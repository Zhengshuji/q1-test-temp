import Mathlib

/-!
# B.3：$\rho=0$ 层（Lean 化，2026-11-01）

纸面（`docs/02` B.3、`proof/rho0_layer/`）：

$$\rho=0\iff\mathcal V\subseteq\mathcal J;\qquad
\text{此时 }(5a)\iff S\subseteq\mathcal J\ \text{且}\ SA\subseteq\mathcal J,\qquad
\text{且 }(5b)\ \text{自动}.$$

子空间语言（$V=\operatorname{row}\mathcal L$、$J=\operatorname{row}[C;CA]$、$\rho=\dim\pi_J(V)$、$S=V\cap J$）：

1. `rho_zero_iff`：$\rho=0\iff\pi_J(V)=\bot\iff V\le J$；
2. `five_a_of_le`：若 $V\le J$，则 $(5a)$（$\dim(AV+V+J)=\dim(V+J)$）$\iff AV\le J$；
3. `five_b_auto`：若 $V\le J$ 且 $AV\le J$，则**每个** $\lambda$ 都有 $\dim((\lambda I-A)V+J)=\dim J$，
   即 $(5b)$ 自动（因为 $\lambda L-LA$ 的行全落在 $J$ 里）。

本文件自包含（逐文件编译、无 `.olean`）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **$\rho=0$ 的刻画**：商像为零 $\iff$ $V\le J$。 -/
theorem rho_zero_iff (V J : Submodule K E) :
    Submodule.map (Submodule.mkQ J) V = ⊥ ↔ V ≤ J := by
  constructor
  · intro h x hx
    have hx' : (Submodule.mkQ J) x ∈ Submodule.map (Submodule.mkQ J) V := ⟨x, hx, rfl⟩
    rw [h] at hx'
    have h0 : (Submodule.mkQ J) x = 0 := by simpa using hx'
    have hker : x ∈ LinearMap.ker (Submodule.mkQ J) := h0
    rwa [Submodule.ker_mkQ] at hker
  · intro h
    rw [eq_bot_iff]
    rintro y ⟨x, hx, rfl⟩
    have hxJ : x ∈ J := h hx
    have h0 : (Submodule.mkQ J) x = 0 := by
      have hker : x ∈ LinearMap.ker (Submodule.mkQ J) := by rwa [Submodule.ker_mkQ]
      exact hker
    rw [h0]
    exact Submodule.zero_mem _

/-- **$(5a)$ 在 $\rho=0$ 层**：若 $V\le J$，则 $(5a)\iff AV\le J$。
（纸面写作"$S\subseteq\mathcal J$ 且 $SA\subseteq\mathcal J$"；$V\le J$ 时 $S=V$，$S\subseteq J$ 自动。） -/
theorem five_a_of_le (A : E →ₗ[K] E) (V J : Submodule K E) (hVJ : V ≤ J) :
    Module.finrank K ↥(Submodule.map A V ⊔ (V ⊔ J)) = Module.finrank K ↥(V ⊔ J)
      ↔ Submodule.map A V ≤ J := by
  have hVJ' : V ⊔ J = J := sup_eq_right.mpr hVJ
  rw [hVJ']
  constructor
  · intro h
    have hsup : Submodule.map A V ⊔ J = J :=
      (Submodule.eq_of_le_of_finrank_eq le_sup_right h.symm).symm
    calc Submodule.map A V ≤ Submodule.map A V ⊔ J := le_sup_left
      _ = J := hsup
  · intro h
    rw [sup_eq_right.mpr h]

/-- **$(5b)$ 自动**：若 $V\le J$ 且 $AV\le J$，则对**每个** $\lambda$，
$\dim((\lambda I-A)V+J)=\dim J$——即 $(5b)$ 在该层恒成立。 -/
theorem five_b_auto (A : E →ₗ[K] E) (V J : Submodule K E) (hVJ : V ≤ J)
    (hAV : Submodule.map A V ≤ J) (lam : K) :
    Module.finrank K ↥(Submodule.map (lam • 1 - A) V ⊔ J) = Module.finrank K ↥J := by
  have hle : Submodule.map (lam • 1 - A) V ≤ J := by
    rintro y ⟨x, hx, rfl⟩
    have h1 : x ∈ J := hVJ hx
    have h2 : A x ∈ J := hAV ⟨x, hx, rfl⟩
    have hval : (lam • (1 : E →ₗ[K] E) - A) x = lam • x - A x := by
      simp
    rw [hval]
    exact J.sub_mem (J.smul_mem lam h1) h2
  rw [sup_eq_right.mpr hle]
