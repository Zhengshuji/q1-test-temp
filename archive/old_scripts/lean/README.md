# scripts/lean — 命题 q 的 Lean 4 形式化

> **状态**：✅ 8 条基础事实**全部机器验证通过**（`lake build` 零 error；有少量 linter warning）
>
> ⚠️ **更新（2026-10-21）**：本文件 §4 只列了最早的一批 8 条定理。当前工程已扩展到
> 70+ 条（含 `Theorems/UpperBound.lean` 的 (5b) 上界）；完整列表以
> `~/WorkSpace/lean4/MyProof` 的源码和 `lake build` 输出为准。
> 本次归档说明见 [`../../archive/2025-10_旧工作/proof/5b_upper_bound/`](../../archive/2025-10_旧工作/proof/5b_upper_bound/README.md)。

---

## 1. 项目结构（在 WSL 里）

形式化库作为 **mathlib4 项目内的正式 lake 库** 存在：

```
~/tools/mathlib4/
├── lakefile.lean          ← 末尾追加了一行：lean_lib QProof
├── QProof.lean            ← 库根：module / import QProof.Foundations
└── QProof/
    └── Foundations.lean   ← 全部定理（本目录下的 Foundations.lean 是其副本）
```

**为什么放在 mathlib4 里**：VS Code 需要 lake 项目提供 `Mathlib` 的 search path ✓
（放在 `Test/` 里会报 `unknown module prefix 'Mathlib'` ✗ —— 因为它不属于任何声明的库 ✗）

---

## 2. 如何用 VS Code 查看

1. VS Code → **WSL 远程**连接
2. **打开文件夹 `/home/zsj/tools/mathlib4`**（不是打开单个文件 ✗）
3. 打开 `QProof/Foundations.lean` ✓
4. Lean 扩展会读 `lakefile.lean` + `lean-toolchain` 自动配置 ✓

---

## 3. 如何从命令行构建

```bash
export PATH="$HOME/.elan/bin:$PATH"     # lake 不在非登录 shell 的 PATH 里
cd ~/tools/mathlib4
lake build QProof
```

**期望输出**：
```
✔ [9040/9042] Built QProof.Foundations
✔ [9041/9042] Built QProof
Build completed successfully (9042 jobs).
```

---

## 4. 已机器验证的定理（8 条）

| # | 定理 | 内容 | 在本项目中的作用 |
|---|---|---|---|
| **F1** | `F1_rank_nullity` | $\dim(\operatorname{range}f)+\dim(\ker f)=\dim V$ | 一切"秩等式"论证的基础 |
| **F3** | `F3_dim_sup_inf` | $\dim(P\sqcup Q)+\dim(P\sqcap Q)=\dim P+\dim Q$ | T5a 的核心工具 |
| **F4** | `F4_inf_ne_bot_iff` | $P\sqcap Q\ne\bot\iff\dim(P\sqcap Q)\ne0$ | T5a 的判定形式 |
| **F4′** | `F4'_sup_lt_of_inf_ne_bot` | $P\sqcap Q\ne\bot\Longrightarrow\dim(P\sqcup Q)<\dim P+\dim Q$ | T5a 的"秩下降"方向 |
| — | `finrank_top_eq` | $\dim\top=\dim V$ | 辅助 |
| **F5** | `F5_range_eq_top_iff` | $\operatorname{range}f=\top\iff\dim(\operatorname{range}f)=\dim W$ | T6 的基础 |
| — | `T5a_core` | $\dim(\operatorname{range}f)<\dim W\iff(\operatorname{range}f)^{\circ}\ne\bot$ | T5a 的核心步骤 |
| **🎯 T5a** | `T5a` | $\dim(\operatorname{range}(X\circ N))<\dim W\iff\exists0\ne y,\ X^*y\in(\ker B)^{\circ}$ | **项目最核心引理** |

**T5a 的语句**（注意右端用 **`B.ker`**，从而真正用到假设 `hN : range N = ker B` ✓）：
```lean
theorem T5a (X : V →ₗ[K] W) (B : V →ₗ[K] G) (N : D →ₗ[K] V)
    (hN : N.range = B.ker) ... :
    Module.finrank K ↥(X.comp N).range < Module.finrank K W ↔
      ∃ y : Module.Dual K W, y ≠ 0 ∧ X.dualMap y ∈ B.ker.dualAnnihilator
```

---

## 5. 待办

