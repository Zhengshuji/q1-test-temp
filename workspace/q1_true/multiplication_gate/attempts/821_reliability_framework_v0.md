# 821 统一可靠性框架 v0：定义、秩一引理的更正与实例分类

## 目标

把 819 与 ChatGPT 的"统一可靠性"框架落成可用的定义 + 两条引理 + 一张分类表；
并更正 605 的"秩一逃逸"（它同样漏了 $(5a)$，与 820 同型）。

## 一、框架（D1–D3）

- $d$：固定数据 $(A,C,L_0,q)$；$R$：存在量词下的 witness；$\mathcal R$ 为其空间。
- $F(d,R)$：q1 的完整可行性条件（$(5a)\wedge(5b)$）。
- $g(d)$：目标关系（如 $z=xy$）。
- $\operatorname{Feas}(d):\iff\exists R\in\mathcal R,\ F(d,R)$。

**D1（数据分离）**：$\operatorname{Feas}(d)\iff g(d)$，且 $g$ 只依赖 $d$。分两向：
DS-S：$\forall d,R,\ F(d,R)\Rightarrow g(d)$；DS-C：$\forall d,\ g(d)\Rightarrow\exists R\,F(d,R)$。

**D2（门可靠性）**：$\operatorname{Reliable}(F,G):\iff\forall d,R,\ F(d,R)\Rightarrow G(d,R)$。
内部门 $G$ 与语义门 $g$ 要分开：$G\Rightarrow g$ 需另证。

**D3（Sound / Complete / Exact）**：
Sound：$\forall d,R,\ F\Rightarrow g$；Complete：$\forall d,\ g\Rightarrow\exists R F$；Exact：两者都成立。

> 量词结构：Sound 是 $\forall d\forall R$，Complete 是 $\forall d\exists R$。不能互换。

## 二、L1：秩一引理（更正版）

### L1a（$W=0$，即 $H_A=HZ'$）

设 $\operatorname{rank}H=1$，$H=uv^{\mathsf T}$（$u,v\ne0$），$H_A=HZ'$。则 $(5a)$ 与 $(5b)$ **不能同时成立**。

**证明.**
- $(5b)$（$\omega=1$）：$\operatorname{rank}H(\lambda I-Z')=1\ \forall\lambda$
  $\iff v^{\mathsf T}(\lambda I-Z')\ne0\ \forall\lambda$
  $\iff v$ **不是** $Z'$ 的左特征向量。
- $(5a)$：由 820 的引理，$(5a)\iff HZ'(\ker H)=0$。
  $\ker H=v^\perp$，故需 $v^{\mathsf T}Z'w=0$ 对一切 $w\in v^\perp$，
  即 $v^{\mathsf T}Z'\in(v^\perp)^\perp=\operatorname{span}\{v^{\mathsf T}\}$，
  $\iff v$ **是** $Z'$ 的左特征向量。
- 两者矛盾。$\square$

**推论.** 605 的"秩一逃逸"在 $W=0$ 模型下**不成立**；605 §"下一步"第 1 条
"$(5a)$ 对秩 1 自动成立"是错的（与 820 同型的缺口）。

### L1b（$W\ne0$，$H_A=HZ'+G$）

此时 $(5a)$ 变为 $\ker H\subseteq\ker(HZ'+G)$，$G=LW$ 由自由行给出。
秩一 $H$ 能否可行，取决于是否存在 $G$ 使 $v^{\mathsf T}Z'+g^{\mathsf T}$ 落在 $\operatorname{span}\{v^{\mathsf T}\}$ 上
（$g$ 为 $G$ 的对应行）。这是 607/609 的"逃逸仍存活"情形，**目前只有分类，没有构造**。
故 L1b 记为**开放**。

## 三、L2：存在可满足 $\ne$ 可靠性

若存在 $R_1$ 使 $F(d,R_1)\wedge G(d,R_1)$，且存在 $R_2$ 使 $F(d,R_2)\wedge\neg G(d,R_2)$，
则 $\exists R F(d,R)$ 不能推出 $\forall R(F\Rightarrow G)$。

证明是定义展开。作用：构造一个满足门的 witness 只证局部可满足；**找到一个违反门的可行 witness 就足以否定可靠性**，
不需要刻画全部可行 witness。

## 四、实例分类（按 820 更正）

| gadget | 模型/入口 | 结论 | 依据 |
|---|---|---|---|
| 520 | 固定数据，$q=r_0$ | 数据分离，单向 sound（$x\ne-1/2$）| 520/526 |
| 528/530 | 固定数据，$q=r_0$ | 数据分离，exact（530 全参数）| 528/530 |
| 531/532 | 固定数据组合 | 数据分离的合取/电路检查器 | 531/532 |
| 598/601/602/613 | $W=0$，witness 内部 | **无效门**：门侧 $(5a)$ 失败 | 820 |
| 605 | $W=0$ 的秩一主张 | **不成立**（L1a）| 本文 |
| 605/607/609（$W\ne0$）| 逃逸 | 条件性开放 | 607/609 |

**结论**：目前**没有**一个同时满足 $(5a)$、$(5b)$ 且能编码输入变量的 witness-dependent 乘法门。
数据分离型（$q=r_0$）是唯一 valid 的乘法检查器，但它没有 $R$，不能承载归约。

## 五、下一步（按成本排序）

1. **L1b**：$W\ne0$ 时秩一逃逸的充要条件；若存在，写构造；若不存在，并入 L1a 得完整 no-go。
2. **重审 605/606/609–611**：把"$(5a)$ 自动"的句子按 L1a 更正。
3. **任何新门的验收清单**：先算 $(5a)$（820 引理），再算 $(5b)$，最后才谈 soundness。
4. **Lean**：L1a 是纯线性代数（$v^\perp$ 与左特征向量），可形式化；暂未做。

## 六、等级与状态

- D1–D3：定义，[已定]；
- L1a：**[已证-纸面]**（依赖 820 的引理）；
- L1b：**开放**；
- L2：定义展开，[已证-纸面]；
- 分类表：基于 820 的 [精确验证]。

## 相关文件

- [819](819_diagnosis_and_next.md)（复盘）、[820](820_5a_gap_right_pencil.md)（$(5a)$ 引理 + 证书）；
- [605](605_reliability_counterexample_rank1.md)、[607](607_nontrivial_5a_rank1_blocked.md)、
  [609](609_rank1_classification.md)、[611](611_block_diagonal_obstruction.md)；
- 证书：[verify_5a_right_pencil.py](../verify_5a_right_pencil.py)。
