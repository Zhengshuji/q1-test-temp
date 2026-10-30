# 谱条件的几何：把 O1 修正成正确的引理（2026-10-30，回应专家 QA9）

> 背景：我们在给专家的报告里写了"incidence 簇闭 ⟹ 投影闭 ⟹ (14b) 是开条件"（观察 O1）。
> 专家指出：**仿射簇的投影一般不必闭**（例：$\{(\theta,\lambda):\theta\lambda-1=0\}$ 投影到 $\theta$ 是 $\mathbb C\setminus\{0\}$）。
> 本文件把这个观察修正为**对本文铅笔成立**的引理，并给出证明；同时给出 (14b) 的 Bézout 表述 ⟹ $\mathrm{DEC}\text{-}\Theta\in\exists\mathbb R$。
>
> 记号（P2，arXiv:2609.37992 Thm 5/6）：固定阶 $q$、$d=n-p-q$、$h(\Theta)=\operatorname{rank}[V\mid Z(\Theta)]$，
> $$P_{\Theta}(\lambda)=[(\lambda I-A)V\mid Z(\Theta)],\qquad (14b):\ \operatorname{rank}P_\Theta(\lambda)=h(\Theta)\ \ \forall\lambda\in\mathbb C .$$
> 其中 $Z(\Theta)=K_LW_I(\Theta)$，$W_I(\Theta)=P_I^{\mathsf T}\binom{I_d}{\Theta}$，$\Theta\in\mathbb R^{(m_L-d)\times d}$；
> $V$ 的列张成 $\ker[C;CA]$（固定）。

## 1. 引理 1（$\lambda=\infty$ 处没有"假失败"）

记 $\mathcal V=\operatorname{col}V$（$\dim=n-r_1$）。对固定 $\Theta$，写 $Z=Z(\Theta)$、$h=\operatorname{rank}[V\mid Z]$。

**引理 1**：存在 $R>0$（依赖 $\Theta$），使得 $|\lambda|>R$ 时 $\operatorname{rank}P_\Theta(\lambda)=h$。

*证明*：$(\lambda I-A)V=\lambda\big(V-\tfrac1\lambda AV\big)$，故 $\operatorname{col}\big((\lambda I-A)V\big)\to\mathcal V$（Grassmann 意义，$\lambda\to\infty$）。
于是 $\operatorname{rank}P_\Theta(\lambda)=\dim\operatorname{col}\big((\lambda I-A)V\big)+\dim\big(Z\bmod \operatorname{col}((\lambda I-A)V)\big)\to\dim\mathcal V+\dim(Z\bmod\mathcal V)=h$。
秩是整数，收敛 ⟹ 最终恒等于 $h$。$\square$

**推论**：在 $\Omega^\star_I=\{\Theta:(14a)\}$ 上（那里已知 $\operatorname{rank}P_\Theta(\lambda)\le h$），“脏”的 $\lambda$ 集合**有界**。
也就是说：**用 $\mathbb P^1$ 紧化不会把 $\lambda=\infty$ 处的东西误算成失败** —— 因为 $\lambda=\infty$ 恰好给出秩 $h$。

## 2. 引理 2（修正后的 O1：不是"闭"，而是"分层闭/可构造"）

**引理 2**：对每个整数 $c$，令 $S_c=\{\Theta:\ h(\Theta)=c\}$（局部闭的分层）。则在 $S_c$ 上
$$\mathrm{Bad}_c:=\{\Theta\in S_c:\ \exists\lambda\in\mathbb C,\ \operatorname{rank}P_\Theta(\lambda)\le c-1\}$$
是 $S_c$ 中的**闭集**；于是 $\mathrm{Good}_c:=S_c\setminus\mathrm{Bad}_c$ 在 $S_c$ 中是**开集**。

*证明*：$W_c=\{(\Theta,\lambda)\in \Omega^\star_I\times\mathbb C:\ \operatorname{rank}P_\Theta(\lambda)\le c-1\}$ 是闭集（子式方程）。
由引理 1，$|\lambda|\gg1$ 时 $\operatorname{rank}P_\Theta(\lambda)=h(\Theta)=c>c-1$，故 $W_c$ 的 $\lambda$-纤维有界。
取 $W_c$ 在 $\Omega^\star_I\times\mathbb P^1$ 中的闭包 $\overline{W_c}$；由引理 1，$\overline{W_c}$ 在 $\lambda=\infty$ 处没有点
（那里秩 $=c$），故 $\overline{W_c}=W_c$ 作为 $\mathbb P^1$-闭集，而 $\Omega^\star_I\times\mathbb P^1\to\Omega^\star_I$ 是 proper，
像 $\mathrm{Bad}_c$ 闭。$\square$

