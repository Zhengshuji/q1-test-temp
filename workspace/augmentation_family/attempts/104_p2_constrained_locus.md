# $k=3,\omega=2,q=3$ 的 $\mathbb P^2$ 约束轨迹：首个正维全坏例子

> 2026-11-08。落实专家 51 号答复的"具体实验"：$k=3,\omega=2,q=3$ 的精确分量分析。
> 实例来自随机生成器（`qmin_scan_pr.make_instance(7,2,1,179)`）；工具在 `workspace/_scratch/`（未入 git）。

## 目标

专家 51 号答复建议：**先做 $k=3,\omega=2,q=3$ 的 $\mathbb P^2$ 精确分量分析**——admissibility、
compatibility 矩阵的秩分层、$E+X_S=S$、逐分量 generic determinant divisor；再写
$k=\omega+1$ 的投影约束定理。本文件记录第一个正维例子。

## 设想与理由

* 专家 51 号答复：先做 $k=3,\omega=2,q=3$ 的 $\mathbb P^2$ 分量分析；不要先分类全部分量，
  先在 incidence 空间上按兼容秩分层。
* 找"正维"可容许轨迹：若 $U_0=0$（$E=0$）且 $Z_1=0$，兼容条件退化为对 $y$ 的一个线性方程；
  $F_0$ 只给 $\sigma$ 一个线性条件，轨迹可能是 $\mathbb P^1$。
* 若 $V_0$ 本身落在兼容核方向里，则 $\lambda_0=0$ 处整族掉秩——这是最便宜的"公共 $\lambda_0$"结构。

## 做法

* 用 `qmin_scan_pr.make_instance(7,2,1,179)` 生成实例；算 $N_K,U_0,V_0,Z_1,Z_2$（$K$-坐标）。
* 枚举 $\sigma=(a,-4b,b)$（即 $\sigma\cdot V_0=0$），对每个 $S=\ker\sigma$ 取基 $B$；
  兼容条件 $y_1=0$，构造 $H=[0;x_1;x_2]$、$H_A=[V_0;y_1;y_2]$，检验 $\operatorname{rank}$ 与 $2$-子式 gcd。
* 一般点用 $\lambda_0=0$ 的秩论证；例外点用纤维搜索。

## 实例

$n=7$、$p=2$、$r=1$、$q=3$；由 `make_instance(7,2,1,179)` 生成。计算得

$$k=3,\qquad d=\dim\ker T=1,\qquad
U_0=L_0N_K=(0,0,0),\qquad V_0=L_0AN_K=(0,-1,-4),$$
$$Z_1=0,\qquad Z_2=e_1=(1,0,0)\quad(\text{K-坐标}).$$

（$E=0$、$F_0=\langle V_0\rangle$；$V_0$ 的第一坐标为 $0$，这是关键。）

## 进展

**1. 可容许轨迹是 $\mathbb P^1$。** $E=0$，故只需 $F_0\subseteq S$，即 $\sigma\cdot V_0=0$：
$$\sigma=(\sigma_1,\sigma_2,\sigma_3),\qquad -\sigma_2-4\sigma_3=0
\iff \sigma\propto(a,-4b,b),$$
即 $\mathbb P^2$ 中的一条**射影直线**（不是有限个点）。

**2. 兼容对与 $X_S$。** $Z_1=0$、$Z_2=e_1$，故兼容条件为 $y_1=0$；对任意 $x\in S$ 都可取
$y\in S\cap\{y_1=0\}$，所以 $X_S=S$，$E+X_S=S$ 自动。于是**整条 $\mathbb P^1$ 都可容许**。

**3. 一般点全坏（证明）。** 设 $S\ne\{y_1=0\}$（即 $\sigma\not\propto(1,0,0)$）。则
$S\cap\{y_1=0\}$ 是 $S$ 中的一条线；又 $V_0\in S$ 且 $(V_0)_1=0$，故
$$S\cap\{y_1=0\}=\langle V_0\rangle.$$
于是每个兼容的 $y_i$ 都是 $V_0$ 的倍数。在 $\lambda_0=0$ 处，铅笔
$$\lambda H-H_A=\begin{pmatrix}-V_0\\-y_1\\-y_2\end{pmatrix}$$
的三行全在 $\langle V_0\rangle$ 里，秩 $\le1<2=\omega$。**故一般点必坏**（公共 $\lambda_0=0$）。

**4. 例外点 $\sigma=(1,0,0)$。** 此时 $S=\{y_1=0\}$，$S\cap\{y_1=0\}=S$（2 维），上面的
"$y_i\parallel V_0$"不再成立；$\lambda_0=0$ 的论证失效。对 16 个采样 $\sigma$（含该点）逐个在纤维里
搜索，**全部为坏**；但例外点尚未证明，只算精确验证。

**5. 采样。** 16 个 $\sigma=(a,-4b,b)$（$a,b\in\{-3,\dots,3\}$，归一化）全部为坏；
每个 $\sigma$ 在纤维里试了 $x$ 的小网格 + $y$ 的 kernel 方向。样本量不大，只作**发现**用。

## 最终结论

* 找到了一个 $k=3,\omega=2,q=3$ 的**正维（$\mathbb P^1$）可容许轨迹**，其中一般点由**公共 $\lambda_0=0$**
  证明全坏；这比 n=5 的两点例子更接近专家所说的"投影约束定理"。
* 例外点 $\sigma=(1,0,0)$ 仍开放（采样全坏，但未证明）；需要单独的论证或 generic gcd。
* **不是阶结论**：这只是 $q=3,\omega=2$ 的层；$\omega=1$ 层与 $q=2$ 仍可能可行（n=5 的教训）。

## 放弃原因

* 例外点的证明没做完；$\mathbb P^1$ 上的 generic determinant divisor（在 $\mathbb C(t)[\lambda]$ 上）还没算。
* 没有检查 $\omega=1$ / $q=2$，所以不能声称 $q_{\min}$。

## 残留价值

* 一个可复用的"公共 $\lambda_0$"结构：**若 $V_0$ 落在兼容核方向的交里，则 $\lambda_0$ 处整族掉秩**。
  这给出 $k=\omega+1$ 投影定理的一个可证明特例。
* 第一个正维约束例子；可用来检验"$\rho$ 分层 + generic gcd"的模板。
* 实例数据（$U_0,V_0,Z_1,Z_2$）与脚本可直接复用。

## 相关文件

* `workspace/_scratch/scan_k3_d1.py`（找实例）
* `workspace/_scratch/p2_seed4.py`（P^2 枚举与纤维搜索；未入 git）
* [workspace/ROADMAP.md](../../ROADMAP.md) §5（专家 51 号答复的优先级）
* [proof/B.24/README.md](../../../proof/B.24/README.md)（块判据、$q=\omega+1$ 判据）

## 状态

* 一般点：**[已证-纸面]**（$\lambda_0=0$ 的秩掉落）。
* 例外点：**[精确验证]**（采样全坏）；证明未给。
* 层结论：$q=3,\omega=2$ 的 $\mathbb P^1$ 上一般点坏；**不是阶结论**。
