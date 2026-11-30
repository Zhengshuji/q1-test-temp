# 838 非冗余扩展的两个必要条件：$m\ge t+1$ 与 $\eta_B\ge1$

## 目标

把"自由行扩展"放到基准 $B=\operatorname{row}H_0+\operatorname{row}H_{A,0}$ 的商空间上，证明两条参数无关的必要条件，
并核对 830/834/835。附 837 精确改写的一个 caveat（谱缺陷信息）。

## 设定

$B=\operatorname{row}H_0+\operatorname{row}H_{A,0}$，$s_0=\dim B$；$Q_B=\mathbb C^{1\times k}/B$，$\pi_B$ 为商映射。

$$\mathcal E_B=\{(\pi_B(\ell N),\pi_B(\ell AN)):\ell\in\mathbb C^{1\times n}\},\quad
X_B=\operatorname{pr}_1(\mathcal E_B),\quad
D_B=\{y:(0,y)\in\mathcal E_B\},\quad
\eta_B=\dim(X_B\cap D_B).$$

设存在完整可行解，$r=\operatorname{rank}H$，$t=r-s_0$。若 $t>0$（非冗余），记 $X=\pi_B(RN)$、$Y=\pi_B(RAN)$（$m$ 行）。

由 $(5a)$ 与 $(5b)$ 在 $\lambda=0$：$\operatorname{row}H_A=\operatorname{row}H$，故

$$\operatorname{row}X=\operatorname{row}Y=:U,\qquad \dim U=t. \tag{1}$$

## 定理 1（$m\ge t+1$，[已证-纸面]）

$$t>0\ \Longrightarrow\ m\ge t+1,\qquad\text{即}\quad r\le s_0+m-1.$$

**证明.** 若 $m=t$：$\operatorname{rank}X=t=m$，写 $X=UV^{\mathsf T}$（$U\in\mathbb C^{t\times t}$ 可逆，$V^{\mathsf T}$ 行满秩）；
由 $\operatorname{row}Y=\operatorname{row}X$，$Y=AV^{\mathsf T}$（$A\in\mathbb C^{t\times t}$）。于是
$$\operatorname{rank}(\lambda X-Y)=\operatorname{rank}((\lambda U-A)V^{\mathsf T})=\operatorname{rank}(\lambda U-A).$$
$\det(\lambda U-A)$ 是正次数复多项式，必有根 $\lambda_0$，使 $\operatorname{rank}(\lambda_0X-Y)<t$，与 $(5b)$ 矛盾。$\square$

**推论**：834 的 $s_0=0,m=1$ 给 $t>0\Rightarrow r\le0$，故**无任何非冗余扩展**——不必再算 $\lambda=1$。

## 定理 2（$\eta_B\ge1$，[已证-纸面]）

$$t>0\ \Longrightarrow\ \eta_B\ge1.$$

**证明.** 由 $\mathcal E_B$ 线性，定义 $T:X_B\to Q_B/D_B$，$T(x)=y+D_B$（$(x,y)\in\mathcal E_B$），良定。
$U\subseteq X_B$，且 $Y$ 的每一行是 $X$ 的行的组合，故 $T|_U:U\to Q_B/D_B$ 的像为 $(U+D_B)/D_B$。

若 $U\cap D_B=0$，则 $U\to(U+D_B)/D_B$ 是单射，$\dim(U+D_B)/D_B=t$；于是 $T|_U$ 是 $U$ 到 $t$ 维空间的同构。
在基下 $Y=TX$ 迫使 $\lambda X-Y$ 对应 $\lambda I-T_U$，它在 $T_U$ 的某个特征值处掉秩，与 $(5b)$ 矛盾。
故 $U\cap D_B\ne0$，即 $\eta_B\ge1$。$\square$

## 三个例子的核对

| 例 | $s_0$ | $m$ | $t=r-s_0$ | 定理 1 | $\eta_B$ | 结论 |
|---|---|---|---|---|---|---|
| 830 | 2 | 0 | 0 | —（冗余）| 0 | 秩钉死 |
| 834 | 0 | 1 | 1（若存在）| $r\le0$，矛盾 | 0 | 无扩展 |
| 835 | 1 | 2 | 1 | $r\le2$，可行 $r=2$ | 1 | 有间隙，非冗余可能 |

835 的 $B=\operatorname{span}\{e_1\}$（$H_0=H_{A,0}=e_1$），与 837 的 $S$ 相同；$D_B=\operatorname{span}\{\bar e_2\}$，$\eta_B=1$。

## Caveat：837 的 $\mathcal E_S$ 在降秩谱点可能丢信息

