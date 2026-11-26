# 520 首个 sound 乘法 gadget：$q=3$、$n=5$，可行 $\iff z=xy$

> 2026-11-27。在 519 的压缩门上完成落地：找到显式 $n=5$、$p=1$、$q=3$ 的观测器数据，使得
> $$\boxed{(5a)\ \text{恒成立},\qquad (5b)\iff z=xy,}$$
> 因而 **q1 可行 $\iff z=xy$**。这是本路线第一个 sound（双向）的乘法 gadget。
> 状态：**[已证-纸面]** + **[精确验证]**。

## 数据

$n=5$、$C=e_5^{\mathsf T}$、
$$A=\begin{bmatrix}
-2&0&0&0&0\\
0&-2&0&0&0\\
0&0&2&0&0\\
2y&2&-2&0&0\\
0&0&0&1&0
\end{bmatrix},\qquad
L_0=\begin{bmatrix}
z&x&0&-1&0\\
y&1&0&2&0\\
0&0&1&2&0
\end{bmatrix}.$$
（$Ae_5=e_4$ ⇒ $CA=e_4^{\mathsf T}$，$K_0=\ker[C;CA]=\operatorname{span}(e_1,e_2,e_3)$，$k=3$；
$A(K_0)\not\subseteq K_0$，$E$ 的第 4 行为 $(2y,2,-2)$。）

压缩：$N=I_3$、$H_0=L_0N$、$H_{A,0}=L_0AN$，其中
$$H_0=\begin{bmatrix}z&x&0\\y&1&0\\0&0&1\end{bmatrix},\qquad
H_{A,0}=\begin{bmatrix}-2(x+1)y&-2(x+1)&2\\2y&2&-4\\4y&4&-2\end{bmatrix}.$$

## $(5a)$ 恒成立

- $z\ne xy$：$\det H_0=z-xy\ne0$，$\operatorname{row}H_0=\mathbb C^3$，行包含自动成立；
- $z=xy$：$h_1=(xy,x,0)=x h_2$，故 $\operatorname{row}H_0=\operatorname{span}\{h_2,h_3\}$；而
  $$H_{A,0}\ \text{的三行}= -2(x+1)h_2+2h_3,\quad 2h_2-4h_3,\quad 4h_2-2h_3,$$
  都在 $\operatorname{span}\{h_2,h_3\}$ 里。$\square$

## $(5b)\iff z=xy$

**$z\ne xy$**：$\operatorname{rank}H_0=3=\omega$，$(5a)$ 给 $H_{A,0}=ZH_0$（$Z$ 为 $3\times3$），
$$P(\lambda)=(\lambda I_3-Z)H_0,\qquad \operatorname{rank}P(\lambda)=\operatorname{rank}(\lambda I_3-Z).$$
$\det(\lambda I_3-Z)$ 是首一三次多项式，在 $\mathbb C$ 上有根，故某个 $\lambda$ 处 $\operatorname{rank}P<3$，$(5b)$ 失败。

**$z=xy$**：$\omega=2$，精确计算 $\lambda H_0-H_{A,0}$ 的全部 $2\times2$ 子式的 gcd：
$$\gcd=1\qquad(\text{符号 }x,y;\ \text{含 }x=0\text{ 的特化}).$$
故 $\operatorname{rank}P(\lambda)=2$ 对一切 $\lambda$，$(5b)$ 成立。$\square$

## 原始矩阵核验（$n=5$）

| 点 | $\operatorname{rank}[L;CA;C]$ | $\operatorname{rank}[LA;L;CA;C]$ | $\lambda=0,1,2,3$ 处 $\operatorname{rank}[\lambda L-LA;CA;C]$ | $\det$ |
|---|---|---|---|---|
| $(2,3,6)$（门） | 4 | 4 | 4,4,4,4 | $0$ |
| $(2,3,7)$（门外） | 5 | 5 | 5,5,5,5 | $(\lambda+2)(\lambda^2+12)$ |
| $(0,3,0)$（门） | 4 | 4 | 4,4,4,4 | $0$ |
| $(0,3,5)$（门外） | 5 | 5 | 5,5,5,5 | $5(\lambda+2)(\lambda^2+12)$ |

门外点 $\det$ 有根（$\lambda=-2,\ \pm2\sqrt3 i$）⇒ $(5b)$ 失败；门内 $\det\equiv0$ 但秩恒 4（由压缩 gcd=1）。

脚本：[520b_verify.py](520b_verify.py)（压缩层 gcd）、[520c_original_check.py](520c_original_check.py)（原始矩阵）。

## 意义

- **第一个 sound 乘法 gadget**：$(5a)$ 恒成立、$(5b)$ 精确等价于 $z=xy$，且是真实观测器数据（$E\ne0$）；
- 关键是把门放进 $(5b)$（$\omega=2<q=3$），而不是 $(5a)$——518 的 $\omega=q$ 障碍被绕开；
- 变量 $x,y,z$ 是 $A$ 与 $L_0$ 的条目（输入控制），不存在 $R=0$ 置零问题（$q=r_0$）。

## 下一步

1. 检查这个 gadget 能否与 296 的非零门、303 C 的输入控制门组合（wiring/equality）；
2. 检查 gadget 的“输入”是 $A,L_0$ 的条目——归约里如何把目标变量写进去（编码规模、$x,y,z$ 的取值范围）；
3. 若组合通过，进入 $\exists\mathbb R$-hardness 的归约骨架。

## 状态

- $(5a)$ 恒成立：**[已证-纸面]**；
- $(5b)\iff z=xy$：**[已证-纸面]**（门外：特征值；门内：符号 gcd=1）+ **[精确验证]**（原始矩阵四点）；
- 组合/归约：**[未做]**。
