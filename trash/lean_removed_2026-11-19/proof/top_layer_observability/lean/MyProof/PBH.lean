import Mathlib
import MyProof.Prelude

/-!
# B.2 的核心：PBH（可观测性 $\iff$ 无 $\ker D$ 里的特征向量）

纸面（`docs/02` B.2）：$\rho=d$ 时 $Q_{\mathcal V}(\lambda)=\begin{pmatrix}-D_W^{\mathsf T}\\ \lambda I-T_W\end{pmatrix}$，
秩恒为 $d$ $\iff$ 不存在 $\ker D_W$ 里的特征向量 $\iff$ **PBH** $\iff$ $(D_W^{\mathsf T},T_W)$ 可观测。

本文件机器化其中**抽象的一步**（对任意 $T,D$）：

$$\bigcap_{n\ge0}\ker(D T^n)=0\iff\text{不存在 }v\ne0:\ Tv=\lambda v,\ Dv=0 .$$

- $(\Leftarrow)$：若 $x\ne0$ 在交里，则 $D$ 在循环子空间 $\operatorname{span}\{T^nx\}$ 上为零；
  该子空间 $T$-不变且非零，代数闭域上 $T$ 在其上有特征向量 $v$，于是 $Dv=0$——矛盾。
- $(\Rightarrow)$：特征向量 $v$ 满足 $T^nv=\lambda^nv$，故 $D(T^nv)=\lambda^nDv=0$，即 $v$ 在交里。

**未覆盖**：$Q_{\mathcal V}(\lambda)$ 的**分块形式**（需要 $X\oplus W$ 分解与 $D_W,T_W$ 的块定义），见 02_证明.md。
-/

variable {K W F : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]
  [AddCommGroup F] [Module K F] [FiniteDimensional K F]

/-- 代数闭域上端同态有特征向量（自包含复制；泛型写法避开子类型实例路径）。 -/
theorem pbh_exists_eigenvector {K V : Type*} [Field K] [IsAlgClosed K] [AddCommGroup V]
    [Module K V] [FiniteDimensional K V] [Nontrivial V] (B : V →ₗ[K] V) :
    ∃ (lam : K) (v : V), v ≠ 0 ∧ B v = lam • v := by
  obtain ⟨mu, hmu⟩ := Module.End.exists_eigenvalue B
  obtain ⟨v, hv⟩ := hmu.exists_hasEigenvector
  exact ⟨mu, v, hv.2, Module.End.mem_eigenspace_iff.mp hv.1⟩

/-- $(D,T)$ **可观测**：$\bigcap_{n\ge0}\ker(DT^n)=0$。 -/
def Observable (T : W →ₗ[K] W) (D : W →ₗ[K] F) : Prop :=
  ∀ x : W, (∀ n : ℕ, D ((T ^ n : W →ₗ[K] W) x) = 0) → x = 0

/-- **PBH**：可观测 $\iff$ 不存在落在 $\ker D$ 里的特征向量。 -/
theorem pbh_iff (T : W →ₗ[K] W) (D : W →ₗ[K] F) [IsAlgClosed K] :
    Observable T D ↔ ∀ (lam : K) (v : W), v ≠ 0 → T v = lam • v → D v ≠ 0 := by
  constructor
  · rintro hobs lam v hv0 heig hD
    have hpow : ∀ m : ℕ, ((T ^ m : W →ₗ[K] W) v) = (lam ^ m) • v := by
      intro m
      induction m with
      | zero => simp
      | succ k ih =>
          have hstep : ((T ^ (k + 1) : W →ₗ[K] W) v) = T (((T ^ k : W →ₗ[K] W) v)) := by
            rw [pow_succ']
            rfl
          rw [hstep, ih, LinearMap.map_smul, heig, smul_smul, pow_succ', mul_comm]
    have hzero : v = 0 := hobs v (fun n => by rw [hpow n, LinearMap.map_smul, hD, smul_zero])
    exact hv0 hzero
  · intro hno x hx
    by_contra hx0
    -- 循环子空间 U = span{T^n x}
    set U : Submodule K W := Submodule.span K (Set.range fun n : ℕ => ((T ^ n : W →ₗ[K] W) x)) with hU
    have hmem : x ∈ U := Submodule.subset_span ⟨0, by simp⟩
    have hUinv : Submodule.map T U ≤ U := by
      rw [Submodule.map_le_iff_le_comap]
      refine Submodule.span_le.mpr ?_
      rintro y ⟨n, rfl⟩
      exact Submodule.subset_span ⟨n + 1, by
        show ((T ^ (n + 1) : W →ₗ[K] W)) x = T (((T ^ n : W →ₗ[K] W)) x)
        rw [pow_succ']
        rfl⟩
    have hne : U ≠ ⊥ := by
      intro hbot
      rw [hbot] at hmem
      exact hx0 (by simpa using hmem)
    haveI : Nontrivial ↥U := Submodule.nontrivial_iff_ne_bot.mpr hne
    -- T 在 U 上的限制
    let S : ↥U →ₗ[K] ↥U := (T.comp (Submodule.subtype U)).codRestrict U (fun u => hUinv ⟨u, u.2, rfl⟩)
    obtain ⟨lam, v, hv0, hv⟩ := pbh_exists_eigenvector S
    -- D 在 U 上为零
    have hDU : ∀ u ∈ U, D u = 0 := by
      intro u hu
      induction hu using Submodule.span_induction with
      | mem y hy =>
          obtain ⟨n, rfl⟩ := hy
          exact hx n
      | zero => simp
      | add a b _ _ ha hb => rw [map_add, ha, hb, add_zero]
      | smul a b _ hb => rw [map_smul, hb, smul_zero]
    have hDv : D ((v : W)) = 0 := hDU _ v.2
    have hTw : T (v : W) = lam • (v : W) := by
      have hval := congrArg Subtype.val hv
      simpa [S] using hval
    exact hno lam (v : W) (fun h => hv0 (Subtype.ext h)) hTw hDv
