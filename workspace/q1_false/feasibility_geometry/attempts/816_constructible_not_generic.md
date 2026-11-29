# 816 构造集包含不能只查一般点：814 的“分量 + 一般点”路线不充分

> **2026-11-29 更正（前提不成立）**：本文依赖 814 的"$\mathcal B_a$ 非闭"，该前提已撤回
> （$\mathcal B_a$ 在固定层上闭，见 803 / Paper V 推论 12）。[805](805_thin_generic_point_gap.md)
> 的命题"每个不可约分支的一般点在 $\mathcal B_a$ 中 ⟹ $C_a\subseteq\mathcal B_a$"用的正是闭性，
> 故"一般点不足以判包含"的结论对本题**不成立**。$x\lambda-1$ 仍是一般构造集的警示例，
> 但与 THIN-FEAS 无关。

## 目标

修正 [814](814_a_dminus2_decision_plan.md) 的一个逻辑漏洞：坏集 $\mathcal B_a$ 是构造集而不是闭集，
因此"在 $\mathcal C_a$ 的每个分量取一个一般点做 gcd 判定"**不能**判定
$\mathcal C_a\subseteq\mathcal B_a$。

## 反例（一般点陷阱）

标量情形：$q(x,\lambda)=x\lambda-1$，坏集 $\mathcal B=\{x\ne0\}$，在 $\mathbb C$ 中稠密开。
一般点（如 $x=1$）在 $\mathcal B$ 里，但 $\mathcal B\ne\mathbb C$（$x=0$ 不在）。

因此：

- "一般点在 $\mathcal B_a$ 中" 只能说明 $\mathcal B_a$ 在分量中稠密（constructible 的某分量开），
  不能说明整个分量被包含；
- THIN-FEAS 要求 $\mathcal C_a\subseteq\mathcal B_a$，必须排除分量中**所有**点（包括边界/特殊点），
  不能只查一般点。

## 对 814 路线的影响

814 的"分量数多项式 + 一般点可计算 ⇒ 多项式算法"**不成立**：
即使分量数多项式、一般点可算，一般点判定也只给出"$\mathcal B_a$ 是否稠密"，而不是包含。

要判定包含，需要：

- 计算 $\mathcal C_a\setminus\mathcal B_a$ 是否为空；这是构造集差集空判定，
  等价于检查 $\mathcal B_a$ 的补集是否与 $\mathcal C_a$ 相交；
- 或对每个分量验证 $\mathcal B_a$ 的**所有**定义方程在整个分量上成立（理想包含），
  不是逐点采样。

## 结论

- 814 的路线需要修正：分量枚举本身已被 815 杀死（指数多分量），即使不死，一般点也不够；
- q1_false 的 $a=d'-2$ 判定目前没有可行路线；
- 若继续，应直接研究 $\mathcal C_a\setminus\mathcal B_a$ 的构造集空判定，而不是分量枚举/一般点。

## 验证

- $x\lambda-1$ 的例子是初等的；[已证-纸面]。
- 这是逻辑修正，不是新定理。

## 相关文件

- [814](814_a_dminus2_decision_plan.md)（被修正的路线）；
- [815](815_component_count_exponential.md)（分量数指数）；
- [813](813_rank1_embedding_failure.md)（构造集非闭的具体反例）。
