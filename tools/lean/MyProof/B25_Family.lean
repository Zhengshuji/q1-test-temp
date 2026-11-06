import Mathlib
import MyProof.F2_B29_B25

/-!
# B.25：公共根 $\Rightarrow$ gcd 在该点为零（进而 gcd 不是非零常数）

"极大子式 gcd 是非零常数 $\iff$ 无公共根"里的一支，用**整除**证（不需要 Bézout）：

$$p(z)=q(z)=0\ \Longrightarrow\ (\mathrm X-z)\mid p,\ q\ \Longrightarrow\ (\mathrm X-z)\mid\gcd(p,q)
\ \Longrightarrow\ \gcd(p,q)(z)=0 .$$

逆否即"$\gcd$ 恒不为零 $\Rightarrow$ 无公共根"，也就是 $(5b)$ 成立的那一支。
另一支（无公共根 $\Rightarrow$ gcd 是单位）需要 Bézout 与 `gcd`/`EuclideanDomain.gcd` 的桥接，尚未写入。
-/

noncomputable section

open Polynomial

namespace B25

variable {K : Type*} [Field K] [DecidableEq K]

/-- **公共根 $\Rightarrow$ gcd 在该点为零**（B.25 判据的一支）。 -/
theorem gcd_eval_eq_zero_of_common_root {p q : K[X]} {z : K}
    (hpz : p.eval z = 0) (hqz : q.eval z = 0) : (gcd p q).eval z = 0 := by
  have h1 : (Polynomial.X - Polynomial.C z) ∣ p := Polynomial.dvd_iff_isRoot.mpr hpz
  have h2 : (Polynomial.X - Polynomial.C z) ∣ q := Polynomial.dvd_iff_isRoot.mpr hqz
  have h3 : (Polynomial.X - Polynomial.C z) ∣ gcd p q := dvd_gcd h1 h2
  obtain ⟨s, hs⟩ := h3
  have hev : (gcd p q).eval z = (Polynomial.X - Polynomial.C z).eval z * s.eval z := by
    rw [hs, Polynomial.eval_mul]
  rw [hev]
  simp

/-- **gcd 是恒非零 $\Rightarrow$ 无公共根**（即 $(5b)$ 的那一支的抽象形式）。 -/
theorem no_common_root_of_gcd_ne_zero {p q : K[X]} {z : K}
    (h : (gcd p q).eval z ≠ 0) : ¬ (p.eval z = 0 ∧ q.eval z = 0) := by
  rintro ⟨hpz, hqz⟩
  exact h (gcd_eval_eq_zero_of_common_root hpz hqz)

/-- **无公共根 $\Rightarrow$ gcd 是常数**（$K$ 代数闭，$p\ne0$）。 -/
theorem gcd_is_const_of_no_common_root {p q : K[X]} (hp : p ≠ 0) [IsAlgClosed K]
    (h : ¬ ∃ z : K, p.eval z = 0 ∧ q.eval z = 0) : (gcd p q).natDegree = 0 := by
  classical
  obtain ⟨r, hr⟩ := gcd_dvd_left p q
  have hg0 : gcd p q ≠ 0 := by
    rintro h0
    rw [h0, zero_mul] at hr
    exact hp hr
  obtain ⟨s, hs⟩ := gcd_dvd_right p q
  by_contra hne
  obtain ⟨z, hz⟩ := exists_eval_eq_zero_iff hg0 |>.mpr (Nat.pos_of_ne_zero hne)
  have hpz : p.eval z = 0 := by rw [hr, Polynomial.eval_mul, hz, zero_mul]
  have hqz : q.eval z = 0 := by rw [hs, Polynomial.eval_mul, hz, zero_mul]
  exact h ⟨z, hpz, hqz⟩

/-- **B.25 的二元判据（双向）**：无公共根 $\iff$ gcd 是非零常数。 -/
theorem no_common_root_iff_gcd_const {p q : K[X]} (hp : p ≠ 0) (_hq : q ≠ 0)
    [IsAlgClosed K] :
    (¬ ∃ z : K, p.eval z = 0 ∧ q.eval z = 0)
      ↔ ∃ c : K, c ≠ 0 ∧ gcd p q = Polynomial.C c := by
  classical
  constructor
  · intro h
    have hdeg := gcd_is_const_of_no_common_root (q := q) hp h
    obtain ⟨r, hr⟩ := gcd_dvd_left p q
    have hg0 : gcd p q ≠ 0 := by
      rintro h0
      rw [h0, zero_mul] at hr
      exact hp hr
    refine ⟨(gcd p q).coeff 0, ?_, Polynomial.eq_C_of_natDegree_eq_zero hdeg⟩
    rintro h0
    exact hg0 (by rw [Polynomial.eq_C_of_natDegree_eq_zero hdeg, h0, map_zero])
  · rintro ⟨c, hc, h⟩ ⟨z, hpz, hqz⟩
    have hz := gcd_eval_eq_zero_of_common_root hpz hqz
    rw [h, Polynomial.eval_C] at hz
    exact hc hz

end B25

end