| # | 目标 | 所需 |
|---|---|---|
| 1 | **T2**：$(\text{S})\iff\operatorname{rank}(\lambda H-F)=\operatorname{rank}H$ | F1 + 矩阵秩 |
| 2 | **T5′**：$(\lambda I-\Lambda)H=\lambda H-F$ | 纯矩阵代数 |
| 3 | **T6**：$\operatorname{rank}H=q_0\Rightarrow(\text{S})$ 失败 | F5 + 特征向量 |
| 4 | D1/D2（子式次数 / $k{=}1$ 仿射） | 多项式次数（较重） |

---

## 6. ⚠️ 踩过的坑（详见 [`../../CLAUDE.md`](../../CLAUDE.md) §6.1–6.2）

| # | 坑 | 解法 |
|---|---|---|
| 1 | `Set-Content -Encoding UTF8` 加 BOM ⟹ Lean 报 "expected token" | 必须用 `UTF8Encoding($false)` |
| 2 | 模块名易错（`RankNullity` 在 `Dimension/` 下） | 直接 `import Mathlib` |
| 3 | `$?` / `${PIPESTATUS}` 经 PowerShell 会碎 | 写 `/tmp/out.txt` 再 grep |
| 4 | 项目路径含中文 ⟹ bash 里易碎 | ASCII 中转目录 `C:\Users\26074\leanwork\` |
| 5 | `lake` 不在非登录 shell 的 PATH 里 | `export PATH="$HOME/.elan/bin:$PATH"` |
| 6 | 独立 lake 项目 + `require mathlib from` 会从 GitHub 拉依赖 | 用项目内 `lean_lib` 声明 |
| 7 | `lean_lib Foo` 需要库根 `Foo.lean` | 建 `Foo.lean`（内容 `import Foo.Bar`）|
| 8 | mathlib4 要求 `module` 头（`requiresModuleSystem`） | 文件首行写 `module` |

---

## 7. 🆕 `DotVecMul.lean`（2026-10-22，已 lake build 通过）

为 [proof/S](../../archive/2025-10_旧工作/proof/S_维数下界定理_2026-10-21.md) §1.5 的代数核心提供机器验证：

```lean
public theorem dotProduct_vecMul_eq (v : m → K) (A : Matrix m n K) (w : n → K) :
    dotProduct (v ᵥ* A) w = dotProduct v (A *ᵥ w)

public theorem orthogonal_iff (v : m → K) (A : Matrix m n K) (w : n → K) :
    dotProduct v (A *ᵥ w) = 0 ↔ dotProduct (v ᵥ* A) w = 0
```

构建结果（WSL，2026-10-22）：

```
✔ [9054/9054] Built MyProof.DotVecMul (4.0s)
Build completed successfully (9054 jobs).
#check @QProof.dotProduct_vecMul_eq  ✓
#check @QProof.orthogonal_iff        ✓
```

用途：把「A'w ⟂ A」与「w ⟂ A A'」合法互换——§1.5「非饱和 ⟹ (L-1) 失效」的唯一代数步骤。

⚠️ Lean 只验证了这个恒等式；§1.5 的其余部分（正交补维数、与 lift 结合）仍是纸面推理。

---

## 8. 🆕 `RankDrop.lean`（2026-10-22，已 lake build 通过）

为 [proof/S](../../archive/2025-10_旧工作/proof/S_维数下界定理_2026-10-21.md) §5.1d（T2）的**秩下降**提供机器验证：

```lean
public theorem finrank_range_comp_lt
    (f : V →ₗ[K] V) (A : Submodule K V)
    (hA : ∀ x ∈ A, f x ∈ A)
    (hker : ∃ v ∈ A, v ≠ 0 ∧ f v = 0) :
    Module.finrank K (LinearMap.range (f.comp A.subtype)) < Module.finrank K A
```

证明：把 `f` 限制到 `A`（`g := f.comp A.subtype`），核非平凡 ⟹ `finrank(ker g) ≥ 1`，
由秩-零化度 `finrank(range g) + finrank(ker g) = finrank A` 得严格小于。

构建结果（WSL，2026-10-22）：

```
✔ [9054/9054] Built MyProof.RankDrop
Build completed successfully (9054 jobs).
#check @QProof.finrank_range_comp_lt  ✓
```

用途：取 `f = λ₀ • 1 - Λ`、`A` = 铅笔行空间，即得「特征向量落在 `A` 里 ⟹ 铅笔降秩」。

⚠️ 这验证的是**秩下降这一步**；T2 还需要的「$\Lambda_{\mathcal A}$ 在 $\mathbb{C}$ 上有特征值」
由 mathlib 的 `Module.End.exists_eigenvalue` 提供（已 `#check` 确认存在），但**尚未组装**。

