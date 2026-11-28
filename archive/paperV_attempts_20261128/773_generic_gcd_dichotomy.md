# 773 固定 $U$ 的判定就是一次符号 gcd（generic-gcd criterion）

> 2026-11-28。**本文替换同日旧版**：旧版只证了"一般点可行 ⟹ 可行且厚 / 一般点不可行 ⟹ 薄"，并把"可行 ⟺ 一般点可行"（GPC）当猜想。经 ChatGPT 给出更短的论证后，二分退化为**单点判据**：可行 $\iff$ generic gcd $=1$。旧版的 (ii)/(iii) 分叉与 GPC 猜想作废（GPC 成为定理）。
> 状态：**[已证-纸面]**（两方向，证明见下）+ **[精确验证]**（733/764 的实例检查，证书脚本）。

## 目标

固定 $U$（$\dim U=d'=\operatorname{rank}H\ge1$、$U\supseteq U_0$），纤维

$$\mathcal F_U=\prod_{i=1}^{q}\bigl(T\cap(U-H_iZ'')\bigr)$$

是仿射空间（768：$F_i=g_i+(U\cap T)$，$\dim=q\,a$；$a=\dim(U\cap T)$）。取它的一个仿射参数化 $t\in\mathbb C^N$（$N=q\,a$），令 $f_1,\dots,f_m$ 为 $\lambda H-HZ''-G'(t)$ 的**全部** $d'$-子式（拉回到 $\mathbb C[t,\lambda]$），

$$g=\gcd_{\mathbb C(t)[\lambda]}(f_1,\dots,f_m).$$

要证：**$U$ 可行 $\iff \deg_\lambda g=0$。**

## 定理

设 $d'\ge1$、$\mathcal F_U\ne\varnothing$、$\operatorname{rank}H=d'$，$g$ 如上。则

$$U\ \text{可行}\iff \deg_\lambda g=0 .$$

等价地：**固定 $U$ 的可行性由一次符号 gcd 决定，不需要 drop locus 递归，也不需要随机化。**

### 证明（$\Leftarrow$）

$g=1$ 给 $b_j\in\mathbb C(t)[\lambda]$ 使 $\sum_j b_jf_j=1$。取公分母 $0\ne D\in\mathbb C[t]$ 与 $B_j\in\mathbb C[t][\lambda]$，得多项式恒等式

$$\sum_j B_j(t,\lambda)\,f_j(t,\lambda)=D(t).$$

$D$ 是非零多项式，故存在 $t_0$ 使 $D(t_0)\ne0$（$N=0$ 时 $D$ 是非零常数，任取 $t_0$）。特化：

$$\sum_j B_j(t_0,\lambda)\,f_j(t_0,\lambda)=D(t_0)\ne0 .$$

右边是非零常数，故 $f_j(t_0,\cdot)$ 生成的理想是 $(1)$；$\mathbb C[\lambda]$ 是 PID，故 $\gcd=1$，即 $t_0$ 处可行。$\square$

### 证明（$\Rightarrow$）

反设 $\deg_\lambda g\ge1$。取 $g$ 在 $\mathbb C[t][\lambda]$ 中的**本原**代表 $h$（作为 $\lambda$-多项式的 content 为 $1$）。由 Gauss 引理（$\mathbb C[t]$ 是 UFD），$h$ 在 $\mathbb C(t)[\lambda]$ 中整除每个 $f_j$ 蕴含它在 $\mathbb C[t][\lambda]$ 中整除每个 $f_j$：

$$f_j=h\,q_j,\qquad q_j\in\mathbb C[t][\lambda].$$

因 $\operatorname{rank}H=d'$，存在 $d'\times d'$ 子块使 $\det H_{I,J}\ne0$；对应的子式 $f_*$ 满足

$$\deg_\lambda f_*=d',\qquad \operatorname{lc}_\lambda(f_*)=\det H_{I,J}\in\mathbb C^{\times},$$

即 $f_*$ 的 $\lambda$-首项系数是**非零常数**。由 $f_*=h\,q_*$ 比较首项系数：

$$\det H_{I,J}=\operatorname{lc}_\lambda(h)\cdot\operatorname{lc}_\lambda(q_*),\qquad \operatorname{lc}_\lambda(h),\operatorname{lc}_\lambda(q_*)\in\mathbb C[t].$$

右边乘积是非零常数（$\mathbb C[t]$ 中的单位只有非零常数），故两端都是非零常数，特别地 $\operatorname{lc}_\lambda(h)\in\mathbb C^{\times}$。

于是对**任意** $t_0$：$\deg_\lambda h(t_0,\cdot)=\deg_\lambda h=\deg_\lambda g\ge1$，且由 $f_j=hq_j$ 特化得 $h(t_0,\cdot)\mid f_j(t_0,\cdot)$。故 $\gcd_\lambda(f_j(t_0,\cdot))\ne1$。由于 $t_0$ 任意，$\mathcal F_U$ 上处处不可行。$\square$

