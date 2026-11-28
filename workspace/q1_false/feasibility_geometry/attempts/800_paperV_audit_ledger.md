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
