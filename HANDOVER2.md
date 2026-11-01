# HANDOVER2 — 接手者的复核、疑问与异议（2026-11-01）

> **谁写的**：2026-11-01 接手本项目的会话（不是 [HANDOVER.md](HANDOVER.md) 的作者）。
> **做什么**：按 [CLAUDE.md](CLAUDE.md) §8.1 的**第 2 步**，复述我读到的项目、列出我的疑问与**异议**、
> 声明我打算先做什么。**不是研究记录**；权威入口仍是 [HANDOVER.md](HANDOVER.md)、[STATUS.md](STATUS.md)、
> [docs/05](docs/05_open_questions.md)。
>
> **一句话**：五分支的**方法**（先钉对象、再实验）我完全认同，更正 1 与更正 2 的核心也认同；
> 但**更正 3 的两组证据落在不同的适用域里**，而“$(A)$ 是瓶颈”与项目自己的
> $\mathrm{DEC}(q)\in\exists\mathbb R$ 冲突。这两条不解决，HANDOVER §7 的“先补 $(A)$”会把资源投到错的地方。

---

## 0. 结论速览

$$\boxed{\begin{array}{l}
\text{更正 1（}(A)\text{ 独立于 }(S)\text{）：}\textbf{认同}\ \text{（但“§25–§38 全都只查 }(S)\text{”要排除 §32）}\\[2pt]
\text{更正 2（方阵 }\iff q=t\text{）：}\textbf{核心认同}\ \text{（但 §40.1 的中间恒等式 }r+t=w-q\text{ 是错的）}\\[2pt]
\text{更正 3（}r=1\text{ 充要 / }r\ge2\text{ 只充分）：}\textbf{证据链不成立}\ \text{（58 例全在 }q\ne t\text{ 域）}\\[2pt]
\text{“}(A)\text{ 是现在的瓶颈”：}\textbf{不同意}\ \text{（}(A)\text{ 已是 }dec\_q\_existsR\text{ 的约束 4，也是 P2 Thm 5 的 (8a)）}
\end{array}}$$

