# 776 引理 E 的完整证明：不用商空间，不假设 $T$-不变性

> 2026-11-28。775 定位了 725 引理 E 的缺口（"模 $T$ 取商"需要 $T$ 在 $Z''$ 下不变）。ChatGPT 给出一个绕开商空间的两行论证，本文核对并落成定理。
> 状态：**[已证-纸面]**（证明三行，无未证假设）+ **[精确验证]**（证书 30 例 + 负控制）。

## 设定与陈述

$X\in\mathbb C^{q\times d}$ 列满秩，$V\in\mathbb C^{d\times k}$ 行满秩，$H=XV$；$R\in\mathbb C^{d\times q}$ 满足 $RX=I_d$；$Z\in\mathbb C^{q\times q}$，$A=RZX$，$\Pi=I_q-XR$；$T\subseteq\mathbb C^k$ 是一个行子空间，$U=\operatorname{row}V$，$a=\dim(U\cap T)$。设 $Z''\in\mathbb C^{k\times k}$ 给定，且

$$G'=ZXV-XVZ''\qquad\text{满足}\qquad \operatorname{row}(G')\subseteq T .$$

**定理**：$\operatorname{rank}(\Pi ZX)\le a$。（**不**假设 $TZ''\subseteq T$。）

## 证明

记 $B=\Pi ZX$。由 $\Pi X=0$：

$$\Pi G'=\Pi(ZXV-XVZ'')=\Pi ZXV-\Pi XVZ''=\Pi ZXV=BV .$$

两个行空间包含：

- $\operatorname{row}(G')\subseteq T$，而左乘 $\Pi$ 只是把 $G'$ 的行作线性组合，故 $\operatorname{row}(\Pi G')\subseteq T$；
- $\operatorname{row}(BV)\subseteq\operatorname{row}(V)=U$。

由 $BV=\Pi G'$ 得 $\operatorname{row}(BV)\subseteq U\cap T$，故 $\operatorname{rank}(BV)\le a$。最后 $V$ 行满秩（秩 $=d$），右乘它不改变秩，$\operatorname{rank}(BV)=\operatorname{rank}(B)$。于是 $\operatorname{rank}(\Pi ZX)\le a$。$\square$

## 为什么原来的缺口消失了

725 的证明走商空间：需要"$\pi$ 与 $Z''$ 交换"（即 $TZ''\subseteq T$）才能把 $G'\in T^q$ 翻译成 $ZX\overline V=X\overline{VZ''}$。上面的证明**根本不进商空间**：它只用"$G'$ 的行在 $T$ 里，$\Pi$ 组合这些行，于是 $\Pi G'$ 的行仍在 $T$ 里"。所以 $T$-不变性完全用不到。

**一个值得记下的点**：$BV$ 的行空间同时落在 $U$（来自 $\operatorname{row}(V)$）与 $T$（来自 $\operatorname{row}(G')$）里——两个约束给出维数上界 $a$；再用 $V$ 的满行秩把 $BV$ 的秩换回 $B$ 的秩。三步都是初等的。

## 证书

[certificates/lemmaE_check.py](../certificates/lemmaE_check.py)：$k=q=3$、$d=2$、$T=\operatorname{span}\{e_1\}$、$a=0$，对 30 个随机 $Z''$ 解 $ZH=HZ''+G'$（$\operatorname{row}G'\subseteq T$）并逐条断言：

- $\Pi X=0$；
- $\Pi G'=\Pi ZXV$（恒等式）；
- $\operatorname{row}(\Pi G')\subseteq T$；
- $\operatorname{row}(BV)\subseteq U$；
- $\operatorname{rank}(BV)=\operatorname{rank}(B)\le a$。

负控制：取 $G'$ **不在** $T$ 里，第一条行空间包含必须失败——已通过。

```
PASS: lemma E verified on 30 instances (k=3,q=3,d=2,a=0); rank(PiZX)=0=a
PASS: negative control (G' outside T) makes the containment fail
```

## 影响

| 条目 | 之前 | 现在 |
|---|---|---|
| 引理 E | 陈述有 300 例支持、证明有缺口 | **已证**（本文，无条件） |
| 726（$a\ge1$） | 条件于引理 E | **已证**（引理 F + 引理 E） |
| 774 定理 A（$t=1$ ⟹ 外层有限） | 条件性 | **无条件** |

## 相关文件

- [725](725_lemmaE_proof.md)（原证明，缺口已标）、[726](726_a_ge_1.md)、[774](774_outer_t_stratification.md)、[775](775_audit_725_726.md)（缺口定位）

## 状态

- 定理：**[已证-纸面]**；
- 证书：**[精确验证]**（30 例 + 负控制）；
- Lean：**可行但不急**（需要 $\Pi X=0$、行空间包含、满行秩保秩三条，Mathlib 都有现成引理；优先级低于 $t\ge2$ 的实验）。
