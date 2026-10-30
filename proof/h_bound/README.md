# 必要条件：$\operatorname{rank}[V\mid Z]<n-p$（否则 $(S)$ 必失败）

> 2026-10-30。这是 P2（arXiv:2609.37992）阶判据的一个**结构性必要条件**，也解释了 P2 例子在 $q=4$ 上的 all-bad
> （无需概率：在 $h=n-p$ 的点上 $(S)$ 必然失败）。

## 记号

固定 $(A,C,L)$（$L$ 为 $q$ 行的增广）、阶 $q$、$d=n-p-q$、$Z\in\mathbb R^{n\times d}$（列满秩、$CZ=0$、$LZ=0$），
$V$ 的列张成 $\ker[C;CA]$（$\dim=n-r_1$，$r_1=\operatorname{rank}[C;CA]$），$h=\operatorname{rank}[V\mid Z]$。
铅笔 $P(\lambda)=[(\lambda I-A)V\mid Z]$，$(S)$：$\operatorname{rank}P(\lambda)=h\ \forall\lambda$。

## 定理

**若 $h=n-p$ 且 $\dim V\ge1$，则 $(S)$ 失败**（对任意满足 $(A)$ 的 $Z$）。

*证明*：
1. **所有列都在 $\ker C$ 里**：对 $v\in V$，$C(\lambda I-A)v=\lambda Cv-CAv=0$（$V\subseteq\ker C\cap\ker CA$）；
   对 $z\in Z$，$Cz=0$ ✓。故 $\operatorname{col}P(\lambda)\subseteq\ker C$，$\dim\ker C=n-p=h$。
2. 取坐标使 $\ker C=\operatorname{span}\{e_1,\dots,e_h\}$。则 $P$ 的每个列的后 $p$ 个分量都是 $0$。
   因此任何用到后 $p$ 行的 $h\times h$ 子式**恒为零**；唯一可能非零的极大子式是**前 $h$ 行**的 $h\times h$ 行列式
   $\det\tilde P(\lambda)$（即 $P(\lambda)$ 在 $\ker C$ 的一组基下的矩阵）。
3. 于是 $\operatorname{rank}P(\lambda)=h\iff\det\tilde P(\lambda)\ne0$。
4. $\det\tilde P$ 的 $\lambda$-次数 $=n-r_1=\dim V\ge1$（$\lambda$ 只出现在前 $n-r_1$ 列），
   且最高次系数 $=\det[V\mid Z]\ne0$（因 $h=\operatorname{rank}[V\mid Z]$）⟹ **非常数** ⟹ 有复根 $\lambda^*$ ⟹ $\operatorname{rank}P(\lambda^*)<h$ ⟹ $(S)$ 失败 ✓。$\square$

**推论**：
$$\text{阶 }q\text{ 可行}\ \Longrightarrow\ \operatorname{rank}[V\mid Z]<n-p\ \ \text{或}\ \ \dim V=0 .$$
由于 $V+Z\subseteq\ker C$，$h\le n-p$ 恒成立，所以可行点是**严格低于** $n-p$ 的 $h$。

## 实例核对

参见 [c215_h_bound.py](../layer_program/c215_h_bound.py)（P1/P2 例子、随机 $\Theta$）：

| 实例/阶 | 采样 | $h=n-p$ 的点 | $(S)$ 成立 | 说明 |
|---|---|---|---|---|
| P2 $q=4$ | 12 | **12** | **0** | 全部在 $h=n-p$ ⟹ 定理给出必失败（**无需概率**）|
| P2 $q=5$ | 12 | 0 | 12 | $h<n-p$，可能可行 ✓ |
| P1 $q=4$ | 12 | 0 | 12 | $h<n-p$ ✓ |

**补充观察（重要）**：在 P2 例子 $q=4$ 处，存在 $Z\subseteq V\cap\ker[C;L]$（$\dim=2$）使 $h=4$、$(S)$ **成立**——
但这样的 $Z$ **违反 $(A)$**（$\operatorname{rank}[Z,AZR_Z]=4\ne d=2$）。
而全部 486 个 $(A)$-点上都有 $r=\operatorname{rank}(CAZ)=d=2$ ⟹ 落在定理的 $h=n-p$ 情形。
$$\boxed{\ \text{q=4 的 all-bad 的**确定性解释**：}(A)\ \text{成立的 }Z\ \text{都满足 }r=d\ \Rightarrow\ h=n-p\ \Rightarrow\ (S)\ \text{必失败}\ }$$
（"$(A)\Rightarrow r=d$" 只是实例内的观察，尚未证明普遍成立；若成立，则任意实例在 $h=n-p$ 的阶上恒不可行。）

### 把"$(A)\Rightarrow r=d$"在实例内查遍（$r<d$ 的除子）

$r<d$ 当且仅当 $\operatorname{im}W$ 与 $N:=\ker(CAK_L)$ 非平凡相交 —— 这是 $\mathrm{Gr}(d,m_L)$ 里的一个**除子**（随机采样碰不到）。
[c216_rdivisor.py](../layer_program/c216_rdivisor.py) 显式构造该除子上的 240 个 $W$：**$(A)$ 成立 0 个** ⟹ 本实例中 $(A)\Rightarrow r=d$（网格范围内）。
结合上面的定理：**$q=4$ 的 all-bad 是确定的**（$[精确验证]$；普遍证明未做）。

## 与项目旧结果的关系

这条"必须严格低于 $n-p$"的退化条件，与本项目旧的"需要模 $B$ 的特征方向"（[../rho1_layer/theorem.md](../rho1_layer/theorem.md) 定理 11.1）
是同族现象：可行层必有一个"退化维数"。联系尚未建立。

## 状态

- 定理：**[已证-纸面]**（本文件的证明）。
- 验证：**[精确验证]**（[c215_h_bound.py](../layer_program/c215_h_bound.py)）；验证的是"$h=n-p$ 时 $(S)$ 失败"与"可行点 $h<n-p$"，不是定理的全部（定理是普遍的）。
