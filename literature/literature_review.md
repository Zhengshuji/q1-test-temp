# 线性功能观测器最小阶设计及其计算复杂度：文献综述

**Literature Review on Minimum-Order Functional Observers and Their Computational Complexity**

文献截止日期：2026 年 11 月 30 日

---

## 摘要

线性功能观测器（linear functional observers）旨在从系统输入与输出中估计状态向量的指定线性函数，而不必重构整个状态向量。与完整状态观测器相比，功能观测器能够在一定条件下显著降低观测器的动态维数，因此其存在性、最小阶设计及参数化问题长期受到控制理论研究的关注。

本文从外部已有文献出发，系统梳理这一研究领域的理论基础及相关计算复杂度结果。首先回顾 Luenberger 观测器、Darouach 功能观测器以及一般阶功能观测器的发展，重点讨论功能可观测性、代数存在条件、谱条件和最小阶构造之间的关系。其次介绍几何控制理论、不变子空间、覆盖问题及矩阵铅笔 Kronecker 理论，分析这些数学工具在观测器存在性与参数化研究中的作用。随后讨论静态输出反馈、双线性矩阵不等式、传感器配置、仿射秩最小化及实代数几何中的复杂度结果，考察这些相邻领域对功能观测器判定问题的理论参考价值。

文献分析表明，功能观测器领域已经形成了较成熟的存在性刻画和构造理论，但这些成果主要关注数学条件与设计方法，而不是一般输入规模下的精确计算复杂度。另一方面，控制系统设计、矩阵秩约束和实代数可行性领域已经出现多项 NP-hard 或 $\exists\mathbb R$-完全性结果，但其问题结构与功能观测器的变量耦合及谱约束并不完全一致。因此，如何将几何控制理论、矩阵铅笔理论与现代计算复杂度理论结合起来，仍然是一个具有研究价值的问题。

**关键词：** 线性功能观测器；最小阶观测器；功能可观测性；几何控制理论；矩阵铅笔；Kronecker 标准形；计算复杂度；实代数几何；$\exists\mathbb R$。

---

## 1. 引言

### 1.1 研究背景

考虑连续时间线性定常系统

\[
\dot x(t)=Ax(t)+Bu(t),\qquad y(t)=Cx(t),
\]

其中 $x(t)\in\mathbb R^n$ 为状态向量，$u(t)$ 为已知输入，$y(t)$ 为可测输出。

传统状态观测器的目标是重构整个状态向量 $x(t)$。然而，在许多控制和工程应用中，实际需要的并不是全部状态，而只是某个指定线性函数

\[
z(t)=Lx(t),
\]

其中 $L\in\mathbb R^{r\times n}$。

如果直接设计完整状态观测器，就可能引入大量不必要的观测器状态。功能观测器的基本思想是：直接估计目标函数 $Lx(t)$，而不必恢复整个 $x(t)$。

这一思想可以追溯到 Luenberger 关于线性系统观测器的早期工作。其 1964 年和 1966 年的论文分别建立了状态重构和多变量系统观测器的经典框架，并指出在某些情况下，估计指定状态函数所需的动态维数可以明显小于完整状态观测器的阶数。

参考：

- Luenberger, 1964, *Observing the State of a Linear System*。
- Luenberger, 1966, *Observers for Multivariable Systems*。

### 1.2 最小阶功能观测器问题

功能观测器研究的核心问题之一是：

给定系统 $(A,C)$ 和指定功能矩阵 $L$，是否存在一个有限维动态观测器，使其输出渐近估计 $Lx(t)$？

进一步的问题是：在所有能够完成这一任务的观测器中，最小的动态维数是多少？

这里必须区分三个不同的问题：

1. **功能可观测性（Functional Observability）：** 指定的状态函数是否能够从输入和输出信息中唯一确定。
2. **观测器存在性（Observer Existence）：** 是否能够构造满足指定动态和收敛要求的有限维观测器。
3. **最小阶设计（Minimum-Order Design）：** 在满足存在性条件的所有设计中，寻找动态维数最小的观测器。

这三个问题在数学上相关，但并不等价。尤其是，功能可观测性本身并不直接给出最小阶观测器的构造，也不能单独决定某个指定阶数的观测器是否存在。

### 1.3 文献综述范围

本文主要关注以下四个方向：

- 线性功能观测器的存在性、最小阶和构造理论；
- 几何控制理论、不变子空间与矩阵铅笔理论；
- 控制系统设计中的计算复杂度与困难性结果；
- 实代数几何、连续变量判定及相关 $\exists\mathbb R$-复杂度理论。

本文讨论的是一般数值型线性系统，而不仅仅是具有给定稀疏结构的网络系统。

---

## 2. 线性功能观测器理论的发展

### 2.1 Luenberger 观测器与功能观测器的起源

Luenberger 的工作奠定了现代线性观测器理论的基础。

在经典全状态观测器框架中，观测器利用系统输入和输出构造状态估计。对于一个具有 $n$ 个状态和 $p$ 个独立输出的可观测系统，可以构造阶数为 $n-p$ 的降阶观测器。

Luenberger 在 1966 年的工作进一步讨论了指定线性状态函数的估计问题。这一工作的重要意义在于：完整状态重构并非所有控制任务的必要条件。

此后，研究者开始关注低阶观测器及其动态参数设计。

Murdoch（1973）研究了指定单个线性状态函数的最小阶观测器构造，给出了允许任意动态的设计方法。