---

## 9. 🆕 `EigenRankDrop.lean`（2026-10-22，已 lake build 通过）

**T2 的 (iii)+(iv) 完整组装**：

```lean
public theorem exists_smul_sub_finrank_lt
    (f : V →ₗ[K] V) (A : Submodule K V)
    (hA : ∀ x ∈ A, f x ∈ A) (hne : A ≠ ⊥) :
    ∃ μ : K,
      Module.finrank K (LinearMap.range ((μ • (1 : V →ₗ[K] V) - f).comp A.subtype))
        < Module.finrank K A
```

**证明**：把 `f` 限制到 `A` 得 `T : A →ₗ A`；`[IsAlgClosed K]` 下
`Module.End.exists_eigenvalue T` 给出 μ 与 eigenspace ≠ ⊥；取非零 `x` 得 `f x = μ • x`；
最后套 `RankDrop.finrank_range_comp_lt`（取 `g = μ • 1 - f`，`g x = 0`）。

构建结果（WSL，2026-10-22）：

```
✔ Build completed successfully (9055 jobs).
#check @QProof.exists_smul_sub_finrank_lt  ✓
```

取 `f = Λ_{\mathcal A}`、`A` = 铅笔行空间、`K = ℂ`，即得

$$\exists\lambda_0:\ \operatorname{rank}(\lambda_0 M-F)<\rho\ \Longrightarrow\ (b)\ \text{必败}$$

⚠️ 仍未形式化的：$\Lambda_{\mathcal A}$ 的**良定义性**（需要 $\mathcal A\cap S=0$ 的推理）
与矩阵/行空间的翻译。

---

## 10. 🆕 `WellDefined.lean`（2026-10-22，已 lake build 通过）

**T2 的 (i)：$\Lambda_{\mathcal A}$ 良定义性的抽象核心**：

```lean
public theorem apply_eq_of_map_eq_of_disjoint
    (M T : V →ₗ[K] W) (A S : Submodule K W)
    (hdisj : A ⊓ S = ⊥)
    (hker : ∀ x : V, M x = 0 → T x ∈ S)
    {x y : V} (hxA : T x ∈ A) (hyA : T y ∈ A) (hxy : M x = M y) :
    T x = T y
```

**证明**：$T x-T y=T(x-y)\in\mathcal A$（因 $Tx,Ty\in\mathcal A$）；$M(x-y)=Mx-My=0$
⟹ $T(x-y)\in S$；故 $Tx-Ty\in\mathcal A\sqcap S=\bot$ ⟹ $Tx=Ty$。

构建结果：

```
✔ [9054/9054] Built MyProof.WellDefined (4.5s)
Build completed successfully (9054 jobs).
#check @QProof.apply_eq_of_map_eq_of_disjoint  ✓
```

取 $M:\ell\mapsto\ell N$、$T:\ell\mapsto\ell AN$、$S=\operatorname{row}(R_0)$，
即得「$\ell_1N=\ell_2N\Rightarrow\ell_1AN=\ell_2AN$」（当 $\mathcal A\cap S=0$）。

---

## 11. T2 的形式化状态总表

| 步骤 | Lean 定理 | 状态 |
|---|---|---|
| (i) 良定义 | `WellDefined.apply_eq_of_map_eq_of_disjoint` | ✅ |
| (ii) $F=\Lambda_{\mathcal A}M$ | — | ⏸ 需矩阵翻译 |
| (iii)+(iv) 特征值 ⟹ 降秩 | `EigenRankDrop.exists_smul_sub_finrank_lt` | ✅ |
| 组装到具体 $(M,F,\rho)$ | — | ⏸ 需矩阵/行空间翻译 |

$$\Longrightarrow\ \textbf{T2 的三个数学步骤都已形式化};\ \text{只差"矩阵翻译"这层工程}$$

---

## 12. 🆕 `RowFamily.lean`（2026-10-22，已 lake build 通过）— F3

**T2 的行族形式**（消掉矩阵翻译）：

```lean
public theorem exists_smul_sub_finrank_span_lt
    (v : ι → V) (f : V →ₗ[K] V)
    (hA : ∀ x ∈ Submodule.span K (Set.range v), f x ∈ Submodule.span K (Set.range v))
    (hne : Submodule.span K (Set.range v) ≠ ⊥) :
    ∃ μ : K, Module.finrank K
        (Submodule.span K (Set.range (fun i => (μ • 1 - f) (v i))))
      < Module.finrank K (Submodule.span K (Set.range v))
```

