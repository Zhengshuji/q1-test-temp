# 773 厚/薄二分是一条定理（generic-gcd criterion）

> 2026-11-28。12 号方案里"好集是厚还是薄"原写作**猜想**；本文证明它其实是**定理**，并给出可执行的判定顺序。
> 状态：**[已证-纸面]**（两条引理的证明在下面）+ **[精确验证]**（733/764 的 generic gcd，证书脚本）。

## 目标

固定 $U$（$\dim U=d'$、$U\supseteq U_0$），纤维

$$\mathcal F_U=\prod_{i=1}^{q}\bigl(T\cap(U-H_iZ'')\bigr)$$

是仿射空间（768，$F_i=g_i+(U\cap T)$，$\dim=q\,a$）。$\theta\in K^{qa}$ 参数化它，$G'(\theta)$ 的每一行仿射依赖于 $\theta$。问：好集

$$\mathcal G_U=\{\theta\in\mathcal F_U:\ \gcd_\lambda(f_1(\theta,\cdot),\dots,f_m(\theta,\cdot))=1\}$$

（$f_j$ 为 $\lambda H-HZ''-G'(\theta)$ 的全部 $d'$-子式）是**开稠密**还是**薄**？12 号把它当猜想；本文证明它是二分，且两支都可判定。

## 设想与理由

关键是把 $\theta$ 与 $\lambda$ **分开**：$f_j\in\mathbb C[\theta,\lambda]$，先算它们在 $\mathbb C(\theta)[\lambda]$ 里的 gcd。

- 若这个 gcd 是 $1$，Bézout 恒等式清分母后给出一个**非零**的 $\theta$-多项式 $D$，凡 $D\ne0$ 处 $\gcd=1$ ⟹ 好集含开稠密子集；
- 若这个 gcd 的次数 $\ge1$，它的首项系数是一个 $\theta$-函数，凡该系数非零处 gcd 都 $\ge1$ ⟹ 好集被压在该系数的零点里。

两条都是"多项式恒等式特化"这一件事的正反两面。

## 做法

1. 陈述并证明两条引理（下面 §定理）；
2. 用证书 [certificates/generic_gcd_dichotomy.py](../certificates/generic_gcd_dichotomy.py) 在 733、764 上算 $\gcd_{\mathbb C(\theta)[\lambda]}$，确认它们落在第一支；
3. 把 705、638、682、765 各自定位到二分的那一支。

## 定理（generic-gcd 二分）

设 $\mathcal F_U\ne\varnothing$，$f_1,\dots,f_m\in\mathbb C[\theta,\lambda]$ 为全部 $d'$-子式，$g=\gcd_{\mathbb C(\theta)[\lambda]}(f_1,\dots,f_m)$（全零时 $g=0$），$c(\theta)$ 为 $g$ 的首项系数。

**(i)** 若 $\deg_\lambda g=0$，则 $U$ **可行**，且 $\mathcal G_U$ 在 $\mathcal F_U$ 中 Zariski 开稠密（"厚"）。

**(ii)** 若 $g$ 有正次数的因子 $h\in\mathbb C[\lambda]$（与 $\theta$ 无关），则 $\mathcal G_U=\varnothing$（整条纤维不可行）。

**(iii)** 若 $\deg_\lambda g\ge1$ 且 $g$ 没有正次数的 $\mathbb C[\lambda]$ 因子：取 $0\ne E\in\mathbb C[\theta]$ 清分母，$\widetilde G=E\,g\in\mathbb C[\theta][\lambda]$，记其首项系数 $\tilde c=E\,c\in\mathbb C[\theta]$（$\tilde c\ne0$）。则 $\mathcal G_U\subseteq\{\tilde c=0\}$（一张真超曲面）。

### 证明

**(i)** $g=1$ 给 $b_j\in\mathbb C(\theta)[\lambda]$ 使 $\sum_j b_jf_j=1$。取公分母 $0\ne D\in\mathbb C[\theta]$ 与 $B_j\in\mathbb C[\theta][\lambda]$，得多项式恒等式

$$\sum_j B_j(\theta,\lambda)\,f_j(\theta,\lambda)=D(\theta).$$

对任意 $\theta_0$ 满足 $D(\theta_0)\ne0$，特化（多项式恒等式在任意点成立）给

$$\sum_j B_j(\theta_0,\lambda)\,f_j(\theta_0,\lambda)=D(\theta_0)\ne0 .$$