Fortmann 和 Williamson 关于低阶观测器设计的工作，则从反馈控制应用角度研究了如何降低观测器维数。

这些早期成果建立了功能观测器研究的基本方向，但对于多功能情形下的一般存在性和最小阶问题，仍然需要进一步的统一理论。

### 2.2 Darouach 的功能观测器存在条件

Darouach 于 2000 年发表：

*Existence and Design of Functional Observers for Linear Systems*，IEEE Transactions on Automatic Control。

该文给出了线性定常多变量系统中功能观测器的存在性与稳定性条件。

其主要研究对象是阶数等于待估计功能维数的功能观测器。换言之，如果需要估计 $r$ 个独立线性功能，该框架考虑阶数为 $r$ 的观测器。

这一理论建立了功能观测器设计的重要代数基础。

不过，指定阶数为 $r$ 并不意味着对于任意系统数据，这一阶数的观测器都存在。因此，研究者需要考虑更一般的阶数以及额外辅助功能的引入。

Darouach 的结果构成了后续一般阶功能观测器研究的重要起点。

参考：

Darouach, M. (2000). *Existence and design of functional observers for linear systems*. IEEE Transactions on Automatic Control, 45(5), 940–943.

DOI: 10.1109/9.855556。

### 2.3 一般阶功能观测器与功能可观测性

Fernando、Trinh 和 Jennings 于 2010 年发表：

*Functional Observability and the Design of Minimum Order Linear Functional Observers*。

这是功能观测器理论中的一项重要工作。

该文引入并系统研究了功能可观测性与功能可检测性，将传统状态可观测性的概念推广到指定状态函数的估计问题。

其核心贡献包括：

1. 建立功能可观测性与传统可观测性的关系。
2. 给出最小阶线性功能观测器的设计方法。
3. 将观测器设计条件转化为矩阵秩条件。
4. 区分代数存在条件与涉及观测器动态的谱条件。

在这一框架下，观测器设计可以通过两个基本条件描述。

对于增广功能矩阵 $\mathcal L$，代数条件可表示为

\[
\operatorname{rank}
\begin{bmatrix}
\mathcal LA\\
\mathcal L\\
CA\\
C
\end{bmatrix}
=
\operatorname{rank}
\begin{bmatrix}
\mathcal L\\
CA\\
C
\end{bmatrix}.
\]

谱条件可表示为

\[
\operatorname{rank}
\begin{bmatrix}
\lambda\mathcal L-\mathcal LA\\
CA\\
C
\end{bmatrix}
=
\operatorname{rank}
\begin{bmatrix}
\mathcal L\\
CA\\
C
\end{bmatrix}.
\]

当要求任意观测器极点配置时，谱条件需要对所有复数 $\lambda$ 成立。对于渐近收敛问题，所需的谱条件则可以根据稳定性要求限制在适当的复平面区域。

这两个条件在数学上具有不同性质：

- 代数条件主要体现行空间包含关系；
- 谱条件要求相应矩阵铅笔在指定谱域内保持所需秩。

这一分解使功能观测器设计能够与线性代数、矩阵铅笔和几何控制理论建立联系。

参考：

Fernando, T. L., Trinh, H. M., & Jennings, L. (2010). *Functional observability and the design of minimum order linear functional observers*. IEEE Transactions on Automatic Control, 55(5), 1268–1273.

DOI: 10.1109/TAC.2010.2042761。

### 2.4 系统分解与功能可观测指标

Fernando 和 Trinh 于 2014 年发表：

*A System Decomposition Approach to the Design of Functional Observers*。

该工作从系统分解角度研究最小阶功能观测器。

其主要思想是将原系统分解为规模更小的子系统，并通过子系统的观测器设计解决原问题。

文中引入了功能可观测指标（functional observability indices），并利用这些指标给出最小阶表达式。

这一方向的意义在于，它将功能观测器的最小阶问题与经典状态观测器理论中的观测指数、系统分解联系起来。

对于理解最小阶的代数来源，这类工作具有重要参考价值。

### 2.5 后续设计方法与一般性推广

此后，功能观测器研究逐渐形成多个分支。

**单功能观测器。**

Rotella 和 Zambettakis（2011）研究了单个线性状态函数的最小阶观测器，提出直接、迭代式的设计程序，并讨论了稳定观测器与指定极点观测器的区别。

**多功能观测器。**

Mohajerpoor、Abdi 和 Nahavandi（2016）提出了多功能观测器的最小阶设计算法，通过递归增加辅助功能，满足观测器存在条件，并研究了观测器参数方程的求解。

**一般存在性与参数化。**

Darouach 和 Fernando（2020）重新研究了功能观测器的存在性条件，修正和补充了此前的一般存在性理论，并给出了功能观测器的参数化及设计算法。

**专著体系。**

Trinh 和 Fernando 于 2012 年出版的 *Functional Observers for Dynamical Systems* 是这一研究方向的重要专著，系统讨论了线性功能观测器、未知输入功能观测器及相关动态系统问题。

这些工作说明，功能观测器的研究已经超越了最初的特殊阶数设计，逐渐发展为涵盖一般阶数、参数化和多种系统模型的理论体系。

### 2.6 功能可观测性与网络系统

功能可观测性还被应用于大规模复杂网络。

Montanari、Duan、Aguirre 和 Motter（2022）在 PNAS 发表：