**意义**：把"矩阵的行"换成"族 $v : ι \to V$"、行空间换成 `span (range v)`、秩换成 `finrank`。
取 $v$ = $M$ 的行、$f = \Lambda_{\mathcal A}$，即得 **$\exists\lambda_0:\operatorname{rank}(\lambda_0M-F)<\operatorname{rank}M$**。

构建：`✔ Built MyProof.RowFamily (4.7s)`，`#check` ✓。
**注意**：结论对任意指标类型 $ι$ 成立（不需要有限性）。

---

## 13. ⏳ F4（(L-2) 的维数引理）的**精确卡点**

要证：$\varphi: U\to V$ 满射、$T\le V$ ⟹ $\dim\varphi^{-1}(T)=\dim T+\dim\ker\varphi$。

- 已有：`LinearMap.finrank_range_add_finrank_ker`、`LinearMap.ker_comp` ✓
- **缺**：`comap` 在**子类型**（inclusion）下的 finrank 保持引理——即
  `finrank (Submodule.comap A.subtype S) = finrank S`。
  mathlib 里没有现成名字（试过 `Submodule.finrank_comap*`、`Submodule.comap_subtype*` 均不存在）。

**绕过方案**：显式构造 `ker ψ ≃ₗ ker φ`（`x ↦ x.1`），用 `LinearEquiv.finrank_eq`。
这是纯工程，~30 行——留给下次。

---

## 14. 🆕 `DimIdentity.lean`（2026-10-22，已 lake build 通过）

为"维数恒等式"与 lift 的代数恒等式提供机器验证：

```lean
public theorem finrank_comap_eq_add (f : U →ₗ[K] V) (W : Submodule K V) :
    Module.finrank K ↥(W.comap f)
      = Module.finrank K ↥(LinearMap.ker f) + Module.finrank K ↥(W ⊓ LinearMap.range f)

public theorem mul_assoc_lift (L : Matrix q n K) (A : Matrix n n K) (N : Matrix n d K)
    (A' : Matrix d d K) (R0 : Matrix n d K) (h : A * N = N * A' + R0) :
    (L * A) * N = (L * N) * A' + L * R0
```

构建结果：

```
✔ [9054/9054] Built MyProof.DimIdentity (4.2s)
Build completed successfully (9054 jobs).
#check @QProof.finrank_comap_eq_add  ✓
#check @QProof.mul_assoc_lift        ✓
```

**用途**：
- 第一条是 [proof/S](../../archive/2025-10_旧工作/proof/S_维数下界定理_2026-10-21.md) §2 维数恒等式的**引擎**
  （$\ell\mapsto\ell N$ 限制在原像上的核-像分解）；
- 第二条是 §1.2 与 §5.1d 里 $\ell AN=(\ell N)A'+\ell R_0$ 的矩阵形式。

**⚠️ 仍未形式化**：维数恒等式的**项目特定**部分（$\ker\cap V_{\mathcal A}$ 的维数 $=(n-d-p)+|\mathcal A\cap S|$，
用到 $S'=S$）、可行性判据、$(\mathrm{L\text{-}1})\iff$ 饱和、以及全部反例（后者由精确有理数计算验证）。

---

## 15. 🆕 `Closure.lean`（2026-10-22，已 lake build 通过）

