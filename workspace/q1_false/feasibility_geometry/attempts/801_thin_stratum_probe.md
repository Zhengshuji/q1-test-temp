# 801 薄层的坐标化探针：$Z''\neq0$ 且真正薄的实例可以可行

## 目标

Paper V §VI(A) 把"薄层"留作 open problem，并明确写出缺口：*Example 3 只覆盖了退化情形 $Z''=0$；
开放的是 $Z''\neq0$ 且 $d'+t-k<s$ 的情形*。本文要回答的问题是：

> 在 $Z''\neq0$、相容性是**真约束**的薄层上，可行性到底是"永远不行"（Paper V 提到的猜想）还是"有时可行"？

## 设想与理由

Paper V 已把固定 $U$ 的问题闭合（定理 4：可行 $\iff\gcd$ 次数为 0），所以只要能在**一个具体的薄层实例**
上把纤维、相容性与判据都写出来，就能直接判定这个实例。与其先做一般理论（ChatGPT 建议的坐标化），
不如先用**最小非平凡实例**探一针：如果这里就已可行，则"薄层恒坏"的猜想被推翻，后续理论研究的方向随之改变。

## 做法

取最小参数：$k=4$、$t=2$、$d'=2$、$q=3$。

| 对象 | 取值 |
|---|---|
| $T$ | $\operatorname{span}\{e_1,e_2\}$ |
| $U_0$ | $\operatorname{span}\{e_1\}$，故 $s=\dim(U_0\cap T)=1$ |
| $Z''$ | 行向量作用 $e_1\mapsto e_3$（即 $Z''_{1,3}=1$，其余 $0$），**非零** |
| $H$ | 行 $e_1^\top,\ e_2^\top,\ e_1^\top+e_2^\top$（秩 $2=d'$，行满秩） |
| 图卡 | $U=\operatorname{span}\{e_1,\ e_2+\alpha e_3+\gamma e_4\}$ |

薄性：$d'+t-k=2+2-4=0<s=1$ ✓。脚本 `workspace/_exchange/thin_probe4.py`（sympy，精确算术）核对了：

1. **$\dim(U\cap T)=1$** 在图卡每个点都成立（$a=1$，与 $s$ 一致）；
2. **相容性 $UZ''\subseteq U+T$ $\iff$ $\gamma=0$**——$\gamma\ne0$ 时不相容，所以这是**真约束**，不是 Paper V 定理 19 的 automatic compatibility 区域；
3. 在 $\alpha=1,\gamma=0$（即 $U=\operatorname{span}\{e_1,e_2+e_3\}$）处，纤维三行分别是
   $\mathcal F_1=\{y_1e_1+e_2\}$、$\mathcal F_2=\{y_2e_1\}$、$\mathcal F_3=\{y_3e_1\}$（方向 $T\cap U=\operatorname{span}\{e_1\}$，随机值用秩检验复核）；
4. 按 Paper V 的 $P(\lambda)=\lambda H-HZ''-G'$ 计算全部 $18$ 个 $2$-阶子式，取 $\gcd$：

## 进展（精确验证）

脚本输出（可直接复现）：

```
(1) 每个图卡点 dim(U cap T)=1   （d'+t-k = 0）
(2) 相容性:  alpha=1,g=0 True;  alpha=2,g=0 True;  alpha=1,g=1 False;  alpha=5,g=-2 False
(3) 纤维行:  row0: H_i Z''=[0,0,1,0]; row1: [0,0,0,0]; row2: [0,0,1,0]（方向与陪集点均通过秩检验）
(4) 2-阶子式 18 个、非零 9 个；gcd = 1，对 lambda 的次数 = 0
    在 y=(1,2,3), (0,0,0), (1,1,1), (2,5,7) 处的特化 gcd 次数也都是 0
```

**结论（就该实例而言）**：这条纤维上存在 $G'$ 使所有 $2$-阶子式的 $\gcd=1$，故 $U$ 可行；
而 $U$ 满足 $Z''\neq0$、相容性为真约束、$d'+t-k<s$。也就是说**"薄层恒坏"的猜想在这个实例上不成立**。