837 用 $S=\operatorname{row}H_0$ 而非 $B$，且把精确改写 (IC) 建立在 $\mathcal E_S$ 上。当 $P_0(\lambda)$ 在 $\lambda_0$ 降秩时，
$\pi_S(\ell AN)$ 丢掉了自由行在 $S/\operatorname{row}P_0(\lambda_0)$ 中的补秩信息。

一个充分的分因子条件：令

$$K_S=\{\ell:\ell N\in S,\ \ell AN\in S\},$$

若 $K_S(\lambda N-AN)\subseteq\operatorname{row}P_0(\lambda)$ 对一切 $\lambda$ 成立，则 $\mathcal E_S$ 足够。这只是一个**充分**条件。

**835 不满足**：$S=\operatorname{span}\{e_1\}$，$K_S=\{\ell=(\ell_1,0,0,0,\ell_5)\}$，
$$\ell(\lambda N-AN)=((\lambda-1)\ell_1-\ell_5,\ -\ell_5,\ 0).$$
在 $\lambda=1$ 为 $(-\ell_1-\ell_5,-\ell_5,0)$，而 $\operatorname{row}P_0(1)=0$；取 $\ell_5\ne0$ 即不满足包含。

**而且 835 的 (IC) 确实不精确**（$\lambda=1$ 直接核验）：可行 $\iff c=0$、$\det[b,s]\ne0$ 时，
$X$ 的行是 $(b_i,0)$、$Y$ 的行是 $(s_i,0)$（$Q$ 坐标），故
$$\operatorname{rank}[H_0;X]=2\quad(\text{$H_0=e_1$ 与 $X$ 的 $e_2$ 方向独立}),$$
而 $P_0(1)=0$、$\operatorname{rank}[P_0(1);X-Y]=\operatorname{rank}(X-Y)=1$（$X-Y$ 的行都在 $e_2$ 方向）。
(IC) 在 $\lambda=1$ 给出 $1=2$，失败。

真正的 $P(1)=H-H_A$ 还含 $S$-分量 $-s_i e_1$，使秩回到 2；这个分量不在 $\mathcal E_S$ 里。
**所以 838 最初的 caveat 成立**：$S_*\subsetneq S$ 时 $\mathcal E_S$ 可能丢信息（835 即失败例）。
但 [841](841_minimal_quotient.md) 证明：把商空间换成 $S_*$ 本身即无损，835 的 $S_*=0$ 使商平凡、$(\mathrm{IC}_*)$ 精确。
所以正确的修正是"商 $S_*$"，而不是"必须用 $B$"。

> **二次修正记录（2026-11-30）**：本轮中途曾误称"835 的 (IC) 精确"，原因是把
> $\operatorname{rank}[H_0;X]$ 算成 1（用了错误的 $X$ 代表）。正确值是 2，IC 在 $\lambda=1$ 失败；
> 该"修正"已撤回，838 原判断恢复。

## Lean（代数核心，[Lean]）

源文件：[lean/EigenCore.lean](../lean/EigenCore.lean)。在 WSL 树中单文件编译：

```
cd ~/WorkSpace/lean4/MyProof && export PATH="$HOME/.elan/bin:$PATH"
lake env lean MyProof/Q1EigenCore.lean    # exit 0
```

声明（`#print axioms` 均为 `[propext, Classical.choice, Quot.sound]`，无 `sorryAx`）：

- `Q1Eigen.exists_eigenvector`：$\exists l\ v,\ v\ne0\wedge T v=l\bullet v$；
- `Q1Eigen.exists_singular_pencil`：$\exists l\ v,\ v\ne0\wedge(l\bullet1-T)v=0$；
- `Q1Eigen.exists_not_injective_pencil`：$\exists l,\ \neg\operatorname{Injective}(l\bullet1-T)$。

**覆盖范围**：只证 838 依赖的代数核心（复域特征值存在 ⇒ 某 $\lambda$ 使 $\lambda I-T$ 奇异）；
**未**形式化 $m\ge t+1$ 的行空间/矩阵部分，也**未**形式化 $\eta_B$ 的商空间构造。

**构建范围**：单文件编译，未加入 `MyProof.lean` 聚合，故不是 `lake build MyProof` 覆盖；
若后续要在聚合中引用，需登记 `STATEMENT_MAP` 并整图构建。

## 等级与状态

- 定理 1、2 与 835 的 $K_S$ 计算：**[已证-纸面]**；
- 代数核心：**[Lean]**（上述三个声明）；
- 未用采样。

## 相关文件

- [837](837_rank_budget.md)、[831](831_saturated_extension_rigidity.md)、[832](832_quotient_extension.md)、
  [834](834_non_saturated_counterexample.md)、[835](835_R4_counterexample.md)。
