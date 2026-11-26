# 648 严格证明：$S=e_1$、$Z'=C_3$ 时秩 1、秩 2 都不可能（但 $\omega=0$ 可行）

> 2026-11-27。把 645/646 的数值证据升级为对秩 1、秩 2 的严格排除。
> **更正**：该实例并非不可行——$r_0=0$ 时 $L=0$ 给出 $\omega=0$ 的可行解。
> 状态：**[已证-纸面]**。

## 设定

$k=q=3$、$Z'=\begin{bmatrix}0&1&0\\0&0&1\\1&0&0\end{bmatrix}$、$S=\operatorname{span}\{e_1\}$、$H_0=0$（$r_0=0$）。

$K=S^\perp=\operatorname{span}\{e_2,e_3\}$；$K_\infty=\operatorname{span}\{e_2\}$，$\omega^*=2$。

## 引理

$G$ 的每一行在 $S$ 内 ⇒ 对任意 $x\in S^\perp=K$：$Gx=0$，即
$$ZHx=HZ'x\qquad(x\in K).$$

## 秩 2 不可能

$H|_{K_\infty}=0$（639）且 $\operatorname{rank}H=2$ ⇒ $\ker H=\operatorname{span}\{e_2\}$。
取 $x=e_2\in K$：$He_2=0$ ⇒ $ZHe_2=0$，故
$$0=Ge_2=-HZ'e_2=-He_3\ \Rightarrow\ He_3=0 .$$
于是 $\ker H\supseteq\operatorname{span}\{e_2,e_3\}$，$\operatorname{rank}H\le1$——矛盾。

## 秩 1 不可能

$H=uv^{\mathsf T}$，$v_2=0$（$\ker H\supseteq K_\infty$）。
$x=e_2$：$0=Ge_2=-u(v\cdot e_3)=-u v_3$ ⇒ $v_3=0$ ⇒ $v\propto e_1$。
$x=e_3$：$0=Ge_3=Zu\,v_3-u(v\cdot e_1)=-u v_1$ ⇒ $v_1=0$——矛盾。

## $\omega=0$ 可行

$r_0=0$ ⇒ 取 $L=0$（$R=0$）：$H=H_A=0$，$(5a)(5b)$ 均成立。
所以该实例**是可行的**（$q_{\min}=0$）。

## 结论

- 秩 1、秩 2 不可能（严格证明）；
- 但 $\omega=0$ 可行 ⇒ 实例可行；
- 644 的猜想**未被反驳**；
- 派生事实：**$r_0=0$ 的实例恒可行**（$L=0$）；因此 q1_true 的 hardness 必须用 $r_0\ge1$。

## 状态

- 秩 1/2 不可能：**[已证-纸面]**；
- 实例可行（$\omega=0$）：**[已证-纸面]**；
- 645/646 的“不可行”解读：**更正**（仅指秩≥1）。
