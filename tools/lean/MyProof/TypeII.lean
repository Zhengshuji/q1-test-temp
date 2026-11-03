import Mathlib

/-!
# B.9b："Type II" 是空类

设 `V = row L`（`rank L = q`）、`J = row[CA;C]`（`r₁ = dim J`）、`h = rank[L;CA;C] = dim (V ⊔ J)`
（行空间 = 子空间并，见 `AlphaBridge` 的约定）。则

* `h ≥ r₁`：因为 `J ≤ V ⊔ J` 且 `finrank` 单调；
* `s = rank L = q`：行满秩；
* 故 `k = q + r₁ - h ≤ q = s`，于是 Type II（`k > s`）**永不发生**。

结论（与 B.9 合起来）：$(5b)$ 的失败只有两类——Type I（`h ≥ q + r₁`）与
Type III（`h < q + r₁` 但 $d_{\mathrm{fin}} > 0$）；"计数不足"一类是空的。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **B.9b 来源 1**：`h ≥ r₁`。行堆叠的行空间 `V ⊔ J` 包含 `J`，故 `dim J ≤ dim (V ⊔ J)`。 -/
theorem typeII_rank_mono (V J : Submodule K E) :
    Module.finrank K ↥J ≤ Module.finrank K ↥(V ⊔ J) :=
  Submodule.finrank_mono le_sup_right

/-- **B.9b 计数核心**：`r₁ ≤ h` 时 `k = q + r₁ - h ≤ q`。 -/
theorem typeII_count (q r1 h : ℕ) (hr : r1 ≤ h) : q + r1 - h ≤ q := by omega

/-- **B.9b**：`h ≥ r₁`（行堆叠）与 `s = q`（行满秩）之下，Type II（`s < q + r₁ - h`）不可能。 -/
theorem typeII_vacuous (q r1 h s : ℕ) (hr : r1 ≤ h) (hs : s = q) :
    ¬ (s < q + r1 - h) := by omega

/-- **B.9b（几何版）**：把 `h`、`r₁`、`s` 都写成维数：`k = q + r₁ - h ≤ s`，其中
`q = dim V`、`r₁ = dim J`、`h = dim (V ⊔ J)`。 -/
theorem typeII_vacuous_geometric (V J : Submodule K E) :
    Module.finrank K ↥V + Module.finrank K ↥J - Module.finrank K ↥(V ⊔ J)
      ≤ Module.finrank K ↥V := by
  have h := typeII_rank_mono V J
  omega