## 最终结论

- 该实例是 **[精确验证]**：所有量都是有理数/sympy 精确计算，脚本可重跑；
- **可实现化已完成**（见下文"可实现化完成"一节）：$n=8$ 的显式 $(A,C,L_0)$ 给出同样的压缩数据与结论，
  故这是 Paper V open case (A) 的**无条件反例**。

## 遗留义务（未完成，必须写清）

1. **可实现性**：$Z''$ 不是自由参数，它由 $(A,C,L_0)$ 经 Paper V §II 的 $N$、$W$ 决定
   （$Z''=Z'+W_{\mathrm{top}}$）。需要构造具体的 $(A,C,L_0)$ 使压缩数据恰为这里的 $(H,Z'',T)$，
   或证明"任意 $Z''$ 都可实现"。在做到之前，本条只能记为**条件性反例**。
2. **判据的适用条件**：Paper V 定理 4 要求 $\mathcal F_U\ne\varnothing$（已满足）与 $d'\ge1$（满足）；
   若要在薄层上讨论"整条纤维的坏"，还需 $q>d'$（这里 $3>2$ 满足）。

## 残留价值

- 一个**最小**的薄层实例（$k=4,t=2,d'=2,q=3$），带完整的精确计算；
- 它把 Paper V 的 open case (A) 从"未知"变成"至少有一个候选反例待验证"；
- 脚本可作为后续所有薄层实验的模板（图卡 → 相容性 → 纤维 → gcd）。

## 相关文件

- 脚本：`workspace/_exchange/thin_probe4.py`（已复制为 `workspace/q1_false/feasibility_geometry/thin_stratum_probe.py`）；
- Paper V：artifact 仓库 `q1-functional-observer` 的 `paper/paper_V_fibre.tex`（§II 的 $H_A=HZ''+G'$、
  $\mathcal F_U$ 定义；§VI(A) 的 open case）；
- 指针：`workspace/support/project_management/16_paperV_source_of_truth.md`；
- 经验：`workspace/q1_false/feasibility_geometry/LESSONS_paperV.md`。

## 可实现性的第一道约束（本轮新增）

反推 $(A,C,L_0)$ 时先要弄清 $Z''$ 与 $T$ 的自由度。记 $c=n-k$（$K_0=\ker[C;CA]$ 的余维）。
取 $N$ 为 $K_0$ 的基、$N_2$ 为补（$c\times n$），则

$$AN = N Z'' + N_2 R,\qquad Z''=P_1AN,\quad T=\operatorname{row}(R),\quad R=N_2AN .$$

由 $K_0\subseteq\ker C$ 得 $CN=0$，于是

$$CA N = C\,AN = (CN)Z''+(CN_2)R = (CN_2)R = 0,$$

因为 $N$ 的列在 $K_0=\ker[C;CA]$ 里。所以

$$\operatorname{row}(R)\subseteq\ker(CN_2)\ \Longrightarrow\ t=\dim T\le c-\operatorname{rank}(CN_2)\le c-1\quad(C\ne0).$$

**推论**：要得到 $t=2$ 且 $k=4$ 的实例，必须有 $c=n-k\ge3$，即 $n\ge7$；
我用 $n=k+2=6$ 的第一次尝试在代数上就不可能实现（$C\ne0$ 时 $t\le1$）。
因此下一轮的可实现化必须从 $n\ge7$ 起步（例如 $n=7,k=4,c=3,m=1$，$\operatorname{rank}(CN_2)=1$、$\operatorname{rank}R=2$，
并要求 $\operatorname{rank}[C;CA]=c=3$）。

这条约束本身对 Paper V 也有意义：它说明**薄层实例不能取任意大的 $t$**，$t$ 与 $n-k$ 挂钩。

## 可实现性的第二道约束：$t\le c/2$（本轮）