*Functional Observability and Target State Estimation in Large-Scale Networks*。

该文研究大规模网络中指定目标状态的可观测性，并提出结构功能可观测性的图论刻画。

其主要特点包括：

- 利用系统结构图研究目标状态的可观测性；
- 将传感器配置与目标状态估计结合；
- 构造适用于大规模网络的算法；
- 说明系统整体不可观测并不意味着指定目标状态不可估计。

这一方向将功能观测器与网络结构、图论和传感器配置联系起来。

随后，Zhang、Fernando 和 Darouach（2025）进一步研究功能可观测性、结构功能可观测性和最优传感器配置。

该文给出相关问题的图论刻画，并证明在给定候选传感器集合的情况下，最少传感器配置问题具有 NP-hard 性质，同时讨论了具有近似保证的贪心算法。

需要强调的是，这些复杂度结果针对传感器选择问题，而不是固定数值系统下的观测器增广行判定问题。两者不能直接等同。

### 2.7 2025—2026 年的理论发展

近年来，功能观测器理论仍在持续发展。

Darouach 和 Fernando（2025）在 *On Functional Observability and Functional Observer Design* 中提出了新的功能可观测性定义及相应代数条件，并讨论极点配置和观测器参数设计。

Fernando 于 2026 年发布了两篇相关预印本：

1. *A Minimum-Order Functional Observer Beyond the Darouach and Luenberger Constructions*，arXiv:2609.33615。
2. *Complete Characterization of Minimum-Order Functional Observers from Darouach to Luenberger*，arXiv:2609.37992。

这两篇工作分别从最小代数阶增广和逐阶可行性刻画的角度，进一步研究 Darouach 与 Luenberger 两类经典观测器之间的一般情形。

此外，Commault（2026）关于结构功能可观测性的研究，将该问题与结构系统中的固定可控子空间联系起来。

这些成果表明，功能观测器的存在性与阶数刻画仍然是一个活跃的研究方向。

不过，必须区分理论刻画、构造算法和复杂度分析：给出一个完整的存在性充要条件，并不自动意味着已经获得关于输入规模的多项式时间算法或复杂度分类。

---

## 3. 几何控制理论与不变子空间

### 3.1 几何控制理论的基本框架

几何控制理论是研究线性系统结构的重要工具。

Wonham 和 Morse（1970）的经典工作：

*Decoupling and Pole Assignment in Linear Multivariable Systems: A Geometric Approach*，

建立了线性多变量系统的几何分析框架。

该理论使用不变子空间、可控子空间及其相关结构描述系统的解耦、扰动抑制和极点配置问题。

在这一框架下，系统设计不再仅仅表现为矩阵方程的求解，而可以转化为满足特定包含关系和不变性条件的子空间寻找问题。

对于功能观测器而言，这一观点尤其重要，因为观测器的代数条件本身就涉及行空间包含关系。

### 3.2 $(A,B)$-不变子空间与可达子空间

Emre 和 Hautus（1980）发表：

*A Polynomial Characterization of $(A,B)$-Invariant and Reachability Subspaces*。

该文建立了几何控制理论与多项式矩阵理论之间的联系。

其主要贡献包括：

- 给出 $(A,B)$-不变子空间的多项式刻画；
- 给出可达子空间的多项式刻画；
- 研究最大 $(A,B)$-不变子空间与可达空间的构造；
- 将几何控制问题与精确模型匹配问题联系起来。

这一工作的重要性在于：某些看起来需要搜索大量子空间的几何问题，实际上可以利用多项式矩阵结构进行刻画。

Willems（1980）关于 almost $A$-invariant subspaces 的研究，以及 Jaffe 和 Karcanias（1981）关于 almost-invariant 子空间的矩阵铅笔刻画，则进一步扩展了这一理论。

### 3.3 子空间维数与 Kronecker 不变量

Warren 和 Eckberg（1975）研究了可控子空间的可能维数与多项式矩阵、Kronecker 不变量之间的关系。

其重要结论是：可控子空间的可能维数并非任意，而是由相关矩阵铅笔的不变量所决定。

这一研究思路对涉及子空间维数约束的问题具有参考价值。

Karcanias 和 Vafiadis（1993）进一步研究了几何理论中的 cover problems，将其转化为矩阵铅笔增广与 Kronecker 不变量变换问题，并给出相应的可解性条件及部分解空间参数化。

覆盖问题的基本思想是：

在两个给定子空间之间，寻找满足特定不变性条件的中间子空间。

这与许多观测器设计问题中的子空间选择具有明显的数学联系。

但这种联系主要体现在结构和数学语言上，并不能据此断言所有观测器最小阶问题都可以直接归结为经典 cover problem。

---

## 4. 矩阵铅笔与 Kronecker 理论

### 4.1 矩阵铅笔的基本作用

矩阵铅笔通常表示为

\[
P(\lambda)=P_0+\lambda P_1.
\]

它是研究线性系统谱结构、广义特征值及描述系统的重要工具。

对于方阵铅笔，行列式多项式可以反映有限特征值；对于矩形或奇异铅笔，则需要进一步研究其行列最小指标及 Kronecker 结构。

在控制理论中，矩阵铅笔可以统一表达多个系统结构问题。

功能观测器的谱存在条件也具有矩阵铅笔的形式，因此 Kronecker 理论构成了重要的外部数学基础。

