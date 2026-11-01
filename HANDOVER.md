# HANDOVER — 2026-11-01

> **交接协议（CLAUDE §8.1，三次握手）**
> 第 1 步：现任写本文件 → 第 2 步：接手方写 `HANDOVER2.md`（复述理解、列疑问、声明计划）
> → 第 3 步：现任确认无疑义后，**两份一起归档**到 `archive/handovers/`。
> **在第 3 步完成前，接手方不得开工。**

---

## 0. 一句话现状

$$\boxed{\ q1\ \text{仍开放};\qquad \text{过去把 }(S)\text{-可行当成了 }\mathrm{DEC}(q)\text{-可行——}(A)\text{ 是独立的第二个条件}\ }$$

上一阶段的净成果：把这条混淆**查清楚**了（五个并行分支），并保住了 16 个 Lean 文件。
**没有**任何"判据"是 Lean 的。

---

## 1. 项目是什么

**MIN-ROWS / q1**：给定 $(A,C,L_0)$，求最小 $q$ 使存在 $R$（$\mathcal L=[L_0;R]$，$q$ 行）满足

$$(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \forall\lambda .$$

问：计算 $q_{\min}$ 是否 NP-hard？**仍开放。**

**主线分解**（现阶段）：
$$q1=\underbrace{\text{(A) 秩条件}}_{\text{新发现的瓶颈}}+\underbrace{\text{(S) 谱条件}}_{\text{已研究较多}}+\underbrace{\exists S\ \text{（基族选择）}}_{\text{与两者都耦合}}$$

---

## 2. 上一阶段做了什么（五分支）

| 分支 | 任务 | 核心产出 | 文档 |
|---|---|---|---|
| **支1** | A-1→A-3 判据链 | **$(A)$ 独立于 $(S)$**；c282 的"4 条可行直线"只是 $(S)$-可行 | [支1](workspace/支1.md) |
| **支2** | B-1→B-5 Bézout | $\gcd(f_i)=1\iff\exists g_i:\sum g_if_i=1$；首个非平凡证书；构造性 | [支2](workspace/支2.md) |
| **支3** | D-5/D-4 Lean | `finrank_map_mkQ_add`；完整恒等式卡在类型簿记 | [支3](workspace/支3.md) |
| **支4** | E-1 Smith/adapted | 适用条件 **$q=t$**；行列式恒等式 $r\le3$；$r=1$ 判据含 True 点验证 | [支4](workspace/支4.md) |
| **支5** | A-5 $D(K_S)$ vs $K_S$ | $D_{\mathrm{adm}}\subsetneq K_S$ 确实发生；58 例无假阳性 | [支5](workspace/支5.md) |
| — | 合并 | 五分支汇总与裁决 | [项目梳理](workspace/项目梳理_2026-11-01.md) |

---

## 3. 三条硬更正（**接手前必须知道**）

### 更正 1：$(A)$ 与 $(S)$ 是两个独立条件

$$\mathrm{DEC}(q)\ \text{可行}\iff\exists U:\ \underbrace{\operatorname{rank}[Z\mid AZR]=d}_{(A)}\ \wedge\ \underbrace{\text{谱条件}}_{(S)}$$

- A2 §25–§38 的所有"固定 $S$ 可行"**只检验 $(S)$**；
- **c282 的"4 条可行直线"降级为 "$(S)$-可行"，$\mathrm{DEC}(q)$ 上 0 条**；
- 数据：R17 上 $(A)\wedge(S)=12/26$（地基检查 ✓）；c282 上 $=0/80$（**反相关**，期望 17.5）。

### 更正 2：方阵判据的适用条件是 $q=t$

$[U\mid P(\lambda)]$ 是 $(w-s)\times(r+t)$ 且 $r+t=w-q$，故方阵 $\iff q=t$。
A2 §33 曾写 "$q=w-h+v-s$"——**错的**。$q\ne t$ 时必须用"全部 $(r+t)$-子式的 gcd"。

### 更正 3：系数判据只在 $r=1$ 充要

| $r$ | 状态 | 依据 |
|---|---|---|
| $r=1$ | **充要**（含 True 点验证）| 支4：trial60，24 个可容许 $u$，4/4，0 不一致 |
| $r\ge2$ | 只**充分** | 支5：$D_{\mathrm{adm}}\subsetneq K_S$（$\dim D=0<\dim K$）|

原因：$a_0\notin\operatorname{span}\{a_j\}\iff K_S\not\subseteq\ker a_0$，而 $U$ 要求 $p_U$ **可分解**；$r=1$ 时无此障碍。

---

## 4. 跨分支的合并发现

**支2 的 Bézout 判据、支4 的 $r=1$ 判据、A2 的系数判据，全都是 $(S)$-判据。**

$$U\cap\operatorname{im}P(\lambda)=0\ \forall\lambda\iff(S)(U)$$

⟹ **支2 的 B-2/B-3/B-5 编码必须补上 $(A)$**，否则编码的是 $(S)$-可行性，不是 $\mathrm{DEC}(q)$。

这同时解释了 A3 阶段三轮"假阳性"：拿 $(S)$-判据去比 $(A)+(S)$ 的 `check_Z`，当然对不上。

---

## 5. 什么站得住 / 什么被撤回

### 站得住（按等级）

| 结论 | 等级 | 位置 |
|---|---|---|
| 结构引理群（16 文件）| **Lean** | `tools/lean/MyProof/` |
| $(A)$ 与 $(S)$ 独立 | 精确 | [支1](workspace/支1.md) §2 |
| $q=t$ 是方阵条件；否则用 gcd | 精确（$r\le3$）| [支4](workspace/支4.md) §3 |
| $\det[U\mid P(\lambda)]=\sum\lambda^j a_j(p_U)$ | 精确（$r\le3$）| [支4](workspace/支4.md) §4.3 |
| $r=1$ 判据充要 | 精确（含 True 点）| [支4](workspace/支4.md) §4.4 |
| $D_{\mathrm{adm}}\subsetneq K_S$ 会发生 | 精确（58 例）| [支5](workspace/支5.md) §3 |
| 第二实例 $q_{\min}=5$ | 精确（完整 `check_Z`）| A2 §32 |

### 已撤回（不要再引用）

| 原表述 | 现状 |
|---|---|
| "固定 $S$ 可行"的判据 | 应改称 **"$(S)$-可行"** |
| c282 "4 条可行直线" | 只是 $(S)$-可行；$\mathrm{DEC}(q)$ 上 0 条 |
| A2 §33 的 $q=w-h+v-s$ | **错**，应为 $q=t$ |
| 系数判据对 $r\ge2$ 成立 | 只充分；$r\ge2$ 有 G3 障碍 |
| 可行 $S$ 集 "Zariski 开" | 只能先主张**构造集**（Chevalley）|

---

## 6. 开放问题（按优先级）

| # | 问题 | 现状 | 归属 |
|---|---|---|---|
| **1** | **$(A)$ 的一般判据**：能否化成 $U$ 的低次代数条件？ | 只有定义式；**现在的瓶颈** | 支1 遗留 |
| **2** | $(A)\perp(S)$ 反相关（c282 0/80 vs 期望 17.5）| 现象；若普遍可能是 $q_{\min}$ 的机制 | 支1 |
| **3** | $D_{\mathrm{adm}}(K_S)=K_S$ 的充要条件 | 只知道"不恒成立" | 支5 |
| **4** | 开性：$\pi_S$ 的纤维维数是否恒定 | 猜想 + 14/14 一致 | 支2 B-4 |
| **5** | 判据的 Lean 化（Grassmannian/Plücker）| 未开始 | 支3 D-1 |
| **6** | 完整语义恒等式 $\dim(T_S\cap B_S)=k-\ell$ | 卡在类型簿记（非数学）| 支3 D-5 |
| **7** | 支2 的编码补 $(A)$ | 未做（合并后才明确）| 新 |

---

## 7. 建议的下一步（按依赖排序）

1. **给所有 $(S)$-判据补上 $(A)$**——支2 的 B-2/B-3/B-5、支4 的验证、A2 的表述都要改。
   不补的话，整条线编码的是错的问题；
2. **攻开放问题 1（$(A)$ 的可判定形式）**——它现在是 $\mathrm{DEC}(q)$ 的真正瓶颈；
3. **支3 收尾**：完整语义恒等式（纯簿记）+ D-4（$r\le p-1$ 的 Lean）；
4. **支5 的定向构造**：找"$(S)$ 对、$(A)$ 错、判据说可行"的实例，量化更正 3 的后果。

---

## 8. 文件地图

| 内容 | 位置 |
|---|---|
| 规范 | [CLAUDE.md](CLAUDE.md)（§8.1 是交接协议）|
| 一页纸现状 | [STATUS.md](STATUS.md) |
| 任务台账 | [workspace/TASKS.md](workspace/TASKS.md)（§8 是并行任务清单）|
| 工作区索引 | [workspace/README.md](workspace/README.md) |
| **交接必读** | [workspace/项目梳理_2026-11-01.md](workspace/项目梳理_2026-11-01.md) |
| A2 理论（归档）| [proof/incidence_strata/README.md](proof/incidence_strata/README.md)（§1–41）|
| Lean | `tools/lean/MyProof/`（16 文件）+ `tools/lean/check_lean.sh` |
| 判据实现 | `tools/verification/coeff_of_S.py`、`base_sweep.py`、`bezout_cert.py` |
| 专家对话 | `archive/expert_correspondence/`（QA15–QA25）|

---

## 9. 环境与复现

```bash
python tools/hygiene/audit_layout.py          # 布局审计（必须 0 issue）
python tools/hygiene/audit_retractions.py     # 撤回检查
wsl -e bash tools/lean/check_lean.sh          # Lean 回归（16 文件）
```

- Python：Windows 侧，无第三方依赖，精确算术用 `fractions.Fraction`。
- Lean：WSL `~/WorkSpace/lean4/MyProof`，工具链 `leanprover/lean4:v4.35.0`。
- **Unicode 陷阱**：Lean 文件用 `write` 工具写，或先写 `workspace/` 再 `cp` 进 WSL。

---

## 10. 给接手方的三句话

1. **先读** [workspace/项目梳理_2026-11-01.md](workspace/项目梳理_2026-11-01.md)——它是五分支的合并裁决；
2. **不要相信任何"判据"**，除非它同时含 $(A)$ 与 $(S)$，且在 Lean 里；
3. **先做"补 $(A)$"**——这是合并后最明确、性价比最高的一步。
