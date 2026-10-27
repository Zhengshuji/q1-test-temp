# 一个 conditioned-invariant 子空间的维数优化问题

## 0. 问题

给定 $A\in\mathbb R^{n\times n}$、子空间 $S\subseteq\mathbb R^n$、$B\subseteq\mathbb R^n$。称子空间 $W$ 是 $(A,B)$-**不变**的，若
$$A W\subseteq W+B .$$
定义
$$P(A,B,S)=\min\big\{\dim W:\ W\supseteq S,\ A W\subseteq W+B\big\}.$$

（即"包含 $S$ 的最小 $(A,B)$-不变子空间"。它的对偶形式是"含于 $F$ 的最大 conditioned-invariant 子空间"。）

---

## 1. 已确认的事实

**(1) 两个端点都是多项式。**
$B=0$ 时 $P=\dim\langle S\rangle_A$（$A$-不变闭包，Kleiman–Krener 迭代）；$B=\mathbb R^n$ 时 $P=\dim S$。

**(2) 等价形式。**
$$A W\subseteq W+B\iff\exists\varphi\in\operatorname{Hom}(\mathbb R^n,B):\ (A+\varphi)W\subseteq W .$$
（证：$\Leftarrow$ 显然；$\Rightarrow$ 在 $W$ 上取 $\varphi(w)=-(Aw)$ 的 $B$-分量，再线性延拓。）
于是
$$\boxed{\ P(A,B,S)=\min_{\varphi\in\operatorname{Hom}(\mathbb R^n,B)}\dim\big(\langle S\rangle_{A+\varphi}\big)\ }$$
其中 $\langle S\rangle_{A+\varphi}$ 是 $A+\varphi$ 的不变闭包。$40/40$ 个随机实例上此等式成立。

**(3) 格结构。**
在 $\mathbb F_3^4$ 上枚举全部 $212$ 个子空间、$6$ 组随机 $(A,B)$，共有 $751$ 个 $(A,B)$-不变子空间、$51118$ 个二元组：

| 运算 | 例外数 |
|---|---|
| $W_1+W_2$ 仍不变 | $\mathbf{0}$ |
| $W_1\cap W_2$ 仍不变 | $\mathbf{13245}$ |

即：族对**和**封闭，对**交不封闭**。

**(4) 自然算法都失败。**

| 算法 | 与精确最小一致 |
|---|---|
| 闭包（$\varphi=0$）| $11/120$ |
| 链 $S,\ S+AS,\ S+AS+A^2S,\dots$ 上第一个满足 $AW\subseteq W+B$ 的元素 | $66/80$ |

**(5) 对偶。**
$L$ 是 $(A,\ker D)$-conditioned invariant $\iff L^{\perp}$ 满足 $A^{\mathsf T}(L^{\perp})\subseteq L^{\perp}+\operatorname{im}D^{\mathsf T}$（$60/60$ 随机验证）。于是
$$\max\{\dim L:\ L\subseteq F,\ A(L\cap\ker D)\subseteq L\}=n-P\big(A^{\mathsf T},\operatorname{im}D^{\mathsf T},F^{\perp}\big).$$

---

## 2. 问题

**Q1**：$P(A,B,S)$ 有多项式算法吗？或者它是 NP-hard？

**Q2**：文献里"**包含** $S$ 的最小 $(A,B)$-不变子空间"（注意不是"含于 $K$ 的最大 $(A,B)$-不变"）有没有算法或复杂度结果？我查到的格论结果（Wonham 一类）只覆盖"最大 $(A,B)$-不变含于 $K$"与"最小 conditioned invariant 含 $S$"这两个角落。

**Q3**：$(A,B)$-不变族对和封闭、对交不封闭。这个"半边格"结构是否已经排除了任何闭包/迭代型算法？有没有文献专门处理这种"非格"的子空间族上的维数优化？

**Q4**：形式 (2) 是"对秩约束扰动 $\varphi$ 最小化 Krylov 闭包维数"。这是否是已知问题（例如与最小秩、稀疏恢复、或者"最小 Krylov 维数"相关）？

**Q5**：若 $P$ 是 NP-hard，有没有已知的归约？若有，归约自哪个问题？

---

## 3. 数据（可复现）

- $\mathbb F_3^4$：$212$ 个子空间；
- 随机 $(A,B)$ 六组：$(A,B)$-不变子空间 $751$ 个，二元组 $51118$；和对封闭 $0$ 例外，交不封闭 $13245$ 例外；
- 随机 $(A,B,S)$ $120$ 组：闭包 $11/120$，链式 $66/80$（$80$ 组）；
- 对偶 $60/60$；等价形式 (2) $40/40$。

---

## 4. 来源

这个问题来自最小阶功能观测器的阶数计算：$q_{\min}$ 的代数部分为
$$q_{\mathrm{alg}}=r+\dim(E\cap K)-L_{\max},$$
其中 $L_{\max}$ 正是"含于 $F$ 的最大 conditioned-invariant 子空间"的维数（$E=\ker C\cap L_0^{\perp}$，$K=\ker[C;CA]$，$F=(E\cap K)\cap A^{-1}E$）。所以 $P$ 的复杂度决定了这条计算路线的复杂度。