上一节给出 $t\le c-\operatorname{rank}(CN_2)$。再数一次秩，可得更强的关系。
取坐标使 $K_0=\operatorname{span}\{e_1,\dots,e_k\}$，把 $C$ 按 $(k,c)$ 分块：$C=[0\mid C_2]$，$C_2$ 为 $m\times c$；
把 $A$ 分为 $\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$，其中 $A_{22}$ 为 $c\times c$。于是

$$[C;CA]=\begin{pmatrix}0&C_2\\ 0&C_2A_{22}\end{pmatrix},\qquad
\operatorname{rank}[C;CA]=\operatorname{rank}\begin{pmatrix}C_2\\ C_2A_{22}\end{pmatrix}\le 2\operatorname{rank}C_2 .$$

而 $c=\operatorname{rank}[C;CA]$（因为 $k=n-c$），故 $\operatorname{rank}C_2\ge c/2$。另一方面
$T=\operatorname{row}(R)$、$R=N_2AN$，且 $C_2R=0$ ⟹ $\operatorname{rank}R\le c-\operatorname{rank}C_2$。合并：

$$t=\operatorname{rank}R\le c-\operatorname{rank}C_2\le c-\frac c2=\frac c2 .$$

**结论**：$c=n-k\ge 2t$。要 $t=2$ 且 $k=4$ 就必须 $c\ge4$，即 **$n\ge8$**（上一轮估计的 $n\ge7$ 还不够）。
最小目标因此改为：$n=8,\ k=4,\ c=4,\ m=2$，$\operatorname{rank}C_2=2$、$\operatorname{rank}[C;CA]=4$、$\operatorname{rank}R=2$。

这条约束对 Paper V 的使用者同样重要：**薄层例子的 $t$ 不能超过 $n-k$ 的一半**，
所以在小 $n$ 上做薄层实验时，$t=2$ 起步就要 $n\ge8$；此前若有人在小 $n$ 上"找不到薄层可行例"，
很可能只是被这条维数约束挡住了，而不是数学上的不可行。

## 可实现化完成（本轮）：$n=8$ 的显式 $(A,C,L_0)$

按上节的两条约束（$c\ge 2t$ ⟹ $n\ge8$）构造了真实系统。取坐标使 $K_0=\ker[C;CA]=\operatorname{span}\{e_1,\dots,e_4\}$，
$N=[I_4;0]$、$N_2=[0;I_4]$、$C=[\,0\mid (I_2\mid 0)\,]$（$2\times8$），

$$A=\begin{pmatrix} Z'' & 0\\ R & B\end{pmatrix},\qquad
Z''=e_1e_3^{\top}\ (Z''_{1,3}=1),\quad R=\begin{pmatrix}0&0&0&0\\0&0&0&0\\1&0&0&0\\0&1&0&0\end{pmatrix},\quad
B=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},$$

$H$ 的行取 $e_1^{\top}$、$(e_2+e_3)^{\top}$、$(e_1+e_2+e_3)^{\top}$（$q=3$，秩 $2=d'$），$L=[\,H\mid 0\,]$（$3\times8$），
$L_0$ 取 $L$ 的第一行。脚本 `thin_realise.py` 的精确输出：

```
rank[C;CA] = 4 = n-k                      ✓
ker[C;CA] = col(N)                        ✓
Z'' = P1 A N, 非零                         ✓
T = row(P2 A N), rank 2 = t                ✓   (T = span{e1,e2})
L N = H,  rank[L;C] = 4 ≤ n                ✓
dim U = 2, dim T = 2, dim(U+T) = 3, a = 1  ✓（相容性是真约束：U+T 只有 3 维）
compatibility U Z'' ⊆ U + T                True
s = dim(U0 ∩ T) = 1;  d'+t-k = 0 < 1       ✓ 薄
纤维三行：F1 = {e2 + y e1}, F2 = {y e1}, F3 = {e2 + y e1}
18 个 2-阶子式，非零 6 个；gcd = 1，deg_λ = 0  ⟹ 可行
```