右边是非零常数，故 $f_j(\theta_0,\cdot)$ 生成的理想是 $(1)$；$\mathbb C[\lambda]$ 是 PID，故 $\gcd=1$。于是 $\{D\ne0\}\subseteq\mathcal G_U$，而 $\{D\ne0\}$ 开稠密。$\square$

**(ii)** $h$ 在 $\mathbb C(\theta)[\lambda]$ 中整除 $g$，故整除每个 $f_j$；$h$ 本原且属于 $\mathbb C[\lambda]$，由 Gauss 引理它整除 $\mathbb C[\theta][\lambda]$ 中的 $f_j$。于是对每个 $\theta_0$，$h\mid f_j(\theta_0,\cdot)$，且 $\deg h\ge1$，故 $\gcd\ne1$。$\square$

**(iii)** 取 $E\in\mathbb C[\theta]$ 清分母，$G=E\,g\in\mathbb C[\theta][\lambda]$，首项系数 $\tilde c=E\,c$。对 $\tilde c(\theta_0)\ne0$ 的 $\theta_0$：首先 $E(\theta_0)\ne0$（否则 $\tilde c(\theta_0)=0$），且 $\deg_\lambda G(\theta_0)=\deg g\ge1$。由 $E f_j=q_jG$（$q_j\in\mathbb C[\theta][\lambda]$）特化得 $E(\theta_0)f_j(\theta_0,\lambda)=q_j(\theta_0,\lambda)G(\theta_0,\lambda)$，故 $G(\theta_0)\mid f_j(\theta_0,\cdot)$ 且次数 $\ge1$，于是 $\gcd\ne1$。即 $\{\tilde c\ne0\}\subseteq\mathcal F_U\setminus\mathcal G_U$，取补得 $\mathcal G_U\subseteq\{\tilde c=0\}$。$\square$

**为什么 (ii) 不能放宽成"$\deg g\ge1$ 就不可行"**：若 $g$ 的正次数因子依赖 $\theta$，它在某些 $\theta_0$ 可以**退化**（首项系数归零、次数跌落），此时特化后的 gcd 可能变成 $1$——765 的例子就是这种情形。所以"薄"不等于"不可行"，这正是 (iii) 与 (ii) 的分界。

## 推论与定位

| 已有结果 | 在二分里的位置 |
|---|---|
| 705（全部 $d'$-子式成比例 ⟹ 不可行） | **(ii)** 的"常数比例"情形：比例系数不依赖 $\theta$ 时公共因子属于 $\mathbb C[\lambda]$ |
| 638（$d'=2$ 不可行，$\rho_2=1$） | 不在二分里：$a=0$ ⟹ $\mathcal F_U$ 是**单点**（707/709 直接判不可行），二分退化 |
| 726（可行 ⟹ $a\ge1$） | 与本文独立：(ii) 不要求 $a$，但可行例必在 (i) 且 $a\ge1$ |
| 733 | **(i)**：证书给出 $\deg g=0$ ⟹ 厚；解释 772 的 322/343 |
| 764 | **(i)**：$\deg g=0$ ⟹ 厚 |
| 682（"固定 $d'$ 的可行性 ∈ RP"） | **前提被本文补上**：RP 论证只在 (i) 成立；当初把它当无条件，故 685 的降级是对的，现在可以精确复原为"$g=1$ 时 ∈ RP" |
| 765 的合成例子 | **(iii) 的可行情形**（好集是一个点）：说明 (iii) 不等于不可行 |
| 43/44 的"掉落轨迹" | 就是 (iii) 的 drop locus |

**一句话**：厚 ⟺ 一般点可行 ⟺ $\deg_\lambda g=0$；薄 ⟺ 一般点不可行但 drop locus 上可能可行。

## 最终结论

1. 12 号方案里的"厚/薄二分"从猜想升级为**定理**，且判定顺序明确：先算一次符号 gcd；
2. 733、764 都在 (i)，所以"目前所有可行例都是厚的"这一观察有了结构性解释，而不只是抽样印象；
3. 真正剩下的只有两件：**(iii) 的 drop locus 递归**与**外层 $\exists U$（Grassmann）**；705 式的"常数比例、整族不可行"已被 (ii) 覆盖，638 则是 $a=0$ 的单点情形（与二分无关）。

### 由此提出的一条猜想（GPC，可判死）

$$\textbf{(GPC)}\qquad U\ \text{可行}\iff \text{一般点可行}\iff \deg_\lambda g=0 .$$

