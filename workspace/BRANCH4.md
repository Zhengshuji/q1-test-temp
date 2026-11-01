# 支 4（分支 4 / E-1）成果汇总

> 任务：**E-1「Smith/Hermite 标准形与 adapted basis（Wilkening–Yu、Forney、Wei Zhou）」**
> 时间：2026-11-01。角色：为 A-1（逐 $U$ 验证行列式恒等式）提供**代数前置**。
> 状态：**可做部分已全部完成并机器验证**；剩余项需新资源或单独立项（见 §8）。

---

## 1. 一句话结论

> 支 4 把 A-1 的代数前置做完了：**恒等式成立（$r\le3$，机器验证）、适用条件钉死（$q=t$）、判据在 $r=1$ 上含 True 点验证通过**；
> 剩下的瓶颈是**可分解性（G3）**与 **Lean 化**，都不属于本分支。

---

## 2. 交付物清单（7 项）

| # | 交付物 | 位置 | 状态 |
|---|---|---|---|
| 1 | 文献笔记（Smith/Hermite/Forney/Zhou/adapted basis）| [`literature/notes/LIT_SMITH_HERMITE_2026-11-01.md`](../literature/notes/LIT_SMITH_HERMITE_2026-11-01.md) | ✅ |
| 2 | adapted basis 实现 | [`tools/verification/coeff_of_S.py`](../tools/verification/coeff_of_S.py)（`adapted_basis`）| ✅ |
| 3 | adapted basis 验证 | [`A3_basefamily/scripts/verify_adapted_basis.py`](A3_basefamily/scripts/verify_adapted_basis.py) | ✅ |
| 4 | **适用条件**（A2 §39–§40）| [`proof/incidence_strata/README.md`](../proof/incidence_strata/README.md) | ✅ |
| 5 | **行列式恒等式**（$r=1,2,3$，A2 §41）| 三个 `verify_det_identity*.py` | ✅ |
| 6 | **判据验证**（$r=1$，含 True 点，A2 §41.9）| `verify_criterion_square_r1.py` | ✅ |
| 7 | 分支 1 的交接清单 | [`A3_basefamily/CHECKLIST_A1.md`](A3_basefamily/CHECKLIST_A1.md) | ✅ |

---

## 3. 四个核心结论

### (1) 适用条件：$q=t$

$[U\mid P(\lambda)]$ 是 $(w-s)\times(r+t)$ 矩阵。用 $t=v-s$、$r=w-q-s$ 得 $r+t=w-q$，故

$$\boxed{\ r+t=w-s\iff q=t\ }$$

- **不是** $r+t=\dim(H/S)=m$（此前误用）；
- **不是** $q\le t$。

### (2) 判据的两种形态

| 情形 | 判据 |
|---|---|
| $q=t$（方阵）| $\det[U\mid P(\lambda)]$ 是非零常数 |
| $q\ne t$（非方阵）| **全部** $(r+t)$-子式的 gcd 是常数 |
| $r+t>w-s$ | 恒不可行 |

### (3) 行列式恒等式（A-1 核心）

$$\det[U\mid P(\lambda)]=\sum_j\lambda^j\Big(\sum_{|I|=r}s_I\,a_j[I]\,p_U[I]\Big),\qquad s_I=\pm1 .$$

$s_I$ 是**逐坐标**符号（由坐标子空间 $U=\operatorname{span}(e_I)$ 定出）。因 $s$ 是可逆对角，
"$a_0\notin\operatorname{span}\{a_j\}$" 与符号约定无关 ✓

### (4) 结构观察：$r\le p$

$$r=w-v,\quad w=n-p,\quad v\ge n-2p\ \Longrightarrow\ r\le p .$$

故 $r=3$ 必须有 $p\ge3$（与 A2 §22 的 $r\le p-1$ 同源）。

---

## 4. 验证数据（全部精确算术）

### 4.1 adapted basis

| 实例 | $T$ 可逆 | $T^{-1}(H/S)=\operatorname{span}(e_1..e_m)$ |
|---|---|---|
| c282 | ✓ | ✓ |

### 4.2 换基缩放

$\det[U_{\rm new}|P_{\rm new}]=\det(T^{-1})\det[U_{\rm old}|P_{\rm old}]$：

