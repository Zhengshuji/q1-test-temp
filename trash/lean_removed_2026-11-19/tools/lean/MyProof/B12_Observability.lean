import Mathlib
import MyProof.PBH

/-!
# B.12 的判据（完整）：Cayley–Hamilton 把"前 $q$ 步"推到"所有步"

$V=\ker[C;CA]$ 的归约是纸面；本文件把 B.12 的**判据部分**做成完整 Lean 命题：

* `krylovMap T D` —— 观测矩阵的算子形式 $x\mapsto\big(i\mapsto D(T^i x)\big)_{i<q}$（$q=\dim E$）；
* `pow_finrank_eq_neg_sum` —— Cayley–Hamilton 的展开形式：$T^q=-\sum_{i<q}c_iT^i$；
* `observable_iff_krylov` —— $\mathrm{Observable}\iff$ 前 $q$ 步的 Krylov 核为零。

**差在哪里**：观测矩阵的**秩形式**（$\operatorname{rank}[E;E\Lambda;\dots]=q$）还需要一层
rank-nullity 换算，尚未写入；`Observable` 是 `PBH.lean` 里的定义（$\bigcap_n\ker(DT^n)=0$）。
-/

noncomputable section

open Polynomial

variable {K E F : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]
  [AddCommGroup F] [Module K F]

/-- 观测矩阵的算子形式：$x\mapsto\big(i\mapsto D(T^i x)\big)_{i<q}$，$q=\dim E$。 -/
def krylovMap (T : E →ₗ[K] E) (D : E →ₗ[K] F) : E →ₗ[K] (Fin (Module.finrank K E) → F) where
  toFun x i := D ((T ^ (i : ℕ)) x)
  map_add' x y := by
    funext i
    simp [map_add]
  map_smul' c x := by
    funext i
    simp

omit [FiniteDimensional K E] in
@[simp]
theorem krylovMap_apply (T : E →ₗ[K] E) (D : E →ₗ[K] F) (x : E)
    (i : Fin (Module.finrank K E)) :
    krylovMap T D x i = D ((T ^ (i : ℕ)) x) := rfl

/-- **Cayley–Hamilton（展开形式）**：$T^q=-\sum_{i<q}c_i\,T^i$。 -/
theorem pow_finrank_eq_neg_sum (T : E →ₗ[K] E) :
    (T ^ Module.finrank K E : E →ₗ[K] E)
      = -∑ i ∈ Finset.range (Module.finrank K E),
          T.charpoly.coeff i • (T ^ i : E →ₗ[K] E) := by
  classical
  set q := Module.finrank K E with hq
  have hchar : aeval T T.charpoly = 0 := LinearMap.aeval_self_charpoly T
  have hdeg : T.charpoly.natDegree = q := by
    rw [LinearMap.charpoly_natDegree]
  rw [Polynomial.aeval_eq_sum_range, hdeg] at hchar
  rw [Finset.sum_range_succ] at hchar
  have hcoeff : T.charpoly.coeff q = 1 := by
    have hmonic := LinearMap.charpoly_monic T
    simpa [hdeg] using hmonic.coeff_natDegree
  rw [hcoeff, one_smul] at hchar
  rw [eq_neg_iff_add_eq_zero, add_comm]
  exact hchar

/-- **B.12 的判据**：可观测 $\iff$ 前 $q=\dim E$ 步的 Krylov 核为零。 -/
theorem observable_iff_krylov (T : E →ₗ[K] E) (D : E →ₗ[K] F) :
    Observable T D ↔
      ∀ x : E, (∀ i : ℕ, i < Module.finrank K E → D ((T ^ i) x) = 0) → x = 0 := by
  classical
  set q := Module.finrank K E with hq
  have hCH := pow_finrank_eq_neg_sum T
  constructor
  · rintro hobs x hx
    have key : ∀ n : ℕ, D ((T ^ n) x) = 0 := by
      intro n
      induction n using Nat.strong_induction_on with
      | _ n ih =>
        rcases Nat.lt_or_ge n q with hn | hn
        · exact hx n hn
        · obtain ⟨m, hm⟩ : ∃ m, n = q + m := ⟨n - q, by omega⟩
          subst hm
          have hstep : (T ^ (q + m)) x = (T ^ m) ((T ^ q) x) := by
            rw [show q + m = m + q from by omega, pow_add]
            rfl
          have hterm : ∀ i : ℕ, (T ^ m) ((T ^ i) x) = (T ^ (m + i)) x := by
            intro i
            rw [pow_add]
            rfl
          have hsum : (T ^ m) ((T ^ q) x)
              = -∑ i ∈ Finset.range q, T.charpoly.coeff i • ((T ^ (m + i)) x) := by
            rw [hCH]
            simp only [LinearMap.neg_apply, LinearMap.sum_apply, LinearMap.smul_apply,
              map_neg, map_sum, map_smul]
            congr 1
            exact Finset.sum_congr rfl (fun i _ => by rw [hterm i])
          rw [hstep, hsum]
          simp only [map_neg, map_sum, map_smul]
          rw [Finset.sum_eq_zero]
          · simp
          · intro i hi
            have hiq : i < q := Finset.mem_range.mp hi
            have hlt : m + i < q + m := by omega
            rw [ih (m + i) hlt]
            simp
    exact hobs x key
  · intro h x hx
    exact h x (fun i _ => hx i)

/-- **B.12 的秩形式**：可观测 $\iff$ 观测矩阵（的算子形式）满秩 $=q=\dim E$。 -/
theorem observable_iff_rank_krylov (T : E →ₗ[K] E) (D : E →ₗ[K] F) :
    Observable T D ↔
      Module.finrank K ↥(LinearMap.range (krylovMap T D)) = Module.finrank K E := by
  rw [observable_iff_krylov]
  constructor
  · intro h
    have hker : LinearMap.ker (krylovMap T D) = ⊥ := by
      rw [Submodule.eq_bot_iff]
      intro x hx
      by_contra hx0
      exact hx0 (h x (fun i hi => by
        have h0 : krylovMap T D x = 0 := hx
        have := congrFun h0 ⟨i, hi⟩
        simpa using this))
    have hrn := LinearMap.finrank_range_add_finrank_ker (krylovMap T D)
    rw [hker, finrank_bot, add_zero] at hrn
    rw [hrn]
  · intro hrank
    have hrn := LinearMap.finrank_range_add_finrank_ker (krylovMap T D)
    have hker0 : Module.finrank K ↥(LinearMap.ker (krylovMap T D)) = 0 := by omega
    intro x hx
    by_contra hx0
    have hmem : x ∈ LinearMap.ker (krylovMap T D) := by
      rw [LinearMap.mem_ker]
      ext i
      simpa using hx (i : ℕ) i.isLt
    have hspan : Submodule.span K {x} ≤ LinearMap.ker (krylovMap T D) := by
      rw [Submodule.span_singleton_le_iff_mem]
      exact hmem
    have h1 : Module.finrank K ↥(Submodule.span K {x}) = 1 := finrank_span_singleton hx0
    have h2 := Submodule.finrank_mono hspan
    omega

end