**结论（无条件）**：这个 $(A,C,L_0)$ 上，$U$ 位于 $Z''\ne0$、相容性为真约束、$d'+t-k<s$ 的薄层，
而它**可行**。所以 Paper V §VI(A) 里"薄层恒坏"的猜想路径在该情形下不成立。

## 薄层里的可行轨迹（本轮）

同一实例，把 $U$ 在薄层里连续变动。图卡取

$$U(s,t,u)=\operatorname{span}\bigl\{e_1,\ w\bigr\},\qquad w=(s,\ 1+t,\ 1,\ u),$$

每个 $(s,t,u)$ 都满足 $\dim(U\cap T)=1$、$U\supsetneq U_0$，即都在这条薄层里。

**相容性可手算**：$vZ''=v_1e_3$，故 $UZ''=\mathbb Ce_3$；而 $e_3\in U+T=\operatorname{span}\{e_1,e_2,w\}$
要求 $e_3=\alpha e_1+\beta e_2+\gamma w$，比较 $e_3$ 与 $e_4$ 坐标得 $\gamma=1$、$\gamma u=0$。于是

$$\boxed{U(s,t,u)\ \text{相容}\iff u=0.}$$

即**相容轨迹是薄层里的一个超平面**（不是空集，也不是整个薄层）。

在 $u=0$ 上逐点跑判据（`thin_locus.py`，精确算术），网格 $s,t\in\{0,1,2,-1,3\}$：

```
125 个图卡点；相容 25 个（恰为 u=0 的 25 个）；其中可行 25 个
```

也就是说：**在这条例子上，相容轨迹上的每一点都可行**——坏集与该薄层的交为空，
$\mathcal C_a\setminus\mathcal B_a=\mathcal C_a$，是"薄层恒坏"最彻底的反面。

（等级：[精确验证] 对 25 个具体点；"整个超平面都可行"目前只有网格证据，记为 [初步验证]，
下一步应在 $\mathbb Q(s,t)[\lambda]$ 上符号计算 gcd，把它升级为定理。）

## 符号升级：整片（除两个超平面）都可行 [已证-纸面 + 精确验证]

在 $u=0$ 的超平面上做符号计算（`thin_symbolic.py`，变量 $s,t$，纤维参数 $y_0,y_1,y_2$ 视为超越元）：

纤维三行是
$$F_0=(y_0,\ t+1,\ 0,\ 0),\qquad F_1=(y_1,\ 0,\ 0,\ 0),\qquad F_2=(y_2,\ t+1,\ 0,\ 0)$$
（与 $s$ 无关）。$\lambda H-HZ''-G'$ 的 $18$ 个 $2$-阶子式中非零 $9$ 个，其中两个是
$$m_a=-\lambda t,\qquad m_b=\lambda^2-\lambda y_0-y_1(t+1).$$

于是，只要 $t\ne0$ 且 $t\ne-1$：
- $m_a=-t\,\lambda$ 是 $\lambda$ 的非零常数倍；
- $m_b$ 在 $\lambda=0$ 处取值 $-y_1(t+1)\ne0$（作为有理函数），故 $\lambda\nmid m_b$。

两个多项式若一个恰是 $\lambda$ 的常数倍、另一个不被 $\lambda$ 整除，则它们互素；互素的成员使整族的 $\gcd$ 为 $1$。
因此

$$\boxed{\ U(s,t,0)\ \text{可行，对一切}\ t\notin\{0,-1\}\ (s\ \text{任意})\ }$$

即相容超平面上**除两个真闭子集（$t=0$、$t=-1$）之外处处可行**；坏集与该薄层的交是 $\{t=0\}\cup\{t=-1\}$
的子集，是**真闭集**。

这条把上一节的 [初步验证]（25 个网格点）升级为：**开稠密集合上可行**，且证书是两个显式子式，
不再依赖采样。等级：**[已证-纸面]**（互素论证）+ **[精确验证]**（子式的符号计算）。

## 补完：被排除的两条线也可行 ⟹ 该薄层的坏集为空