**结论（修正的 O1）**：
$$\text{“}(14b)\text{ 失败”是 \textbf{可构造集}（Chevalley），在每个秩层 }S_c\text{ 上是闭的；}\ \text{它不是无条件闭的。}$$
专家举的 $\theta\lambda-1$ 反例正对应"$h$ 随 $\Theta$ 变化"或"$\lambda=\infty$ 处秩降"的情形；在我们的铅笔里后者不会发生（引理 1）。

**对一般点归约的影响**（专家 §3）：因此正确的表述是**分层 + 逐分量**的：
$$\exists\Theta\in\Omega^\star_I\ \text{满足 }(14b)\iff \exists c,\ \exists\ \text{不可约分量 }X\subseteq S_c\ \text{使}\ X\not\subseteq\mathrm{Bad}_c .$$
在**实**参数上还需要专家 §3.1 的条件（$X$ 定义在 $\mathbb R$ 上、$X(\mathbb R)$ 在 $X$ 中 Zariski 稠密），否则复不可约性说明不了实可行性（反例 $x^2+y^2=0$）。

## 3. 引理 3（Bézout 表述 ⟹ $\mathrm{DEC}\text{-}\Theta\in\exists\mathbb R$）

设 $f_1,\dots,f_s$ 是 $P_\Theta$ 的极大子式（关于 $\lambda$ 的多项式，系数是 $\Theta$ 的多项式，次数有界 $D_0$）。
$$\gcd(f_1,\dots,f_s)=1\ \text{in}\ \mathbb R[\lambda]\iff \exists h_1,\dots,h_s:\ \sum_i h_i(\lambda)f_i(\lambda)=1,\quad \deg h_i\le D .$$
（Bézout 恒等式；$D=\max_i\deg f_i$ 即可。）

把 $h_i$ 的系数当作**新的实未知量**，则"$\sum h_if_i=1$"是**线性**方程（系数是 $\Theta$ 的多项式），
并且 $(14a)$ 是多项式等式组。于是

$$\mathrm{DEC}\text{-}\Theta:\ \exists\Theta\in\mathbb R^{(m_L-d)\times d},\ \exists\{h_i\}\ :\ (14a)\wedge\text{Bézout}\ \in\ \exists\mathbb R .$$

- 实系数多项式：$\gcd$ 在 $\mathbb R[\lambda]$ 与 $\mathbb C[\lambda]$ 上一致（共轭配对）⟹ 用实 Bézout 表述正确 ✓（专家 §5.1）。
- 图卡枚举是**有限析取**（$\binom{m_L}{d}$ 个，指数级）——不影响 $\exists\mathbb R$ 归属 ✓，但影响多项式时间（专家 §9.1）。
- 技术细节（待补）：极大子式的选取（$h\times h$，$h$ 依赖 $\Theta$ 的层）、恒零子式的处理、次数的多项式上界。

## 4. 现在能严格说什么

| 断言 | 等级 |
|---|---|
| 引理 1（$\lambda=\infty$ 处秩 $=h$）| **[已证-纸面]**（本文件 §1）|
| 引理 2（Bad 可构造；每层上闭；Good 每层开）| **[已证-纸面]**（本文件 §2）|
| 引理 3（Bézout ⟹ $\mathrm{DEC}\text{-}\Theta\in\exists\mathbb R$）| **[已证-纸面】**（本文件 §3；细节待补）|
| 一般点归约（复几何）| **需不可约性 + 分量逐一检验**（未证 ✗）|
| 一般点归约（实几何）| **需 $X(\mathbb R)$ 稠密**（未证 ✗；专家 §3.1）|
| 多项式时间 | **未证** ✗（专家 §4.2：消元/分量分解都不是多项式）|
| $\exists\mathbb R$-hard | **未证** ✗ |

## 5. 对项目的直接后果

1. 我们的"O1 是开条件"必须改成"**分层开 / 可构造**"——已在 [../layer_program/SPECTRAL_STEP_DESIGN.md](../layer_program/SPECTRAL_STEP_DESIGN.md) 加更正。
2. 一般点归约不能作为"多项式算法"的依据（专家 §4.2）；它至多给出**可判定性**。
3. 下一步按专家的 Phase I：把引理 3 的细节补齐（子式选取、次数界），写成"$\mathrm{DEC}\text{-}\Theta\in\exists\mathbb R$"的**严格定理**；
   再按 Phase II 研究 $\Omega^\star_I$ 的几何（不可约性、实点稠密、all-bad 例子）。

## 6. 复现（数值旁证，不是证明）

```bash
python proof/layer_program/c206_paper_example.py    # 复算 P1 例子（含 λ=−5 的失败）
python proof/layer_program/c209_paper2_example.py   # 复算 P2 例子的 q0=3、n0=8
```