### 4.2 Kronecker 标准形

矩阵铅笔的 Kronecker 标准形通过有限特征值、无穷特征值、左右最小指标等不变量，描述铅笔在适当等价变换下的结构。

Verdier（2012）的 *Reduction and Normal Forms of Matrix Pencils* 对矩阵铅笔的约化与标准形进行了系统研究。

该工作强调从不依赖具体基选择的方式理解铅笔不变量。

Kronecker 理论的优势在于，它能够把矩阵铅笔的秩与结构问题转化为有限个离散不变量的分析。

但是，Kronecker 标准形主要提供结构分类，并不意味着所有带有额外参数约束的铅笔设计问题都可以通过一次标准形计算解决。

### 4.3 矩阵铅笔补全问题

Dodig（2008）研究了矩阵铅笔的行补全和列补全问题：

*Matrix Pencils Completion Problems*。

其主要目标是确定通过增加行或列，能够实现哪些 Kronecker 不变量。

随后，Dodig（2008）在 *Matrix Pencils Completion Problems II* 中进一步研究具有指定子铅笔和正则子铅笔的补全问题。

Dodig 和 Stošić（2019）则研究了一般矩阵铅笔补全问题的最小情形。

这些成果对于理解矩阵铅笔的结构约束、增广机制和可实现性具有重要意义。

但必须区分两种问题：

1. 给定铅笔，研究增加行或列之后可能得到哪些 Kronecker 不变量；
2. 给定一组特殊耦合约束，寻找一个参数化铅笔，使其在整个谱域内保持指定秩。

前者主要属于矩阵铅笔结构分类；后者则包含额外的参数可行性与全谱约束。

因此，矩阵铅笔补全文献提供了重要工具，但不能直接视为后者的完整解决方案。

---

## 5. 控制系统设计问题的计算复杂度

### 5.1 控制系统复杂度研究的经典框架

Blondel 和 Tsitsiklis（2000）的综述：

*A Survey of Computational Complexity Results in Systems and Control*，

是理解控制系统计算复杂度的重要文献。

该文系统介绍了复杂度理论的基本概念，并总结了当时控制领域中若干典型问题的可计算性与困难性结果。

其研究表明，连续数值型控制系统并不天然具有容易的计算复杂度。

一些经典控制设计问题，即使系统矩阵具有较简单的形式，也可能具有 NP-hard 性质。

因此，不能仅仅因为一个问题可以写成矩阵方程或矩阵不等式，就认为它能够通过常规线性代数算法在多项式时间内解决。

### 5.2 静态输出反馈与 NP-hard 性

Blondel 和 Tsitsiklis（1997）在：

*NP-Hardness of Some Linear Control Design Problems*，

证明了若干线性控制设计问题的 NP-hard 性。

研究对象包括：

- 静态输出反馈稳定化；
- 带增益约束的状态反馈和输出反馈；
- 分散控制；
- 区间矩阵族的稳定性判定。

其主要技术之一，是将组合问题编码进矩阵族的稳定性条件。

这一结果说明，即使控制器只通过有限维矩阵参数表示，控制器存在性问题也可能具有很高的计算复杂度。

### 5.3 双线性矩阵不等式

Toker 和 Özbay（1995）研究了双线性矩阵不等式（Bilinear Matrix Inequalities, BMI）的计算复杂度。

他们证明了 BMI 可行性问题具有 NP-hard 性，并研究了静态输出反馈下的同时镇定问题。

Fu 和 Luo（1997）则研究了固定阶输出反馈设计中的矩阵不等式问题。

其问题涉及两个正定矩阵 $X,Y$，满足相应线性矩阵不等式以及

\[
XY=I.
\]

他们证明了该类问题具有 NP-hard 性。

这些研究的共同特点是：设计变量之间存在非凸的乘积关系，无法简单地利用标准半定规划方法解决一般情形。

对于含有乘积、秩和子空间约束的控制设计问题，这些文献提供了重要的复杂度参考。

### 5.4 结构型传感器配置问题

传感器配置问题也是控制复杂度研究的重要方向。

Dey、Balachandran 和 Chatterjee（2021）研究了受约束的结构可观测性传感器配置问题。

他们证明，在某些固定结构可观测指数条件下，最小传感器配置问题是 NP-complete。

Montanari 等（2022）则将功能可观测性应用于大规模网络，研究最小传感器配置和目标状态估计。

Zhang、Fernando 和 Darouach（2025）进一步研究了结构功能可观测性及其最优传感器配置，并证明相关最小传感器选择问题具有 NP-hard 性。

这些工作表明，功能可观测性与组合优化之间存在紧密联系。

但需要注意：

传感器配置问题的变量通常是从候选测量集合中选择传感器，而一般功能观测器设计中的变量是连续矩阵参数。

二者虽然都涉及可观测性，但其变量空间和复杂度来源不同。

### 5.5 2026 年静态输出反馈复杂度的新进展

2026 年，静态输出反馈和一般输出反馈的复杂度研究取得了重要进展。

**Löfberg（2026）**

*Static Output-Feedback Stabilization is NP-hard*，arXiv:2609.16886。

该文从 NP-complete 的 Betweenness 问题出发，构造静态输出反馈稳定化实例，证明无约束静态输出反馈稳定化问题具有 NP-hard 性。

其技术包括：

- 通用三次多项式构造；
- Routh 判据；
- 锚点约束；
- 频率分离。