- **支持**：733、764 都成立；638 的 $a=0$ 情形与 705 的常数比例情形都与它相容（两者一般点也不可行）；
- **反例来源**：只要找到**一个**落在 (iii) 支（$\deg g\ge1$、无 $\mathbb C[\lambda]$ 因子）却在 drop locus 上可行的 Q1 实例，GPC 即被推翻——这正是 W2 的搜索目标；
- **若成立**：固定 $U$ 的判定 = 一次符号 gcd（无需 drop locus 递归），$q1$ 只剩外层 $\exists U$；Paper V 的结论可以写成"一般点判据"。

**注意**：765 的合成例子满足 (iii) 且可行，但它不是 Q1 实例（不是某个 $(\lambda H-HZ''-G')$ 的 $d'$-子式族），所以它不构成 GPC 的反例——这正说明 W2 必须**在 Q1 的家族里**找，而不能用抽象多项式族代替。

## 放弃原因（若失败）

不适用（未放弃）。

## 残留价值

- 把 682 的 RP 论证修好了：不是"随机点总行"，而是"$g=1$ 时随机点行"；
- 给 12 号方案的 A2 一个可执行形态：固定 $U$ 的判定 = 一次符号 gcd + （仅在 (iii) 时）drop locus 递归；
- 统一了 705/638/726/682/765/43/44 六处结果的语言。

## 相关文件

- [certificates/generic_gcd_dichotomy.py](../certificates/generic_gcd_dichotomy.py)（733/764 的 $\deg g=0$ 与见证特化）
- [772](772_degree_strata_733.md)（733 的层表）、[768](768_FU_affine_geometry.md)、[761](761_fixed_U_existence.md)
- [705](705_proportional_minors_infeasible.md)、[682](682_fixed_d_RP.md)、[765](765_B_bezout_interface.md)
- [12 号方案](../../../support/project_management/12_next_stage_plan.md)

## 复核（ChatGPT，2026-11-28，只审陈述）

- **(i)** 无实质漏洞；它把清分母写得更明确（$D$ 非零、$\mathbb C(\theta)[\lambda]$ 是 PID），并补一句"好集本身也开"（有限个一元多项式有公共根的条件是闭的，见 A1 的射影 incidence 论证）。
- **(ii)** **不能**放宽成"$\deg g\ge1$ 就不可行"，必须保留"存在与 $\theta$ 无关的正次数因子"；它把这条写成 $\exists h\in\mathbb C[\lambda]$、$\deg h\ge1$、$h\mid f_j\ \forall j$，与本定理一致。
- **(iii)** 方向对，但要求把 $E$ 与首项系数的关系写清——已按此改写为单一多项式 $\tilde c=E\,c$，结论收紧成 $\mathcal G_U\subseteq\{\tilde c=0\}$。
- 它指出**唯一未决点**：765 的"薄可行"机制能否在真实的线性铅笔子式结构里实现。这与本文 GPC 的判死条件一致，也正是 W2 的搜索目标。

## 文献（W3 的第一轮，2026-11-28）

三条检索词都命中同一族工作，说明 A1 的"次数保持下特化"是标准事实，不需要自证：

- **parametric GCD 的构造集分层**：参数空间被分成有限多个构造集，每块上 gcd 有统一表达式——这正是 A1 的"层"，见 [An Extended GCD Algorithm for Parametric Univariate Polynomials (ISSAC)](http://mmrc.iss.ac.cn/~dwang/papers/20issac2.pdf)。
- **subresultant 的特化性质**（含次数跌落时的处理）：[specialization property of subresultants](https://www.opendata.uni-halle.de/bitstream/1981185920/7892/1/Dissertation%20-%20Christian%20Stussak%20-%20On%20reliable%20visualization%20algorithms%20for%20real%20algebraic%20curves%20and%20surfaces.pdf)（Stussak 学位论文 Lemma 2.3.32）。
- **多多项式的广义 subresultant**：[Computing the GCD of several parametric univariate polynomials via generalized subresultants](https://par.nsf.gov/biblio/10701761-computing-greatest-common-divisor-several-parametric-univariate-polynomials-via-generalized-subresultants)（JSC 2026）。

写作时的口径：A1 引"parametric GCD 分层 + subresultant 特化性质"，**只把"接到 $\mathcal B_U$ 与 GPC"算作本文的新内容**。

## 状态

- 二分定理：**[已证-纸面]**（两条引理，证明在上面，未用任何未证假设）；
- 733/764 的 $\deg g=0$：**[精确验证]**（sympy，$\mathbb Q(\theta)[\lambda]$ 上的 gcd，秒级）；
- 未做：符号 gcd 的位复杂度记账；(iii) 的递归；(1)(2) 是否为**充要**（本文只给"⟸"方向与 (ii) 的"⟹ 不可行"）。
