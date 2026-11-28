# 799 猜想 (O) 被推翻：开放区可以有可行实例（$q>d'$）

> 2026-11-28。798 提出 (O)（开放区 ⟹ 恒 NO）。ChatGPT 给出一个 $q>d'$ 的小反例，我用校准过的 `fibre_lib` 复核：**可行**。(O) **推翻**。
> 状态：**[精确验证]**（反例 + 复核）。

## 反例（ChatGPT）

$$k=3,\quad t=2,\quad d'=1,\quad q=2,\quad T=\operatorname{span}\{e_1,e_2\},\quad U=U_0=\operatorname{span}\{e_1\},\quad Z''=0,$$

$$H=\begin{bmatrix}1&0&0\\1&0&0\end{bmatrix}\quad(\text{两行都是 }e_1).$$

- $s=\dim(U_0\cap T)=1>d'+t-k=0$ ✓ 开放区；$U+T=T\subsetneq\mathbb C^3$ ✓；$q=2>d'=1$ ✓；
- 相容：$UZ''=0\subseteq U+T$ ✓（$Z''=0$ 时对任何 $U$ 都自动）；
- 纤维：$Z''=0$ ⟹ $F_i=T\cap U=U$ ⟹ $G'_i=(y_i,0,0)$ 自由；
- 铅笔：$P(\lambda)=\begin{bmatrix}\lambda-y_1&0&0\\\lambda-y_2&0&0\end{bmatrix}$；
- $d'=1$ ⟹ 1-子式就是元素，$\gcd(\lambda-y_1,\lambda-y_2)=1$（generic $y_1\ne y_2$）⟹ **可行** ✓。

## 复核（用 797 校准过的工具）

```
rank H = 1   a = 1   d+t-k = 0
G = [[c0_0 + c0_1, 0, 0], [c1_0 + c1_1, 0, 0]]
gcd degree = 0    gcd = 1
```

与手算一致 ✓。反例成立，(O) **推翻**。

## 为什么 (O) 的直觉错了

我原来的猜测是"$U+T\ne\mathbb C^k$ ⟹ $U$ 被迫贴着 $Z''$ 的谱点 ⟹ 必有固定秩亏点"。ChatGPT 指出：$\varphi\in(U+T)^\perp$ 只给出 $P(\lambda)\varphi=0$，即**一个右核方向**；但 $\operatorname{rank}P\le d'$ 本来就有 $k-d'$ 维右核空间，多一个方向推不出 $\operatorname{rank}<d'$。

而反例里真正起作用的是：**不同行的纤维参数各自独立地移动同一个 $U$ 方向上的系数**——$\lambda=y_1$ 与 $\lambda=y_2$ 一般没有公共解，于是公共根不存在。

## 对复杂度图景的影响

- 798 的"RP + 恒 NO"图景**不成立**；开放区需要单独处理；
- 但注意：本反例的 $Z''=0$ 使**相容对一切 $U$ 自动**——所以它的相容层是"厚"的（整张 $\mathrm{Gr}$），并不是 796 所说的"薄层"。也就是说 794 的**充分条件**（$d'+t-k\ge s$）可以放松成"相容层在 $\mathrm{Gr}$ 里不被坏集吞掉"，而 (O) 的反例恰好落在放松后的 RP 区域里。

$$\boxed{\text{正确的判据应写成：相容层是否整条落进坏集（789），而不是只看 }d'+t-k\text{ 与 }s\text{ 的大小。}}$$

## 与已有结论的关系

- 794（RP regime $d'+t-k\ge s$）：仍成立，但只是充分条件；
- 795（$t=1$ 有限枚举）、796（边界表）、798（(O)）：798 的猜想**推翻**，796 的表里"开放区 = 恒 NO"的暗示要删掉；
- 789 的"负面实例 = 整层落进坏集"仍然是**正确**的刻画。

## 相关文件

- [798](798_open_region_scan.md)（(O) 原陈述）、[796](796_open_region_boundary.md)、[794](794_RP_regime.md)、[789](789_negative_instances_shape.md)

## 状态

- 反例：**[精确验证]**；
- (O)：**推翻**；
- 正确的判据：相容层 ⊆ 坏集（789），而非 $d'+t-k$ 与 $s$ 的大小比较；
- 未做：把 794 的 RP 论证推广到"相容层厚但 $U+T\ne\mathbb C^k$"的情形。
