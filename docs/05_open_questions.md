# 05 · 开放问题

> 只列**真的开放**的。已解决的见 [docs/02](02_theorems_proven.md)；已死的见 `proof/refuted/` 与 `workspace/q1_true/attempts/`。

---

## Q1（主问题）· 可达性的复杂度

$$\text{给定 }(\rho,c)\text{，判定 }"\exists\,\mathcal V\supseteq S:\ \rho(\mathcal V)=\rho,\ c(\mathcal V)=c,\ (5a)\wedge(5b)"\text{ 的复杂度？}$$

**已证可判的层**：$\rho=0$（B.3）、$\rho=d$（B.2）、以及 $\mathcal V=\mathbb C^n$ 的可行性（B.4）。
**未证**：$0<\rho<d$ 的一般层。$(2,1)$ 层（$\rho=2,c=1$）已**条件性证明**：判据是"一个**一次**函数在仿射集上不恒零"，可多项式判定——但桥接依赖 Q5（见下）。

**两种结局**
- 多项式 ⟹ 逐层扫描 ⟹ $q_{\min}$ 多项式 ⟹ **$q1$ = 假**；
- $\exists\mathbb R$-hard ⟹ **$q1$ 强 hard**。

**入口建议**：从 $\rho=\rho_{ci}$ 层开始（$\rho_{ci}=P(T,B,U_0)$ 已可算）。若该层可行性等价于"某多项式在仿射空间上不恒零"，则层判定是线性的 ⟹ $q1$ 假。

---

## Q2 · $\sigma$ 存在性的 Lean 化

[proof/p_is_polynomial/theorem.md](../proof/p_is_polynomial/theorem.md) 的 $({\le})$ 用到 $\sigma$ 存在性（纸面已证）。
已有 [Lean]：通用提升引理 `exists_lift_of_range_le`（[tools/lean/PRecursionSigma.lean](../tools/lean/PRecursionSigma.lean)）。
**缺**：解包 level-1 可行性得到区间包含 $\operatorname{range}\varphi\le\operatorname{range}\psi$。

---

## Q3 · 文献核查（决定"是否新结果"）

$$\textbf{Emre–Hautus (SIAM JCO 18(4), 1980)}\ \text{必须读。}$$

它给 $(A,B)$-不变与可达子空间的多项式矩阵刻画；若其中已有"最小维数"的多项式算法，则 $P\in\mathbf P$ 不是新结果（递归定理仍是独立证明）。见 [docs/03](03_theorems_cited.md) 引用 5。

---

## Q4 · $q_{\min}$ 的下界能否收紧

$q_{\min}\ge\max(r+\varepsilon,\ \rho_{ci}+\max(c_0,1))$（A.3）已知**不紧**（$n{=}4$ 反例：下界 3、真值 4）。缺的是对 $c$ 的上估计：
$$c\ \le\ ?\quad(\text{在 }\rho\text{ 最优的层上})$$

---

## Q5 · $(5b)\iff(S_\tau,\beta|_H)$ 可控 —— **已证一半，缺口已定位**

**已证**（[proof/controllability_equivalence/](../proof/controllability_equivalence/theorem.md)）：

- 引理 2.1：铅笔的行是 $(\lambda I-S_\tau)u_i$ 与 $-\beta(h_k)$；
- 命题 3.1：**不可控 $\Rightarrow(5b)$ 失败**（一般情形，无需假设）；
- 推论 3.2：**$B\subseteq\mathcal U$ 时等价成立**（完整）。

**缺口**（一般情形）：

$$(5b)\iff (\mathrm{i})\ (S_\tau,\beta|_H)\ \text{在}\ (\mathcal U+B)/B\ \text{上可控}\ \wedge\ (\mathrm{ii})\ \dim R_\lambda=\rho\ \forall\lambda,$$

而 $(\mathrm{ii})$ 比 $(\mathrm{i})$ 多出"$R_\lambda\cap B$ 的维数"这一项。**下一步**：构造 $B\not\subseteq\mathcal U$ 的实例检验 $(\mathrm{ii})$ 是否自动，或直接证 $(\mathrm{ii})$ 自动成立。

## Q6 · 退化情形（写论文时要交代）

| 情形 | 事实 | 等级 |
|---|---|---|
| $d=0$（$K=0$）| $q_{\min}=r$（$(5a)(5b)$ 自动）| [已证]（$(5a)$ 自动：$\mathcal J=\mathbb C^n$）|
| $\mathcal J=\mathbb C^n$ | 同 $d=0$ | [已证] |
| $A=0$ | $q_{\min}$ 由 $L_0$ 的支撑决定 | [精确验证] 多例，非定理 |
