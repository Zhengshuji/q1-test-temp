# 项目现状、缺口与请求

本份完整描述：**问题**、**已做的工作**（含关键证明思路与等级）、**当前卡点**、**我们的思路**，
最后是具体请求。全部陈述自包含；记号一次定义，后文沿用。

---

# Part I 问题与标准形式

## I.1 原始问题（$q1$）

给定 $A\in\mathbb C^{n\times n}$、$C\in\mathbb C^{p\times n}$、行块 $L_0\in\mathbb C^{r\times n}$。
对 $q\ge r$ 取 $\mathcal L=\begin{bmatrix}L_0\\R\end{bmatrix}\in\mathbb C^{q\times n}$（$R$ 自由），要求
$$(5a)\ \operatorname{rank}\begin{bmatrix}\mathcal LA\\ \mathcal L\\ CA\\ C\end{bmatrix}=\operatorname{rank}\begin{bmatrix}\mathcal L\\ CA\\ C\end{bmatrix},
\qquad
(5b)\ \operatorname{rank}\bigl[\lambda\mathcal L-\mathcal LA;\ CA;\ C\bigr]=h\ \ \forall\lambda\in\mathbb C,$$
其中 $h:=\operatorname{rank}\begin{bmatrix}\mathcal L\\CA\\C\end{bmatrix}$（**法秩**）。
$$q_{\min}:=\min\{q:\ \exists R\ \text{使 }(5a)\wedge(5b)\},\qquad q1:\ \text{计算 }q_{\min}\ \text{是否 NP-hard？}$$

**文献已解决（不由本项目承担）**：[P1] arXiv:2609.33615、[P2] arXiv:2609.37992（Fernando, 2026）给出
阶谱 $\Sigma_{FO}\subseteq[q_0,\,n_0-p]$、每阶充要条件（P2 Thm 5 的 $\exists Z$；Thm 6 的图卡 $Z_I(\Theta)$）、
$\nu_{\min}=\min\Sigma_{FO}$、以及构造；$q_0=\sum_j\eta_j$（functional observability indices）亦是多项式。

$$\boxed{\ \textbf{唯一还开放的}：\ \exists\Theta\ \text{（图卡}\times\text{半代数）的判定复杂度\ —— 即 }q1\ }$$

## I.2 记号

* $\mathcal J:=\operatorname{row}[C;CA]$（$j:=\operatorname{rank}C$，$r_1:=\operatorname{rank}[CA;C]$）；
* $\mathcal V:=\operatorname{row}[\mathcal L;C]\le\mathbb C^n$（$d:=\dim\mathcal V$），$\mathcal Z:=\ker[C;\mathcal L]$，$\mathcal V=\mathcal Z^{\perp}$（在 $\mathcal L$ 行满秩时）；
* $S:=\mathcal V\cap\mathcal Z$（$c:=\dim S$）；$\rho:=\dim\pi(\mathcal V)$，$\pi$ 为模 $\mathcal J$ 的商映射；
* $K:=\ker[C;CA]$（$k:=\dim K$）；$W:=\mathcal LV\le\mathbb C^q$；
* 铅笔 $Q_{\mathcal L}(\lambda):=\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\CA\\C\end{bmatrix}\in\mathbb C^{(q+2p)\times n}$；
* $\delta:=\dim\bigl(\operatorname{row}(CA)/(\operatorname{row}(CA)\cap\mathcal V)\bigr)=h-(q+p)$；
* $d_{\rm fin}$ / $d_\infty$：有限 / 无穷初等因子的总次数；$r(\lambda):=\dim\pi\bigl(\mathbb C^n(\lambda I-A)\bigr)=\operatorname{rank}[\lambda I-A;\,C;\,CA]-j$。

## I.3 三个等价形式（后面反复用到）