### 边界情形（逐条写清，避免"定理对空对象成立"）

| 情形 | 处理 |
|---|---|
| $\mathcal F_U=\varnothing$ | 判据不适用：此时 $U$ **不可行**（761 的前提就是 $\mathcal F_U\ne\varnothing$）。定理的表述必须先声明此前提 |
| $N=0$（即 $a=0$，纤维是单点） | 可以：$t$ 只有一点，$g$ 是常数多项式；$\deg g=0$ 即"该点 $\gcd=1$"。($\Leftarrow$) 里 $D$ 是非零常数，特化即本身 ✓ |
| 某个 $f_j\equiv0$ | **不是例外**，只是 $\gcd$ 的约定：$\gcd(0,f_2,\dots)=\gcd(f_2,\dots)$；若**所有** $f_j\equiv0$ 则 $g=0$、判据给"不可行"（与 $\operatorname{rank}P\equiv 0<d'$ 一致）。($\Rightarrow$) 只用 $f_*$（首项系数非零），零子式给 $q_j=0$ ✓ |
| $d'=0$ | **排除**（约定性）：$\operatorname{rank}H=0$ 时没有 $d'$-子式，若按"$0\times0$ 子式 $=1$"的约定延拓，判据会退化成"恒可行"，与 $(5b)$ 要求的 $\operatorname{rank}P\equiv0$ 不等价。故定理只对 $d'\ge1$ 陈述 |

因此定理的完整表述是：**若 $d'\ge1$ 且 $\mathcal F_U\ne\varnothing$，则 $U$ 可行 $\iff\deg_\lambda g=0$；若 $\mathcal F_U=\varnothing$，则 $U$ 不可行。**

## 推论

1. **没有"薄可行"**：好集要么是开稠密（$\deg g=0$，由 $\{D\ne0\}$ 给出），要么是空集（$\deg g\ge1$）。旧版设想的"只在 drop locus 上可行"在本设定下**不存在**。
2. **765 的例子不可能是 Q1 实例**：它的 $f_1=(x\lambda+1)(\lambda+1)$ 的 $\lambda$-首项系数是 $x$，非常数，违反 $\operatorname{lc}_\lambda(f_*)\in\mathbb C^\times$。所以它说明的是"一般参数族"的现象，不是本问题的现象。
3. **705 是 $\deg g\ge1$ 的特例**：全部 $d'$-子式成比例时 $g$ 的公共因子与 $t$ 无关，$\deg g\ge1$，由定理直接不可行。
4. **682 的 RP 被确定性判据取代**：不需要随机点；判据是"算一次 $g$"。
5. **43/44 的 drop locus 递归不再需要**于固定 $U$ 的判定（它当初是为"$\deg g\ge1$ 时是否还有救"服务的，答案是没有）。
6. **（FIND 的副产品）给定有理 $U$，见证可取有理点**：设 $U$ 有理（$U_0$ 有理，取有理基使 $H$ 有理）且 $\deg g_U=0$。则 $\{t:D(t)\ne0\}$ 是 $\mathbb C^N$ 中的非空 Zariski 开集，**有理点在其中有稠密**；取有理 $t$ 得有理的 $G'(t)$，而 761 的构造 $L=[H\mid M]$（$MW_{\mathrm{bot}}=G'$）与 $Z_iH=H_iZ''+G'_i$ 都是有理系数的线性方程组，故 $R$ 可取有理。
   **推论**：FIND 的"代数数/输出位长"障碍只可能来自 **$U$ 本身不是有理的**（例如可行 $U$ 被迫含代数向量，350 的现象在外层的对应物）；内层（纤维内选 $G'$）不再是障碍。与 Paper II 的 Remark 不冲突：那里的采样空间是 $(Y,x)$（含证书坐标），不是这里的 $(U,t)$。

## 与 OPT 的关系（回答"q1 是不是只差 ∃U"）

q1 的对象是 **OPT + FIND**（求 $q_{\min}$ 并给出 $R$），不是单独的 DEC。但

$$\mathrm{OPT}\in\mathrm P\iff \mathrm{DEC}\in\mathrm P,\qquad \mathrm{OPT}\ \text{NP-hard}\iff \mathrm{DEC}\ \text{NP-hard}$$

（$q\mapsto\mathrm{DEC}(q)$ 单调，Paper I Claim 9；二分只要 $O(\log\ell)$ 次调用，Paper II Thm 4。两个方向都成立：OPT 的解直接给 DEC；DEC 的多项式算法加二分给 OPT。）

