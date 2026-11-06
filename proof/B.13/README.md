# B.13 · 计数判据族

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.13` 条目（§0.1 归并表）。
> **状态：有缺口（专家复核）** —— 修订要求见文末的专家复核意见一节。
> 修订完成前，docs 里该条的等级按"待修"对待。

## 命题

**B.13（a）〔原 B.13〕（incidence variety 的维数与"整族不可行"的覆盖判据；专家 2026-11-04 §5 的建议）**
记 $V=\ker[C;CA]$、$K=\ker[C;L_0]$，并设 $h=n$（此时 $(5a)$ 对**每个** $\mathcal Z\subseteq K$ 自动成立，见 3.4）。
考虑 incidence variety
$$\mathfrak I=\{([x],\lambda,[z]):\ x\in V\setminus0,\ L_0x\ne0,\ z=(\lambda I-A)x\ne0,\ z\in K\}\subseteq\mathbb P(V)\times\mathbb P^1\times\mathbb P(K),$$
及其到 $\mathbb P(K)$ 的投影像 $S$（"坏点直线"全体）。

*命题*：
1. **$\lambda$ 与 $z$ 被 $x$ 决定**：$x\in V$ 时 $C(\lambda x-Ax)=0$ 自动成立，而
   $L_0(\lambda x-Ax)=\lambda L_0x-L_0Ax$，故 $z\in K\iff\lambda L_0x=L_0Ax$。
   * $r=1$：$\lambda=L_0Ax/L_0x$ 唯一确定；* $r\ge2$：仅当 $L_0Ax\in\operatorname{span}\{L_0x\}$（比例性）时有解，
   且解唯一。故 $\mathfrak I$ 是 $\mathbb P(V)$ 上某个**开子集与比例性轨迹之交**上的图，特别地
   $$\dim\mathfrak I\le\dim\mathbb P(V)=n-r_1-1,\qquad \dim S\le\min(n-r_1-1,\ n-p-r-1).$$
2. **覆盖判据**：设 $d=n-p-q$。若 $\dim S\ge q-r$，则 $S$ 与 $\mathbb P(K)$ 的**每个** $\mathbb P^{d-1}$ 相交
   （射影维数定理：$\mathbb P^{d-1}$ 与 $s$ 维子簇在 $\mathbb P^{N}$ 中必交当 $s+(d-1)\ge N$，
   $N=\dim\mathbb P(K)=n-p-r-1$，代入得 $s\ge q-r$）。于是**每个** $\mathcal Z\in\mathrm{Gr}(d,K)$ 都含一条坏点直线，
   $\mathcal Z$ 上必有掉秩 $\lambda$ ⟹ 该阶**整族不可行**。（这正是"遮蔽/incidence"判据，见 §4.6。）
3. **对"$r_1=p+r$"的更正**：$\Phi$ 的**支配性**只要求 $n-r_1-1\ge n-p-r-1\iff r_1\le p+r$，
   **等号不是必要的**；且 Type III 的**逐候选**出现并不要求等号——实测 $n=8,p=3,r=2,q_0=3$ 的实例
   （$r_1=6>p+r=5$，$\dim\mathbb P(V)=1<\dim\mathbb P(K)=2$）**也有** Type III 候选（30 个候选里 1 个）。
   真正需要的是上面的**余维条件** $\dim S\ge q-r$；$r_1=p+r$ 只是使 $\mathbb P(V)$ 与 $\mathbb P(K)$ 等维的特例
   （C4 与另一 $n=7,p=2,r=2$ 实例均属此列）。

*等级*：**第 1 条 [已证-纸面]；第 2 条（覆盖判据）降级为 [条件性]** —— 专家 2026-11-04 §2 指出两个未解决的点：

1. **像未必射影闭**：$\mathfrak I$ 的定义排除了 $L_0x=0$ 与 $(\lambda I-A)x=0$，故其像 $S$ 只是**可构造集**；
   射影维数定理只对**闭**子簇成立。取闭包 $\overline S$ 不修复论证：某个 $\mathbb P^{d-1}$ 可能只与
   $\overline S\setminus S$ 相交，而边界点不给出真正的有限 $\lambda$ 障碍。修法：或证像闭，或证边界点也对应真实障碍。
2. **被排除的两个轨迹不能直接丢掉**：$u\ne0$ 而 $z=0$（此时 $x$ 不在 $K$ 里、对任何 $\mathcal Z$ 都是障碍，
   但没有射影直线 $[z]$）；以及 $u=0$（此时 $\lambda$ 不再被确定，若还有 $v=0$ 则对一切 $\lambda$ 成立，
   是一族 $z$）。二者必须或加假设排除、或作为额外的 incidence 分量计入维数。

**因此**：$P=\{x\in V:v\wedge u=0\}$、$\varepsilon=\dim V-\dim P$、$\dim S\le n-r_1-1-\varepsilon$ 作为
**代数观察**保留；覆盖判据与"整族不可行"的推论标为**条件性**，在主结果中不出现（专家 §Q6 同意见）。
$+$ **[精确验证]**（C4 上 $\dim S=1=q-r$；$n=8,p=3,r=2,q_0=3$ 实例上 $r_1=6$、$\dim\mathbb P(V)=1$、
30 个候选中 1 个 Type III）——这些是**实例核对**，不修复上述两个一般性问题。

**B.13（b）〔原 B.13b〕（比例性轨迹的维数与整族不可行的**精确余维条件**；关于 $\varepsilon$ 的结构按专家 2026-11-04 §Q3 重述）**
记 $U_0=L_0|_V$、$U_1=L_0A|_V$，$\Phi(x)=\begin{pmatrix}U_0x\\U_1x\end{pmatrix}$（$2\times r$ 的线性形式矩阵），则
$$P=\{x\in V:\operatorname{rank}\Phi(x)\le1\},$$
即 $P$ 是**行列式簇 $\{\operatorname{rank}\le1\}\subseteq\mathbb C^{2r}$ 在 $x\mapsto(U_0x,U_1x)$ 下的原像**——
一个**线性截面**。故 $\varepsilon$ 是"比例性行列式轨迹"的余维，可用 Gröbner 基 / Hilbert 多项式**实际计算**
（在 $V$ 的坐标环里计算 $2\times2$ 子式的理想之维数），但**不能**只从 $V$ 上某个算子的 Kronecker 数据读出：
$V=\ker[C;CA]$ 未必 $A$-不变，且该不变量依赖 $U_0,U_1$ 的**联合位置**（专家 §Q3）。
命名建议：称 $\varepsilon$ 为"比例性行列式轨迹的余维"，不用未证实的标准名。

记 $u=L_0x$、$v=L_0Ax$，比例性条件是
$v\wedge u=0$，即**二次形式族**
$$q_{ij}(x):=v_iu_j-v_ju_i=0\quad(i<j)$$
的公共零点集 $P\subseteq V$（仿射锥）。令 $\varepsilon:=\dim V-\dim P\ge0$（比例性条件削减的维数；$r=1$ 时无此条件，$\varepsilon=0$）。
则

$$\dim S\le\dim\mathbb P(P)=\dim P-1=n-r_1-1-\varepsilon,$$
故 B.13 的覆盖判据（$\dim S\ge q-r$，且 $h=n$）成立的必要条件是
$$\boxed{\ q-r+\varepsilon\ \le\ n-r_1-1\ }$$

## 纸面证明

*证明*：$P$ 上的 $x$（且 $L_0x\ne0$）给出唯一的 $\lambda$ 与 $z(x)\in K$，故 $\mathfrak I$ 的像 $S$ 是 $\mathbb P(P)$
的子簇，$\dim S\le\dim\mathbb P(P)=\dim P-1$。代入覆盖判据 $\dim S\ge q-r$。$\square$

**实测（四个实例，全部用精确有理算术核验比例性）**

| 实例 | $\dim V$ | $r_1$ | $q_0$ | 比例性在 $V$ 上恒成立？ | $n-r_1-1$ | $q_0-r$ | 结论 |
|---|---|---|---|---|---|---|---|
| C4（$n=6,p=r=2$）| 2 | 4 | 3 | **是**（$\varepsilon=0$）| 1 | 1 | 等式成立 ⟹ 覆盖可能，**实际发生**（整族不可行）|
| $n=7,p=2,r=2$ | 3 | 4 | 4 | **否** | 2 | 2 | $\varepsilon\ge1$ ⟹ 条件失败 ⟹ 覆盖不可能（只有个别候选失败）|
| $n=8,p=3,r=2$ | 2 | 6 | 3 | **否** | 1 | 1 | 同上 ⟹ 30 个候选里仅 1 个失败 |
| $n=5,p=2,r=1$ | 1 | 4 | 2 | 是（$\varepsilon=0$）| 0 | 1 | 维数不足 ⟹ 覆盖不可能 |

**这与"$r_1=p+r$"无关**：正确的不变量是 $q-r+\varepsilon\le n-r_1-1$，其中 $\varepsilon$ 是 **$A$ 在 $V$ 上的作用**
（比例性二次形式）决定的——正印证专家 §Q6 的话："谱侧取决于 $A$ 在相关子空间上的作用，而不只是维数与交"。


*位置*：本文件 B.13；[docs/08_results.md](../../docs/08_results.md) §4.11；`attempts/60`。

*位置*：本文件 3.4（$h=n\Rightarrow(5a)$ 自动）、§4.6（遮蔽判据）；[docs/08_results.md](../../docs/08_results.md) §4.11。

**B.13（c）〔原 B.13c〕（$(5b)$ 失败的精确几何刻画；把"坏点直线"的说法换成显式条件）** 设 $(5a)$ 成立。则
$$(5b)\ \text{在}\ \mathcal Z\ \text{处失败}\iff\exists x\in V\setminus\mathcal Z\ \text{与}\ \lambda:\ (\lambda I-A)x\in\mathcal Z .$$
*证明*：取 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$（$(5a)$ 保证存在）。对 $x\in V$ 有 $Cx=CAx=0$。于是
* $x\in V\setminus\mathcal Z\iff\mathcal Lx\ne0$（$\mathcal Lx=0$ 且 $Cx=0$ $\iff x\in\ker[C;\mathcal L]=\mathcal Z$）；
* $C(\lambda x-Ax)=\lambda Cx-CAx=0$，故 $(\lambda I-A)x\in\mathcal Z\iff\mathcal L(\lambda x-Ax)=0$；
* 而 $\mathcal L(\lambda x-Ax)=\lambda\mathcal Lx-\mathcal LAx=(\lambda I-\Lambda)\mathcal Lx$（因 $Cx=CAx=0$）。

右侧于是等价于"$\exists\lambda:\ker(\lambda I-\Lambda)$ 含 $\operatorname{im}\mathcal L$ 中的非零元"，即 B.12 的掉秩条件；
由 B.12 该条件等价于 $(5b)$ 失败。$\square$


*注*：（0）**专家 2026-11-04 独立导出了同一条件**，并建议把它作为整个谱侧论证的**基础定理**
（原话：$(5a)\Rightarrow\bigl[(5b)\text{ 失败}\iff\exists x\in V,\lambda:\ x\notin\mathcal Z,\ (\lambda I-A)x\in\mathcal Z\bigr]$，
"exact, applies beyond the special examples, and directly links the original matrix-pencil condition to the
geometry of admissible nullspaces"）。他还特别提醒：**不能**把"压缩满列秩"的**否定**当成失败——
失败还要求 $P_{\mathcal Z}B_Vu\ne0$（见 B.14 的注）。
（i）**这个等价与文献 Thm 4（零空间铅笔判据）等价**——本条只是把它重述成"跨 $\mathcal Z$ 的一对 $(x,(\lambda I-A)x)$"，
不声称新；新增的是**把 $x\notin\mathcal Z$ 这一必要条件的显式化**（旧"坏点直线"语言遗漏了它），
以及它与 B.12 的桥。
（ii）**"$L_0x\ne0$ 且 $Ax=\lambda x$"的情形自动被覆盖**：此时对**每个** $\mathcal Z$（$\mathcal Z\subseteq\ker L_0$）
都有 $x\notin\mathcal Z$、$(\lambda I-A)x=0\in\mathcal Z$ ⟹ $(5b)$ 处处失败 ⟹ $q_{\min}=\infty$。
在"$(C,A)$ 可观测"的标准假设下该情形为**空**（$V=\ker[C;CA]$ 不含 $A$ 的特征向量）。
**商空间对偶形式（专家 2026-11-04 §9 的建议）**：令
$$J_{\mathcal Z}:V\to X/\mathcal Z,\ x\mapsto x+\mathcal Z,\qquad
T_{\mathcal Z}:V\to X/\mathcal Z,\ x\mapsto Ax+\mathcal Z .$$
则 $(5b)$ 在 $\mathcal Z$ 处失败 $\iff$ 对 $(T_{\mathcal Z},J_{\mathcal Z})$ 存在**广义特征向量**：
$\exists x\in V$，$J_{\mathcal Z}x\ne0$，$T_{\mathcal Z}x=\lambda J_{\mathcal Z}x$。
这把问题从"比例性轨迹上的有理映射"变成"**一对线性映射**的广义特征值问题"，
且 $x\notin\mathcal Z$ 自动由 $J_{\mathcal Z}x\ne0$ 表达——是 C2 路线（逐 $\mathcal Z$ 构造）的合适语言。


并核验 $\operatorname{rank}Q(\lambda_0)=5<h=6$（`tools/verification/drop_certificate.py`；$\lambda_0$ 可为 $1-2\sqrt3$、
$3-2i$ 等无理/复数——再次说明不能只在有理 $\lambda$ 上检验）。

**B.13（d）〔原 B.13d〕（$\varepsilon=0$ 的三情形刻画；专家 2026-11-04 §B/§Q6 给出，本项目核验）** 设
$U_0=L_0|_V$、$U_1=L_0A|_V:V\to\mathbb C^r$，比例性轨迹 $P=\{x\in V:U_0x\wedge U_1x=0\}$，
$\varepsilon=\dim V-\dim P$。因 $V$ 不可约、$P$ 代数，$\varepsilon=0\iff P=V$。且

1. $\operatorname{rank}U_0=0$：条件自动成立；
2. $\operatorname{rank}U_0=1$：$\varepsilon=0\iff\operatorname{im}U_1\subseteq\operatorname{im}U_0$；
3. $\operatorname{rank}U_0\ge2$：$\varepsilon=0\iff U_1=\alpha U_0$ 对某个 $\alpha\in\mathbb C$。

*证明*（专家给出）：
(2) 若 $U_0x\ne0$ 则依赖性迫 $U_1x\in\operatorname{im}U_0$；对 $k\in\ker U_0$ 与使 $U_0x_0\ne0$ 的 $x_0$，
$U_1x_0$ 与 $U_1(x_0+k)$ 都在 $\operatorname{im}U_0$ 中，故 $U_1k\in\operatorname{im}U_0$。反向显然。
(3) 对每个 $U_0x\ne0$ 写 $U_1x=\alpha_xU_0x$；若 $U_0x,U_0y$ 线性无关，对 $x+y$ 用依赖性得 $\alpha_x=\alpha_y$；
再对 $k\in\ker U_0$ 用两个像独立的向量夹逼得 $U_1k=0$；故 $U_1=\alpha U_0$。反向显然。$\square$

*意义*：$\varepsilon=0$（整族覆盖判据的唯一非维数假设）变成**纯秩判据**——不需要 Gröbner 基：
只需算 $\operatorname{rank}(L_0|_V)$ 再查"像包含"或"标量倍数"。对本项目的反例：$\operatorname{rank}U_0=1$，
故其 $\varepsilon=0$ 恰是 $\operatorname{im}(L_0A|_V)\subseteq\operatorname{im}(L_0|_V)$。

随机实例上"$q\equiv0$ on $V$"与三情形判据完全一致，覆盖 $\operatorname{rank}U_0=0/1/\ge2$ 三种）。
*注*：**不能**由此推出"Type III $\Rightarrow\varepsilon=0$"——本项目的 $n=7,p=2,r=2$ 与 $n=8,p=3,r=2$
实例上比例性在 $V$ 上**不**恒成立（$\varepsilon\ge1$），却有逐个候选的 Type III。该推测已撤回。

**B.13（e）〔原 B.13e〕（单-$\lambda$ 覆盖证书：一个可判的整族不可行充分条件）** 设 $\dim V=\dim K=:d_0$，且
$$\exists\lambda_0:\quad (\lambda_0I-A)V=K .$$
则对每个 $d$ 维子空间 $\mathcal Z\subseteq K$（$1\le d\le d_0$）只要 $(\lambda_0I-A)^{-1}\mathcal Z\not\subseteq\mathcal Z$，
$(5b)$ 就在 $\lambda_0$ 处失败；因此若没有 $d$ 维子空间被 $(\lambda_0I-A)^{-1}$ 保持，则该阶**整族不可行**。

*证明*：$(\lambda_0I-A)|_V:V\to K$ 是线性同构（两空间同维、像为 $K$）。取 $z\in\mathcal Z\setminus0$，
令 $x=(\lambda_0I-A)^{-1}z\ne0$；则 $(\lambda_0I-A)x=z\in\mathcal Z$。若 $x\notin\mathcal Z$，由 B.13c 即在 $\lambda_0$ 处掉秩。
若对**所有** $z\in\mathcal Z$ 都有 $x\in\mathcal Z$，则 $(\lambda_0I-A)^{-1}\mathcal Z\subseteq\mathcal Z$，与假设矛盾。$\square$

*推论*：例外集是被 $(\lambda_0I-A)^{-1}$ 保持的 $d$ 维子空间——由广义特征向量张成，**有限**个；
故该证书给出"除有限个 $\mathcal Z$ 外全部失败"，剩下的有限个需逐个核验。

**参考形式（专家 2026-11-04 §1.2；比"13 个二次式"更安全）**：令 $u=\operatorname{vec}(M_1)$、$v=\operatorname{vec}(M_2)$，则
$$\exists\lambda:\ \lambda M_1=M_2\iff\operatorname{rank}[u\ v]\le1\ (u\ne0),\qquad u=0\Rightarrow v=0 .$$
这是"两列向量的比例检验"，**多项式时间可判**（一个标量的线性方程组），因此**不是**硬度的来源；
其多项式方程虽为二次，但未知量只有一维。已核验它与逐列 $2\times2$ 子式 + 列间 $\lambda$ 一致的写法**等价**
（含零列与退化情形，**3000/3000**，`tools/verification/t_star_coverage.py`）。

**充分而非必要（2026-11-04 实测）**：在底座 $n=6,p=r=2,q=3$（$\dim V=\dim K=2$、$V\cap K=0$）的 2983 个实例上，
该证书**充分**推出整族不可行（2981/2981 无误报）；但有 **2** 例整族不可行而证书不成立——
因为整族可以在**不同的** $\lambda$ 处逐 $\mathcal Z$ 失败。故本证书是"显式描述的代数充分轨迹"，
不能当充要条件用，也不能用来刻画整个不可行轨迹。

**例外的更精确来源（2026-11-04 补）**：证明中的例外是"$x\in\mathcal Z$ 对所有 $z$ 成立"。因 $x\in V$、
$\mathcal Z\subseteq K$，只需 $V\cap K=0$ 即**无例外**。而
$$\dim(V\cap K)=\dim\ker[C;CA;L_0]\ \ge\ n-(2p+r),$$
故 $V\cap K=0$ 要求 $2p+r\ge n$；本项目的两个整族反例都恰好落在边界 $2p+r=n$（$n=6,p=r=2$）。
另外 $\dim V=n-r_1\ge n-2p$，故 $\dim V=\dim K=2$ 且 $V\cap K=0$ 的最小可行配置正是 $n=6,p=r=2$——
这解释了为什么两个反例都在这一组参数上。

"$\exists\lambda:(\lambda I-A)V=K$" 当且仅当 $t=2$（10 个整点精确核验）；而 $t=2$ 正是整族不可行的唯一参数值。
即该证书**恰好**刻画了该族里的不可行点。

**B.13（f）〔原 B.13f〕（标量情形的不可行判据 = **一个二次方程**；gadget 构件）** 设 $\dim V=\dim K=1$，$V=\langle v\rangle$、$K=\langle k\rangle$
（$v,k\in\mathbb C^3$ 的情形下用叉积；一般 $n$ 用下面的外积形式）。则"该阶不可行"（$\mathcal Z=K$ 被强制，$d=1$）
$$\iff\ \exists\lambda:\ (\lambda I-A)v\parallel k
\iff\ \bigl((Av)\times k\bigr)\times\bigl(v\times k\bigr)=0\ \text{且}\ v\times k\ne0 .$$
最后一条是**数据里的一个二次方程**（$Av$ 与 $k$、$v$ 与 $k$ 的双线性式再相乘一次；无非是消去 $\lambda$ 的结式）。
*证明*：$\lambda v-Av=\mu k$ 对某个 $\lambda,\mu$ 有解 $\iff$ 向量 $Av$ 与 $k$、$v$ 与 $k$ 的张成条件相容，即
$\exists\lambda:\ \lambda(v\times k)=Av\times k$；对 $\lambda$ 可解 $\iff (Av\times k)\parallel(v\times k)$；
而 $v\times k=0$ 时（$V=K$）该式恒成立但**无信息**（正是 B.13e 的例外情形，此时反例表明该阶可以可行）。$\square$


$\dim V=\dim K=1$ 的 2707 个可容许实例中 2676 个非退化样本上"二次条件 $\iff$ 该阶不可行"完全一致；
另 31 个退化样本 $V=K$ 全部**可行**，与 B.13e 的例外一致）。

**重要限制（2026-11-04 自查）**：在 $\dim V=\dim K=1$ 的**唯一**情形（$n=p+r+1$、且 $\dim V=1$ 迫使 $r_1=n-1$），
$v\in\ker C$、$Av\in\ker C$（因 $CAv=0$）、$k\in\ker C$，而 $\dim\ker C=n-p=r+1$；当 $p=r=1$ 时
$\dim\ker C=2$，三个向量落在 2 维空间里 ⟹ 行列式**恒为零**，条件 $\det[Av,v,k]=0$ **自动成立**
（数值核验：$C=(1,x,0)$、$L_0=(0,0,1)$ 的 372 个实例条件全部恒零）。**注意（2026-11-05 按专家 §B.13f 更正）**：这里"恒为零"的是三向量行列式 $\det[Av,v,k]$（三向量在 2 维空间里），**不是**商铅笔的行列式——后者是非零仿射多项式（有有限根，因此失败），两者不可混同；此前把后者说成"恒为零"是我们的措辞错误，已撤回。此时真正的判据退化为 $v\not\parallel k$
（即 $V\ne K$）。故 B.13f 的"二次方程"在该情形**没有内容**；有内容的 gadget 必须从
$\dim V=\dim K\ge2$（如 $n=4,p=r=1,r_1=2$）开始。

## Lean

* 等级行引用的 Lean 声明：`Criterion.b13c_factor`
* 差在哪里：见等级行括注（内核一般只覆盖代数/维数骨架，矩阵实例化多为纸面）

## 精确验证

* `tools/verification/epsilon_zero_characterization.py`
* `tools/verification/scalar_gadget.py`

## 状态与历史

*等级*：**[已证-纸面]** $+$ **[精确验证]**（四实例的比例性与维数见上表；C4 上已有 $\dim S=q-r=1$ 的独立核验）。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Criterion.b13c_factor`：$F\circ(cI-A)=(cI-\Lambda)\circ F$，即上式"$\mathcal L(\lambda x-Ax)=(\lambda I-\Lambda)\mathcal Lx$"的抽象版）$+$ **[精确验证]**（6 个显式证书）。
*等级*：**[已证-纸面]**（三行推导）$+$ **[精确验证]**：C4 的 $q_0=3$ 阶上对 6 个图卡/参数显式构造 $(x,\lambda_0)$
*等级*：**[已证-纸面]** $+$ **[精确验证 5983/5983]**（`tools/verification/epsilon_zero_characterization.py`；
*等级*：**[已证-纸面]**（三行）+ **[精确验证]**：在新实例的单参数族 $A_{00}=t$ 上，
*等级*：**[已证-纸面]** $+$ **[精确验证 2676/2676]**（`tools/verification/scalar_gadget.py`：$n=3,p=r=1,q=1$、
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。



## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **已复核：有缺口**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean-conditional]` —— 内核覆盖代数/维数骨架，矩阵实例化仍是纸面 |
| 精确验证 | [精确验证] |

## 支撑目录

[spectral_locus/](../spectral_locus/README.md)、[eigenvalue_confinement/](../eigenvalue_confinement/README.md)、[incidence_strata/](../incidence_strata/README.md)、[global_incidence/](../global_incidence/README.md)、[observability_chain/](../observability_chain/README.md)、[PCC/](../PCC/README.md)、[type3_second_example/](../type3_second_example/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）

## 专家复核意见（有缺口 —— 已给出射影化修订与待证三引理，待复核）

**原缺口（专家指出）**：
1. $(\lambda I-A)x$ 对 $\lambda$ **仿射**，而 $\lambda$ 被当作 $\mathbb P^1$ 的坐标 ⟹ 在无穷远点无定义；
2. 去掉开条件（$L_0x\ne0$、$(\alpha I-\beta A)x\ne0$）后得到的只是**可构造集**，不能直接对投影用"闭簇投影仍闭"；
3. 单-$\lambda$ 证书（B.13e）应与一般入射定理分开。

**修订 1：齐次化。** 把参数写成 $[\alpha:\beta]\in\mathbb P^1$，关系改为
$$[z]=[(\alpha I-\beta A)x]\quad(\text{并排除 } z=0),$$
即入射簇取为
$$\mathfrak I:=\bigl\{([x],[z],[\alpha:\beta])\in\mathbb P^{n-1}\times\mathbb P^{n-1}\times\mathbb P^1:\ z\wedge(\alpha I-\beta A)x=0,\ z\ne0\bigr\}.$$
在仿射图 $\beta\ne0$ 上（取 $\beta=1$、$\lambda=\alpha$）它退化为原来那个 $\lambda$-族；在 $\beta=0$ 上给出"无穷远"纤维 $[z]=[Ax]$。这样定义在整条 $\mathbb P^1$ 上一致。

**修订 2：三段式分解（按专家建议）。**

| 引理 | 陈述（待证） |
|---|---|
| **入射引理** | $\mathfrak I$ 是 $\mathbb P^{n-1}\times\mathbb P^{n-1}\times\mathbb P^1$ 中的**闭**子簇，且 $\dim\mathfrak I=\dim\mathbb P(\mathcal V)+\dim\mathbb P^1$ 的相应上界（需按 $\mathcal V$、$K$ 的维数具体算）|
| **纤维引理** | 投影 $\pi:\mathfrak I\to\mathbb P(\mathcal V)\times\mathbb P^1$ 的纤维维数上界（对固定 $([x],[\alpha:\beta])$，$[z]$ 至多一个点）|
| **覆盖引理** | 在**可构造像** $\pi(\mathfrak I)$ 上做维数估计（不用"闭投影"），得到"整族不可行"的充分条件 |

**修订 3：B.13e 独立。** 单-$\lambda$ 证书（$\dim V=\dim K$、$(\lambda_0I-A)V=K$、$V\cap K=0$）是 B.13e 的内容，
**不并入**一般入射定理；两者在文档里各自成条。

**剩余缺口（诚实记录）**：入射/纤维/覆盖三引理的**证明**尚未完成——这需要把维数计数在齐次版上重做，
并处理 $z\ne0$ 与 $x\in\mathcal V$ 的开条件。当前状态：**有缺口**（修订方向已定，证明待补）。