**Barkai 和 Shames（2026）**

*On the NP-Hardness of Unconstrained Static Output Feedback Stabilization*，arXiv:2609.38728。

该文从 Subset Sum 问题进行归约，通过近似离散选择、加权求和约束、频率分离和 Rouché 定理，证明无约束静态输出反馈稳定化问题具有 NP-hard 性。

**Ahmadi、Chaudhry、Narang 和 Tang（2026）**

*Complexity of Output Feedback Stabilization*，arXiv:2609.20636。

该文证明了一般输出反馈稳定化问题的强困难性：除非 P=NP，否则不存在多项式时间甚至伪多项式时间算法，并研究了连续时间和离散时间两种情形。

**Liu（2026）**

*Computational Complexity of Static Output Feedback Stabilization*，arXiv:2610.00390。

该文证明有理数据下的静态输出反馈稳定化问题是 $\exists\mathbb R$-完全的，并提出有效增益维数（effective gain dimension）的概念。

特别地，当有效增益维数固定时，相关判定和有理稳定增益构造可以在多项式时间内完成。

上述成果说明，控制器设计问题中已经存在非常强的复杂度结果。

不过，这些工作主要研究的是稳定化条件，即闭环矩阵的特征值是否位于指定稳定区域。它们并不直接研究矩阵铅笔在整个复平面内保持常秩的问题。

因此，其 NP-hard 或 $\exists\mathbb R$-完全性不能直接转移到功能观测器问题。

---

## 6. 实代数几何与 $\exists\mathbb R$ 复杂度理论

### 6.1 实代数几何的算法基础

许多连续变量判定问题都可以表示为多项式方程与不等式的可行性问题。

例如：

\[
f_1(x)=0,\ldots,f_s(x)=0,
\]

\[
g_1(x)>0,\ldots,g_t(x)>0.
\]

寻找满足这些条件的实数向量 $x$，属于实代数几何中的基本计算问题。

这一领域的经典成果包括：

- Tarski–Seidenberg 的实闭域量词消去理论；
- Canny（1988）关于实代数几何计算的 PSPACE 算法；
- Renegar（1992）关于实数一阶理论判定和量词消去的复杂度分析；
- Basu、Pollack 和 Roy（2006）关于实代数几何算法的系统性专著。

其中，Basu、Pollack 和 Roy 的 *Algorithms in Real Algebraic Geometry* 是研究半代数集判定、实根计算、连通分支和量词消去的重要参考书。

这些算法为研究连续参数矩阵问题提供了严格的计算基础。

### 6.2 $\exists\mathbb R$ 复杂度类

$\exists\mathbb R$ 用于描述与实数存在量词理论多项式时间等价的判定问题。

其典型问题形式为：

\[
\exists x_1,\ldots,x_n\in\mathbb R:
\quad
\Phi(x_1,\ldots,x_n),
\]

其中 $\Phi$ 是由多项式等式和不等式组成的公式。

这一复杂度类连接了实代数几何、计算几何、组合数学和代数问题。

Canny（1988）证明实数存在理论可以在 PSPACE 中判定，为这一方向提供了重要复杂度上界。

Schaefer、Cardinal 和 Miltzow（2024）发表的：

*The Existential Theory of the Reals as a Complexity Class: A Compendium*，

系统总结了 $\exists\mathbb R$ 的定义、历史、复杂度关系及其完全问题。

这篇综述是理解现代连续变量计算复杂度的重要参考文献。

### 6.3 具有 $\exists\mathbb R$-完全性的代数问题

一些与矩阵秩、线性相关性和代数实现有关的问题已经被证明具有 $\exists\mathbb R$-完全性。

**实数上的拟阵表示问题。**

Kim、de Mesmay 和 Miltzow（2024）证明，实数上的拟阵可表示性问题是 $\exists\mathbb R$-完全的，即使拟阵秩限制为 3，该结论仍然成立。

这一结果体现了线性相关性和秩约束在表达连续代数可行性方面的强大能力。

**仿射秩最小化问题。**

Majumdar（2026）的预印本：

*Affine Rank Minimization is ER Complete*，arXiv:2602.14037。

研究的问题是：给定一组仿射线性约束，是否存在一个满足约束且秩不超过固定常数的矩阵？

该文证明固定秩上界为 3 的仿射秩最小化问题是 $\exists\mathbb R$-完全的。

其关键技术包括：

- 将实代数公式转换为算术电路；
- 使用矩阵秩约束编码乘法关系；
- 使用固定秩子块消除分解中的基变换歧义；
- 使用组合引理保证多个局部构造能够正确组合。

这类结果说明，矩阵秩约束本身可能具有很强的连续代数表达能力。

但是，不能由此直接推出任何带有秩条件的控制系统问题都是 $\exists\mathbb R$-困难的。要得到复杂度下界，仍然需要保持目标问题自身的矩阵结构、变量约束和输入规模，并给出正确的多项式时间归约。

---

## 7. 外部文献之间的联系与研究空白

前述文献可以归纳为五个相互关联但研究目标不同的领域。

### 7.1 文献体系对照