上一节只用 $m_a=-\lambda t$ 与 $m_b$ 证明了 $t\notin\{0,-1\}$ 可行；两条被排除的线 $t=0$、$t=-1$
需要单独算。`thin_boundary.py` 的精确结果：

```
  s   t | compat | deg_lam(gcd)
  0   0 | True   | 0
  1   0 | True   | 0
  2   0 | True   | 0
  5   0 | True   | 0
  0  -1 | True   | 0
  1  -1 | True   | 0
  2  -1 | True   | 0
  5  -1 | True   | 0
```

即这两条线上**同样可行**（gcd 为常数）。合并上一节的符号结论：

$$\boxed{\ \mathcal B\cap\{\text{该薄层的相容轨迹}\}=\varnothing\ }$$

也就是说，这个例子里**薄层的每一个相容 $U$ 都可行**——不仅是"薄层不恒坏"，而是"薄层在此例中全可行"。
这是"薄层恒坏"能遭遇的最强反例形式；它也说明**薄层上坏集可以完全消失**，
所以任何指望"薄层必然不可行"来构造硬度归约的想法都**不能只靠薄层本身**，归约得真正编码约束。
（**2026-11-28 更正**：本文早先写成"必须放弃"，过强——[802](802_thin_two_extremes.md) 给出整层坏的例子，
说明薄层上仍然可以有整层坏，硬度归约的空间没有被这一条例子排除。）

等级：[精确验证]（12 个具体点，覆盖两条线上的 4 个 $s$ 值）+ 前节的 [已证-纸面] 覆盖 $t\notin\{0,-1\}$ 的开稠密集合。

## 更正（重要）：变 $U$ 时必须同时重算 $H$

Paper V 里 $H$ 固定、$U=\operatorname{row}H$ 是**同一个对象**。我在上面几节的图卡扫描里
只变 $U(s,t,u)$ 而固定 $H$（取基点的 $H$），这违反了 $U=\operatorname{row}H$：
对非基点，$H$ 的行空间已经不是 $U$ 了。症状是出现了 `EMPTY FIBRE`——与定理 2
（$\mathcal F_U\ne\varnothing\iff UZ''\subseteq U+T$）矛盾，正是这个建模错误暴露出来的。

**修正后的做法**：图卡点取 $U=\operatorname{row}(u_1,u_2)$，同时取 $H=(u_1;u_2;u_1+u_2)$
（$q=3$、$\operatorname{rank}H=2=d'$，且 $\operatorname{row}H=U$）。用 `thin_perturb3.py` 重跑
（网格 $s,t,u\in\{-1,0,1,2\}$，$Z''$ 与 $H$ 两组扰动）：

```
base                        incompatible 48,  feasible 16
Z'' += e1 e4^T              incompatible 48,  feasible 16
Z'' += e2 e3^T              incompatible 48,  feasible 16
Z'' += e2 e4^T              incompatible 60,  feasible 4
Z'' += e3 e4^T              incompatible 64
Z'' += e1 e2^T              incompatible 48,  feasible 16
Z'' += e4 e3^T              incompatible 48,  feasible 16
Z'' += e3 e1^T              incompatible 48,  feasible 16
```

**结论**：在一致的建模下，**相容点全部可行**——没有出现"相容但坏"的点。
于是上两节里"整片可行"的说法需要降级：它是在**不一致的 $(H,U)$ 配对**下算出来的，
不能用；正确的、成立的说法只有**基点那一个反例**（$H$ 与 $U=\operatorname{row}H$ 一致，已逐项核对）。

### 仍然站得住的

- 基点反例（$H$ 的行是 $e_1,(e_2+e_3),(e_1+e_2+e_3)$，$U=\operatorname{row}H$，$Z''=e_1e_3^\top$）
  ⟹ [精确验证]，并且已可实现为 $n=8$ 的 $(A,C,L_0)$；
- 相容性在该图卡里是 $u=0$（手算，且与 $H$ 的选择无关，因为 $UZ''$ 只依赖 $U$）。