* $(5a)\iff\pi(\mathcal VA)\subseteq\pi(\mathcal V)$（$\pi$ 模 $\mathcal J$）；
* $(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\ \ \forall\lambda$，其中 $Q_{\mathcal V}(\lambda)=\lambda\pi(\mathcal L)-\pi(\mathcal LA)$；
* 层分解：$q=\rho+c$，其中 $\rho$ 是"模 $\mathcal J$ 的维数"、$c$ 是"落在 $\mathcal Z$ 里的维数"。

---

# Part II 已做的工作

等级记号：**[纸面]** = 有完整纸面证明；**[Lean]** = 有机器检查的内核（字面或内核级，注明差在哪）；
**[复核]** = 经独立专家复核。所有实验（精确算术/随机实例）只作参考，**不计入证明**。

## II.1 阶序的结构与下界

**A.1（层分解与下界）[纸面 + Lean，复核]** $q=\rho+c$，且
$$q_{\min}\ \ge\ \max\bigl\{r+\varepsilon,\ \ \rho+\max(c_0,1)\bigr\}.$$
*思路*：$q=\rho+c$ 是定义性的加性分解；两个下界各自对可行 $U$ 取最小，加性下界来自
$\min(f+g)\ge\min f+\min g$（**不**假设同时可达）。

## II.2 铅笔与谱条件

**B.1（商铅笔等价）[纸面 + Lean 字面，复核]** $(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\ \forall\lambda$。
*思路*：对 $\mathcal J$ 取商，秩条件变成 $\operatorname{rank}(\lambda\pi(\mathcal L)-\pi(\mathcal LA))=\dim\pi(\mathcal V)$。

**B.2（顶层）[纸面 + Lean 内核，复核]** 若 $\rho=d$，则 $(5b)\iff(D_W^{\mathsf T},T_W)$ 可观测（PBH）。
**B.3（$\rho=0$ 层）[纸面 + Lean 字面]** $\rho=0\iff\mathcal V\subseteq\mathcal J$；此时 $(5b)$ 自动成立。
**B.4（$V=\mathbb C^n$）[纸面 + 精确核验，复核]** 全空间铅笔列满秩 $\iff$ $A$ 在 $K=\ker[C;CA]$ 里**没有右特征向量**。

> **一处更正（值得记录）**：我们原先把它写成"$A^{\mathsf T}$ 没有落在 $K$ 里的特征向量"。
> 复核时被指出这是**对偶写法**、与铅笔秩降不等价。我们用 3962 个随机整数实例核验：
> 右特征向量判据 **3962/3962** 与铅笔秩降一致；对偶写法有 **117 个反例**。现已改为右特征向量形式。

**F.1（秩屏障）[纸面 + Lean 内核，复核]** 若 $(5b)$ 在 $\lambda_0$ 处成立，则
$$\rho\ \le\ r(\lambda_0);\qquad\text{故 }\ \rho>\min_\lambda r(\lambda)\ \Longrightarrow\ \text{该层不可行。}$$
*思路*：$Q_{\mathcal L}(\lambda_0)$ 的行空间包含 $\pi_\mathcal J\bigl((\lambda_0I-A)\mathbb C^n\bigr)$ 的像，其维数至少 $\rho$。
**秩屏障只是必要条件**，不能反过来当充分条件用。

**B.9（边界与等号）[纸面 + Lean 字面(矩阵级)，复核]** $h\le q+r_1$，且 $L_0\ne0$ 时严格；等号处 $\mathcal V\cap W_0=0$（$W_0=\operatorname{row}[CA;C]$）。
**B.22（等号障碍）[纸面 + Lean 内核，复核]** 若 $h=q+r_1$、$q\ge1$，则 $(5b)$ 必失败；更强：
$$Q_{\mathcal L}\ \text{严格等价于}\ \operatorname{diag}(\lambda I_q-K_1,\ I_{r_1}),\qquad d_{\rm fin}=q,\ \ d_\infty=r_1.$$
*思路*：取 $B$ 使 $\operatorname{row}B=\operatorname{row}[CA;C]$、$H_0=[\mathcal L;B]$ 满行秩；由 $(5a)$ 得 $\mathcal LA=KH_0$，
于是 $\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\B\end{bmatrix}=\begin{bmatrix}\lambda I_q-K_1&-K_2\\0&I_{r_1}\end{bmatrix}H_0$，
方块行列式 $=\det(\lambda I_q-K_1)$ 是 $q$ 次首一 ⟹ 有根 ⟹ 秩跌。

**B.6（右最小指标与无穷初等因子）[纸面 + Lean 内核，复核]** 只用 $(5a)$：$Q_{\mathcal L}$ 的右最小指标全为 $0$
（右零模由常值向量生成）；无穷初等因子全是 $1$ 次，故 $d_\infty=h-\operatorname{rank}\mathcal L$。

**B.8（Smith/gcd 判据）[纸面，复核]** 设 $Q(\lambda)$ 为 $a\times b$ 多项式矩阵、正规秩 $h$。则
$$\operatorname{rank}Q(\lambda)=h\ \ \forall\lambda\in\mathbb C\iff \Delta_h(\lambda):=\gcd\{\text{全部 } h\times h\text{ 极大子式}\}\in\mathbb Q^{\times},$$
且 $\Delta_h=d_1d_2\cdots d_h$（不变因子之积）。
*思路（不需要 Smith 形）*：有限族 Bézout 恒等式 $g=\sum a_ip_i$ 给出 $g(\alpha)=0\iff\forall i,\ p_i(\alpha)=0$；
再用"$\mathbb C$ 上非常数多项式必有根"。

## II.3 必要条件与终端区

**B.31（可行性必要条件）[纸面 + Lean 内核，复核]** $\mathcal L$ 可容许、$q+p<n$ 时
$$(5b)\ \text{成立}\ \Longrightarrow\ 1\le\delta(\mathcal V)<r_1-p.$$
*思路*：$\delta=r_1-p$ 时得 $h=q+r_1$，由 B.22 必失败；$\delta=0$ 时用 B.28(a) 的不变子空间排除。

**B.32（终端唯一区）[纸面 + Lean 内核，复核]** $r_1\le p+1$ 时 $q_{\min}=n-p$。
（$p=r=1$ 的 Class I 定理是该条的实例；证明用 B.31 的"次终端全不可行 + 终阶可行"。）

## II.4 统一商铅笔定理（三层合一）

**B.17（统一商铅笔定理）[纸面 + Lean 内核，复核]** 记 $\overline N_{\mathcal Z}(\lambda):V/S\to X/\mathcal Z$。则
* **永久核**：$\ker\overline N_{\mathcal Z}(\lambda)$ 与 $\lambda$ 无关的部分 = $S$（只用 $(5a)$）；
* **精确失败判据**：$(5b)\iff\ker\overline N_{\mathcal Z}(\lambda)=S\ \ \forall\lambda$；
* **右零空间**：$s=n-h$，右零空间 $=S\otimes\mathbb C[\lambda]$，$\sum_j\eta_j=0$；
* **分层**：按 $\operatorname{rank}(J_{\mathcal Z}|_V)$ 的三层判据（$s=0$ / 中间 / $s=\dim V$），中间层的正确判据是
  $\exists\lambda:\ker N_Z(\lambda)\not\subseteq S$（**不能**用"$N_Z(\lambda)$ 满列秩"）。

## II.5 内蕴谱刻画（本项目最"可计算"的形式）

**B.23（分块因子化）[纸面 + Lean 内核，复核]** $Q_{\mathcal L}(\lambda)=P(\lambda)H_0$，
$P(\lambda)=\begin{pmatrix}\lambda I_q-K_1&-K_2\\0&I_{r_1}\end{pmatrix}$，$\det P=\det(\lambda I_q-K_1)$（只需块三角性）。

**B.24（偏算子）[纸面 + Lean 内核（商泛性质），复核]** 定义
$$\Phi:W\to\mathbb C^q,\qquad \Phi(x\mathcal L):=x\Lambda,$$
它**良定义**只需 $(5a)$（**不需要** $\mathcal L$ 行满秩），且 $\Phi=K_1|_W$。于是
$$\boxed{(5b)\ \text{失败}\iff\exists\,0\ne w\in W:\ \Phi(w)\in\mathbb C\,w.}$$
注意 $\Phi$ 的像在 $\mathbb C^q$ 而非 $W$，故这是**部分特征向量条件**，不是"$W$ 上的算子"。
等价地令 $\mathcal E_\Phi:=\{[w]\in\mathbb P(W):\Phi(w)\in\mathbb Cw\}$，则
$$(5b)\iff\mathcal E_\Phi=\varnothing .$$
**这一形式不依赖人为选择的整空间扩张 $\Lambda$。**

## II.6 入射簇与覆盖判据（"结构性不可行"的现成工具）

**B.13a（齐次入射簇）[纸面，复核]** 取 $P_{\alpha,\beta}=\alpha I-\beta A$、$[\alpha:\beta]\in\mathbb P^1$、
$\mathfrak I=\{([x],[z],[\alpha:\beta])\in\mathbb P(V)\times\mathbb P(K)\times\mathbb P^1:\ z\wedge P_{\alpha,\beta}x=0\}$、
基轨迹 $\mathcal B=\{([x],[\alpha:\beta]):P_{\alpha,\beta}x=0\}$。则
* $\mathfrak I$ 闭；
* $\mathcal B$ 之外纤维维数 $\le0$（$P_{\alpha,\beta}x\ne0$ 时 $[z]=[P_{\alpha,\beta}x]$ 至多一个点）；
* $\mathcal B$ 之上纤维 $=\mathbb P(K)$（维数 $k-1$）；
$$\dim\mathfrak I\ \le\ \max\{v,\ \dim\mathcal B+k-1\},\qquad v=\dim V .$$

**B.13b（抽象覆盖引理）[纸面，复核]** $\dim\mathfrak I<k-1=\dim\mathbb P(K)\ \Longrightarrow$ 投影 $\mathfrak I\to\mathbb P(K)$ 不满，
故存在 $[z]$ 使 $z\wedge(\alpha x-\beta Ax)\ne0$ 对一切**非零** $x$ 与一切 $[\alpha:\beta]$。

**B.13c（充分条件）[纸面，复核]** $\mathcal B=\varnothing$ 且 $v<k-1\ \Longrightarrow\ \dim\mathfrak I\le v<k-1$，套用 B.13b。
并注意：$\mathcal B\ne\varnothing$ 时投影**必满**（一个基轨迹点就让所有 $[z]$ 进来），故 $\mathcal B=\varnothing$ 是本质条件。

> 这条是**充分条件**（否定可行性），不是充要；我们把它当"做硬度的接口"。

## II.7 算术侧与复杂度侧

**D.1（$P\in\mathbf P$）[纸面 + Lean 内核，复核]** 定义
$$P(A,B,S):=\min\{\dim U:\ S\le U,\ \Phi(U)\subseteq(U+B)/B\}\quad(\text{空族时 }=+\infty),$$
则 $P$ 满足一步递归
$$\mathcal P(Y,C,\Phi,T)=\dim T+\mathcal P(Y/M,C',\Phi',T'),\qquad M=T+C,\ C'=\widehat\pi\Phi(M),\ T'=\widehat\pi\Phi(T),$$
由 $\widehat\pi:Y/C\to Y/M$（$C\subseteq M$）与 $\sigma=-\gamma\circ\beta$ 的显式校正给出，迭代 $O(n)$ 步、每步 $O(n^3)$ ⟹ $O(n^4)$。
并且 $\rho_{ci}=P(T,B,U_0)$，其中 $T$ 是 $A$ 在 $\mathbb C^n/\mathcal J$ 上的作用。

> **限定**：$\rho_{ci}$ 只对应 $(A)$ 侧的最小维数，**弱于** $q_{\min}$（不含谱条件）。

**G.1（DEC $\in\exists\mathbb R$）[纸面 + Lean 内核，复核]** chart-free 编码：变量/方程 $O(n^3)$、次数 $\le n$、
只有 $O(n)$ 个 $s$ 分支，无图卡析取。核心引理 $\ker(CAZ)=Z\cap\mathcal V$ 与"左逆 ⟹ 单射"已机器检查。
**这仍是上界**：下界（$\exists\mathbb R$-hard 或 NP-hard）与多项式算法都未知。

**H.1（商等价 Theorem Q）[纸面 + Lean 字面，复核]** $Z\subseteq H$、$A(S)\subseteq Z$ 时，
$$\operatorname{rank}[(\lambda I-A)V\mid Z]=\dim(V+Z)\iff\operatorname{rank}[U\mid P(\lambda)]=r+t,$$
其中 $U=Z/S$、$P(\lambda)=(A-\lambda I)|_{V/S}$。注意 $A(S)\subseteq Z$ 必须作为**显式假设**保留；
$[U\mid P(\lambda)]$ 一般**不必方阵**，方阵性对应 $q=t$。

**C.1（特殊族）[纸面 + Lean 字面]** $S=\mathcal J$ 的闭包族：唯一可行解是全空间，$q_{\min}=n$。

## II.8 已撤回 / 已死（不要重走）

* 四个"闭式"（$q_{\min}$ 的四种猜测公式）——被反例推翻；
* "可控性"刻画（$(5b)\iff$ 某可控性）：桥 $\beta(\mathcal H)\subseteq B$ **恒为零**，是退化项；
* 拟阵 / TAP / Schubert 计数路线；
* "$\dim V+1$" 型猜测。

## II.9 验证纪律（供核对）

* 每条命题都有完整纸面证明，收在各自的"卷宗"里（陈述 / 证明 / 内核 / 实验 / 状态）；
* 22/29 条有 Lean 内核（其中 8 条是**字面陈述**，14 条是**非平凡内核**并写明差在哪一步）；
* 每条标注数学状态（M3 = 独立复核/可信来源）与形式化状态（F1–F3）；
* 实验（精确算术、随机实例）**不计入证明**；全部机器检查可用同一条命令复跑（整图编译 exit=0）。

---

# Part III 当前卡点、我们的思路与请求

## III.1 卡点（诚实版）

$$\nexists\ \text{归约（无 } \exists\mathbb R\text{-hard / NP-hard 证据）};\qquad
\nexists\ \text{多项式判定算法}$$

真正的瓶颈被我们记为 **带约束的 regular subpencil（AVOID）**：
在满足 $(5a)$ 的增广族里，判定"能否避开谱条件"。

**为什么难**：谱障碍是**解析性**的（"$A$ 的右特征向量是否落在 $K$ 里"、或"$\Phi$ 在 $W$ 里是否有特征向量"），
不是组合性的。所有纯组合归约（拟阵/TAP/Schubert/计数）都已失败——障碍不在维数/计数层。

## III.2 我们的思路（两条，互斥）

**路线 A（证 hard）**：用"不可行"接口做归约。
现成接口有二：**F.1 秩屏障**（$\rho$ 太大 ⟹ 不可行，是**必要**条件）与 **B.13c 覆盖判据**
（$\mathcal B=\varnothing$ 且 $v<k-1$ ⟹ 存在 $[z]$ 避开整个入射族，是**充分**的不可行条件）。
自然的做法：把某个 real-algebraic 难题编码成"某个 $[z]$ 必须存在"或"某个层的秩屏障被触发"。

**路线 B（证易）**：用 **B.23 + B.24** 的内蕴形式消掉图卡枚举。
现状：$(5b)$ 失败 $\iff\mathcal E_\Phi\ne\varnothing$，即"$\Phi$ 在 $W$ 上有部分特征向量"。
若能在不枚举图卡的前提下把 $\mathcal E_\Phi$ 的判定化成有限个线性代数判据（例如 $\Phi$ 的极小多项式在 $W$ 上的根判定），
就是多项式算法。

## III.3 具体请求

1. **问题定位**：DEC-Θ（$\exists$ 图卡 × 半代数）这个判定问题，在文献里是否已有相近的复杂度结果
   （例如静态输出反馈的 NP-hard 结果、regular subpencil / 谱指定问题的硬度）？我们应把它归到哪个已知问题类别？
2. **路线 A**：若要做归约，你建议从哪个已知难题出发？我们手上的两个接口（秩屏障 / 覆盖判据）
   哪一个更像"可编码的否定条件"？覆盖判据的 $\mathcal B=\varnothing$ 条件是否过强（是否需要先把它弱化）？
3. **路线 B**：$\Phi:W\to\mathbb C^q$ 的部分特征向量判定，是否存在不枚举图卡的多项式判据？
   换言之，**图卡枚举**是否就是本问题的真正障碍，还是它可以被内蕴化？
4. **结构侧**：B.17（统一商铅笔）与 B.23+B.24（内蕴刻画）是否已经构成你设想的"统一谱障碍描述"？
   如果还差一块，是哪一块？
5. **论文层面**：以上结果里，哪些是值得写入论文的**新结果**、哪些只是 $\exists Z$ 判据（P2 Thm 5）的重新表述？
   我们不想与 [P1][P2] 重复声称。

## III.4 我们明确不做什么

* 不把 $(5a)$ 的几何结果当"结果"写（$(5a)$ 只作定义域）；
* 不为迁就证明库而改陈述（宁可停在"内核级"，也不把弱命题标成整条命题）；
* 不把实验当证明；不用"采样没找到反例"支持任何结论。
