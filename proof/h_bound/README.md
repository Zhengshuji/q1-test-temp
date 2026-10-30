# 方阵情形的谱障碍：$\ker C=\mathcal V\oplus Z$ 时 $(S)$ 必失败（更正版 2026-10-30，含宽矩阵数据）

> 本文件经历过一次更正：原先把结论写成"$h=n-p\Rightarrow(S)$ 失败"（无条件），**错了**；
> 宽矩阵反例见 [proof/refuted/README.md](../refuted/README.md) **R13**。
> 正确的形式是下面的"互补障碍"，它要求**同时**满足列数 $N_c=h$ 与 $h=n-p$。

## 记号

$L$ 为 $q$ 行增广、$\operatorname{rank}[C;L]=p+q$（P2 的假设，[../l0_reduction/README.md](../l0_reduction/README.md) 可保证），
$d=n-p-q$，$Z$ 的列张成 $\ker[C;L]$，$V$ 的列张成 $\ker[C;CA]$（$\dim n-r_1$），
$h=\operatorname{rank}[V\mid Z]$，铅笔 $P(\lambda)=[(\lambda I-A)V\mid Z]$，列数 $N_c=(n-r_1)+d$。

## 定理（互补障碍）

**若 $V\cap Z=0$ 且 $V+Z=\ker C$（即 $\ker C=\mathcal V\oplus Z$）且 $\dim V\ge1$，则 $(S)$ 失败**（对满足 $(A)$ 的 $Z$）。

注意这两个条件是 $N_c=h$（即 $V\cap Z=0$）与 $h=n-p$（即 $V+Z=\ker C$）的合取；由 $d=r_1-p$ 得它只在 $q=n-r_1$ 时可能发生。

*证明*：
1. $P(\lambda)$ 的列全在 $\ker C$ 里（$C(\lambda I-A)V=\lambda CV-CAV=0$、$CZ=0$）。
2. $\ker C=\mathcal V\oplus Z$ 且 $N_c=h=\dim\ker C$ ⟹ 取 $\ker C$ 的基，$P$ 是**方阵** $\tilde P(\lambda)$（$h\times h$），唯一极大子式是 $\det\tilde P(\lambda)$。
3. $\det\tilde P$ 的 $\lambda$-次数 $=n-r_1=\dim V\ge1$，首项系数 $=\det[V\mid Z]\ne0$ ⟹ **非常数** ⟹ 有复根 ⟹ 秩降 ⟹ $(S)$ 失败。∎

## 宽矩阵数据（[c218_wide_case.py](../layer_program/c218_wide_case.py)，随机 $n=5,6$、$p=1,2$、所有 $q$）

| 情形 | 采样 | $(S)$ 成立 |
|---|---|---|
| **方阵**（$N_c=h$）且 $h=n-p$ | 88 | **0** ← 定理 |
| 方阵且 $h<n-p$ | 54 | 54 |
| 宽（$N_c>h$），$h=n-p$ | 114 | 114 |
| 宽，$h<n-p$ | 2 | 2 |

即：在这些采样里，**唯一的谱障碍就是"互补"情形**；其余情形 $(S)$ 都成立。
（这是 `[精确验证]`，不是证明；"其余情形恒成立"未证。）

## 实例

- **P2 例子 $q=4$**：$n=8,p=2,q=4$，$n-r_1=4$ ⟹ $q=n-r_1$，且 $N_c=6=h=n-p$ ⟹ **互补障碍** ⟹ $(S)$ 必失败；
  配合 [c216_rdivisor.py](../layer_program/c216_rdivisor.py)（$r<d$ 除子上 $(A)$ 0/240），得 $q=4$ 的 all-bad 是确定的 ✓。
- **P2 例子 $q=5$**：$q\ne n-r_1$ ⟹ 不可能是互补情形 ⟹ 无障碍（且确实可行）✓。

## 状态

- 定理（互补障碍）：**[已证-纸面]**（方阵 + 互补，本文件）。
- 宽矩阵：**[精确验证 246/246 通过]**；"宽矩阵恒通过"是**猜想**，未证。
- "可行 $\Rightarrow h<n-p$"：**已推翻**（R13）。
- 推论：**只有阶 $q=n-r_1$ 可能被互补障碍挡住**（因为 $d=r_1-p$ 是唯一的相容条件）。

## 猜想（唯一障碍）与数据

**猜想**：设 $Z$ 满足 $(A)$（$CZ=L_0Z=0$、$\operatorname{rank}Z=d$、$\operatorname{rank}[Z,AZR_Z]=d$）。则
$$(S)\ \text{失败}\ \Longrightarrow\ \ker C=\mathcal V\oplus Z\quad(\text{等价地 }N_c=h=n-p,\ q=n-r_1).$$
若成立，则：**阶 $q\ne n-r_1$ 上"$(A)$ 可行 $\iff$ 该阶可行"**（谱条件不再添障碍），阶搜索就只剩一个"被挡住的阶"。

**数据**（[c218_wide_case.py](../layer_program/c218_wide_case.py)，随机 $n=5,6$、$p=1,2$、全部 $q$，精确 gcd）：

| 情形 | 采样 | $(S)$ 成立 |
|---|---|---|
| 互补（方阵 $\wedge$ $h=n-p$）| 177 | **0** |
| 其余全部 | 351 | **351** |

即采样中 $(S)$ 失败**当且仅当**互补。这是 `[精确验证 528 个点]`，**不是证明**；
反向（"互补 ⟹ 失败"）是上面的定理 ✓，正向（"失败 ⟹ 互补"）只是数据。
