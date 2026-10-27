# 命题：$\rho=d_0{+}1$ 层的二次型判据

## 陈述

在 $\rho=d_0{+}1$ 层（$d_0=\dim U_0=r-c_0$），记 $b=\beta(h)$（$h\in\mathcal J$ 的像），$\tau$ 遍历一个由 $S$ 的约束给出的**仿射空间**。则

$$(5b)\ \text{在该层可满足}\ \Longleftarrow\ \det\,[\,b;\ S_\tau b\,]\ \not\equiv\ 0\ \text{在 }\tau\text{-仿射空间上}.$$

即：把 $\tau$ 当变量，行列式是一个**二次型**；"在仿射空间上是否恒零"是**线性代数**问题（求系数、判零），可多项式判定。

## 状态

| 项 | 值 |
|---|---|
| 验证 | [精确验证 46/47]（$\mathbb F_5$、$n{=}5$，穷举全部 $\rho=2$ 子空间）|
| 误报 | **0**（判据说"可行"时确实可行；唯一漏报 1 例）|
| 等级 | 充分条件（不是充要）；[精确验证] |

## 为什么重要

这是目前**唯一**能对"中间层"做多项式判定的工具。若能把 $\rho=d_0{+}2,\dots$ 层也化成同样形状（"某多项式在仿射空间上非恒零"），则层判定多项式 ⟹ $q1=$ 假。

## 相关

- 复现：`tools/layer_search/c192_reduced_search.py`（穷举对照）、`workspace/q1_false/attempts/07_quadratic_criterion.md`
- 上下文：[docs/04](../../docs/04_structure.md) §4.3

## 关于 verify.py

本 claim **没有**独立的 `verify.py`：判据的复核依赖 `tools/layer_search/c192_reduced_search.py`
（穷举全部 $\rho=2$ 子空间做真值）与 `c194_layer2.py`（$\rho=2$ 层的定量实验）。
若要把 46/47 的判定固化成一个自包含脚本，需要把 $\tau$-仿射空间上的二次型判据重写一遍——**待做**。
