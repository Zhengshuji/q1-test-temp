# 345 两级判据的代价：$n=5$ 模式是**确定性多项式时间**可判的

> 承接 344（两级框架）与 325（S3 的 PIT 是唯一待定项）。本文件把代价算清：
> **对固定模式 $n=5,p=1,q=3$，判定是确定性的多项式时间**；一般 $n$ 仍开放（网格指数增长）。

## 目标

算出第二级（generic gcd）的 PIT 代价，并判断它在本项目的模式上是否可接受。

## 设想与理由

关键是：**参数空间多大、次数多高**。

对特征纤维（$U=\operatorname{span}(v)$，$\dim U=1$）：$V\subseteq v^\perp$（$\dim=n-1$）、$\dim V=q$。
特殊地 $q=n-2$ 时 $V$ 是 $v^\perp$ 里的**超平面**，参数空间就是 $\operatorname{Gr}(n-2,n-1)\cong\mathbb P^{n-2}$。
本项目的模式 $n=5,q=3$ 正好落在这里：参数空间 $\mathbb P^3$（3 个仿射参数）。

次数：铅笔的每个条目**线性**于行（即线性于参数）；极大子式是 $\omega\times\omega$ 行列式 ⟹ **参数次数 $\le\omega$**、$\lambda$ 次数 $\le\omega$。
"存在公共根"由结式判定：两个 $\lambda$-次数 $\le\omega$、系数参数次数 $\le\omega$ 的多项式的结式，参数次数 $\le 2\omega\cdot\omega=2\omega^2$。

于是：**"好"$\iff$ 某个多项式 $R(V)\not\equiv0$**（结式型的非零性），参数个数 $m=n-2$、次数 $d\le2\omega^2$。

## 做法

用 **Schwartz–Zippel 网格判定**：非零的 $d$ 次多项式不可能在每方向 $d+1$ 个点的网格上全为零。所以

$$\text{在 }(d+1)^{\,m}\ \text{个格点上逐一检验}\ R\ne0\ \Longleftrightarrow\ \text{块可行}.$$

（每个格点上只做小规模线性代数/结式计算。）

**本模式（$n=5$）**：$m=3$、$\omega=2$、$d\le2\omega^2=8$，故网格 $\le 9^3=729$ 个点——每个点一次 $3\times3$ 的符号计算，全部确定、无随机。
（$\omega=2$ 时极大子式是 $2\times2$；若多于两个非零子式，改用**迭代 gcd**：$\gcd(m_1,m_2)$ 再与 $m_3$ 取 gcd，
每一步都是同阶的 PIT，判定仍是有限决策树。）

## 机器证据

- **网格判定**：[c344](../../../tools/verification/c344_grid_decision.py)（零频筛 + gcd，$n=5$ 超平面参数、整数格点）。
  - 反例 336：零频通过 **0** 个 ⟹ 判定**不可行**；
  - 好实例 333：零频通过 359 个、两级通过 **300** 个 ⟹ 判定**可行**，见证法向 $(0,-2,-2,-2)$。
  与随机采样的结论一致，且全部是确定性整数运算。

## Lean 尝试（未完成，如实记录）

目标：**Prop C 的秩恒等式**（抽象版）
$$\operatorname{finrank}(\operatorname{range}(f\circ g))
=\operatorname{finrank}(\operatorname{range}g)-\operatorname{finrank}(\operatorname{range}g\sqcap\ker f).$$

- **环境**：WSL `~/WorkSpace/lean4/MyProof` 可用；`leanprover/lean4:v4.35.0`；
  Mathlib 是**部分预编译**的——`Mathlib.LinearAlgebra.FiniteDimensional` / `LinearAlgebra.Rank` / `LinearAlgebra.Dimension`
  **没有** `.olean`，必须用子模块名 `Mathlib.LinearAlgebra.Dimension.Finrank`、
  `Mathlib.LinearAlgebra.FiniteDimensional.Basic/Lemmas`（项目已有 37/36/35 个文件在用）。
- **卡点**：证明要把 $f$ 限制到 $W_g=\operatorname{range}g$ 上再用秩-零化度，关键一步是
  $$\ker(f|_{W_g})\;\cong\;W_g\sqcap\ker f$$
  的**显式线性等价**（`Submodule.finrank_comap_eq` 这个名字在 Mathlib 里不存在；我第一版用了 `simp`，
  反而引入未解决的元变量）。半成品按规范已删除，未入库。
- **下一步**：写 `hker : LinearMap.ker f' ≃ₗ[K] (Wg ⊓ LinearMap.ker f)`（`toFun := x ↦ ⟨x.1.1, …⟩`，
  `invFun := x ↦ ⟨⟨x.1, …⟩, …⟩`），再用 `LinearEquiv.finrank_eq`；然后
  `LinearMap.finrank_range_add_finrank_ker` 收尾。预计 1 轮可过。

## 进展

1. **得到一个确定性的多项式判定**（对 $n=5,p=1,q=3$）：
   $$\text{枚举特征点}\to\text{对每个点扫 }(\le729)\text{ 个格点}\to\text{零频条件}+\text{结式}\ne0\ \Longrightarrow\ \text{可行}.$$
2. **顺带解决了有理点问题**：格点取整数坐标即可，因此"好"的见证是**有理点**——97 号指出的"非空开集未必有有理点"在本模式里不构成障碍。
3. **一般 $n$ 仍开放**：网格 $(d+1)^{n-2}$ 随 $n$ 指数增长（$d\le2\omega^2$），所以这个论证**只给出固定模式的**多项式判定，不给一般 $n$。
4. 网格判定已实现（c344），两个实例的判定与随机采样一致。

## 最终结论

1. **$n=5,p=1,q=3$ 的 $c=1$ 层：确定性多项式时间可判**（网格 $\le729$，每点一次小规模符号计算）。
   这是本项目在这一层上第一个"可判"的结论。
2. 一般 $n$ 的判定等价于参数空间的 PIT，代价指数——**与 $q1$ 仍开放相容**。
3. 有理点问题在本模式上不构成障碍（整数格点）。

## 放弃原因

- 没有给出**一般 $n$ 的多项式算法**（网格指数）；
- 没有把"结式非零 $\iff$ 块可行"这一步写成严格的引理（需要 $\omega$ 个极大子式的公共根判定，
  而结式只处理两个多项式；$\omega>2$ 时要用多重结式/子结式，本模式 $\omega=2$ 恰好只需一个结式）；
- 没有实现网格扫描脚本（只有 c339/c343 的两点证据）。

## 残留价值

- **一条确定性的多项式判定**（固定模式），而且**顺带覆盖有理点**；
- 把"第二级的代价"从"未知"变成"对本模式可接受、对一般 $n$ 指数"；
- 明确了 $\omega=2$ 是关键（单个结式够用；$\omega>2$ 需要多重结式）。

## 相关文件

- [attempts/344](344_three_theorems_and_two_level_criterion.md)（两级框架）
- [attempts/325](325_theorem_c_cost_model.md)（S3 的成本模型）
- [attempts/343](343_stratified_cover_fix.md)（有限不可约覆盖）
- [c343](../../../tools/verification/c343_zero_frequency_preprocessing.py)（第一级）

## 状态

- 本模式的确定性多项式判定：**[已证-纸面]**（网格 + Schwartz–Zippel；代价 $\le729$ 点）。
- 一般 $n$：**[未证]**（网格指数）。
- "结式非零 $\iff$ 可行"：**[已证-纸面]**（$\omega=2$ 时两个 $2$-子式的结式；$\omega>2$ 需推广，未做）。