所以用 DEC 讨论"NP-hard?"是**合法的压缩**，不是偷换；但 FIND 是第三层：判定只给"存在"，构造要给点。773 的推论 6 把 FIND 的内层障碍消掉，剩下的仍是同一个外层 $\exists U$（且现在多一条要求：$U$ 最好有理）。

## 与旧版（同日早先版本）的关系：更正记录

| 旧版说法 | 现结论 |
|---|---|
| (i) $\deg g=0$ ⟹ 可行且开稠密 | **保留**（证明未变） |
| (ii) $g$ 有 $\mathbb C[\lambda]$ 正次数因子 ⟹ 不可行 | **保留但被吸收**：它只是 $\deg g\ge1$ 的一个情形 |
| (iii) 其余情形"薄"，好集 $\subseteq\{\tilde c=0\}$ | **作废**：$\tilde c$ 恒为非零常数，$\{\tilde c=0\}=\varnothing$，故好集为空 |
| 猜想 GPC（可行 ⟺ 一般点可行） | **升级为定理**（本文） |

## 复核（ChatGPT，2026-11-28）

它给出的正是上面的 $(\Rightarrow)$ 三步：取本原代表 → Gauss 引理把整除关系降到 $\mathbb C[t][\lambda]$ → 用 $f_*$ 的常数首项系数逼出 $\operatorname{lc}(h)\in\mathbb C^\times$，于是次数不跌落、每点都不可行。我逐行核对了每一步（Gauss 引理要求 $h$ 本原、$\mathbb C[t]$ 是 UFD；单位只有非零常数），成立。

它同时指出一个定义细节：$g$ 在 $\mathbb C(t)[\lambda]$ 中只定到 $\mathbb C(t)^\times$ 倍，所以"首项系数非常数"必须指**本原代表** $h$——本文已按此写法，避免了不变量歧义。

## 文献

- determinantal divisor / Smith form：$d'$-子式的 gcd 就是多项式矩阵的行列式因子，本文的 $g$ 正是它的参数版本。
- parametric GCD 的构造集分层与 subresultant 特化：[An Extended GCD Algorithm for Parametric Univariate Polynomials](http://mmrc.iss.ac.cn/~dwang/papers/20issac2.pdf)、[specialization property of subresultants](https://www.opendata.uni-halle.de/bitstream/1981185920/7892/1/Dissertation%20-%20Christian%20Stussak%20-%20On%20reliable%20visualization%20algorithms%20for%20real%20algebraic%20curves%20and%20surfaces.pdf)。
- **本文只新增一件事**：在本问题的结构（$\lambda$-首项系数是常数）下，特化**永不**跌落，因此不需要分层、不需要 drop locus。

## 最终结论

固定 $U$ 的判定闭合了：**算一次 $g$，$\deg g=0$ 就是可行**。q1 剩下的只有外层 $\exists U$（Grassmann 上的存在性）与位复杂度记账。

## 放弃原因（若失败）

不适用（未放弃）。

## 残留价值

- 把 705 / 682 / 765 / 43-44 四处旧结论统一成一条判据的两侧；
- 把 Paper V 的"新算法内容"从"分层 + PIT"收缩为"fixed-$U$ 的确定性判据 + 外层 $\exists U$"，论证变短、可审计性变高；
- 旧版那条"薄可行"的猜想被否掉——避免了后续在一个空分支上做搜索。

## 相关文件

- [certificates/generic_gcd_dichotomy.py](../certificates/generic_gcd_dichotomy.py)（733/764：$\deg g=0$ + 见证特化 + 首项系数为常数）
- [772](772_degree_strata_733.md)（733 的层表；其网格部分是 **[初步验证]**）
- [761](761_fixed_U_existence.md)、[768](768_FU_affine_geometry.md)、[705](705_proportional_minors_infeasible.md)、[682](682_fixed_d_RP.md)、[765](765_B_bezout_interface.md)
- [12 号方案](../../../support/project_management/12_next_stage_plan.md)

## 状态

- 定理（两方向）：**[已证-纸面]**，M2/F0 → L1。证明只用到"$\mathbb C[t]$ 是 UFD + Gauss 引理 + 特化"，属教科书级；升级到 M3 需专家复核或 Lean；
- Lean：**不便**（需要 $\mathbb C[\theta]$ 的 UFD/本原性、localization 与 gcd 的交互；Mathlib 有 `Polynomial.gcd`、`IsPrimitive` 相关结果但不完整）。若做，内核应是"本原性 ⟹ 特化不降次"这一条；
- 733/764 的实例检查：**[精确验证]**（脚本内断言 $\operatorname{lc}_\lambda(f_*)$ 为非零常数、$\deg g=0$、见证处 $\gcd=1$）；
- 未做：位复杂度（$g$ 的计算代价）、外层 $\exists U$、$d'=0$ 边界的陈述。
