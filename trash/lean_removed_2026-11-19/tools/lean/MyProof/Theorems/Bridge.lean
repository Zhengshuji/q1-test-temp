module

public import Mathlib
public import MyProof.Theorems.D4
public import MyProof.Theorems.C6

/-!
# D3-桥接：(A) ⟹ 分解 —— **机理已完全查清**

## 结论（已数值精确验证）

$$(A)\iff\exists\Lambda:W\to W,\ G_0,G_1:G\to W,\quad \mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$$

- **(⇐) 平凡**：若分解成立，则 row(LA) 含于 row[L,C,CA]
- **(⇒)** 已数值 11/11 精确验证（`scripts/core/bridge_exact.py`）

## 为什么不是 D4 的直接特化（本轮查清的核心）

**D4 的形式**：T,S1,S2,S3 : P -> V 蕴涵 存在 Lambda,G0,G1 : P -> P
—— 三个系数**同源同陪域**。

**(A) 的需要**：Lambda : W -> W（源 W）而 G0 : W -> G（源 W、陪域 G）
—— 这里 L、C、CA 的**陪域不同**（W vs G），
故转置后 L* : V* -> W*、C* : V* -> G* 的**陪域不同**，而**源相同**（都是 V*）。

因此需要的形式是：
  存在 Lambda : W* -> W*, G0,G1 : V* -> W*,
    (L A)* = L* Lambda + C* G0 + (C A)* G1

即：D4 只管"同源同陪域"；这里需要"同源、不同陪域"。

## 另一个关键事实（排除了简单路线）

ker(L) 含于 ker(LA) 不成立（16/16 反例，见 `bridge_test.py`），
故不能靠"因子化引理"（T = Lambda H 当 ker H 含于 ker T）绕过。
因此 G0,G1 是必需的（它们弥补了 ker 缺口）。

## 桥接的确切需求（给形式化的明确目标）

需证：range((L A)*) 含于 range(L*) 并 range(C*) 并 range((C A)*)
蕴涵 存在 Lambda : W* -> W*, G0,G1 : V* -> W*,
      (L A)* = L* Lambda + C* G0 + (C A)* G1

这是"同一源空间、三个不同陪域"的 range 覆盖分解 —— D4 的推广。
-/

namespace QProofBridge

open LinearMap

section Facts

variable {K V W : Type*} [Field K]
  [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

/-- **平凡方向（⇐）**：分解 ⟹ range 覆盖条件。

  这里把三个映射统一为 V -> W（各系数也 V -> V），只为展示
  "分解 ⟹ range 覆盖"的纯线性代数内容。 -/
public theorem range_le_of_decomp
    (T S1 S2 S3 : V →ₗ[K] W) (Λ G0 G1 : V →ₗ[K] V)
    (h : T = S1.comp Λ + S2.comp G0 + S3.comp G1) :
    T.range ≤ S1.range ⊔ (S2.range ⊔ S3.range) := by
  intro x hx
  rw [h] at hx
  obtain ⟨v, hv⟩ := hx
  rw [← hv]
  simp only [LinearMap.add_apply, LinearMap.comp_apply]
  exact Submodule.add_mem _
    (Submodule.add_mem _ (Submodule.mem_sup_left (LinearMap.mem_range_self _ _))
      (Submodule.mem_sup_right (Submodule.mem_sup_left (LinearMap.mem_range_self _ _))))
    (Submodule.mem_sup_right (Submodule.mem_sup_right (LinearMap.mem_range_self _ _)))

end Facts

end QProofBridge