| 实例 | 结果 |
|---|---|
| 第二实例 $q=2,s=2$ | **6/6** ✓ |
| 第二实例 $q=3,s=1$ | **6/6** ✓ |

### 4.3 行列式恒等式

| $r$ | 实例 | 结果 |
|---|---|---|
| 1 | 第二实例 $q=2$ | **8/8** |
| 1 | 第二实例 $q=3$ | **8/8** |
| 2 | R17 $q=2,s=2$ | **8/8** |
| 3 | $p=3$ 的两随机实例 | **8/8**、**8/8** |

### 4.4 判据验证（方阵、$r=1$，含可容许性）

| 实例 | 可容许 $u$ | 直接可行 | 判据可行 | 不一致 |
|---|---|---|---|---|
| 第二实例 $q=2,s=2$ | 120 | 0 | 0 | 0（**空检验**）|
| 第二实例 $q=3,s=1$ | 600 | 0 | 0 | 0（**空检验**）|
| **trial60**（$n=6,p=2,s=2$）| 24 | **4** | **4** | **0** ✓ |

**trial60 是关键**：唯一含 **True 点**的方阵 $r=1$ 实例（CLAUDE §10.2 地基检查）。

---

## 5. 被证伪的（不要再犯）

| 做法 | 结果 |
|---|---|
| "只用 $P$ 的前 $m$ 行"（截断）| **0/6** ✗ |
| "换基是必需的" | 不需要（$s_I$ 自动吸收）|
| "符号是整体常数" | 是**逐坐标**的 $s_I$ |

---

## 6. 踩过的坑（本分支内）

| # | 坑 | 症状 |
|---|---|---|
| 1 | $G$ 用"基"当"零化子" | `solve_in_basis: 无解` / `S ⊄ H` |
| 2 | 忘了把 $P$ 也做换基 | 缩放恒等式 1/6 |
| 3 | 想"截断到前 $m$ 行" | 0/6 |
| 4 | 适用条件写成 $r+t=m$ | 单行列式用错 |
| 5 | 尾部未裁剪就比系数 | 误判为"符号不一致" |
| 6 | 空检验（无 True 点）当验证 | 差点误报"通过" |

---

## 7. 与分支 1 的接口（三条硬性提醒）

1. **先查 $q=t$**；不满足就切到"全部子式的 gcd"（`feasible_by_minors`）；
2. **不要截断、不要换基**；直接用完整的 $\det[U\mid P(\lambda)]$；
3. $a_0\notin\operatorname{span}\{a_j\}$ 在 $r=1$ 是**充要**（已验证）、在 $r\ge2$ 只是**充分**
   （缺可分解性 = G3）——必须另外做 A-4（$D(K_S)$ vs $K_S$）。

完整清单：[`A3_basefamily/CHECKLIST_A1.md`](A3_basefamily/CHECKLIST_A1.md)

---

## 8. 剩余项（本分支不继续的原因）

| 项 | 为什么不做 |
|---|---|
| $r\ge4$ 的恒等式 | 需 $p\ge4$ 实例；项目现有实例 $p\le3$ |
| $r\ge2$ 的判据充分性（G3）| 不是文献问题，是 A-4/A-5 的内容 |
| Lean 化（D-1）| 单独立项：需 Grassmannian/Plücker 形式化 |
| Forney 原文 / Zhou 论文 | 需 PDF；当前结论不依赖 |
| Smith 形乘子（Wilkening–Yu）| 备用；判据已不需要多项式标架 |

---

## 9. 文件索引

| 类型 | 路径 |
|---|---|
| 文献笔记 | `literature/notes/LIT_SMITH_HERMITE_2026-11-01.md` |
| 实现 | `tools/verification/coeff_of_S.py`（`adapted_basis`、`hquot_rows`、`feasible_by_minors`）|
| 验证脚本 | `workspace/A3_basefamily/scripts/verify_*.py`（adapted_basis / square_case / det_identity / det_identity_r2 / det_identity_r3 / criterion_square_r1）|
| 文档 | A2 §33–§41；`workspace/A3_basefamily/README.md`、`CHECKLIST_A1.md`、`BRANCH4_SUMMARY.md` |
| 任务台账 | `workspace/TASKS.md`（E-1）|
