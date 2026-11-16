# 326 坏性的特征向量形式：等价引理与它的边界

> 承接 325（Theorem C 归约到一个 PIT）与 94 号 Q2 的提示（"用不可观测特征向量入射簇重述"）。
> 本文件证明一个等价引理，说明它给什么、**不给**什么。

## 目标

把"$\operatorname{rank}P(\lambda)<\omega$"从"极大子式的 gcd"改写成**关于 $A$ 的特征结构**的条件，
并判断这样改写是否能绕开 325 的 S3（PIT）。

## 设想与理由

在超平面层（$\ker H=\operatorname{span}(v)$，$v=N\sigma^{\mathsf T}$）里，自由行满足
$$r_i v=0,\quad r_iAv=0\iff r_i\in U^\perp,\qquad U:=\operatorname{span}(v,Av).$$
于是（自由行一般张满 $U^\perp$）
$$\ker L=(\operatorname{row}L_0+U^\perp)^\perp=\ker L_0\cap U .$$
而 $P(\lambda)w=L(\lambda I-A)Nw$，所以 $P(\lambda)w=0\iff(\lambda I-A)u\in\ker L_0\cap U$，$u=Nw\in K_0$。

## 做法

### 引理（坏性的特征向量形式）

> **引理.** 超平面层里，对任意 $\lambda\in\mathbb C$：
> $$\operatorname{rank}P(\lambda)<\omega\iff
> \exists u\in K_0:\ u\notin\operatorname{span}(v)\ \text{且}\ (\lambda I-A)u\in\ker L_0\cap\operatorname{span}(v,Av).$$

*证明.* $\operatorname{rank}P(\lambda)<\omega$ $\iff$（法秩为 $\omega=k-1$）$\dim\ker P(\lambda)\ge2$ $\iff$
存在 $w\notin\ker H$ 使 $P(\lambda)w=0$。取 $u=Nw$（$w\mapsto u$ 是 $K_0$ 上的同构，$\ker H\leftrightarrow\operatorname{span}(v)$）：

- $P(\lambda)w=L(\lambda I-A)u$，故 $P(\lambda)w=0\iff(\lambda I-A)u\in\ker L$；
- $\ker L=\ker L_0\cap U$（上式）；
- $w\notin\ker H\iff u\notin\operatorname{span}(v)$。

合并即得。$\square$

（若自由行**没有**张满 $U^\perp$，则 $\ker L\supseteq\ker L_0\cap U$，引理给的是**充分**条件——
这正是"按层抽样"里 $m\ge2$ 一般性假设要负责的地方。）

### 它给出什么

1. **坏性的见证**：一个坏点可由 $(\lambda,u)$ 当场验证——两条线性条件 + 一条"$u\notin\operatorname{span}(v)$"。
   这比"$\gcd\neq1$"更好检验，也更好写进证书。
2. **固定 $v$ 时是纯数值问题**：把 $\psi_\lambda:K_0\to\mathbb C^n/(\ker L_0\cap U)$、$u\mapsto(\lambda I-A)u$
   看作仿射铅笔 $\psi_0+\lambda\psi_1$，则
   $$\text{坏}\iff\exists\lambda:\ \operatorname{rank}(\psi_0+\lambda\psi_1)\le k-2 .$$
   给定数值的 $v$，这是矩阵铅笔的秩跌落问题，**多项式时间**（Kronecker/gcd；无符号参数）。
3. **与 $A$ 的特征结构挂钩**：条件形如"$\lambda$ 是 $A$ 在商空间 $\mathbb C^n/(\ker L_0\cap U)$ 上的一个特征值"，
   把问题移到了 $A$ 的谱与 $U$ 的相互作用上——这正是 94 号建议的方向。

### 它**不**给什么

- 判定仍要回答"**存在** $v\in B$ 使上面不成立"，即 $\exists v$ 的量词仍在。
  由 324 的分量结构 + 闭性，这等价于"generic $v$ 上成立"，而"generic"的判定仍是 325 的 S3（PIT）。
- 所以引理**不**消掉 S3；它把 S3 的被测对象从"$\binom{q}{\omega}$ 个 $\omega$-子式的 gcd"换成
  "一个 $(n-\dim(\ker L_0\cap U))\times k$ 仿射铅笔的 $(k-1)$-子式 gcd"。哪个更小取决于 $n,q,\omega$ 的相对大小，
  没有无条件优势。

## 进展

- 引理及证明已给出（依赖"自由行张满 $U^\perp$"这个一般性假设，否则只给充分方向）。
- 三个后果（坏性见证 / 固定 $v$ 数值可判 / 与谱结构挂钩）已明确。
- 边界已写明：**不**消掉 S3。

## 最终结论

1. 坏性有了一个**谱形式**的等价刻画（引理），它把"gcd 语言"换成"$\lambda$ 是某商空间上的特征值"。
2. 对固定 $v$，判定是数值的、多项式时间的——所以 325 的 S2/S3 里"逐点检验"那一半是廉价的；
   昂贵的一直是 **$\exists v$ 的 generic 判定**。
3. 94 号说 Q2"可能绕过恒等测试"——本文件的判断是：**光靠这个等价不够**；要绕过 PIT，还需要
   "商空间上的特征值随 $v$ 如何移动"的结构性结论（例如：$B^\circ$ 上特征值集合是常值 / 有限覆盖 /
   或存在一个与 $v$ 无关的公共 $\lambda_0$）。这是一个明确的、可攻的命题。

## 放弃原因

- 没有证明"特征值随 $v$ 的移动"的任何结构性结论（那是下一步的靶子）。
- 没有处理自由行未张满 $U^\perp$ 的退化情形（此时引理只给充分方向）。

## 残留价值

- 一个可写进论文的等价刻画（谱形式），以及坏性的 $(\lambda,u)$ 证书格式；
- 明确了"逐点便宜、generic 昂贵"的分界——这解释了为什么 123 的抽样在实践上有效而理论上不够；
- 把 S3 的靶子具体化为"特征值随 $v$ 的移动"这一结构问题。

## 相关文件

- [attempts/325](325_theorem_c_cost_model.md)（S3：唯一的 PIT）
- [attempts/324](324_hyperplane_component_theorem.md)（分量结构）
- [attempts/121](121_hyperplane_vector_bundle.md)（$U=\operatorname{span}(v,Av)$ 与 $\rho$）
- [docs/05 Q9](../../../docs/05_open_questions.md)（分量与谱）

## 状态

- 引理：**[已证-纸面]**（在"自由行张满 $U^\perp$"下双向；否则充分）。
- 结构性结论（特征值移动）：**[未做]**。