修正闭式 $q_{\min}=\min(d+1-p,\dim V)+1$ 里**唯一的结构量** $V=\langle S\rangle_{A'}$：

```lean
public def closure (f : V →ₗ[K] V) (S : Submodule K V) : Submodule K V :=
  Submodule.span K (⋃ n : ℕ, (S.map (f ^ n) : Set V))

public theorem le_closure (f) (S) : S ≤ closure f S
public theorem closure_invariant (f) (S) : ∀ x ∈ closure f S, f x ∈ closure f S
public theorem closure_le_of_invariant (f) (S) (W) : S ≤ W → (∀ x ∈ W, f x ∈ W) → closure f S ≤ W
```

构建：`✔ [9054/9054] Built MyProof.Closure`，四条 `#check` 全过 ✓

**用途**：$V$ 出现在修正公式里 ⟹ 它的存在性/极小性现在有机器背书。

**坑**：`f^0` 下的 `Submodule.map 1 S = S` **不是** simp 引理，需显式 `ext`；`pow_succ'`（而非 `pow_succ`）才给出 $f^{n+1}=f\cdot f^n$。

---

## 16. 🆕 `Admissible.lean`（2026-10-22，已 lake build 通过）

admissibility 的推论链（[命题 B](../../record/LEMMA_B.md) 的踏脚石）：

```lean
public def Admissible (f : V →ₗ[K] V) (A S : Submodule K V) : Prop :=
  ∀ x ∈ A, f x ∈ A ⊔ S

public theorem map_sup_closure_le (f : V →ₗ[K] V) (A S : Submodule K V)
    (hadm : Admissible f A S) (hSV : S ≤ closure f S) :
    ∀ x ∈ A ⊔ closure f S, f x ∈ A ⊔ closure f S
```

**内容**：$\mathcal A+V$ 是 $f$-不变的（$V$ 是，且 $f(\mathcal A)\subseteq\mathcal A+S\subseteq\mathcal A+V$）。

构建：`✔ [9055/9055] Built MyProof.Admissible`，两条 `#check` 通过 ✓

**坑**：`Submodule.add_mem_sup` 要求两个加数分别落在**两个**子空间里；这里两个都在同一个 `A ⊔ closure` 里，
要用 `(A ⊔ closure f S).add_mem h1 h2`。

---

## 17. 🆕 `LowerBound.lean`（2026-10-23，已 lake build 通过）

**下界 $q\ge\dim V+1$ 的核心引理**——这一次是**机器验证的定理** ✓

```lean
public theorem closure_le_of_admissible (f : V →ₗ[K] V) (S A : Submodule K V)
    (hS : S ≤ A) (h : ∀ x ∈ A, f x ∈ A ⊔ S) : closure f S ≤ A

public theorem finrank_closure_le_of_admissible
    [FiniteDimensional K V] (f : V →ₗ[K] V) (S A : Submodule K V) (hS : S ≤ A)
    (h : ∀ x ∈ A, f x ∈ A ⊔ S) :
    Module.finrank K ↥(closure f S) ≤ Module.finrank K ↥A
```

构建：`✔ [9055/9055] Built MyProof.LowerBound`，两条 `#check` 通过 ✓

**内容**：

$$\mathcal A\ \text{admissible}\ (S\subseteq\mathcal A,\ \mathcal AA'\subseteq\mathcal A+S)\ \Longrightarrow\ V=\operatorname{closure}_{A'}(S)\subseteq\mathcal A\ \Longrightarrow\ \dim V\le\dim\mathcal A=\rho$$
$$\text{再接}\ q\ge\rho+1\ \Longrightarrow\ \boxed{q\ge\dim V+1}$$

**注意**：这一步**不需要** $(5b)$，也**不需要**任何构造——它是**无条件**的 ✓

**⚠️ 仍未形式化**：$\rho=\operatorname{rank}(\mathcal LN)=\dim\operatorname{row}(\mathcal LN)$ 这一定义等式（需要矩阵 rank 基础设施 ✗）；
以及 $(5a)\iff F=\Lambda M$（项目旧的 `Factor/ABridge` 模块覆盖了抽象版本 ✓）。

---

## 18. 🆕 `Lemma31.lean`（2026-10-23，已 lake build 通过）

**引理 3.1（商空间特征值）**——把"$B$ 的特征向量落在 $S^{\perp}$"约化到商 $V/S$：

```lean
public theorem quotient_eigen_of_eigen
    (A' N' : V →ₗ[K] V) (S : Submodule K V)
    (hAS : ∀ x ∈ S, A' x ∈ S) (hN : ∀ x, N' x ∈ S)
    (ξ : V) (hmem : ξ ∉ S) (lam : K) (h : (A' + N') ξ = lam • ξ) :
    ∃ m : V ⧸ S, m ≠ 0 ∧ Submodule.mapQ S S A' hAS m = lam • m
```

构建：`✔ [9054/9054] Built MyProof.Lemma31` ✓

**内容**：若 $N'$ 的值域含于 $S$、$A'$ 保持 $S$，则 $(A'+N')$ 的本征向量 $\xi\notin S$ 给出商映射 $\bar A'$ 的本征向量 $\pi(\xi)$。

**用途**：项目里 $B=A'+(\ell_iR_0)$，$N'=(\ell_iR_0)$ 的行都在 $S$ 中 ⟹
"$B$ 有特征向量 ⊥ $S$" ⟹ 该特征值必是 $\bar A'$ 的特征值 ✓（这正是 §3ter 的引理 3.1 ✓）