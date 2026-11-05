import Mathlib

/-!
# B.31 / B.32 / B.33 的 Lean 内核

三件事：
1. `B31.logic` —— 若"$\\delta=\\rho$ ⟹ 不可行"且"$\\delta=0$ ⟹ 不可行"，则"可行 ⟹ $1\\le\\delta<\\rho$"（纯逻辑/算术）；
2. `B32.no_intermediate` —— $\\rho\\le1$ 时不存在整数 $\\delta$ 满足 $1\\le\\delta<\\rho$（算术），
   于是次终端全部不可行、只剩终阶；
3. `B33.dim` —— 商空间维数公式 $\\dim(V/S)=\\dim V-\\dim S$（用 Mathlib 的商维数引理），
   配上 $\\dim V=n-r_1$、$\\dim S=n-h$、$h=q+p+\\delta$、$r_1=p+\\rho$ 得 $q+\\delta-\\rho$。

差在哪里：行空间/零化子的实例化（$\\mathcal V=\\mathcal Z^\\perp$（代数零化子）$=\\operatorname{row}[\\mathcal L;C]$、$\\ker B=V$ 等）
与 B.22、B.28(3) 的矩阵层面结论是纸面 + 精确验证覆盖。
-/

namespace B31

variable {δ ρ : ℕ}

/-- **B.31 的逻辑内核**：两个极端层都不可行 ⟹ 可行时 $\\delta$ 落在中间层。 -/
theorem logic (hρ : δ ≤ ρ)
    (h_eq : δ = ρ → False) (h_zero : δ = 0 → False) :
    1 ≤ δ ∧ δ < ρ := by
  constructor
  · by_contra h
    have : δ = 0 := by omega
    exact h_zero this
  · by_contra h
    have : δ = ρ := by omega
    exact h_eq this

/-- **B.31（改写形式）**：把"不可行"写成谓词，便于与应用对接。 -/
theorem necessary {feasible : ℕ → Prop} (δ ρ : ℕ) (hρ : δ ≤ ρ)
    (h_eq : δ = ρ → ¬ feasible δ) (h_zero : δ = 0 → ¬ feasible δ)
    (h : feasible δ) : 1 ≤ δ ∧ δ < ρ :=
  logic hρ (fun he => h_eq he h) (fun hz => h_zero hz h)

end B31

namespace B32

/-- **B.32 的核心**：$\\rho\\le1$ 时没有中间层 $\\delta$。 -/
theorem no_intermediate {ρ : ℕ} (hρ : ρ ≤ 1) : ¬ ∃ δ : ℕ, 1 ≤ δ ∧ δ < ρ := by
  rintro ⟨δ, h1, h2⟩
  omega

/-- **B.32（终端唯一，逻辑形式）**：若"次终端的每个阶都不可行"且"终阶可行"，则最小可行阶就是终阶。 -/
theorem terminal_only {feasible : ℕ → Prop} {q0 Q : ℕ}
    (h_sub : ∀ q : ℕ, q < Q → ¬ feasible q) (h_Q : feasible Q) :
    IsLeast {q : ℕ | feasible q} Q := by
  refine ⟨h_Q, ?_⟩
  intro q hq
  by_contra hlt
  exact h_sub q (by omega) hq

end B32

namespace B33

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **B.33 的维数内核**：$\\dim(V/S)=\\dim V-\\dim S$。 -/
theorem dim_quotient (S : Submodule K V) [FiniteDimensional K V] :
    Module.finrank K (V ⧸ S) = Module.finrank K V - Module.finrank K S := by
  have h := Submodule.finrank_quotient_add_finrank S (R := K)
  omega

/-- **B.33 的算术部分**：$\\dim V=n-r_1$、$\\dim S=n-h$、$h=q+p+\\delta$、$r_1=p+\\rho$ ⟹
$\\dim V-\\dim S=q+\\delta-\\rho$。 -/
theorem dim_arith {n r1 h q p ρ δ dV dS : ℕ}
    (hV : dV = n - r1) (hS : dS = n - h)
    (hh : h = q + p + δ) (hr : r1 = p + ρ)
    (hb : q + p + δ ≤ n) (hb2 : p + ρ ≤ n) :
    dV - dS = q + δ - ρ := by
  omega

end B33
