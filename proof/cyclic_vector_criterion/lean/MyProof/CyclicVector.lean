import Mathlib
import MyProof.Prelude

/-!
# B.5：循环向量判据（Lean 化，2026-11-01）

纸面（`docs/02` B.5）：$c_0=1$、$\mathcal V=\operatorname{span}\{j_0\}\oplus W$ 时，

$$(5b)\iff v_W\ \text{是}\ T_W\ \text{的循环向量}.$$

证明靠一条纯线性代数事实（本文件机器化）：

- **循环判据**：$v$ 循环 $\iff$ 不存在**含 $v$ 的真 $T$-不变子空间**；
- 而"$(5b)$ 失败 ⟹ 存在左特征向量 $\psi$，且 $\ker\psi$ 含 $v_W$、是 $T_W$-不变、且非全空间"——
  于是 $\ker\psi$ 就是一个含 $v_W$ 的真不变子空间，$v_W$ 不循环。

本文件给出：`cyclicSpan`、`isCyclic_iff`（判据本身）、`ker_invariant_of_left_eigen`（左特征向量的核不变）。
"$\psi$ 存在"那一半（$(5b)$ 失败 ⟹ 左特征向量）由 B.1/B.4 的判据提供，见 02_证明.md。
-/

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

/-- $v$ 在 $T$ 下的**循环子空间**：$\operatorname{span}\{v,Tv,T^2v,\dots\}$。 -/
noncomputable def cyclicSpan (T : W →ₗ[K] W) (v : W) : Submodule K W :=
  Submodule.span K (Set.range fun n : ℕ => ((T ^ n : W →ₗ[K] W) v))

/-- $v$ 属于自己的循环子空间。 -/
lemma mem_cyclicSpan_self (T : W →ₗ[K] W) (v : W) : v ∈ cyclicSpan T v :=
  Submodule.subset_span ⟨0, by simp⟩

/-- 循环子空间是 $T$-不变的。 -/
lemma map_cyclicSpan_le (T : W →ₗ[K] W) (v : W) :
    Submodule.map T (cyclicSpan T v) ≤ cyclicSpan T v := by
  rw [Submodule.map_le_iff_le_comap]
  refine Submodule.span_le.mpr ?_
  rintro x ⟨n, rfl⟩
  exact Submodule.subset_span ⟨n + 1, by
    show ((T ^ (n + 1) : W →ₗ[K] W)) v = T (((T ^ n : W →ₗ[K] W)) v)
    rw [pow_succ']
    rfl⟩

/-- **循环判据**：$v$ 循环（$\operatorname{span}\{T^kv\}=\top$）$\iff$
不存在含 $v$ 的真 $T$-不变子空间。 -/
theorem isCyclic_iff (T : W →ₗ[K] W) (v : W) :
    cyclicSpan T v = ⊤
      ↔ ∀ U : Submodule K W, v ∈ U → Submodule.map T U ≤ U → U = ⊤ := by
  constructor
  · intro hcyc U hv hTU
    have hle : cyclicSpan T v ≤ U := by
      refine Submodule.span_le.mpr ?_
      rintro x ⟨n, rfl⟩
      induction n with
      | zero => simpa using hv
      | succ n ih =>
          have hstep : T ((T ^ n : W →ₗ[K] W) v) ∈ U := hTU ⟨_, ih, rfl⟩
          simpa [pow_succ'] using hstep
    rw [hcyc] at hle
    exact top_le_iff.mp hle
  · intro h
    exact top_le_iff.mp (by rw [← h (cyclicSpan T v) (mem_cyclicSpan_self T v) (map_cyclicSpan_le T v)])

/-- **左特征向量 ⟹ 核不变**：若 $\psi\circ T=\lambda\psi$ 而 $\psi\ne0$，
则 $\ker\psi$ 是 $T$-不变的**真**子空间（$\psi\ne0$ 给真性）。 -/
theorem ker_invariant_of_left_eigen (T : W →ₗ[K] W) (ψ : Module.Dual K W) (lam : K)
    (h : ψ.comp T = lam • ψ) :
    Submodule.map T (LinearMap.ker ψ) ≤ LinearMap.ker ψ := by
  rintro y ⟨x, hx, rfl⟩
  have hx0 : ψ x = 0 := LinearMap.mem_ker.mp hx
  show ψ (T x) = 0
  have hx' := LinearMap.congr_fun h x
  simp only [LinearMap.comp_apply, LinearMap.smul_apply] at hx'
  rw [hx', hx0, smul_zero]

/-- 左特征向量的核是真子空间（$\psi\ne0$）。 -/
theorem ker_ne_top_of_left_eigen (ψ : Module.Dual K W) (hψ : ψ ≠ 0) :
    LinearMap.ker ψ ≠ ⊤ := by
  intro htop
  apply hψ
  ext x
  have : x ∈ LinearMap.ker ψ := by rw [htop]; exact Submodule.mem_top
  simpa using this

/-- **B.5 的"$\Longrightarrow$"(contrapositive)**：若存在 $0\ne\psi$ 以 $v$ 为根
（$\psi v=0$）且是 $T$ 的左特征向量（$\psi\circ T=\lambda\psi$），则 $v$ **不循环**。
（这正是"$(5b)$ 失败 ⟹ $v_W$ 不循环"那一步。） -/
theorem not_cyclic_of_left_eigen (T : W →ₗ[K] W) (v : W) (lam : K) (ψ : Module.Dual K W)
    (hψ : ψ ≠ 0) (hv : ψ v = 0) (h : ψ.comp T = lam • ψ) :
    cyclicSpan T v ≠ ⊤ := by
  intro hcyc
  have hU : LinearMap.ker ψ = ⊤ :=
    (isCyclic_iff T v).mp hcyc (LinearMap.ker ψ) (LinearMap.mem_ker.mpr hv)
      (ker_invariant_of_left_eigen T ψ lam h)
  exact ker_ne_top_of_left_eigen ψ hψ hU
