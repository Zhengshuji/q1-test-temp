# 专家 §Q5 的数据表：结构化实例上"零阶差 vs 正阶差"的对比

## 目标

按专家 2026-11-03 §Q5 的要求，为每个实例记录动力学 / 可观测性 / 代数最小 / 代数族 / 谱条件五类量，
并比较 $q_{\min}=q_0$ 与 $q_{\min}>q_0$ 的实例。

## 设想与理由

专家指出：单看 $A$ 的特征值不足以解释阶差，应把"代数族"的量（可行样本数、$h$ 的可达值）一起记录。
本脚本用三项可算代理量：$q_0$ 阶 $Z$-参数化的**可行样本数**（代数族是否厚）、$h$ 的**可达集合**、
$d_{\\rm fin}$ 的取值；并用有理根定理列出 $A$ 的有理特征值作为动力学摘要。

## 做法

[q0_scan_structured.py](../../../tools/verification/q0_scan_structured.py)：三族结构化 $A$
（对角互异 / 对角重复 / Jordan 块）× $p\in\{2,3\}$ × $r\in\{1,2\}$，每实例在 $q_0$ 阶抽 60 个
$Z$-参数化候选；记录表中的量。

## 进展

| family | $n$ | $p$ | $r$ | $q_0$ | $r_1$ | 可行样本 | $(5b)$ | $h$ 取值 | $d_{\rm fin}$ 取值 |
|---|---|---|---|---|---|---|---|---|---|
| diag-distinct | 5 | 2 | 1 | 2 | 4 | 16 | 16 | 5 | 0 |
| diag-distinct | 5 | 2 | 2 | 2 | 4 | 1 | 1 | 5 | 0 |
| diag-distinct | 5 | 3 | 1 | 1 | 5 | 1 | 1 | 5 | 0 |
| jordan | 5 | 2 | 1 | 1 | 4 | 1 | **0** | 5 | **1** |
| jordan | 5 | 2 | 2 | 2 | 4 | 1 | 1 | 5 | 0 |
| jordan | 5 | 3 | 1 | 1 | 5 | 1 | 1 | 5 | 0 |
| diag-distinct | 6 | 2 | 1 | 2 | 4 | 60 | **0** | 6 | **2** |
| diag-distinct | 6 | 2 | 2 | 2 | 4 | 1 | 1 | 5 | 0 |
| diag-distinct | 6 | 3 | 1 | 1 | 6 | 1 | 1 | 6 | 0 |
| diag-distinct | 6 | 3 | 2 | 2 | 6 | 1 | 1 | 6 | 0 |
| jordan | 6 | 2 | 1 | 1 | 4 | 1 | 1 | 4 | 0 |
| jordan | 6 | 2 | 2 | 3 | 4 | 16 | **0** | 6 | **2** |
| jordan | 6 | 3 | 1 | 1 | 6 | 1 | 1 | 6 | 0 |
| jordan | 6 | 3 | 2 | 2 | 6 | 1 | 1 | 6 | 0 |
| diag-distinct | 7 | 2 | 1 | 2 | 4 | 4 | **0** | 6 | **2** |
| diag-distinct | 7 | 2 | 2 | 3 | 4 | 60 | **0** | 7 | **3** |
| diag-distinct | 7 | 3 | 1 | 1 | 6 | 1 | **0** | 7 | **1** |
| diag-distinct | 7 | 3 | 2 | 2 | 6 | 1 | **0** | 7 | **1** |
| jordan | 7 | 3 | 1 | 1 | 6 | 1 | 1 | 6 | 0 |
| jordan | 7 | 3 | 2 | 2 | 6 | 1 | 1 | 6 | 0 |

（另有两个实例在 $q_0$ 阶找不到代数可行样本，未列入表内。）

**汇总**：$q_0$ 阶可行（$q_{\min}=q_0$ 精确）**13** 个；$q_0$ 阶不可行 **7** 个；无样本 2 个。

**对 7 个"不可行"实例做 Type I/III 分类**（$k=q_0+r_1-h$）：

| 实例 | $h$ | $q_0+r_1$ | 类型 |
|---|---|---|---|
| jordan 5/2/1 | 5 | 5 | I |
| diag-distinct 6/2/1 | 6 | 6 | I |
| **jordan 6/2/2** | 6 | 7 | **III**（$d_{\rm fin}=2$）|
| diag-distinct 7/2/1 | 6 | 6 | I |
| diag-distinct 7/2/2 | 7 | 7 | I |
| diag-distinct 7/3/1 | 7 | 7 | I |
| **diag-distinct 7/3/2** | 7 | 8 | **III**（$d_{\rm fin}=1$）|

## 最终结论

1. **Type III 在结构化实例上不是孤例**：7 个正阶差实例中 **2 个是 Type III**（$h<q_0+r_1$ 但仍失败），
   与 [C4](../../../proof/refuted/C4_type3_counterexample.md) 一致；
2. **阶差与"重复特征值"没有简单对应**：`diag-distinct` 族（特征值互异）同样出现正阶差
   （$n=6,7$、$p=2,3$），所以不能说"必须重特征值"；
3. **代数族的厚度与阶差也没有简单对应**：有的实例 60/60 可行样本却全失败
   （diag-distinct 6/2/1、7/2/2），有的 1/1 就成功；
4. 因此"什么时候 $q_{\min}=q_0$"仍需结构性的判据——**不是** $A$ 的谱型，也**不是**整数不变量
   （$h,q,r_1$ 不够，见 C4）。

## 放弃原因

不适用（数据表完成）。**未做**：对正阶差实例做完整的图卡分析（仍需符号消元）。

## 残留价值

* 一张按专家模板填好的数据表（$20+$ 实例 × 5 类量），可直接用于后续的结构分析；
* 两条负面结论（与重特征值无关、与族厚度无关），可避免再走这两条直觉；
* Type III 的第二个独立例子（`diag-distinct 7/3/2`），可与 C4 对照。

## 相关文件

- [tools/verification/q0_scan_structured.py](../../../tools/verification/q0_scan_structured.py)
- [proof/refuted/C4_type3_counterexample.md](../../../proof/refuted/C4_type3_counterexample.md)
- [workspace/augmentation_family/attempts/11_type3_refutation.md](11_type3_refutation.md)
- [proof/eigenvalue_confinement/README.md](../../../proof/eigenvalue_confinement/README.md)（B.10）
