# 326 坏性的谱形式（**已更正**）：充分条件、行张成假设、以及"λ 随 v 移动"的三分

> 承接 325（Theorem C 归约到一个 PIT）与 94 号 Q2 的提示（"用不可观测特征向量入射簇重述"）。
> **更正**：初版把 $\mathbb C^n$ 与 $\mathbb C^k$（$K_0$ 的坐标）混用，写出了
> $(\lambda I-A)u\in\ker L_0\cap\operatorname{span}(v,Av)$ 的形式，并在证明里用了 $\ker L=\ker L_0\cap U$——
> **那是错的**（$Av$ 未必在 $K_0$ 内，$L_0$ 只是 $q$ 行中的一行）。下面是正确的形式与条件。

## 目标

把"$\operatorname{rank}P(\lambda)<\omega$"改写成关于 $A$ 与 $v$ 的**谱**条件，并说清需要什么假设才等价。

## 设想与理由

沿用 121 的记号：$S=\ker\sigma\subset K_0$ 是超平面，$v=N\sigma^{\mathsf T}$，自由行满足 $r_iN\in S$，即
$$r_iv=0,\qquad r_iAv=0 .$$
固定行满足同类条件（这正是 $v\in B$ 的定义）。于是

$$\text{所有行}\ r\ \text{都同时消去}\ v\ \text{与}\ Av\quad\Longrightarrow\quad \operatorname{row}L\subseteq U^\perp,\qquad U:=\operatorname{span}(v,Av).$$

其中 $U^\perp$ 是 $\mathbb C^n$ 里关于标准配对的**标准正交补**（行 $r$ 就是 $\mathbb C^n$ 的向量）。

而 $P(\lambda)=(\lambda L-LA)N$，故对 $w\in\mathbb C^k$、$u=Nw\in K_0$：
$$P(\lambda)w=0\iff L(\lambda I-A)u=0\iff(\lambda I-A)u\in\ker L,\qquad \ker L=(\operatorname{row}L)^\perp .$$

## 做法

### 引理（坏性的谱形式）

> **引理.** 设 $v\in B$、$U=\operatorname{span}(v,Av)$，并设**行空间张满** $U^\perp$（即 $\operatorname{row}L=U^\perp$；
> 若 $L$ 的行数 $q\ge n-\dim U$ 且取一般的行，这成立）。则对任意 $\lambda$：
> $$\operatorname{rank}P(\lambda)<\omega\iff\exists u\in K_0:\ u\notin\operatorname{span}(v)\ \text{且}\ (\lambda I-A)u\in U .$$

*证明.* $\operatorname{row}L=U^\perp\Rightarrow\ker L=U$。又 $\operatorname{rank}P(\lambda)<\omega=k-1\iff\dim\ker P(\lambda)\ge2\iff$
存在 $w\notin\ker H$ 使 $P(\lambda)w=0$；而 $\ker H=\operatorname{span}(v)$（$121$ 的超平面层），
$w\mapsto u=Nw$ 是 $K_0$ 上的同构。代入上式即得。$\square$

**只有一半时（$\operatorname{row}L\subsetneq U^\perp$）**：仍有 $\ker L\supseteq U$，引理给的是**充分**条件
（$(5a)$ 的两个约束保证所有行消去 $v,Av$，这一步不依赖张成）。

（更正说明：初版写作"$\ker L=\ker L_0\cap U$"，隐含了 $Av\in K_0$ 且 $L_0$ 决定 $\ker L$，两者都不成立。）

### 它给出什么

1. **坏性的 $(\lambda,u)$ 证书**：一个坏点由两条线性条件 + "$u\notin\operatorname{span}(v)$" 当场验。
2. **固定 $v$ 时是纯数值问题**：$\psi_\lambda:K_0\to\mathbb C^n/U$、$u\mapsto(\lambda I-A)u$ 是仿射铅笔
   $\psi_0+\lambda\psi_1$，$\ker\psi_\lambda\ni$ 至少 $\operatorname{span}(v)$，故
   $$\text{bad}\iff\exists\lambda:\ \operatorname{rank}(\psi_0+\lambda\psi_1)\le k-2 .$$
   数值矩阵、无符号参数 ⟹ 多项式时间（Kronecker/子式 gcd）。
