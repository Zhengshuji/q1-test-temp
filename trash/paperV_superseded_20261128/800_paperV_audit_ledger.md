# 800 Paper V 第二轮审读清单（25 项）与处理状态

> 2026-11-28。子 agent `accuracy-audit` 逐条对照 paper_V_fibre.tex 与本地卷宗 773–799，报出 25 项。本文是**台账**：每条记状态。**状态：25 项已全部处理完毕**（21 项直接修，4 项按「收尾方式」关闭），对应 artifact 仓库提交 `196c9fe`、`ef18818`、`355bef3`、`a860201`。
> 状态：**[台账]**（不是新定理）。

## 已修（本日，两轮共 13 项）

| # | 级别 | 问题 | 处理 |
|---|---|---|---|
| 1 | S1 | Prop 15（系数判据）把"逐点坏"当"存在固定 $\lambda_0$" | 定义 9 区分两种坏；Prop 15 的陈述与证明改为**一致（固定 $\lambda_0$）**的坏，并写明 $q=d'$ 时 $\mathcal B=\mathcal C$ 可能不成立、由定理 11 连接两者 |
| 2 | S1 | 定理 11 末尾 $g_Y\mid h$ 忽略重根 | $h=\prod_{\alpha\in A}(\lambda-\alpha)^{d'}$ |
| 3 | S1 | Prop 16（结式判据）在 λ-首项系数退化时失效 | **删掉 Prop 16**，改为直接证明坏集闭：$\mathfrak S\subseteq\mathbb P^1\times G_\alpha$ 闭、投影 $\mathbb P^1$ 紧 ⟹ 闭映射 |
| 4 | S1 | "网格 $\{0..2d'^2\}$ 错过概率 $\ge1/2$" 算错 | 网格改 $\{0,\dots,4d'^2\}$，成功概率 $\ge3/4$ |
| 5 | S2 | 定理 11 说 $V^+$ 是 $V$ 的**左**逆 | 改为右逆 |
| 6 | S2 | 例 2 被说成"列依赖型"，与 783 的 $J=\{2,3\}$ 矛盾 | 改为"两列被 $HZ''$ 吃掉" |
| 7 | S2 | 定理标题 "Closed and thin" 与内容相反 | 改为 "Closed; not necessarily thin" |
| 8 | S2 | 例 2 声称"坏集无内点" | 改为"该坏点不是内点" |
| 9 | S2 | "薄层上可行集不稠密"与定理 13 矛盾 | 改为"环境采样无保证" |
| 10 | S2 | 定理 17 的有限枚举未证明（$Z''=cI$ 反例） | 改为：有限时（如特征值单）枚举；一般归约为不变子空间子簇上的判定 |
| 11 | S2 | Prop 18 证明用了"$G'A=0$"（不成立） | 改用 $(T\cap U)^q$ 差集论证 |
| 12 | S2 | prop:drop / dependence 的结论"$U$ is bad"需 $\mathcal F_U\ne\varnothing$ | 改为"不可行：或 $\mathcal F_U=\varnothing$ 或 $U$ 坏" |
| 13 | S3 | 定理 4 证明的 "finite $\mathbb Z$-combination" | 改为 $\mathbb C[t]$ 上的多项式组合 |

## 后续 12 项及其处理（本轮全部闭环）

| # | 级别 | 问题 | 计划 |
|---|---|---|---|
| 14 | S2 | thm:factor 的 $B_0$ 漏了基点 $G'_0V^+$；"minors 差一个 $\det(VV')$"理由错 | 改成 $B_0:=H_AV^+$，并引 779 的 Cauchy–Binet"同理想"论证 |
| 15 | S2 | 消元步骤未处理 $\det H_{IJ}$ 在图点上退化（$\lambda$-首项系数消失） | 齐次化到 $\mathbb P^1$（$\lambda_0=\infty$ 由某个 $\det H_{IJ}\ne0$ 排除），或按 $\det H_{IJ}\ne0$ 细图卡分情形 |
| 16 | S2 | 纤维的 "admissible $H_A$" 未定义清（应是 $\mathcal K(H)\cap U^q$，维数 $q\,a$） | 在定理 1 前显式定义，并核对维数 |
| 17 | S2 | 例 2 缺 $H$ 与 $L_0$；"$s\ne0$ 都可行"只有 5 点精确验证 | 补 $H$、写 $L_0=0$；把结论降级为"在 $s\in\{-1,1,2,1/2,3\}$ 处精确验证" |
| 18 | S2 | 例 3 被冠以 "thin region"，但 $Z''=0$ 时相容自动 | 标题已改；正文还要明说它**不覆盖** open problem (A) 的真薄层 |
| 19 | S2 | thm:regime 缺 $d'\ge\dim U_0$；与 794 的定量结论冲突 | 补假设；并在论文里写清"794 的定量外层界不成立/已撤回及原因" |
| 20 | S2 | "feasible ⟹ $a\ge1$ 引 paperI" | 改引 726 / 776（Lemma E），并补 $d'\ge1$ |
| 21 | S3 | $W_{\mathrm{top}}$ 未定义、$W$ 形状写错 | 写成 $W=NW_{\mathrm{top}}+[0;W_{\mathrm{bot}}]$、$T=\operatorname{row}(W_{\mathrm{bot}})$ |
| 22 | S3 | $U-X$ 记号不可读；`natDegree`、$r$ 未定义 | 补定义或删去 |
| 23 | S3 | 例 2 段落重复两遍 | 删重复段 |
| 24 | S3 | 附录标题 "two algebraic lemmas used in §IV" 与内容不符 | 改标题；Lemma A.1 推广到整环 |
| 25 | S3 | 复现性清单有误（称形式化了已删的 Prop 15；prop:drop 两项重复；"例 3 不作证据"与后文矛盾） | 重写该节 |

## 复现

- 论文：`paper/paper_V_fibre.tex`（artifact 仓库）；
- 审读依据：`workspace/q1_false/feasibility_geometry/attempts/` 下 773–799；
- 本台账对应的提交：`f1e261a`（前 13 项的一部分）与后续修复提交。

## 相关文件

- 论文正本：artifact 仓库 `q1-functional-observer` 的 `paper/paper_V_fibre.tex`（跨仓库，不给相对链接）
- 冻结文档：`workspace/support/project_management/15_stage_freeze_paperV.md`


## 闭环记录（2026-11-28）

- 直接修改 21 项：见上两张表；
- 收尾关闭 4 项：
  * **#15**（消元在 $\det H_{IJ}$ 退化时的处理）：已随删除 Prop 16 消解——闭性改用 $\mathbb P^1$ 紧投影，不做消元；论文里明写了这一点；
  * **#17**（例 2 数据与"$s\ne0$ 都可行"）：补 $H$、$L_0=0$，结论降级为 5 点精确验证；
  * **#18**（例 3 的定位）：明说 $Z''=0$ 时相容自动，不实例化开放情形 (A)；
  * **#23**（例 2 段落重复）：删重复段，保留 Remark。
- 下一步：第三轮外部检查（"论文每句话是否被来源或 Lean 支撑"）。


## 第三轮（"每句话是否有依据"）5 项，全部闭环（2026-11-28，提交 `51a2530`）

| 位置 | 断言 | 缺的依据 | 处理 |
|---|---|---|---|
| Prop 15 | 坏 ⟺ 系数族有公共根 | 未要求 $\mathcal F_U\ne\varnothing$ | 补假设 |
| Cor 17 | $\mathcal B\cap G_\alpha=\pi(\mathfrak S)$ | 缺相容条件与图卡上的多项式性 | 把 $UZ''\subseteq U+T$ 并入 $\mathfrak S$（对 $p$ 多项式） |
| Thm 17 | 枚举不变子空间 | 未保证有限 | 改为"有限时（如特征值单）枚举；一般归约为子簇上判定" |
| Thm 9 | 系数网格项 $d'/|S_c|$ | 双随机组合的公共因子条件次数无依据 | 固定一个非零成员、只随机化一个组合（附录 Lemma A.1 的形式），并给出"$\operatorname{Res}(f,g_c)$ 对 $g_c$ 系数齐次 $\deg f\le d'$"的次数依据 |
| §VI | "每个定理都有仓库证据" | Theorem 11/12/15 是 paper-only | 改为"每个定理有文本证明；选定的代数步骤机器检查，例子独立验证" |

累计：三轮共 39 项，全部闭环。


## 第四、五轮（读者视角复核与复评）2026-11-28

第四轮（ChatGPT，判定"需大修"）3 项：

| 位置 | 问题 | 处理 |
|---|---|---|
| Thm 11 | 量词缺口（把逐点坏当一致坏） | 定义 9 恢复「逐点坏」+ 新增「一致坏」；Thm 11 回到「逐点坏 ⟹ 一致坏且 $g\in\mathbb C[\lambda]$」 |
| Thm 12 / Cor 17 | 闭性只对一致坏集成立，需接回坏集 | 推论改称「一致坏集闭」，并在 Thm 11 假设下推出坏集闭 |
| Remark 常数 | $|S|=4d'^2+1$ 时失败概率 $≈ 1/2$ 而非 $1/4$ | 改为 $|S|\ge 8d'^2$ |

第五轮（复评，判定"需小修"）2 项：

| 位置 | 问题 | 处理 |
|---|---|---|
| Prop 15 | 陈述（逐点坏）与证明（一致坏）不一致 | 陈述改为「一致坏 ⟺ 系数族有公共根」 |
| Cor 17 | 射影化不足（仿射零点集不自动是 $\mathbb P^1$ 上的闭集） | 补齐次化 $Q_{I,m}=\sum a_{I,m,e}\lambda_0^e\mu^{d'-e}$，并用「$\lambda^{d'}$ 系数含 $\det H_{IJ}$ 不全为零」排除无穷远 |

累计：**41 项**，全部闭环；投稿建议由「需大修」变为「需小修」。


## 第六轮（ChatGPT 复核）2026-11-28

| 位置 | 问题 | 处理 |
|---|---|---|
| Thm 11 的 incidence | $lpha$ 放在 $\mathbb P^1$，但 $(lpha X-B_0-YM)v=0$ 非齐次 | 底空间改为 $\mathbb A^1	imes\mathbb P^{d'-1}$；维数估计 $1+(d'-1)=d'$ 与 $qa-q+d'<qa$ 不变（提交 `6ec9717`） |

累计：**42 项**。六轮结论演进：需大修 → 需小修 → （待确认）。


## 第七轮（闭性链专项，子 agent）2026-11-28：**未闭合**

> ChatGPT 浏览器端不可用（连续 CDP 超时），改用子 agent `closure-audit` 做同样核对。结论：**方向正确、命题为真，但两个承重步在原文里只是断言**。

**成立的部分**
- 定理 13 的 incidence 取 $\mathbb A^1	imes\mathbb P^{d'-1}$ 合法；$\dim\mathcal I^\circ=qa-q+d'<qa$；投影闭包 $Z$ 是真闭集；$Y
otin Z$ ⟹ 公共根满足 $Mv=0$；
- Cor 12 的齐次化给出 $\mathbb P^1	imes G_lpha$ 中的闭集；无穷远由 $\det H_{IJ}
e0$ 排除；$\pi$ 是闭映射。

**两个承重缺口（S1）**
1. **定理 13 的 "$g\mid h\Rightarrow g\in\mathbb C[\lambda]$"**：从"稠密开集上 $g_Y\mid h$"推不出 $g\mid h$（反例 $g=\lambda-t$, $h=\lambda$）。**修法**（子 agent 给出）：取本原代表 $G=Dg$（$\mathrm{lc}=D$），在 $\{Y
otin Z,\ D(Y)
e0\}$ 上 $G(Y,\cdot)\midarphi=\prod(\lambda-lpha)^{d'}$；$G$ 的 $\lambda$-次数固定 ⟹ $arphi$ 的除子有限 ⟹ $G$ 的系数在稠密开集取有限值 ⟹ 常值 ⟹ $g\in\mathbb C[\lambda]$。另需补 $\deg g\ge1$ 与"取 $g$ 的根 $\lambda_0$ 代回每个 $f_I$"。
2. **Cor 12 内 $a_{I,m,e}(p)$ 的正则性**：纤维参数化要选 $T\cap U$ 的基，$a=\dim(U\cap T)$ 会跳变；$\mathfrak S$ 的"多项式性"只在分层上成立。**修法**：按 $a$ 与固定的 $a$ 阶可逆子式把 $G_lpha$ 分成有限局部闭层，每层取局部多项式标架；或改用"$\operatorname{row}(f_I(\lambda_0,\cdot))\subseteq\operatorname{row}(\Lambda(p))$"的无坐标刻画。

**三处内部不一致（S2/S3）**
- 附录说"Cor 12 用到附录 A.2 的结式消元"，而 Cor 12 的证明明写"不做消元"——自相矛盾；
- $r_1=0/1$ 在正文/附录里悬空未定义；
- :380 把 $\pi(\mathfrak S)$ 写成 $\mathcal B\cap G_lpha$（实为 $\mathcal B_{
m unif}$）；:445 与 :761 把系数族与子式族混用。

**依赖表**：定理编号按共用计数器实际为 pair=1, fibre=2, criterion=4, …, coeff=11, closed=12, factor=13, infeasible=15, drop=16, dependence=17, regime=19, t=1=22, generic-combo=26；表中 11 以后全错，需重编；Cor 10 的"used by"应为定理 4 而非 13；定理 15 的假设需补 $q>d'$（仅稠密性用）。

**状态**：累计 42 项 + 本轮 10 项 ≈ **52 项**；本轮 10 项**待修**（两条 S1 + 三条 S2/S3 + 依赖表重编）。


## 第八轮（终审闭性链）与处理 2026-11-28，提交 `c819264`、`26b85dc`

**判定**：定理 13（本原代表）、三处不一致、依赖表编号均已修好；**闭性链首环未闭合**。

**原因**：按 $a=\dim(U\cap T)$ 分层得到的是**局部闭**层，"逐层闭"推不出并集闭（$a$ 的跳变恰在层边界）；且所选的 $a\times a$ 子式来自固定的 $T$，给不出随 $U$ 的多项式标架。

**处理（降级，不掩盖）**
- Cor 12 改为"在每个 $a=$ const 的层上闭"，明写不声称整体闭性；
- Thm 14 同步改为"在每层上闭、可行集在层内相对开"；
- 定理 15/19 补 $q>d'$ 与公共方向假设（此前量词越界）；
- §VI 新增 open problem (E)：整体闭性，列出两条可行路线（层排序 / 无坐标行刻画 $\operatorname{row}(f_I(\lambda_0,\cdot))\subseteq\operatorname{row}(\Lambda(p))$）。

**当前状态**：论文无已知错误陈述；未解决项集中在 (E)。


## 第九轮（终读：过度声称）12 项，全部处理 2026-11-28，提交 `5ca8f3c`、`f2f65fe`

| 位置 | 过强的词 | 处理 |
|---|---|---|
| 摘要 | bad set「closed」（全空间） | 改为「每个 $a$ 恒定的层上闭（整体留 open）」 |
| 摘要 | 维数 $q\,a$ 无条件 | 加「when nonempty」 |
| 关键词 | randomised **decision** procedure | 改 one-sided test |
| §I-A | 「bad set is closed」 | 加「on each stratum」 |
| §I-A | 「settles $t=1$ by enumeration」 | 加「当不变子空间有限时」 |
| Thm 14 陈述 | 「closed in $\mathrm{Gr}$」 | 降为「每层闭」，整体留 §VI |
| Thm 14 证明 | 「feasible points arbitrarily close」 | 改「五个显式验证的邻近值」 |
| Thm 15 | 「dense in some component of $\mathcal C$」 | 限定到 $a$ 恒定的层 |
| Cor 12 证明末句 | 「hence closed」（与同段「general case as open」矛盾） | 改「on every stratum」 |
| Prop 16（drop） | 「then $U$ is bad」 | 改「infeasible：或空或 bad」 |
| §VI(E) | 「would have to encode」 | 改「could target …；不声称 must」 |

累计约 **64 项**，全部闭环。
