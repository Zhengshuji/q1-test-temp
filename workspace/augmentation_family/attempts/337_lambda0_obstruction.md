# 337 $\lambda=0$ 障碍：命题、推论，以及"全坏可以有多个固定根"

> 承接 336（反例：$K_0$ 含特征向量但整条纤维全坏）与 96 号"三 regime / 可观测性"的框架。
> 本文件把 336 的机制写成命题，并给出**第二批反例**：$\lambda=0$ 不是唯一的障碍。

## 目标

1. 把 336 的 $\lambda=0$ 障碍写成一般命题与推论。
2. 检验"$\operatorname{rank}(A|_{K_0})=k$"是否是修正判据——并用实验否掉它。

## 设想与理由

$(5b)$ 要求 $\operatorname{rank}P(\lambda)=\omega$ 对**每个** $\lambda$；特别 $\lambda=0$ 时是
$\operatorname{rank}H_A=\omega$，这是**与谱无关的纯线性代数条件**。而
$$\operatorname{rank}H_A=\dim(A K_0)-\dim(A K_0\cap V^\perp).$$
所以只要某条"交集下界"被强制，整层就直接不可行。

## 做法

### 命题（$\lambda=0$ 障碍）

> **命题.** 临界模式（$k=\omega+1$、$n-2-p=k-1$）里，设层点是 $(v,V)$（$V\subseteq v^\perp$、$\dim(V\cap K_0)=\omega$）。
> 若 $v\in A K_0$，则
> $$\operatorname{rank}H_A\le\dim(A K_0)-1 .$$
> 因此**若 $\dim(A K_0)=\omega$**，则该层点（以及所有此类点）在 $\lambda=0$ 处就已违反 $(5b)$。

*证明.* $V\subseteq v^\perp$ ⟹ $V^\perp\supseteq\operatorname{span}(v)$；$v\in A K_0$ ⟹ $A K_0\cap V^\perp\supseteq\operatorname{span}(v)\ne0$
⟹ $\dim(A K_0\cap V^\perp)\ge1$ ⟹ $\operatorname{rank}H_A=\dim(A K_0)-\dim(\cdot)\le\dim(A K_0)-1$。$\square$

**推论.** 临界模式里，若层点的核方向 $v$ 是**非零特征值**的特征向量（$Av=\lambda_0v$，$\lambda_0\ne0$），
则 $v=A(v/\lambda_0)\in A K_0$，于是
$$\text{可行}\ \Longrightarrow\ \dim(A K_0)\ge\omega+1=k .$$
所以 $\operatorname{rank}(A|_{K_0})<k$ 的实例，**该层直接不可行**——无需任何谱计算。

### 实验：$\operatorname{rank}(A|_{K_0})=k$ 是否就够？

60 个随机实例（$Ae_1=\lambda_0e_1$，$\lambda_0\ne0$，$C=e_5^{\mathsf T}$），每个取 8 个随机层点：

- $\operatorname{rank}(A|_{K_0})$ **全部等于 3**（$=k$）——因为 $\lambda_0\ne0$ 迫使 $e_1\in A K_0$，而随机 $A$ 在 $K_0$ 上满秩；
- 54 个实例出现好点，**6 个实例 8 个样本全坏**。

把 6 个疑例的样本加到 24 个，**仍然全坏**（23–24 个坏样本）。抽检其中一个：

$$\text{rank}(A|_{K_0})=3,\qquad \operatorname{rank}H_A=2\ (\lambda=0\ \text{过关}),\qquad
\gcd\equiv\lambda+2 .$$

**公共根固定在 $\lambda=-2$。** 所以障碍不止 $\lambda=0$ 一种：**任何"固定根"都能使整条纤维全坏**。

## 进展

1. $\lambda=0$ 障碍已是**命题**（含证明），推论给出可判的充分不可行条件：$\operatorname{rank}(A|_{K_0})<k$。
2. **$\operatorname{rank}(A|_{K_0})=k$ 不是充分条件**——实验给出 6 个反例（24 样本全坏），抽检的那个障碍在 $\lambda=-2$。
3. 于是与 96 号的框架完全一致：
   $$\text{可行}\iff\text{没有"恒不可观测"的特征方向}\iff\text{约简铅笔可观测}.$$
   "全坏"的机制是**一族固定的 $\lambda$（可能不止 $0$）**，它们各自给一个闭条件，把整条纤维覆盖掉。

## 最终结论

1. 判据的形态应为：**逐 $\lambda$ 检查"是否整条纤维都在该 $\lambda$ 掉秩"**；只要有一个 $\lambda$ 做到，整条全坏。
2. $\lambda=0$ 那一档现在有定理（命题 + 推论）；其它 $\lambda$ 需要同样的处理——**这是下一步的具体工作**。
3. 纤维充分性猜想**双重失败**：$K_0$ 含特征向量不够，连 $\operatorname{rank}(A|_{K_0})=k$ 也不够。

## 放弃原因

- 只抽检了一个"$\lambda=-2$"的实例，没有给出"固定根 $\lambda_0$"的一般命题（应与 0 的情形同型，但未写）。
- 没有给出存在固定根的**判定**算法（未刻画哪些 $\lambda$ 会成为固定根）。
- 6 个疑例只有"24 样本全坏"的证据（坏集闭 + 开集稠密使这证据很强，但仍非证明）。

## 残留价值

- 一个带证明的 $\lambda=0$ 命题 + 可判的充分不可行条件（$\operatorname{rank}(A|_{K_0})<k$）；
- **第二批反例**（6/60），并指出机制不止 $\lambda=0$；
- 把"全坏"统一解释为"某固定 $\lambda$ 的闭条件覆盖整条纤维"，与 96 号的可观测性框架对上。

## 相关文件

- [attempts/336](336_fibre_sufficiency_counterexample.md)（第一个反例：$\lambda=0$）
- [attempts/335](335_expert96_verdict.md)（96 号裁决与 Conjecture）
- [attempts/331](331_eigenvector_criterion.md)（被判据为必要条件）
- [attempts/328](328_quotient_pencil_theorem.md)（商铅笔与可观测性）
- [c341](../../../tools/verification/c341_fibre_sufficiency_counterexample.py)

## 状态

- $\lambda=0$ 命题与推论：**[已证-纸面]**。
- 第二批反例（6 个全坏实例 + $\lambda=-2$ 的抽检）：**[精确验证，样本级]**。
- "固定根"的一般刻画与判定：**[未做]**。