3. **坏集 $\Lambda(v)$ 的显式描述**：记
   $$\Lambda(v)=\{\lambda\in\mathbb C:\ \dim\{u\in K_0:(\lambda I-A)u\in U\}\ge2\},$$
   它是 $(k-1)$-子式的 gcd 的零点集，**有限**（除非 $\psi_\lambda$ 恒降秩）。

### 遗留：$\lambda$ 随 $v$ 的三分

判定要回答"$\exists v\in B$：$\Lambda(v)=\varnothing$"。按 $\Lambda(v)$ 随 $v$ 的行为分三类：

| 类 | 定义 | 现状 |
|---|---|---|
| **1 固定根** | $\exists\lambda_0$ 使 $\lambda_0\in\Lambda(v)$ 对**所有** $v$ 成立（等价于 $\lambda_0 I-A$ 的某个子式恒零） | 104 的 $Z^\circ$ 属此类（$\lambda_0=0$）；**已可判**（325 的 S2，精确除法） |
| **2 覆盖型** | $\lambda$ 随 $v$ 变但 $\Lambda(v)$ 由一个与 $v$ 无关的有限集覆盖 | 未判；若能证，S3 退化为有限次数值检验 |
| **3 真移动** | 否则（公共根真正随 $v$ 移动） | 未判；这一类才真正需要 S3 的 PIT |

## 进展

- 引理已更正（假设改为"行张满 $U^\perp$"，证明改为 $\ker L=U$）；初版的错误与该错误为何不成立已写明。
- 三个后果（证书 / 固定 $v$ 数值可判 / $\Lambda(v)$ 的显式描述）成立。
- 三分表已写出，作为 S3 的判定转接点。

## 最终结论

1. 坏性有**谱形式**（在行张成假设下双向；否则充分）。
2. 逐点判定便宜（数值铅笔的秩跌落）；昂贵的仍是"$\exists v$"，即 325 的 S3。
3. **下一步的靶子被精确化**：证明"类 2 覆盖"或给出"类 3"的实例。若所有超平面分量都落在 1/2 类，则 S3 可用有限检查代替 ⟹ 定理 C 有望。

## 放弃原因

- 没有证明三分中"类 2/类 3"的判别准则，也没有构造类 3 的实例。
- 行张成假设在 $q<n-\dim U$ 时不成立，此时只有充分方向（未处理）。

## 残留价值

- 一个更正后的、可写进论文的谱形式引理（含正确假设）；
- $\Lambda(v)$ 的显式描述与三分表——把 S3 从"一个 PIT"进一步收窄成"类 2 vs 类 3"的结构判断；
- 记录了初版坐标混淆的错误，避免后续会话沿用。

## 相关文件

- [attempts/325](325_theorem_c_cost_model.md)（S3：唯一的 PIT）
- [attempts/324](324_hyperplane_component_theorem.md)（分量结构）
- [attempts/121](121_hyperplane_vector_bundle.md)（$S=\ker\sigma$、$U=\operatorname{span}(v,Av)$、$\rho$）
- [docs/05 Q9](../../../docs/05_open_questions.md)

## 状态

- 引理：**[已证-纸面]**（作为**条件命题**：若 $\operatorname{row}L=U^\perp$，则双向；否则只充分）。初版的错误已更正。
- **适用性：待核**。今天试着在具体层上核对 $q$ 与 $n-\dim U$ 的秩记账时没走通：
  $V\subseteq U^\perp$、$\omega=\dim(V\cap K_0)$、层条件 $\omega=k-1$ 三者联立给出的约束
  （例如 $U$ 是 1 维还是 2 维、$V\cap K_0$ 该多大）还没有算清。**在实例核对之前，不得把本引理当作层的判据使用。**
- 三分：**定义已给，判别未做**。
