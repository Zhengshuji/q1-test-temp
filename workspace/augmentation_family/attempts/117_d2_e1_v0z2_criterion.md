# $d=2,e=1$：全坏的真正条件是 $V_0Z_2=0$（$U_0Z_1=0$）

> 2026-11-08。解释 116 的边界：753 全坏、1081/1327/1491 好——差别在 $V_0Z_2$。
> 证明"$V_0Z_2=0\Rightarrow$ 全坏"；反方向（$V_0Z_2\ne0\Rightarrow$ 好）在三个实例上验证，
> 作为猜想。这把受限全坏定理的 $U_0=0$ 假设**加细**为 $V_0Z_2=0$。

## 目标

对 $k=3,q=3,\omega=2,d=2$（故 $\operatorname{rank}Z_2=2$，$\ker Z_2=\operatorname{span}\{\ell\}$ 一维），
$e=1$，刻画"每个可容许压缩点都坏"的充要条件。

## 设想与理由

* 116 的数据：753 的 $V_0=2U_0$ 且 $Z_1=0$，故 $V_0Z_2=0$；它全坏。
  1081/1327/1491 的 $U_0Z_1\ne0$，故 $V_0Z_2=-U_0Z_1\ne0$；它们有好点。
* 机制：兼容的 $y$ 满足 $yZ_2=0$，即 $y\in\ker Z_2=\operatorname{span}\{\ell\}$。于是 $H_A$ 的行
  $V_0,y_1,y_2$ 全在 $\operatorname{span}\{V_0,\ell\}$ 里。
  若 $V_0Z_2=0$，则 $V_0\in\operatorname{span}\{\ell\}$，所有行在同一线里；
  $\lambda=0$ 处 $P(0)=-H_A$ 秩 $\le1$，全坏。
* 若 $V_0Z_2\ne0$，则 $V_0\notin\operatorname{span}\{\ell\}$；$\lambda=0$ 处 $P(0)$ 的顶行 $V_0$
  与底行（$\in\operatorname{span}\{\ell\}$）独立，秩 2；好点可能出现。

## 做法

**关键恒等式**：由 $NZ_1+ANZ_2=0$ 左乘 $L_0$，得
$$U_0Z_1+V_0Z_2=0\qquad\Longrightarrow\qquad V_0Z_2=0\iff U_0Z_1=0.$$

**命题（充分方向）**：若 $V_0Z_2=0$，则每个可容许压缩点都坏。

*证明*：$V_0Z_2=0\Rightarrow V_0\in\ker(\cdot Z_2)=\operatorname{span}\{\ell\}$。
兼容 $y_iZ_2=0\Rightarrow y_i\in\operatorname{span}\{\ell\}$。故 $H_A$ 的三行全在 $\operatorname{span}\{\ell\}$；
$\lambda=0$ 处 $P(0)=-H_A$ 秩 $\le1<2$。$\square$

**反方向（三实例验证）**：$V_0Z_2\ne0$ 时，三个实例都有好点并能 lift：

| seed | $V_0Z_2$ | 好坏 |
|---|---|---|
| 753 | $(0,0)$ | 全坏（4/4） |
| 1081 | $(1,0)$ | 好（1/1），lift |
| 1327 | $(0,1)$ | 好（1/1），lift |
| 1491 | $(0,-1)$ | 好（1/1），lift |

（与 116 的表一致。）

## 进展

* 充分方向已证（一行）。
* 反方向在 3 个实例上验证；没有一般证明。
* 这把 110 的受限定理（$U_0=0\Rightarrow$ 全坏）加细为 $V_0Z_2=0$：
  $U_0=0\Rightarrow V_0Z_2=0$；但 753 说明 $U_0\ne0$ 也可能 $V_0Z_2=0$ 而全坏。

## 最终结论

* $d=2,e=1$ 时，**$V_0Z_2=0$（$\iff U_0Z_1=0$）是"全坏"的充分条件**；
  在三个 $V_0Z_2\ne0$ 的实例上，"好"出现。
* 猜想（**未证**）：$V_0Z_2\ne0\Rightarrow$ 存在好点。若成立，则全坏的充要条件就是 $V_0Z_2=0$。
* 这把"$U_0=0$ 全坏"的边界说清楚了：真正起作用的是 $V_0Z_2$，不是 $U_0$ 本身。

## 放弃原因

* 反方向没有一般证明；只有三个实例的显式好点 + lift。
* 只处理 $d=2$（$\operatorname{rank}Z_2=2$）、$k=3,e=1$；$d\ge2$ 但 $\operatorname{rank}Z_2<2$ 的情形未做。

## 残留价值

* 一个干净的充分条件与一个可检验的猜想；直接解释 116 的边界。
* 把受限全坏定理的假设从 $U_0=0$ 加细到 $V_0Z_2=0$。
* 为下一步（证明反方向，或找 $V_0Z_2\ne0$ 但全坏的反例）给出明确目标。

## 相关文件

* [attempts/116](116_k3_e_positive.md)（$e=1$ 表）
* [attempts/110](110_d2_all_bad_example.md)（$U_0=0$ 受限全坏）
* [attempts/113](113_projective_theorem_corrected.md)（$\widetilde E_S$ 与 lifted incidence）
* [tools/verification/incidence_table.py](../../../tools/verification/incidence_table.py)

## 状态

* 充分方向：**[已证-纸面]**。
* 反方向：**[精确验证 3 实例]**（猜想，未证）。
* 未做：一般反方向；$\operatorname{rank}Z_2<2$ 的 $d=2$ 情形；$k>3$。
