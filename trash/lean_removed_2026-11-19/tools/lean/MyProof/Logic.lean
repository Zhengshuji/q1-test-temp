import Mathlib

/-!
# 两条"归约型"命题的逻辑骨架（B.11d、B.18e）与 Type I 的算术内核

1. `Logic.typeI_kills` —— 若对每个 `λ` 有 $\operatorname{rank}Q(\lambda)\le c$ 且 $c<h$，则
   "$\operatorname{rank}Q(\lambda)=h$ 对一切 `λ`"**不可能**。这就是"计数障碍（Type I）$h>q+r_1$ 杀掉 $(5b)$"
   的算术内核（$c=q+r_1$ 是 $\operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]\le \operatorname{rank}\mathcal L+\operatorname{rank}[CA;C]$
   给出的界；秩不等式的矩阵部分由纸面/精确验证覆盖）。
2. `Logic.b11d_css` —— CSS（计数-谱分离）下"存在可行增广"$\iff$"存在满足 $(5a)$ 且计数侧可行的增广"。
3. `Logic.b18e_family` —— 三情形（$z\in V$ 不可容许；$z\notin V$ 可容许但谱上失败）⟹ $d=1$ 阶整族不可行。
-/

namespace Logic

/-- **Type I 的算术内核**：若一切 `λ` 的秩都不超过 `c`，而 `c < h`，则不可能处处等于 `h`。 -/
theorem typeI_kills {σ : Type*} [Nonempty σ] (R : σ → ℕ) {h c : ℕ}
    (hb : ∀ s, R s ≤ c) (hh : c < h) :
    ¬ ∀ s, R s = h := by
  intro hall
  have h1 : R (Classical.arbitrary σ) = h := hall _
  have h2 : R (Classical.arbitrary σ) ≤ c := hb _
  omega

/-- **B.11d（CSS 归约）**：设
* `(5a) i` 表示第 `i` 个候选满足 $(5a)$；`(5b) i` 表示满足 $(5b)$；`cnt i` 表示计数侧 `h < q + r₁`；
* Type I 杀掉 $(5b)$：`h5a : (5a) i → ¬ cnt i → ¬ (5b) i`；
* CSS：`hcss : (5a) i → cnt i → (5b) i`。

则 $\exists i,\ (5a)_i\wedge(5b)_i\iff\exists i,\ (5a)_i\wedge cnt_i$。 -/
theorem b11d_css {ι : Type*} (five_a five_b cnt : ι → Prop)
    (h5a : ∀ i, five_a i → ¬ cnt i → ¬ five_b i)
    (hcss : ∀ i, five_a i → cnt i → five_b i) :
    (∃ i, five_a i ∧ five_b i) ↔ (∃ i, five_a i ∧ cnt i) := by
  constructor
  · rintro ⟨i, ha, hb⟩
    refine ⟨i, ha, ?_⟩
    by_contra hc
    exact h5a i ha hc hb
  · rintro ⟨i, ha, hc⟩
    exact ⟨i, ha, hcss i ha hc⟩

/-- **B.18e 的整族不可行模式**：设第 `i` 个候选的 $\mathcal Z=\langle z_i\rangle$。若
* `hV : z ∈ V → ¬ admissible`；
* `hs : z ∉ V → z ∈ imψ → ¬ (5b)`；
* `hall : z ∉ V → z ∈ imψ`，

则不存在"可容许且满足 $(5b)$"的候选（即该阶整族不可行）。 -/
theorem b18e_family {ι : Type*} (zV : ι → Prop) (adm five_b inIm : ι → Prop)
    (hV : ∀ i, zV i → ¬ adm i)
    (hs : ∀ i, ¬ zV i → inIm i → ¬ five_b i)
    (hall : ∀ i, ¬ zV i → inIm i) :
    ¬ ∃ i, adm i ∧ five_b i := by
  rintro ⟨i, ha, hb⟩
  by_cases hz : zV i
  · exact hV i hz ha
  · exact hs i hz (hall i hz) hb

end Logic
