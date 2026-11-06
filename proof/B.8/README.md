# B.8 · 铅笔的 Smith/Kronecker 结构

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.8` 条目（§0.1 归并表）。

## 命题

**B.8（a）〔原 B.8a〕（Smith 判据；(5b) $\iff$ 无有限初等因子）** 设 $L$ 满足 $(5a)$、$h=\operatorname{rank}[L;CA;C]$。则
$$(5b)\iff d_{\rm fin}=0,$$
其中 $d_{\rm fin}$ 是 $Q_L(\lambda)$ 的 Smith 形中**非零不变因子的次数之和**（等价地：有限初等因子的总大小）。

## 纸面证明

*证明*：设 Smith 形的非零不变因子为 $d_1,\dots,d_h$。在有限 $\lambda_0$ 处秩跌破 $h$，当且仅当某个 $d_i(\lambda_0)=0$；
$\mathbb C$ 上非常数多项式必有根，故"$\operatorname{rank}Q(\lambda)=h$ 对一切 $\lambda\in\mathbb C$"$\iff$ 每个 $d_i$ 是非零常数
$\iff d_{\rm fin}=0$。$\square$


**B.8（b）〔原 B.8b〕（观测器铅笔的 Kronecker 恒等式；2026-11-05 修正）** 设 $\mathcal L$ 满足 $(5a)$、$h=\operatorname{rank}[\mathcal L;CA;C]$。则
$Q_{\mathcal L}$ 的**右最小指标全为零次**（由 B.21：右零空间 $=S[\lambda]$，共 $n-h$ 个），故正确的恒等式是
$$h=\sum_i\varepsilon_i+d_{\rm fin}+d_\infty .$$
*证明*：一般恒等式 $h=\sum\varepsilon+\sum\eta+d_{\rm fin}+d_\infty$ 中 $\sum\eta=0$（B.21）。$\square$
*修正记录*：
* 原版把上式写成 $h=\sum\varepsilon_i+d_{\rm fin}$（即假设 $d_\infty=0$）——**错误**：等号情形下 $d_\infty=r_1>0$（B.22）。
* 原版还说"观测器铅笔无右最小指标"——**也不准确**：它恰有 $n-h$ 个右最小指标，只是**全为零次**（专家 2026-11-05 §Q3）。
* 有用的记账引理（专家 §Q1.2）：$\nu_\infty:=h-\operatorname{rank}A_1$ 数的是无穷初等因子的**个数**（不是总次数）；
  对本铅笔 $A_1=[\mathcal L;0;0]$、秩 $q$，故 $\nu_\infty=r_1$ ✓。**总次数** $d_\infty$ 不能由 $\operatorname{rank}A_0,\operatorname{rank}A_1,h$ 决定
  （专家给了同秩不同 $d_\infty$ 的反例）。

## Lean

* 无独立 Lean 内核（该条为纸面证明）。

## 精确验证

* 该条暂无独立精确验证脚本（纸面证明 + 支撑目录）。

## 状态与历史

*等级*：**[已证-纸面]**（初等；专家 2026-11-05 §Q3 确认此半正确）。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。

## 支撑目录

[5a_archive/](../5a_archive/README.md)、[5b_upper_bound/](../5b_upper_bound/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）