| 研究方向 | 代表性成果 | 已建立的理论 | 主要未覆盖内容 |
|---|---|---|---|
| 功能观测器设计 | Darouach；Fernando 等 | 存在性、功能可观测性、构造 | 一般输入规模下的复杂度分类 |
| 几何控制理论 | Wonham–Morse；Emre–Hautus | 不变子空间、覆盖问题 | 特殊耦合参数族的复杂度 |
| 矩阵铅笔理论 | Warren–Eckberg；Dodig | Kronecker 不变量、补全 | 带全谱常秩约束的参数可行性 |
| 控制复杂度 | Blondel–Tsitsiklis；Liu；Löfberg | NP-hard、$\exists\mathbb R$-完全 | 与功能观测器结构的直接归约 |
| 实代数几何 | Renegar；Basu–Pollack–Roy；Schaefer 等 | 判定、量词消去、复杂度分类 | 特定观测器模型的紧致表示与算法界 |

### 7.2 不同研究方向的数学联系

首先，功能观测器的代数条件与几何控制理论中的子空间包含关系密切相关。

因此，可以利用不变子空间、商空间和覆盖问题的语言描述观测器设计。

其次，功能观测器的谱条件可以表示为矩阵铅笔的秩约束。

这使 Kronecker 标准形、矩阵铅笔补全和多项式矩阵理论成为重要工具。

再次，当观测器参数作为连续未知量时，设计问题可能表现为实代数可行性问题。

因此，实代数几何和 $\exists\mathbb R$ 理论提供了自然的复杂度研究框架。

最后，静态输出反馈、BMI 和仿射秩最小化中的复杂度结果，说明某些连续参数矩阵设计问题确实可能具有 NP-hard 或 $\exists\mathbb R$-完全性。

然而，这些方向之间还存在一个关键区别：

**数学结构相似，不意味着计算复杂度相同。**

例如：

- 静态输出反馈中的增益矩阵与功能观测器中的自由行矩阵具有不同的结构限制；
- BMI 中的双线性乘积不等式与矩阵铅笔的全谱常秩条件并不等价；
- 仿射秩最小化中的自由矩阵变量与由同一个观测器矩阵诱导的多个相关矩阵之间存在不同的自由度；
- 传感器配置中的离散选择变量与数值型观测器设计中的连续变量也不能混为一谈。

因此，迁移相邻领域的复杂度结果必须建立在严格的模型对应或多项式时间归约之上。

### 7.3 文献揭示的主要研究空白

综合现有外部文献，可以归纳出以下几个值得进一步研究的问题。

**第一，最小阶功能观测器的精确计算复杂度。**

现有功能观测器文献主要提供存在性条件、最小阶刻画和设计算法。尚未找到一项明确针对一般有理数值型系统、固定指定功能块及自由增广行的最小阶判定问题，并给出完整计算复杂度分类的外部研究。

这意味着传统控制理论的存在性结果与复杂度理论之间仍有明显的衔接空间。

**第二，带约束矩阵铅笔的全谱秩判定。**

经典矩阵铅笔理论能够描述 Kronecker 不变量和结构补全，但带有特殊变量耦合、固定数据和全谱常秩条件的可行性问题，需要进一步研究。

**第三，矩阵秩约束与控制器变量之间的表达能力。**

仿射秩最小化和拟阵可表示性已经证明秩约束具有很强的代数表达能力。

但在控制系统中，未知矩阵通常不是任意自由矩阵，而是由原系统矩阵和观测器参数共同决定。因此，如何保持这些实现约束并完成复杂度归约，是一个独立的数学问题。

**第四，连续参数判定的精确位复杂度。**

实代数几何提供了通用判定工具，但一般量词消去的复杂度可能很高。

因此，若希望获得具有实际意义的算法，需要利用特定矩阵结构、维数约束和低阶参数化，寻找比一般量词消去更紧致的算法。

**第五，固定参数与一般参数之间的复杂度差异。**

控制理论中存在许多固定维数、固定阶数或固定有效参数维数时可高效求解，而一般情形具有困难性的例子。

因此，固定输出维数、固定观测器阶数、固定矩阵秩或固定结构维数所对应的参数化复杂度，是值得单独研究的方向。

---

## 8. 结论

从外部文献的发展可以看出，线性功能观测器理论已经形成了较完整的数学基础。

Luenberger 建立了经典观测器理论；Darouach 和 Fernando 等研究者发展了功能观测器的存在性与最小阶设计；几何控制理论提供了不变子空间和覆盖问题的数学语言；矩阵铅笔理论提供了谱结构和 Kronecker 不变量的分析工具。

另一方面，计算复杂度研究表明，静态输出反馈、BMI、结构型传感器配置、仿射秩最小化和实代数可行性等问题具有不同程度的计算困难性。

这些成果为研究功能观测器判定问题提供了充分的理论背景，但不能直接替代针对具体观测器模型的复杂度证明。

从学术角度看，现有文献的主要空白并不在于缺少功能观测器的数学刻画，而在于如何将这些刻画转化为严格的、考虑输入规模和位复杂度的计算理论。

因此，未来相关研究需要同时考虑：

1. 功能观测器的几何结构；
2. 矩阵铅笔的谱性质；
3. 连续参数可行性与实代数几何；
4. 变量耦合所带来的表达能力限制；
5. 参数化算法与复杂度下界。

这几个方向的结合，是将经典功能观测器理论推进到现代计算复杂度研究的重要途径。

---

# 参考文献

## A. 线性观测器与功能观测器

