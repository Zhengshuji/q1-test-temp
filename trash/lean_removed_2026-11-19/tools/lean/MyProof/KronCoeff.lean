import Mathlib

/-!
# B.6 的核：观测器铅笔右零向量的系数全部落在常值零空间（2026-11-02）

纸面（`proof/kron_null_module/theorem.md`，docs/02 B.6）：若 $(5a)$ 成立（即
$\operatorname{row}(LA)\subseteq\operatorname{row}(L;CA;C)$），则观测器铅笔
$$Q_L(\lambda)=\begin{bmatrix}\lambda L-LA\\ CA\\ C\end{bmatrix}$$
的每个多项式右零向量 $v(\lambda)=\sum_{k\le d}\lambda^k v_k$ 的所有系数都属于
$$N=\ker L\cap\ker LA\cap\ker CA\cap\ker C .$$
于是右零模有常值基，右最小指标全为 $0$。

本文件机器化其中**纯线性代数的那一步**——不涉及多项式环，只处理**系数序列**：

`kron_coeff_chain`：设 (5a) 的函数形式
`hrow : ∀ v, L v = 0 → C v = 0 → CA v = 0 → LA v = 0`
（由 $LA=XL+Y_1CA+Y_2C$ 得到，正是 $(5a)$ 的行包含），
并设序列 $v_0,\dots,v_d$ 满足系数方程
`L v_k = LA v_{k+1}`（$k<d$）与 `L v_d = 0`，以及 `C v_k = CA v_k = 0`；
则**每个** `LA v_k = 0`。

**差异（相对整条 B.6）**：本文件不含"多项式理想 ↔ 系数提取"的翻译，也不含
"右零模由常值向量生成 ⟹ 右最小指标为 0"的 Kronecker 语言。那些在纸面上完成；
这里只把**归纳核心**机器化。自包含（逐文件编译，无 `.olean`）。
-/

variable {K V W U : Type*} [Field K]
variable [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W]
variable [AddCommGroup U] [Module K U]

/-- **(5a) 的函数形式**：行包含 $LA\subseteq\operatorname{row}(L;CA;C)$ 的等价的核条件。 -/
def RowContains (L LA : V →ₗ[K] W) (C CA : V →ₗ[K] U) : Prop :=
  ∀ v, L v = 0 → C v = 0 → CA v = 0 → LA v = 0

/-- **B.6 的归纳核心（强形式）**：$L v_k=0$ 与 $LA v_k=0$ 同时成立。

证明是**倒向归纳**：$L v_d=0$ 加上 $C v_d=CA v_d=0$ 由 (5a) 给出 $LA v_d=0$；
再由 $L v_k=LA v_{k+1}=0$ 往下推。 -/
theorem kron_coeff_chain_strong
    (L LA : V →ₗ[K] W) (C CA : V →ₗ[K] U)
    (hrow : RowContains L LA C CA)
    (d : ℕ) (v : Fin (d + 1) → V)
    (hstep : ∀ k : Fin d, L (v k.castSucc) = LA (v k.succ))
    (hLd : L (v (Fin.last d)) = 0)
    (hC : ∀ k, C (v k) = 0) (hCA : ∀ k, CA (v k) = 0) :
    ∀ k, L (v k) = 0 ∧ LA (v k) = 0 := by
  refine Fin.reverseInduction ?base ?step
  · exact ⟨hLd, hrow _ hLd (hC _) (hCA _)⟩
  · intro i hi
    refine ⟨?_, ?_⟩
    · rw [hstep i]; exact hi.2
    · exact hrow _ (by rw [hstep i]; exact hi.2) (hC _) (hCA _)

/-- **B.6 的归纳核心**：系数序列的每一项都落在 $\ker LA$ 里。 -/
theorem kron_coeff_chain
    (L LA : V →ₗ[K] W) (C CA : V →ₗ[K] U)
    (hrow : RowContains L LA C CA)
    (d : ℕ) (v : Fin (d + 1) → V)
    (hstep : ∀ k : Fin d, L (v k.castSucc) = LA (v k.succ))
    (hLd : L (v (Fin.last d)) = 0)
    (hC : ∀ k, C (v k) = 0) (hCA : ∀ k, CA (v k) = 0) :
    ∀ k, LA (v k) = 0 :=
  fun k => (kron_coeff_chain_strong L LA C CA hrow d v hstep hLd hC hCA k).2

/-- 特例 $d=0$：常值向量。 -/
theorem kron_coeff_const
    (L LA : V →ₗ[K] W) (C CA : V →ₗ[K] U)
    (hrow : RowContains L LA C CA)
    (w : V) (hL : L w = 0) (hC : C w = 0) (hCA : CA w = 0) :
    LA w = 0 :=
  hrow w hL hC hCA

/-- **汇总**：序列的每一项都落在常值零空间 $N$ 里。 -/
theorem kron_coeff_mem_N
    (L LA : V →ₗ[K] W) (C CA : V →ₗ[K] U)
    (hrow : RowContains L LA C CA)
    (d : ℕ) (v : Fin (d + 1) → V)
    (hstep : ∀ k : Fin d, L (v k.castSucc) = LA (v k.succ))
    (hLd : L (v (Fin.last d)) = 0)
    (hC : ∀ k, C (v k) = 0) (hCA : ∀ k, CA (v k) = 0) :
    ∀ k, v k ∈ (LinearMap.ker L ⊓ LinearMap.ker LA ⊓ LinearMap.ker C ⊓ LinearMap.ker CA) := by
  intro k
  obtain ⟨hL, hLA⟩ := kron_coeff_chain_strong L LA C CA hrow d v hstep hLd hC hCA k
  exact ⟨⟨⟨hL, hLA⟩, hC k⟩, hCA k⟩
