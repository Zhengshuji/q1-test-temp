import Mathlib
import MyProof.Prelude
import MyProof.ProjW

/-!
# B.2 的分块形式（逐点版，2026-11-01）

纸面（`proof/top_layer_observability/theorem.md` 引理 1.1）：$\rho=d$ 时

$$Q_{\mathcal V}(\lambda)=\lambda\pi(\mathcal L)-\pi(\mathcal LA)
=\begin{pmatrix}-D_W^{\mathsf T}\\ \lambda I_d-T_W\end{pmatrix}.$$

矩阵写法需要"取基 + 对齐标准基"。本文件给出**坐标无关**的等价内容：
铅笔映射 $\Phi_\lambda=\pi\circ(\lambda I-A)|_{\mathcal V}$ 在两个块上的作用

- $h\in H\subseteq\mathcal J$：$\Phi_\lambda h=-\pi_W(Ah)$（$= -D_W^{\mathsf T}$ 的第 $h$ 行）；
- $w\in W$：$\Phi_\lambda w=\lambda w-\pi_W(Aw)=\lambda w-T_Ww$（$=\lambda I_d-T_W$ 的第 $w$ 行）。

**尚未做**：把它们组装成矩阵并接上秩条件——那是"取基/对齐"的建模工作，见 03_验证.md。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **铅笔的逐点公式**（纯线性性）：$\pi_W((\lambda I-A)x)=\lambda\,\pi_Wx-\pi_W(Ax)$。 -/
theorem pencil_pointwise (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J) (lam : K)
    (x : E) :
    projW W J h ((lam • (1 : E →ₗ[K] E) - A) x)
      = lam • projW W J h x - projW W J h (A x) := by
  simp [map_sub, map_smul]

/-- **$H$-块**：$h\in\mathcal J$ 时 $\pi_W((\lambda I-A)h)=-\pi_W(Ah)$（$= -D_W^{\mathsf T}$ 的行）。 -/
theorem block_on_J (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J) (lam : K)
    {x : E} (hx : x ∈ J) :
    projW W J h ((lam • (1 : E →ₗ[K] E) - A) x) = -(projW W J h (A x)) := by
  rw [pencil_pointwise]
  have h0 : (projW W J h) x = 0 := Subtype.ext (projW_of_mem_J W J h hx)
  rw [h0, smul_zero, zero_sub]

/-- **$W$-块**：$w\in W$ 时 $\pi_W((\lambda I-A)w)=\lambda w-T_Ww$（$=\lambda I_d-T_W$ 的行）。 -/
theorem block_on_W (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J) (lam : K)
    {x : E} (hx : x ∈ W) :
    projW W J h ((lam • (1 : E →ₗ[K] E) - A) x)
      = lam • (projW W J h x) - projW W J h (A x) :=
  pencil_pointwise A W J h lam x

/-- **$W$-块的 T_W 形式**：$\pi_W((\lambda I-A)w)=\lambda w-\pi_W(Aw)$，而 $\pi_W(Aw)=T_Ww$。 -/
theorem block_on_W_compression (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J)
    (lam : K) {x : E} (hx : x ∈ W) :
    projW W J h ((lam • (1 : E →ₗ[K] E) - A) x)
      = lam • (projW W J h x) - compression A W J h ⟨x, hx⟩ := by
  rw [block_on_W A W J h lam hx]
  rfl
