import Mathlib

/-!
# 状态反馈不改变"包含 `range B` 的不变子空间"族

控制理论中的标准引理（抽象线性代数版本）：

给线性系统 `x' = A x + B u` 加状态反馈 `u = F x`，得到 `x' = (A + B F) x`。
若子空间 `M` 包含输入通道的像 `range B`，则

`M` 在 `A` 下不变 `↔` `M` 在 `A + B ∘ₗ F` 下不变。

因此"包含 `range B` 的 `A`-不变子空间族"与"包含 `range B` 的
`(A + B ∘ₗ F)`-不变子空间族"是**同一个集合**；两个族的交集（即最小元、
在控制里就是可达子空间）也相同。

## 主要内容

* `IsInvariant f M`：子空间 `M` 在 `f` 下不变，即 `∀ x ∈ M, f x ∈ M`；
* `isInvariant_add_feedback`：`range B ≤ M` 时
  `IsInvariant (A + B ∘ₗ F) M ↔ IsInvariant A M`；
* `invariantFamily A B`：包含 `range B` 的 `A`-不变子空间组成的集合；
* `reachable_family_eq`：`invariantFamily A B = invariantFamily (A + B ∘ₗ F) B`，
  即两个族是同一个集合；
* `reachable_eq`：两个族的最小元（`sInf`）相同；
* `reachable_isLeast` / `reachable_isLeast_feedback`：`sInf` 确实是族的最小元，
  且反馈前后的最小元是同一个子空间。

本文件只做抽象线性代数，不涉及拓扑、微分方程或能控性的其它判据。
-/

noncomputable section

namespace Feedback

variable {K V U : Type*} [Field K]
  [AddCommGroup V] [Module K V] [AddCommGroup U] [Module K U]

/-- 子空间 `M` 在 `f` 下不变：`∀ x ∈ M, f x ∈ M`。 -/
def IsInvariant (f : V →ₗ[K] V) (M : Submodule K V) : Prop := ∀ x ∈ M, f x ∈ M

/-- **反馈不变性**：若 `range B ≤ M`，则 `M` 在 `A + B ∘ₗ F` 下不变当且仅当
`M` 在 `A` 下不变。

两个方向都是逐点的：

* `(A + B F) x = A x + B (F x)`，而 `B (F x) ∈ range B ≤ M`；
* `A x = (A + B F) x - B (F x)`，同样 `B (F x) ∈ M`。 -/
theorem isInvariant_add_feedback (A : V →ₗ[K] V) (B : U →ₗ[K] V) (F : V →ₗ[K] U)
    (M : Submodule K V) (hB : LinearMap.range B ≤ M) :
    IsInvariant (A + B ∘ₗ F) M ↔ IsInvariant A M := by
  constructor
  · intro h x hx
    have h1 : (A + B ∘ₗ F) x ∈ M := h x hx
    have h2 : (B ∘ₗ F) x ∈ M := hB (LinearMap.mem_range.mpr ⟨F x, rfl⟩)
    have h3 : (A + B ∘ₗ F) x - (B ∘ₗ F) x ∈ M := M.sub_mem h1 h2
    simpa using h3
  · intro h x hx
    have h1 : A x ∈ M := h x hx
    have h2 : (B ∘ₗ F) x ∈ M := hB (LinearMap.mem_range.mpr ⟨F x, rfl⟩)
    simpa using M.add_mem h1 h2

/-- 包含 `range B` 的 `A`-不变子空间组成的集合。 -/
def invariantFamily (A : V →ₗ[K] V) (B : U →ₗ[K] V) : Set (Submodule K V) :=
  {M | LinearMap.range B ≤ M ∧ IsInvariant A M}

/-- **族相同**（`reachable_family_eq`）：反馈不改变"包含 `range B` 的不变子空间"族，
两个族是同一个集合。

这是 `isInvariant_add_feedback` 逐点应用后集合外延的直接结果。 -/
theorem reachable_family_eq (A : V →ₗ[K] V) (B : U →ₗ[K] V) (F : V →ₗ[K] U) :
    invariantFamily A B = invariantFamily (A + B ∘ₗ F) B := by
  ext M
  constructor
  · rintro ⟨hB, hA⟩
    exact ⟨hB, (isInvariant_add_feedback A B F M hB).mpr hA⟩
  · rintro ⟨hB, hA⟩
    exact ⟨hB, (isInvariant_add_feedback A B F M hB).mp hA⟩

/-- **可达子空间相同**：两个族的最小元（下确界）是同一个子空间。

这是 `reachable_family_eq` 的直接推论：`sInf` 只依赖集合本身。 -/
theorem reachable_eq (A : V →ₗ[K] V) (B : U →ₗ[K] V) (F : V →ₗ[K] U) :
    sInf (invariantFamily A B) = sInf (invariantFamily (A + B ∘ₗ F) B) := by
  rw [reachable_family_eq]

/-- `sInf (invariantFamily A B)` 确实是该族的最小元：

* 它本身也包含 `range B`（`le_sInf`）；
* 它本身也在 `A` 下不变（逐点用族中每个成员的不变性）；
* 它被族中每个成员包含（`sInf_le`）。

在控制里这个子空间就是 `⟨A | range B⟩`（可达子空间）。 -/
theorem reachable_isLeast (A : V →ₗ[K] V) (B : U →ₗ[K] V) :
    IsLeast (invariantFamily A B) (sInf (invariantFamily A B)) := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · exact le_sInf fun M hM => hM.1
  · intro x hx
    rw [Submodule.mem_sInf] at hx ⊢
    intro M hM
    exact hM.2 x (hx M hM)
  · intro N hN
    exact sInf_le hN

/-- 反馈前后的最小不变子空间是**同一个**子空间。 -/
theorem reachable_isLeast_feedback (A : V →ₗ[K] V) (B : U →ₗ[K] V) (F : V →ₗ[K] U) :
    IsLeast (invariantFamily (A + B ∘ₗ F) B) (sInf (invariantFamily A B)) := by
  rw [← reachable_family_eq]
  exact reachable_isLeast A B

end Feedback

end

#print axioms Feedback.isInvariant_add_feedback
#print axioms Feedback.reachable_family_eq
#print axioms Feedback.reachable_eq
#print axioms Feedback.reachable_isLeast
#print axioms Feedback.reachable_isLeast_feedback
