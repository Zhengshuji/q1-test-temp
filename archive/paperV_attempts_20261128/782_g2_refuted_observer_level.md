# 782 G2 在原问题层也被推翻：$a=1$、$q>d'$ 但仍整条纤维不可行

> 2026-11-28。781 只否掉了 G2 的**几何理由**（铅笔层反例），当时还留着"原问题里能不能实现"的问题。本文给出**原问题层**的反例：$k=3$、$t=2$、$d'=2$、$a=1$、$q=3>d'$，纤维正维，但 $\gcd$ 有一个**与 $\theta$ 无关**的公因子。
> 状态：**[精确验证]**（符号 gcd，逐项可复核）。

## 数据

$$k=3,\quad q=3,\quad d'=2,\quad T=\operatorname{span}\{e_1,e_2\},\quad
Z''=\begin{bmatrix}-2&-2&0\\-2&1&-2\\1&0&-1\end{bmatrix},$$

$$U=\operatorname{row}\begin{bmatrix}1&0&0\\0&1&1\end{bmatrix}=\operatorname{span}\{e_1,\,e_2+e_3\},\qquad a=\dim(U\cap T)=1,\qquad U+T=\mathbb C^3 .$$

相容自动（$U+T=\mathbb C^3$）。纤维：$x\in T$ 且 $x+H_iZ''\in U$，其中 $U=\{y: y_1 = y_2+y_3\ \text{的某种线性关系}\}$——按图卡直接解 $y_3=a y_1+b y_2$（此处 $a=0,b=1$），得每个 $F_i$ 是 1 维仿射空间，参数 $p_i$。

## 计算

$$P(\lambda)=\lambda H-HZ''-G'(p)=\begin{bmatrix}\lambda-p_0+2&0&0\\ 1-p_1&\lambda+3&\lambda+3\\ -p_2&0&0\end{bmatrix}.$$

四个非零 $2\times2$ 子式：

$$-(\lambda+3)(-\lambda+p_0-2),\quad -(\lambda+3)(-\lambda+p_0-2),\quad p_2(\lambda+3),\quad p_2(\lambda+3),$$

$$\gcd=\lambda+3 .$$

**$\lambda+3$ 与 $p$ 无关**，所以对**每个**纤维点 $\gcd\ne1$ ⟹ 由 773 的判据，该 $U$ **不可行**。

## 机制（与零列不同）

$P$ 的第 2、3 列相等（$(0,\lambda+3,0)^{\mathsf T}$），于是凡含这两列的子式恒零、其余子式都带同一个因子 $\lambda+3$。用 779 的语言：$P=(\lambda X-B)V$，这里 $V$ 的两列相同（$U$ 的基取成 $e_1,e_2+e_3$ 时 $\operatorname{col}_2 V=\operatorname{col}_3 V$），于是 $\lambda X-B$ 的同一列被用了两次——**列重合**，不是零列。

**所以 781 排掉的是"零列"，而不是"列退化"**。零列被排除（$a\ge1$ ⟹ $V^+$ 无零列），但列重合（或更一般的"$V$ 的列落在低维空间里"）仍可实现。

## 对 G2 的最终裁决

$$\textbf{G2（}a\ge1\ \text{且}\ q>d'\Rightarrow\text{可行）}\qquad\textbf{推翻，原问题层反例见上}.$$

同时它也说明：**外层不是自动成立的**，$\exists U$ 有真实内容——这对硬度方向是好消息（gadget 的入口），对算法方向是坏消息（不能靠"$a\ge1$ 就自动可行"）。

## 复核（ChatGPT，同日）

**它确认了结论**，并把 gcd 算得更细：记 $a_0=\lambda-p_0+2$、$b=1-p_1$、$c=-p_2$，全部二阶子式是 $a_0(\lambda+3)$、$b(\lambda+3)$、$c(\lambda+3)$ 的两两重复，故

$$\gcd=\left(\lambda+3\right)\cdot\gcd(a_0,b,c).$$

$a_0$ 是首一一次，所以 $(b,c)\ne(0,0)$ 时 $\gcd=\lambda+3$；$b=c=0$ 时 $\gcd=(\lambda+3)(\lambda-p_0+2)$。**两种情形都 $\ne1$**，结论不变。

**它的一个反对意见不成立**：它说"$a\ge1$ 不能推出 $V$ 无零列"，并举 $T=U=\operatorname{span}\{e_1,e_2\}$、$V$ 的基取 $e_1,e_2$ 时第三列为零。但 781 排的是 **$V^+$**（右逆）的零列，不是 $V$ 的零列：$VV^+=I_{d'}$，故 $V^+$ 的任何一列都不能为零。$V$ 本身有零列完全可能（$U\subseteq\{x_j=0\}$ 时），而且**无害**——$P$ 的零列只是让含该列的子式消失，$\operatorname{rank}(\lambda X-B)$ 不受影响。

**它给的分层建议（采纳）**：把退化分成
1. **表示层**：$V$ 的 Plücker 支撑（决定哪些列指标集参与）；
2. **谱层**：$\lambda X-B(y)$ 的公共有限秩亏点（决定 gcd 是否非平凡）。

并指出：由于 $V$ 行满秩有右逆，$\lambda X-B$ 的 $d'$-子式与 $P$ 的生成同一理想，故 $\gcd$ 与 $V$ 无关——**$\gcd$ 只由 $X$ 与 $B(y)$ 决定**。

**与 773 的关系**：773 已经给出"整条纤维是否全坏"的精确判据——在纤维自己的坐标上算 $\deg_\lambda g$：$=0$ 则泛点可行（且开稠密），$\ge1$ 则**每一点**都坏。所以 782 的实例就是 $\deg g=1$ 的情形，无须另立判据；外层要问的是**哪些 $U$ 使 $\deg g_U=0$**。

## 剩下的问题

把 773 的 branch (ii)（$\gcd$ 有 $\mathbb C[\lambda]$ 正次数因子）**翻译成 $U$ 的条件**：

> 何时 $UZ''\subseteq U+T$ 且 $\lambda X-B$ 的 $d'$-子式带一个与 $\theta$ 无关的公因子？

本实例给出一种机制（$V$ 的列重合）。下一个问题是：这是不是唯一的机制？如果是，外层就化成"检查 $V$ 的列秩"，可以多项式判定；如果不是，需要枚举机制。

## 相关文件

- [779](779_g1_refuted.md)、[780](780_grassmann_all_feasible.md)、[781](781_chatgpt_audit_g2.md)、[773](773_generic_gcd_dichotomy.md)

## 状态

- 反例：**[精确验证]**（符号 gcd = $\lambda+3$，与 $p$ 无关）；
- G2：**推翻**（原问题层）；
- 零列 vs 列重合：**[已证-纸面]**（781 的排除只针对零列）；
- 未做：机制是否唯一；可实现 $(A,C,L)$ 的显式验证（压缩判据已由 773 保证，但按项目纪律应补一次）。