[1] Luenberger, D. G. (1964). Observing the state of a linear system. *IEEE Transactions on Military Electronics*, 8(2), 74–80. DOI: [10.1109/TME.1964.4323124](https://doi.org/10.1109/TME.1964.4323124).

[2] Luenberger, D. G. (1966). Observers for multivariable systems. *IEEE Transactions on Automatic Control*, 11(2), 190–197. DOI: [10.1109/TAC.1966.1098323](https://doi.org/10.1109/TAC.1966.1098323).

[3] Murdoch, P. (1973). Observer design for a linear functional of the state vector. *IEEE Transactions on Automatic Control*, 18(3), 308–310. DOI: [10.1109/TAC.1973.1100304](https://doi.org/10.1109/TAC.1973.1100304).

[4] Darouach, M. (2000). Existence and design of functional observers for linear systems. *IEEE Transactions on Automatic Control*, 45(5), 940–943. DOI: [10.1109/9.855556](https://doi.org/10.1109/9.855556).

[5] Fernando, T. L., Trinh, H. M., & Jennings, L. (2010). Functional observability and the design of minimum order linear functional observers. *IEEE Transactions on Automatic Control*, 55(5), 1268–1273. DOI: [10.1109/TAC.2010.2042761](https://doi.org/10.1109/TAC.2010.2042761).

[6] Rotella, F., & Zambettakis, I. (2011). Minimal single linear functional observers for linear systems. *Automatica*, 47(1), 164–169. DOI: [10.1016/j.automatica.2010.10.027](https://doi.org/10.1016/j.automatica.2010.10.027).

[7] Trinh, H., & Fernando, T. (2012). *Functional Observers for Dynamical Systems*. Lecture Notes in Control and Information Sciences, Vol. 420. Springer. DOI: [10.1007/978-3-642-24064-5](https://doi.org/10.1007/978-3-642-24064-5).

[8] Fernando, T., & Trinh, H. (2014). A system decomposition approach to the design of functional observers. *International Journal of Control*, 87(9), 1846–1860. DOI: [10.1080/00207179.2014.891293](https://doi.org/10.1080/00207179.2014.891293).

[9] Mohajerpoor, R., Abdi, H., & Nahavandi, S. (2016). A new algorithm to design minimal multi-functional observers for linear systems. *Asian Journal of Control*, 18(3), 842–857. DOI: [10.1002/asjc.1179](https://doi.org/10.1002/asjc.1179).

[10] Darouach, M., & Fernando, T. (2020). On the existence and design of functional observers. *IEEE Transactions on Automatic Control*, 65(6), 2751–2759. DOI: [10.1109/TAC.2019.2944904](https://doi.org/10.1109/TAC.2019.2944904).

[11] Montanari, A. N., Duan, C., Aguirre, L. A., & Motter, A. E. (2022). Functional observability and target state estimation in large-scale networks. *Proceedings of the National Academy of Sciences*, 119(1), e2113750119. DOI: [10.1073/pnas.2113750119](https://doi.org/10.1073/pnas.2113750119).

[12] Zhang, Y., Fernando, T., & Darouach, M. (2025). Functional observability, structural functional observability, and optimal sensor placement. *IEEE Transactions on Automatic Control*, 70(3), 1592–1607. DOI: [10.1109/TAC.2024.3462558](https://doi.org/10.1109/TAC.2024.3462558).

[13] Darouach, M., & Fernando, T. (2025). On functional observability and functional observer design. *Automatica*, 173, 112115. DOI: [10.1016/j.automatica.2025.112115](https://doi.org/10.1016/j.automatica.2025.112115).

[14] Fernando, T. (2026). A minimum-order functional observer beyond the Darouach and Luenberger constructions. arXiv:2609.33615. [https://arxiv.org/abs/2609.33615](https://arxiv.org/abs/2609.33615).

[15] Fernando, T. (2026). Complete characterization of minimum-order functional observers from Darouach to Luenberger. arXiv:2609.37992. [https://arxiv.org/abs/2609.37992](https://arxiv.org/abs/2609.37992).

[16] Commault, C. (2026). A note on the structural functional observability problem. *Systems & Control Letters*, 215, 106503. DOI: [10.1016/j.sysconle.2026.106503](https://doi.org/10.1016/j.sysconle.2026.106503).

## B. 几何控制理论与矩阵铅笔

[17] Wonham, W. M., & Morse, A. S. (1970). Decoupling and pole assignment in linear multivariable systems: A geometric approach. *SIAM Journal on Control*, 8(1), 1–18. DOI: [10.1137/0308001](https://doi.org/10.1137/0308001).

[18] Warren, M. E., & Eckberg, A. E. (1975). On the dimensions of controllability subspaces: A characterization via polynomial matrices and Kronecker invariants. *SIAM Journal on Control*, 13(2), 434–445. DOI: [10.1137/0313026](https://doi.org/10.1137/0313026).

[19] Emre, E., & Hautus, M. L. J. (1980). A polynomial characterization of $(A,B)$-invariant and reachability subspaces. *SIAM Journal on Control and Optimization*, 18(4), 420–436. DOI: [10.1137/0318031](https://doi.org/10.1137/0318031).

[20] Willems, J. C. (1980). Almost $A$ (mod $\beta$)-invariant subspaces. *Astérisque*, 75–76, 239–248.

[21] Jaffe, S., & Karcanias, N. (1981). Matrix pencil characterization of almost $(A,Z)$-invariant subspaces: A classification of geometric concepts. *International Journal of Control*, 33(1), 51–93. DOI: [10.1080/00207178108922907](https://doi.org/10.1080/00207178108922907).

[22] Karcanias, N., & Vafiadis, D. (1993). On the cover problems of geometric theory. *Kybernetika*, 29(6), 547–562.

[23] Dodig, M. (2008). Matrix pencils completion problems. *Linear Algebra and its Applications*, 428(1), 259–304. DOI: [10.1016/j.laa.2007.08.029](https://doi.org/10.1016/j.laa.2007.08.029).

[24] Dodig, M. (2008). Matrix pencils completion problems II. *Linear Algebra and its Applications*, 429(2–3), 633–648. DOI: [10.1016/j.laa.2008.03.021](https://doi.org/10.1016/j.laa.2008.03.021).

[25] Dodig, M., & Stošić, M. (2019). The general matrix pencil completion problem: A minimal case. *SIAM Journal on Matrix Analysis and Applications*, 40(1), 347–369. DOI: [10.1137/17M1155041](https://doi.org/10.1137/17M1155041).

[26] Verdier, O. (2012). Reduction and normal forms of matrix pencils. arXiv:1205.1138. [https://arxiv.org/abs/1205.1138](https://arxiv.org/abs/1205.1138).

## C. 控制系统计算复杂度

[27] Blondel, V. D., & Tsitsiklis, J. N. (1997). NP-hardness of some linear control design problems. *SIAM Journal on Control and Optimization*, 35(6), 2118–2127. DOI: [10.1137/S0363012994272630](https://doi.org/10.1137/S0363012994272630).

[28] Toker, O., & Özbay, H. (1995). On the NP-hardness of solving bilinear matrix inequalities and simultaneous stabilization with static output feedback. *Proceedings of the American Control Conference*, 4, 2525–2526. DOI: [10.1109/ACC.1995.532300](https://doi.org/10.1109/ACC.1995.532300).

[29] Fu, M., & Luo, Z.-Q. (1997). Computational complexity of a problem arising in fixed order output feedback design. *Systems & Control Letters*, 30(5), 209–215. DOI: [10.1016/S0167-6911(97)00014-5](https://doi.org/10.1016/S0167-6911(97)00014-5).

[30] Blondel, V. D., & Tsitsiklis, J. N. (2000). A survey of computational complexity results in systems and control. *Automatica*, 36(9), 1249–1274. DOI: [10.1016/S0005-1098(00)00050-9](https://doi.org/10.1016/S0005-1098(00)00050-9).

[31] Dey, P., Balachandran, N., & Chatterjee, D. (2021). Complexity of constrained sensor placement problems for optimal observability. *Automatica*, 131, 109758. DOI: [10.1016/j.automatica.2021.109758](https://doi.org/10.1016/j.automatica.2021.109758).

[32] Löfberg, J. (2026). Static output-feedback stabilization is NP-hard. arXiv:2609.16886. [https://arxiv.org/abs/2609.16886](https://arxiv.org/abs/2609.16886).

[33] Ahmadi, A. A., Chaudhry, A., Narang, I., & Tang, Y. (2026). Complexity of output feedback stabilization. arXiv:2609.20636. [https://arxiv.org/abs/2609.20636](https://arxiv.org/abs/2609.20636).

[34] Barkai, G., & Shames, I. (2026). On the NP-hardness of unconstrained static output feedback stabilization. arXiv:2609.38728. [https://arxiv.org/abs/2609.38728](https://arxiv.org/abs/2609.38728).

[35] Liu, Z. (2026). Computational complexity of static output feedback stabilization. arXiv:2610.00390. [https://arxiv.org/abs/2610.00390](https://arxiv.org/abs/2610.00390).

## D. 实代数几何与连续变量复杂度

[36] Canny, J. (1988). Some algebraic and geometric computations in PSPACE. *Proceedings of the Twentieth Annual ACM Symposium on Theory of Computing*, 460–467. DOI: [10.1145/62212.62257](https://doi.org/10.1145/62212.62257).

[37] Renegar, J. (1992). On the computational complexity and geometry of the first-order theory of the reals. Parts I–III. *Journal of Symbolic Computation*, 13(3), 255–352.

[38] Basu, S., Pollack, R., & Roy, M.-F. (2006). *Algorithms in Real Algebraic Geometry* (2nd ed.). Springer.

[39] Schaefer, M., Cardinal, J., & Miltzow, T. (2024). The existential theory of the reals as a complexity class: A compendium. arXiv:2407.18006. [https://arxiv.org/abs/2407.18006](https://arxiv.org/abs/2407.18006).

[40] Kim, E. J., de Mesmay, A., & Miltzow, T. (2024). Representing matroids over the reals is $\exists\mathbb R$-complete. *Discrete Mathematics & Theoretical Computer Science*, 26(2), Article 10. DOI: [10.46298/dmtcs.10810](https://doi.org/10.46298/dmtcs.10810).

[41] Majumdar, A. (2026). Affine rank minimization is ER complete. arXiv:2602.14037. [https://arxiv.org/abs/2602.14037](https://arxiv.org/abs/2602.14037).

---

**文献范围说明：** 本文只讨论项目之外的公开学术文献。2026 年 arXiv 条目均按预印本引用，不视为已经完成同行评审的期刊出版物。文献综述中的复杂度结论仅适用于各自原文定义的问题，不因数学形式相似而自动推广至其他模型。