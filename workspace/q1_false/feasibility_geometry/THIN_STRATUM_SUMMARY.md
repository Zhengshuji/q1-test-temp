# 薄层结构小结（801–803）

> 2026-11-28。把这一阶段关于"薄层（$d'+t-k<a<d'$）"的结果整理成一份可交接的小结。
> Paper V 的正文与 Lean 在 artifact 仓库 `q1-functional-observer`；本文件只记研究侧的结构与状态。

## 一、问题

固定 $U$（$U=\operatorname{row}H$，$d'=\operatorname{rank}H$）、$T$（$\dim T=t$）、$Z''$，记 $a=\dim(U\cap T)$、$S=T\cap U$。

- **相容**：$UZ''\subseteq U+T$（等价于纤维 $\mathcal F_U\ne\varnothing$）；
- **可行**：存在 $G'\in\mathcal F_U$ 使命题 V 的判据通过（$\gcd$ 次数为 0）；
- **薄层**：$d'+t-k<a<d'$——相容不自动成立，且 $a$ 小于压缩秩（后者是判据的前提）。

**THIN-FEAS**：给定 $(Z'',T,U_0)$，是否存在薄层中的 $U$ 既相容又可行？

## 二、已证

| 结论 | 表述 | 出处 |
|---|---|---|
| **$\rho$ 判据（方向 i）** | 若某 $\lambda_0$ 使 $\rho(\lambda_0)<d'$，则 $\lambda-\lambda_0$ 整除每个 $d'$-子式，$U$ 坏 | 802 |
| **谱形式** | $U$ 坏 $\iff\exists\lambda_0\in\operatorname{spec}(Z'')$ 使 $\rho(\lambda_0)<d'$（"谱外从不掉秩"：右乘可逆矩阵保行空间维数） | 803（Lean：`SpectralRank.lean`） |
| **核形式（充分）** | 若 $U\cap\ker(\lambda I-Z'')=0$，则 $\rho(\lambda)=d'$，$\lambda$ 处不掉秩；故 $U$ 与全部特征空间平凡相交 ⟹ 可行 | 803 |
| **$\lambda_0=0$ 的充分条件** | $HZ''\subseteq(T\cap U)^q$（即 $UZ''\subseteq T\cap U$）且 $a<d'$ ⟹ 一致坏（$\lambda_0=0$） | 802 |
| **可实现性两条约束** | $t\le c-\operatorname{rank}(CN_2)$ 与 $t\le c/2$（$c=n-k$）；故 $t=2,k=4$ 需 $n\ge8$ | 801 |

其中 $\rho(\lambda)=\dim\operatorname{span}\bigl(S,\{\lambda H_i-H_iZ''\}\bigr)$。

## 三、有强证据但未证

| 观察 | 证据 | 缺口 |
|---|---|---|
| 薄层可以**整层坏**、**整层可行**、**混合** | 20 个 $Z''$ × 36 个相容图卡点（精确验证） | 只有网格，"整层"未符号化 |
| 投影型 $Z''=\operatorname{diag}(1_S)$：坏 $\iff\exists\lambda_0\in\{0,1\}$ 使 $\rho(\lambda_0)<d'$ | 384/384 个相容点吻合 | 谱形式已证；"每个谱值都查"是定理，非观察 |
| 分块若尔当族：与特征空间平凡相交 ⟹ 可行 | 12/12 吻合且手算确认 | 只覆盖"避开"的正面例 |

## 四、开放

1. **整层坏的组合谓词**：在坐标投影族里 16 个子集有 8 个整层坏、8 个混合，判定具补集不变性，但没有简单的基数规律——谓词未找到（803 §"路径 2"）。
2. **THIN-FEAS 的复杂度**：已证可判定、属 XP（参数 $d'$）；NP-hard 与多项式都未定。已定位"难度只能来自 $d'$ 或 $Z''$ 的编码规模"。
3. **位复杂度**：所有判据的位代价未做。

## 五、脚本索引

| 脚本 | 作用 |
|---|---|
| `thin_stratum_probe.py` | 最小薄层实例的判据计算 |
| `thin_realise.py` | 该实例的 $n=8$ 可实现化（$(A,C,L_0)$） |
| `thin_scan_allbad.py` | 20 个 $Z''$ × 36 点的整层坏/可行分类 |
| `thin_perturb3.py` | **修正建模**（$U=\operatorname{row}H$）后的扰动扫描 |
| `thin_clean_bad.py` | 干净判据 $UZ''\subseteq T\cap U$ 的检验 |
| `thin_dim_criterion.py` | $\rho$ 判据的数值检验 |
| `thin_rho_criterion.py` | 有限形式（$[S;\lambda H-HZ'']$ 子式 gcd）的检验 |
| `thin_a2_test.py` | $a=2$ 的检验 |
| `thin_projection.py` / `thin_proj_predicate.py` | 坐标投影族与谱谓词（384/384） |
| `thin_jordan_test.py` | 分块若尔当族的核形式检验 |

## 六、一处必须记住的建模纪律

**变 $U$ 时必须同时重建 $H$（使 $U=\operatorname{row}H$）**。801 曾因只变 $U$ 而固定 $H$ 得出错误结论，
症状是与定理 2 矛盾的 `EMPTY FIBRE`。已更正（见 801 的"更正"一节）。