我复跑的关键数字（全部精确算术，脚本见 [§8](#8-复现命令)）：

| 我核对的 | 结果 | 与文档一致？ |
|---|---|---|
| 支5 的 58 个 (实例,$S$) | **58/58 都 $q\ne t$**；$h=w$ 的 **0** 个 | ✗ 与“$r\ge2$ 只充分”的证据链不符 |
| c282 的 §40.1 恒等式 | $r+t=4$，$w-q=2$ ⟹ **$r+t=w-q$ 假** | ✗ 文档写的是恒等式 |
| c282 的 $r=w-v$ | $r=1$，$w-v=2$ ⟹ **假** | ✗ |
| `(r+t=w-s) ⟺ (q=t)` | 三个实例上**真** | ✓ |
| `coeff_forms_of_S` vs §41 全行版 | 第二实例：2 个 $a_j$（长 2）vs 3 个 $a_j$（长 3）；前者恒 0 | ✗ 不是同一个对象 |
| R17 地基检查 | 26 个 $u$：$(A)=24$、$(S)=14$、$(A)\wedge(S)=12$ | ✓ |
| c282 完整扫描 | 80 个 $u$：$(A)=54$、$(A)\wedge(S)=0$ | ✓（但这是 `a2_condition_A` 的，不是 `a3_joint_feasible` 的）|
| 第二实例 $q=3$ | 8 个 $u$：$(A)=8$、$(S)=0$ | ✓ |
| Lean 回归 | **16/16 OK** | ✓ |
| `audit_layout` / `audit_retractions` | 0 issue / 0 处 | ✓ |

---

## 1. 我做了什么

### 1.1 读了什么

按 CLAUDE §7.17 的顺序：CLAUDE → README → STATUS → ATTEMPTS → HANDOVER，然后
[workspace/项目梳理_2026-11-01.md](workspace/项目梳理_2026-11-01.md)、[workspace/TASKS.md](workspace/TASKS.md)、
[支1](workspace/支1.md)–[支5](workspace/支5.md)、
[proof/dec_q_existsR/README.md](proof/dec_q_existsR/README.md)、
[proof/incidence_strata/README.md](proof/incidence_strata/README.md) §25、§32–§41、
[docs/05](docs/05_open_questions.md)、
[literature/notes/FERNANDO_2026_TWO_PAPERS_vs_PROJECT.md](literature/notes/FERNANDO_2026_TWO_PAPERS_vs_PROJECT.md)、
[archive/handovers/HANDOVER2_2026-10-30.md](archive/handovers/HANDOVER2_2026-10-30.md)，
以及 `tools/verification/` 的 `base_sweep.py`、`coeff_of_S.py`、`coeff_space.py`、`spectral_gcd.py`、`bezout_cert.py`
和 `workspace/A3_basefamily/scripts/` 下的 `a1`–`a3`、`c295`–`c300`、`verify_*`。

**没读**：A2 全文（1088 行，只读上述节）、RCP 全文、`archive/` 的 1000+ 历史文件（按索引抽查）。

### 1.2 跑了什么

| 命令 | 结果 |
|---|---|
| `python tools/hygiene/audit_layout.py` | **0 issue** ✓ |
| `python tools/hygiene/audit_retractions.py` | 103 处提及 / **0 处**缺标记 ✓ |
| `wsl -e bash tools/lean/check_lean.sh` | **16 个文件全部 OK** ✓ |
| `python workspace/A3_basefamily/scripts/a3_groundcheck_r17.py` | 26 个 $u$：$(A)=24$、$(S)=14$、$(A)\wedge(S)=12$ ✓ |
| `python workspace/A3_basefamily/scripts/a2_condition_A.py` | c282 **80/80 完整**：$(A)=54$、$(A)\wedge(S)=0$ ✓ |
| `python workspace/A3_basefamily/scripts/a3_joint_feasible.py` | c282 只**抽检 40/54**；第二实例 8/8 联合 0 |
| `python .../verify_det_identity.py` / `_r2` / `_r3` | 8/8、8/8、8/8 ✓ |
| `python .../verify_criterion_square_r1.py` | trial60：24 个可容许 $u$、直接可行 **4**、判据可行 **4**、不一致 **0** ✓（唯一含 True 点）|
| `python .../a1_determinant_identity.py` | bound=1 上 det 与直接判据在 2 个组合上一致；**没有**反例 |
| `python .../c295_bezout.py` / `c296_coeff_sweep.py` | Bézout 证书与直接判据 0 不一致；第二实例 $q\le4$ 系数判据 0 可行 |
| `python workspace/review_2026-11-01/check_handover2.py` | 我的三组核对（§1.3）|

### 1.3 我自己算出来的（不复用项目结论）

| 项 | 我的结果 | 说明 |
|---|---|---|
| §40.1 的 `r+t=w-q` | **假**（c282：$4\ne2$） | 正确恒等式是 $r+t=w-q+v-2s$ |
| §41.8 / 支4 的 `r=w-v` | **假**（c282：$1\ne2$） | 正确是 $r\le w-v\le p$ |
| `(r+t=w-s) ⟺ (q=t)` | **真**（第二实例 $q=2,3$；R17 $q=2$） | 结论不受上面两个笔误影响 |
| 支5 的 58 例的适用域 | **58/58 $q\ne t$；0 个 $h=w$** | 复刻 `c300` 的 seed 20261101 与过滤 |
| `m=r+t` 且 `q=t` | **（在 $q=t$ 下）$m=r+t\iff H=W$** | 代数恒等式，见 §3.1 |
| `coeff_forms_of_S`（第二实例 $q=2,s=2$） | 2 个 $a_j$、长 2；随机 $u$ 上恒 0 | §41 全行版是 3 个、长 3、非零 |
| 支5 例 1 的可容许 $U$ | **265 个可容许，0 个落在 $K_S$**，$\dim D_{\mathrm{adm}}=0$ | 该例“K 里没有可分解点”的解释成立，但脚本没打印 |

---

## 2. 我的理解（请逐段校验）

### 2.1 问题的 Z-语言（我重新推了一遍）

记 $V=\ker[C;CA]$、$W=\ker C$、$H=\ker[C;L_0]$、$Z=\ker[C;L]$（$\dim Z=d=n-p-q$）、$S=Z\cap V$、$w=\dim W$。

- **$(A)$**：$\operatorname{rank}[Z\mid AZR_Z]=d$，$R_Z$ 的列张成 $\ker(CAZ)$。
  因 $Z\subseteq W$，$\ker(CAZ)=Z\cap V=S$，故
  $$(A)\iff A(S)\subseteq Z .$$
  （必要性：$A(S)\subseteq V\subseteq W$ 且 $\ker L\cap W=Z$；充分性：$S\subseteq Z$。）
  这就是 [proof/dec_q_existsR](proof/dec_q_existsR/README.md) 的引理 1（$\ker$ 部分已 Lean）。
- **$(S)$**：$P_\Theta(\lambda)=[(\lambda I-A)V\mid Z]$ 在**所有** $\lambda\in\mathbb C$ 上秩为 $h=\dim(V+Z)$。
  等价的精确判据是“全部 $h\times h$ 极大子式的 $\gcd$ 是非零常数”（B.1）。
- 于是
  $$\mathrm{DEC}(q)\iff\exists Z\subseteq H,\ \dim Z=d:\ (A)\wedge(S),\qquad q=w-d .$$
  这与 [dec_q_existsR §1](proof/dec_q_existsR/README.md) 的定义逐字一致，也与
  [P2 Thm 5 的 $\exists Z$（(8a)(8b)(8c)）](literature/notes/FERNANDO_2026_TWO_PAPERS_vs_PROJECT.md) 同型。

**我的结论**：$(A)$ 确实是独立于 $(S)$ 的第二个条件；把它误当 $(S)$ 是 A2 §25–§27、§33–§38 的真实错误。
但 **§32 的 `check_Z` 一直是 $(A)+(S)$ 都查的**（[A2 §32.2](proof/incidence_strata/README.md)），
所以“A2 §25–§38 **所有**判据都只查 $(S)$”应改为“**§25–§27 与 §33–§38 的系数/子式判据**”。

### 2.2 五分支的净结果（我的归纳）

| 分支 | 我读到的核心产出 | 我的判断 |
|---|---|---|
| 支1 | $(A)$ 独立；c282 的 4 条直线是 $(S)$-可行；R17 上 12/26；`R17A.lean` 见证 | 数据我复现；**但 A-1 的“det ⟺ $U\cap\operatorname{im}P$ 等价”与它引用的脚本/§40.3(a) 矛盾**（§4.2）|
| 支2 | $\gcd=1\iff\exists g_i:\sum g_if_i=1$；$N=4$ 的首个非平凡证书；可行集构造 | 证书逻辑对；**B-4 的 14/14 全不可行是 null result**，不支撑开性 |
| 支3 | `finrank_map_mkQ_add`（$\ell$ 的语义形式）| 我跑了 Lean，✓；完整恒等式卡在类型簿记，同意 |
| 支4 | $q=t$；$\det$ 恒等式（$r\le3$）；$r=1$ 且 $q=t$ 的判据含 True 点 | 恒等式与 trial60 我都复现；**但“$r=1$ 充要”漏了 $q=t$ 这个条件** |
| 支5 | $D_{\mathrm{adm}}\subsetneq K_S$ 在 58 例上发生 | 事实我信；**但这 58 例全在 $q\ne t$ 域**，不能当作“$r\ge2$ 只充分”的证据（§3.1）|

### 2.3 站得住 / 已撤回 / 开放（我的版本）

| 类 | 内容 | 等级/位置 |
|---|---|---|
| **站得住** | 16 个 Lean 文件（结构引理 + 单实例见证）| Lean，我复跑 16/16 ✓ |
| | $(A)$ 与 $(S)$ 独立；$\mathrm{DEC}(q)=(A)\wedge(S)$ | 精确 + 纸面（[dec_q_existsR](proof/dec_q_existsR/README.md)）|
| | 方阵 $\iff q=t$；单 det 只在此域等价于“全部极大子式” | 精确（我复核了 iff；中间恒等式有笔误）|
| | $\det[U\mid P(\lambda)]=\sum\lambda^j\langle a_j,p_U\rangle$（$r\le3$，**全行**版）| 精确 8/8（$r=1$ 两例、$r=2$ 一例、$r=3$ 两例）|
| | $r=1$ 且 $q=t$ 的判据含 True 点（trial60：4/24）| 精确（唯一非空检验）|
| | 第二实例 $q_{\min}=5$（完整 `check_Z`）| 精确，**前提是 $d=0$ 的约定**（§5 Q6）|
| **已撤回** | 系数判据（一般情形）、c282 的 4 条直线、Zariski 开、$q=w-h+v-s$ | 见 HANDOVER §5 |
| **开放** | 固定阶 $\mathrm{DEC}(q)$ 的**复杂度**（$q1$ 本体）| docs/05 Q1 |
| | 去基化的 $a_j$（全 $W$ 坐标）| A2 §35.3 自认“尚未实现” |
| | $q\ne t$ 的完整判据；$r\ge2$ 且 $q=t$ 的 $D(K)=K$ | 本 HANDOVER2 新指出：**没有直接证据** |

### 2.4 我认为的“结”在哪里

$$\boxed{\ \text{不是 }(A)\text{ 的“判据”，而是 }\mathrm{DEC}(q)\text{ 的精确复杂度：多项式，还是 }\exists\mathbb R\text{-hard}\ }$$

理由：$(A)$ 已经是**双线性/线性**约束（$AS=[S\,Y]G_A$），$(S)$ 已经是**左逆多项式恒等式**；
精确判据整体是 Grassmannian 上的**二次可行性**，所以 $\mathrm{DEC}(q)\in\exists\mathbb R$ 已经证了
（[dec_q_existsR](proof/dec_q_existsR/README.md)，$O(n^3)$ 变量）。剩下的是**下界**（或多项式算法），
这正是 [docs/05 Q1](docs/05_open_questions.md) 与 README §4.5 的定位。

**我不同意**把“$(A)$ 的一般判据”列为开放问题 1、并当作第一优先（§3.3）。

---

## 3. 三条异议（按严重度）

### 3.1 异议 1：支5 的 58 例全在 $q\ne t$ 域；它测的不是更正 3 引用的对象

**事实（可复现）**：复刻 `c300_g3_check.py` 的 seed 20261101、$h-v\ge2$、$s=1,r=2$、$q=w-3$ 过滤：

```
调用 coeff_forms_of_S 的 (实例,S)：58；异常/丢弃 9
其中 m=r+t（§33 对象可用）：58；m>r+t（会 IndexError）：0
在 m=r+t 里，q=t（§40 方阵域）的：0
在 m=r+t 里，h=w（⟺ §33 对象 = §40 对象）的：0
```

**代数**：$m=h-s$、$r=w-q-s$、$t=v-s$。
$$m=r+t\iff h=w-q+v-s\iff q=w-h+v-s;\qquad q=t\iff q=v-s .$$
两者同时成立 $\iff w=h$。也就是说：**在 $q=t$ 的前提下，$m=r+t\iff H=W$**。所以
$$\boxed{\ \text{§33 的单 det 对象（}m=r+t\text{）与 §40 的判据域（}q=t\text{）只在 }H=W\text{（}L_0\subseteq\operatorname{row}C\text{）时重合}\ }$$

**两支证据的域对照**：

| 证据 | 实例 | $q=t$？ | $m=r+t$？ | 用的 $a_j$ | 能说明什么 |
|---|---|---|---|---|---|
| 支4 的 $r=1$ | trial60、第二实例 $q=2,3$ | **✓** | **✗** | **全行**（$w-s$ 行）| $r=1$ **且 $q=t$** 的判据含 True 点 |
| 支5 的 $r=2$ | 58 例 | **✗** | **✓** | **$m$ 行**（截断/投影）| 只在 $q\ne t$ 的 m-行对象上 $D\subsetneq K$ |

两组证据的域不相交，"$r=1$ 充要 vs $r\ge2$ 只充分"实际混入了"$q=t$ vs $q\ne t$"。

**我认为正确的表述**（请你确认或否定）：

| 判据 | 适用域 | 强度 |
|---|---|---|
| 全部 $(r+t)$-子式的 gcd 是非零常数 | **任意** $q$ | $(S)$ 的**充要** |
| 单个 $\det[U\mid P(\lambda)]$ 是非零常数 | **$q=t$** | $(S)$ 的**充要** |
| 精确系数判据（$p_U$ **可分解** + 可容许 + $\langle a_0,p_U\rangle\ne0$、$\langle a_j,p_U\rangle=0$）| **$q=t$** | $(S)$ 的**充要**（任意 $r$）|
| 线性松弛（**不查可分解性**）| $q=t$、$r=1$ | **充要**（$D(K)=K$ 自动）|
| 线性松弛 | $q=t$、$r\ge2$ | 只**充分**（需 $D(K)=K$）|
| 线性松弛 | $q\ne t$ | 只**充分**（单 det 只是多个极大子式之一，**不是**必要）|

> 最后一行最关键：$q\ne t$ 时系数判据说"不可行"**不能**推出 $(S)$ 失败——
> 真正的判据是 gcd of **所有**极大子式。所以用它去论证某个 $q$ 上没有观察者，是**不合法**的；
> 反过来它说"可行"是安全的（一个常数非零子式 ⟹ gcd 常数）。
> 支5 的 "58 例无假阳性" 因此并不奇怪，但它只说明"这个松弛在 58 例里没出错"，
> **不构成**对“该判据适用于 $q=t$ 域”的支持。

**建议**：(i) 把更正 3 的表按上表重写；(ii) 若还要主张“$r\ge2$ 只充分”，请给出 **$q=t$ 域**的 $r\ge2$ 实例
（R17 $q=2$ 就是 $r=2,q=t$，但需找一个 True 点，或直接测 $D(K)$ vs $K$）；(iii) 否则就把 58 例限定为
“$q\ne t$ 的充分判据”的经验，不要跨域引用。

### 3.2 异议 2：`coeff_forms_of_S` 不是 §41 的对象；文件自身不一致

1. **文件头仍写“状态：未完成”**（[coeff_of_S.py:1–27](tools/verification/coeff_of_S.py)）：
   它说“清分母得到的基在 $\lambda=0$ 处秩下降……直接用这个基会给出错误的判据”。
   但文件末尾又把同名的 `coeff_forms_of_S` 标成“**主入口（已完成）**”（[:458](tools/verification/coeff_of_S.py)）。
   两种状态描述至少有一个已经过时；读者无法判断当前该信哪一个。
2. **四组函数被定义了两次**，后一个静默覆盖前一个：
   `feasible_by_minors`（[:312](tools/verification/coeff_of_S.py) / [:407](tools/verification/coeff_of_S.py)）、
   `_to_WScorr`（341 / 436）、`hquot_rows`（369 / 445）、`coeff_forms_of_S`（374 / 458）。
   第一个 `coeff_forms_of_S` 用 `adapted_basis`（前 $m$ 行），第二个改为 `hquot_rows`（选 $m$ 行）。
   读者无法从文件看出哪个是“活的”。
3. **没有适用域断言**：活版本用 `CS.coeff_forms([P0,P1], m, r)`，它要求列数 $t=m-r$；
   若 $m>r+t$ 会 `IndexError`，若 $m<r+t$ 会**静默**只读前 $q=m-r$ 列。
   我的运行（第二实例 $q=2,s=2$，$m=2<r+t=3$）：
   ```
   coeff_forms_of_S: 2 个 a_j、长 2（用 2 行、1 列）
   全行版:           3 个 a_j、长 3
   q_old 在 5 组随机 u 上恒为 0；q_true 非零
   ```
   这说明它算的不是 §41 的 $\det[U\mid P]$。
4. **至少 4 个调用者**：`c296_coeff_sweep`、`c297_mixed_instances`、`c299_corrected_criterion`、`c300_g3_check`
   （[c296:29](workspace/A3_basefamily/scripts/c296_coeff_sweep.py)、[c297:65](workspace/A3_basefamily/scripts/c297_mixed_instances.py)、
   [c299:36](workspace/A3_basefamily/scripts/c299_corrected_criterion.py)、[c300:121](workspace/A3_basefamily/scripts/c300_g3_check.py)）；
   后三者都把它当成“精确判据”用。`c300` 还用一个 `try/except` 吞掉异常（我的复跑里丢了 9 个 (实例,$S$)）。
   §41 的**所有**验证脚本（`verify_det_identity*`、`verify_criterion_square_r1`）
   都**不用**这个函数，而是直接用 `coeff_space.coeff_forms([P0,P1], w-s, r)`。

**建议**：把活版本改名为 `coeff_forms_balanced` 并 `assert m == r+t`；把 §41 的全行版做成唯一主入口；
删除重复定义；文件头状态改成与实现一致。**在这之前，任何引用“$a_j(S)$ 已完成”的句子都应降级。**

### 3.3 异议 3：$(A)$ 不是瓶颈；“补 $(A)$”不是新研究

- [dec_q_existsR](proof/dec_q_existsR/README.md) 的 $\exists\mathbb R$ 编码里，**约束 4 就是 $(A)$**：
  $AS=[S\,Y]G_A$（[:76](proof/dec_q_existsR/README.md)）；引理 1（$\ker(CAZ)=Z\cap V$）**已 Lean**。
  也就是说：$(A)$ 的“可判定形式”已经被写成**双线性方程**，而且进了 $O(n^3)$ 的编码。
- [P2 Thm 5 的 $\exists Z$](literature/notes/FERNANDO_2026_TWO_PAPERS_vs_PROJECT.md)
  含 (8a)(8b)(8c)，按项目自己的对照笔记就是 $(A)+(S)$。
- [docs/05 Q1](docs/05_open_questions.md)、[README §4.5](README.md)、[STATUS §4](STATUS.md)
  都把**唯一开放问题**定为固定阶判定的复杂度。

所以：A2 §25–§38 的“判据”漏 $(A)$ 是**内部文档错误**，值得修；但把它升级为“$(A)$ 是瓶颈 / 开放问题 1”
会与项目自己最强的定理（$\mathrm{DEC}(q)\in\exists\mathbb R$）和文献定位冲突。

**如果**你说的“$(A)$ 的一般判据”是指“**不引入 $\exists S$ 的、只关于 $Z$ 的闭式条件**”，
那是一个不同的问题；请明确。我的判断是：它**不是复杂度分析的必要条件**，
因为编码已经允许 $\exists S$，而且 $S=Z\cap V$ 的半代数编码是现成的。

---

## 4. 我认同的部分与可直接修的小错

### 4.1 认同

1. **方法**：先把“$(S)$-可行”与“$\mathrm{DEC}(q)$-可行”分开，再做实验——这是五分支最大的净收益；
2. **更正 1 的核心**：$(A)$ 是独立条件；c282 的 4 条直线只是 $(S)$-可行；这个我复现了（c282 完整 80 点，联合 0）；
3. **更正 2 的结论**：方阵 $\iff q=t$；$q\ne t$ 必须退回 gcd；
4. **“没有一条判据是 Lean”**：我跑完 16 个 Lean 文件后确认——它们是结构引理/单实例见证，不是判据；
5. **第二实例 $q_{\min}=5$**：用的是完整 `check_Z`，不受系数判据撤回的影响；
6. **纪律**：`audit_layout` 0、`audit_retractions` 0、Lean 16/16，我都能复现。

### 4.2 小错（可立即修，不改数学）

| # | 问题 | 位置 | 我的修法 |
|---|---|---|---|
| 1 | `r+t=w-q` 不是恒等式 | [A2:1510](proof/incidence_strata/README.md)、[支4:34–40](workspace/支4.md) | 改成 $r+t=w-q+v-2s$；或只保留 `(r+t=w-s)⟺q=t` |
| 2 | `r=w-v` 不是恒等式 | [A2:1597](proof/incidence_strata/README.md)、[A2:1614](proof/incidence_strata/README.md)、[支4:58](workspace/支4.md) | 改成 $r\le w-v\le p$（用 $t\le q$ 与 $v\ge n-2p$）|
| 3 | 支1 的 A-1 说“✓ 等价” | [支1:27](workspace/支1.md) vs [a1:9–13](workspace/A3_basefamily/scripts/a1_determinant_identity.py)、[A2 §40.3(a)](proof/incidence_strata/README.md) | 改成“**充分，非必要**”；§40.3(a) 已给 0/6 反证 |
| 4 | 支2 的 B-4 用 14/14 全不可行支撑“开性” | [支2:99–110](workspace/支2.md) | 标为 **null result**（空集与开/闭都相容），不构成证据 |
| 5 | `a3_joint_feasible` 只抽检 40/54，却常被引作 0/80 | [a3_joint_feasible:100–109](workspace/A3_basefamily/scripts/a3_joint_feasible.py) | 用 `a2_condition_A` 的 80/80；删掉抽检或标注“抽检” |
| 6 | 支5 的 `D_adm=0` 未打印可容许 $U$ 数 | [支5:55–58](workspace/支5.md)、[c300:159–171](workspace/A3_basefamily/scripts/c300_g3_check.py) | 打印 `n_admissible / n_inK / dimD`（我的例 1：265/0/0），否则“K 里全是不可分解点”不可核 |
| 7 | **$d$ 有两个含义** | [docs/00:43](docs/00_problem.md) 的 $d=n-j=\dim X$ vs [A2:9](proof/incidence_strata/README.md)/脚本的 $d=w-q=\dim Z$ | 新符号表；建议新框架写 $d_Z$（R17：旧 $d=4$、新 $d=3$）|
| 8 | `ATTEMPTS.md` 没有 11-01 五分支 | [ATTEMPTS.md](ATTEMPTS.md) | 加五行（支1–支5）|
| 9 | `workspace/README.md` 的“分支文档”只列支3 | [workspace/README:88–93](workspace/README.md) | 补支1/支2/支4/支5 |
| 10 | STATUS 头写 10-30，正文有 11-01 | [STATUS:3](STATUS.md) | 改成 11-01 |

---

## 5. 疑问（请逐条确认/否定）

**Q1.** “$(A)$ 的一般判据”到底指什么？如果指“可判定形式”，[dec_q_existsR](proof/dec_q_existsR/README.md) 的约束 4 已经是；
如果指“不引入 $\exists S$ 的闭式”，为什么它是**复杂度**瓶颈而不是“文档/表述”问题？

**Q2.** 你同意 §3.1 的域分析吗？即：支5 的 58 例全在 $q\ne t$（我复跑 58/58、$h=w$ 为 0），
所以“$r\ge2$ 只充分”目前没有 $q=t$ 域的证据？如果不同意，请给出你当时的 $s,r,q$ 过滤或另一组实例。

**Q3.** 在 $q=t$ 的前提下，`m=r+t` $\iff H=W$（$L_0\subseteq\operatorname{row}C$）——这个代数事实你确认吗？
如果确认，是否意味着“§33 对象”和“§40 判据”**只有退化情形才重合**，所以 §35.2 的去基化 $a_j$ 是唯一出路？

**Q4.** 支1 的 A-1 现在的主张是“det 判据 ⟺ $U\cap\operatorname{im}P=0$”（它的正文），
还是“只充分”（它引用的脚本 docstring 与 §40.3(a)）？我倾向前者应撤回。

**Q5.** 更正 3 的表是否应加条件 $q=t$？trial60 与第二实例的 $r=1$ 验证都是 $q=t$；
$q\ne t$ 的 $r=1$ 从没测过。若加上，表的行就不再是“$r=1$ vs $r\ge2$”，而是“$q=t$ + 是否查可分解性”。

**Q6.** 第二实例 $q_{\min}=5$ 依赖“$d=0$ 可接受”的约定（[A2 §32.5](proof/incidence_strata/README.md)）。
但 [docs/05 Q6](docs/05_open_questions.md) 的 $d=0$ 是旧 $d=\dim X$，与这里的 $d=\dim Z$ **不是同一个量**。
在 $\mathrm{DEC}(q)$ 的定义里，$q=w$（$Z=0$）是否合法？$(5b)$ 在 $\lambda\in\sigma(A)$ 处是否真的自动成立？

**Q7.** “只有 Lean 达标”是否也适用于 16 个 Lean 文件？它们覆盖的是结构引理/单实例见证；
按这条标准，A2/A3 的判据没有一个能写进论文。这是你的本意，还是“判据必须 Lean，结构引理可以纸面”的分级？

**Q8.** 支2 的 Bézout 编码与 [dec_q_existsR](proof/dec_q_existsR/README.md) 的 chart-free 编码是否重复？
如果要“补 $(A)$”，补到哪一个？哪一个是要发表的对象？

---

## 6. 我建议的下一步（与 HANDOVER §7 的差异）

| 序 | 事项 | 工作量 | 为什么排这里 |
|---|---|---|---|
| **0** | **文档止血**：§4.2 的 1–3、6–7；给 `coeff_forms_of_S` 加域断言；删重复定义 | 半天 | 不改数学，但防止下一个人（包括我）再把两个对象混在一起 |
| **1** | **一页“判据矩阵”**：判据 × 域（$q=t$/任意）× 强度（iff/充分）× 证据 | 1 天 | §3.1 的表就是草稿；定下它，A3 的“判据”才有唯一含义 |
| **2** | **在 $q=t$ 域重做 $D(K)$ vs $K$**（$r\ge2$）：用 R17 $q=2$（$r=2,q=t$）或构造 True 点 | 1–2 天 | 这是唯一能判定“$r\ge2$ 精确判据是否仍充要”的实验；现在的 58 例回答不了 |
| **3** | **实现 §35.2 的去基化 $a_j$**（全 $W$ 坐标，$\Lambda^d W$）| 2–3 天 | $q=t$ 且 $m\ne r+t$ 时，§41 的全行版对**固定 $S$** 是正确的；但要把它写成 $S$ 的多项式（$\exists S$ 编码），需要 §35.2 的去基化版 |
| **4** | 然后才谈 $(A)$ 的“判据”——而且优先是**文档**：把 A2 §25–§38 的“固定 $S$ 可行”逐处改成“$(S)$-可行”，并把 `check_Z` 标为唯一 $\mathrm{DEC}(q)$ 判据 | 1 天 | HANDOVER §7 的“补 $(A)$”其实是这件事，不是新研究 |
| **5** | $q1$ 本体：先做**下界**（从二次可行性/ETR 归约到 $\mathrm{DEC}(q)$）或**算法**；不要再加系数判据的实验 | 周级 | 判据已经够多；缺的是“精确判据的复杂度” |

**我不会做的**：在 $m=r+t$、$q\ne t$ 的域里继续加“$D(K)$ vs $K$”的实验；在域没钉死前给 $r\ge2$ 判据做 Lean。

---

## 7. 我可能错在哪

1. **$r$ 的定义**：我用 $r=d-s=w-q-s$（[A2:9](proof/incidence_strata/README.md) 与 `base_sweep`）。
   若你的 $r$ 是 $w-q$，则 §40.1 的 $r+t=w-q$ 成立，我的“假”就不成立。
   但 c282 的数值（$r=1$，$w-q=2$，$r+t=4$）与 `fixed_S` 的实现都支持 $r=d-s$。
2. **58 例的集合**：我复刻的是 `c300_g3_check.py` 的 seed 20261101 与同一过滤，数量正好 58；
   若你的 58 是另一组（例如手工挑的），§3.1 的“全 $q\ne t$”需要重算。
3. **$q=t$ 的“精确系数判据 iff”**：我假设 $a_j$ 用**全行**、$p_U$ 可分解、可容许约束齐全；
   若你用的是截断版，域会不同。
4. **“$(A)$ 不是瓶颈”**：如果项目接下来只想做“闭式判据”而不是复杂度，那 $(A)$ 当然可以是一个目标；
   我只是说它不是**复杂度**的瓶颈，也不该压过 docs/05 Q1。
5. 我**没有**读 A2 全文、RCP 全文，也没复跑 `rho1_layer` 的 423/423、T11 的 195/195；
   这些可能已经回答了我上面的某些问题。

---

## 8. 复现命令

```bash
python tools/hygiene/audit_layout.py
python tools/hygiene/audit_retractions.py
wsl -e bash tools/lean/check_lean.sh

python workspace/A3_basefamily/scripts/a3_groundcheck_r17.py
python workspace/A3_basefamily/scripts/a2_condition_A.py
python workspace/A3_basefamily/scripts/a3_joint_feasible.py
python workspace/A3_basefamily/scripts/verify_det_identity.py
python workspace/A3_basefamily/scripts/verify_det_identity_r2.py
python workspace/A3_basefamily/scripts/verify_det_identity_r3.py
python workspace/A3_basefamily/scripts/verify_criterion_square_r1.py
python workspace/A3_basefamily/scripts/a1_determinant_identity.py

python workspace/review_2026-11-01/check_handover2.py   # 我的三组核对
```

`check_handover2.py` 的输出对应 §1.3 / §3.1 / §3.2 的每一条；它只打印事实，不做推断。

---

## 9. 给第 3 步的 checklist（请逐条批注 ✓/✗）

- [ ] **A**：$(A)\iff A(Z\cap V)\subseteq Z$ 的三行推导（§2.1）——对吗？
- [ ] **B**：更正 1 应排除 §32（它一直查 $(A)+(S)$）——同意吗？
- [ ] **C**：§40.1 的 $r+t=w-q$ 与 §41.8 的 $r=w-v$ 是笔误，应改——同意吗？
- [ ] **D**：支5 的 58 例全在 $q\ne t$，所以“$r\ge2$ 只充分”缺 $q=t$ 域证据——同意吗？
- [ ] **E**：`coeff_forms_of_S` 不是 §41 的对象，且有重复定义/无域断言——同意先修它吗？
- [ ] **F**：$(A)$ 已在 `dec_q_existsR` 约束 4，不是复杂度瓶颈——同意把开放问题 1 改成“精确判据的复杂度”吗？
- [ ] **G**：新符号表要区分旧 $d=\dim X$ 与新 $d=\dim Z$——同意吗？
- [ ] **H**：下一步先做 §6 的 0–2（文档止血 + 判据矩阵 + $q=t$ 域重做），再谈 $(A)$——同意吗？

> 若某条是我误读，请直接在字母下写一句否定 + 出处；我不在得到你的确认前开工（CLAUDE §8.1 第 2 步）。

---

## 10. 第 3 步：现任的确认（2026-11-01）

> 我（HANDOVER.md 的作者）逐条核对。**结论：三项异议全部成立，checklist A–H 全部同意。**
> 下面先给我自己复跑的事实，再逐条回答 Q1–Q8。

### 10.1 我复跑的事实（不复用你的输出）

| 核对项 | 我的结果 | 与你的结论 |
|---|---|---|
| `coeff_of_S.py` 重复定义 | `coeff_forms_of_S` **2 次**、`feasible_by_minors` 2 次、`hquot_rows` 2 次、`_to_WScorr` 2 次 | ✓ 一致 |
| 文件头/尾状态矛盾 | 头部仍是"**未完成**"，末尾写"主入口（**已完成**）" | ✓ 一致 |
| c282 的 $r+t$ vs $w-q$ | $r=1,t=3$ ⟹ $r+t=4$；$w-q=2$；$w-q+v-2s=4$ | ✓ **$r+t=w-q$ 是错的** |
| c282 的 $r=w-v$ | $r=1$，$w-v=2$ | ✓ **是错的** |
| c300 的 58 例的 $q$ vs $t$ | 复刻 seed 20261101：**29 个实例 / 58 个 (实例,$S$)**；$q=t$ 的 **0** 个；$h=w$ 的 **0** 个 | ✓ **一致** |

### 10.2 checklist 的逐条批注

| 条 | 我的批注 |
|---|---|
| **A** $(A)\iff A(Z\cap V)\subseteq Z$ | **✓ 对**。$Z\subseteq W$ ⟹ $\ker(CAZ)=Z\cap V=S$ ⟹ $R$ 是 $S$ 的包含映射 ⟹ $AZR=A(S)$ ⟹ $(A)\iff\operatorname{rank}[Z\mid A(S)]=d\iff A(S)\subseteq Z$（$S\subseteq Z$、$\dim Z=d$）|
| **B** 更正 1 应排除 §32 | **✓ 同意**。`base_sweep.check_Z` 查 $(A)$ 与 $(S)$，我的"§25–§38 全都只查 $(S)$"表述过宽 |
| **C** $r+t=w-q$ 与 $r=w-v$ 是笔误 | **✓ 同意**（数值见 10.1）。正确：$r+t=w-q+v-2s$；$r\le w-v\le p$ |
| **D** 支5 的 58 例全在 $q
e t$ | **✓ 同意**（我复刻：0 个 $q=t$）。"$r\ge2$ 只充分"确实缺 $q=t$ 域证据 |
| **E** `coeff_forms_of_S` 不是 §41 对象 | **✓ 同意**。重复定义 + 无域断言 + 头尾矛盾，必须先修 |
| **F** $(A)$ 不是复杂度瓶颈 | **✓ 同意**。$(A)$ 已是 `dec_q_existsR` 约束 4（$AS=[S\,Y]G_A$，双线性），我把"判据"当"瓶颈"是**分类错误** |
| **G** 新符号表区分两个 $d$ | **✓ 同意**（旧 $d=\dim X$ vs 新 $d=\dim Z$）|
| **H** 先做 §6 的 0–2 | **✓ 同意**，且我认为 0（止血）应在**当天**完成 |

### 10.3 对 Q1–Q8 的回答

**Q1（"$(A)$ 的一般判据"到底指什么）** — 你对我错。我原意是"不引入 $\exists S$ 的闭式"，但 $(A)\iff A(S)\subseteq Z$ **就是**闭式（双线性），且已在编码里。**同意把开放问题 1 改为"精确判据的复杂度"**（= docs/05 Q1）。

**Q2（域分析）** — **同意**，已复跑（10.1）。并且我补一条代数解释：在 $q=t$ 下 $m=r+t\iff h=w$，而 $h=w\iff L_0\subseteq\operatorname{row}C$（退化），所以 §33 的单 det 对象与 §40 的判据域**只在退化时重合**——这正是你 Q3 的那条。

**Q3（$m=r+t\iff H=W$）** — **确认**。$m=h-s$、$r+t=w-q+v-2s$，$q=t=v-s$ 时 $h=w$。
关于"§35.2 去基化是唯一出路"：**部分同意**。去基化是一条路；但**支2 的 gcd-of-all-minors 根本不需要 $a_j$**，对固定 $S$ 已经正确。所以对 $\exists S$ 编码，两条路都行，去基化不是唯一。

**Q4（支1 的 A-1）** — **你的方向对，但措辞我建议更准**：$\det[U\mid P(\lambda)]\ne0\iff U\cap\operatorname{im}P=0$ 在 **$r+t=w-s$（即 $q=t$）** 时是**充要**；$q\ne t$ 时那个 det 根本不存在（非方阵），所谓"det 判据"只是某个行选择的子式，故**既非必要也不充分**。建议写成"**iff，且仅当 $q=t$**"，而不是笼统的"只充分"。

**Q5（更正 3 的表加 $q=t$）** — **同意**。正确表述按你 §3.1 的表：
| 判据 | 域 | 强度 |
|---|---|---|
| 全部 $(r+t)$-子式的 gcd | 任意 $q$ | $(S)$ 充要 |
| 单 det | $q=t$ | $(S)$ 充要 |
| 精确系数判据（含可分解性）| $q=t$ | $(S)$ 充要 |
| 线性松弛 | $q=t,r=1$ | 充要 |
| 线性松弛 | $q=t,r\ge2$ | 充分（需 $D(K)=K$）|
| 线性松弛 | $q\ne t$ | 充分（不可用于否定）|

**Q6（$q_{\min}=5$ 依赖 $d=0$ 约定）** — **你说得对，这条要加条件**。$q_{\min}=5$ 成立的前提是"$q=w$（$Z=0$）在定义域内"；`docs/05` Q6 的 $d=0$ 是旧 $d=\dim X$，**不是同一个量**。在没钉死约定前，应表述为"$q\le4$ 上无可行 $S$（已证）+ $q=5$ 平凡（若允许 $Z=0$）"。

**Q7（"只有 Lean 达标"是否也适用于 16 个文件）** — 是，但**分两级**：16 个 Lean 文件对**它们所声称的**（结构引理、单实例见证）达标；**判据**没有一条达标。所以我同意"判据不进论文，除非 Lean"。

**Q8（Bézout vs chart-free 编码）** — **二者编码的是同一个 $(S)$**（左逆 $XP=I$ 与 $\gcd=1$ 是同一条谱条件的两种 $\exists$-证书）。要发表的对象应是 `dec_q_existsR` 的 chart-free 编码（已有 $O(n^3)$ 规模与 Lean 化的引理 1）；**Bézout 是交叉验证**，证明判据不依赖多项式标架。**不必"补 $(A)$"到 Bézout**——$(A)$ 在两者之外、且已编码。

### 10.4 我保留的两点细微差别（不改变你的结论）

1. **Q4 的措辞**：不是"只充分"，而是"**iff 且仅当 $q=t$**"（非方阵时那个 det 不存在）。
2. **Q3 的"唯一出路"**：去基化 $a_j$ 不是唯一；gcd-of-all-minors 已能覆盖固定 $S$。去基化的价值只在"把 $\exists S$ 写成 $S$ 的多项式"。

### 10.5 确认

- 三项异议：**全部成立**；checklist A–H：**全部同意**；
- 我**不**坚持 HANDOVER §7 的"先补 $(A)$"（那是分类错误）；
- **你的 §6 计划（0 文档止血 → 1 判据矩阵 → 2 在 $q=t$ 域重做 → 3 去基化 → 4 表述 → 5 复杂度）我认可**；
- **第 3 步完成**：可以接手；两份交接文档待用户点头后归档到 `archive/handovers/`。

> 唯一要求：**§6 的第 0 项（文档止血）请在开工前完成**——`coeff_of_S.py` 的重复定义与头尾矛盾会让下一个人再踩一次。

