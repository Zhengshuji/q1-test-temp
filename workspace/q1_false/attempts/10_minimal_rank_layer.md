# 最小秩层（$\rho=\rho_{ci}$）的判定：能否化为多项式恒等测试

> 方向：$q1$ = 假（多项式算法）。优先级：**专家 2026-11-01 指定的第一目标**。
> 相关：专家复核 §6（Q5.1）、[docs/05](../../../docs/05_open_questions.md) Q1。

## 目标

证明或推翻下面这条**候选定理**（专家 2026-11-01 §6.4 的表述）：

> **Minimal-rank-layer reduction.** 设 $\mathcal A_{\min}$ 是 $\rho=\rho_{ci}$ 层上"代数可容许"实现的仿射参数空间。
> 若谱条件可表示为一个多项式 $F$ 使
> $$\mathrm{DEC}_{\rho_{ci}}(q)\iff\exists x\in\mathcal A_{\min}:F(x)\ne0,$$
> 则 $\mathrm{DEC}_{\rho_{ci}}(q)\iff F|_{\mathcal A_{\min}}\not\equiv0$。

若成立且 $F$ 可显式写出，"该层判定"就归到**多项式恒等测试（PIT）**；再若 $F$ 的结构允许确定性多项式时间测试，则 $q1$ = 假（至少该层）。

## 设想与理由

- 该层 $\rho_{ci}=P(T,B,U_0)$ 已可算（$O(n^4)$，D.1–D.3、E.1）；
- 层内"代数可容许"部分是**线性/仿射**约束（$T_S\subseteq U$、$U\subseteq\ldots$），只有谱条件是"非零"型；
- 非零型条件在无限域上有标准事实：**$\exists x\in\mathcal A:F(x)\ne0\iff F|_{\mathcal A}\not\equiv0$**（只要 $\mathcal A$ 非空；若 $\mathcal A$ 是仿射空间或其**非空 Zariski 开子集**，后者稠密，结论同样成立）；
- 专家指出：$\rho_{ci}$ 可算**不**推出该层可判——缺的正是"可行集是仿射/开稠密集"与"$F$ 显式构造"两件。

## 做法（三步，按专家 Stage A/B/C）

1. **写出 $\mathcal A_{\min}$**：在 $\rho=\rho_{ci}$ 层，把 $\mathcal V$ 参数化（$U$ 的 Grassmann 坐标 $\times$ 基），
   把 $(5a)$、$T_S\subseteq U$、"$U\cap(G/S)=0$" 化成对参数的**线性等式 + 线性不等式**；
   记录哪些是开条件（后者给 Zariski 开）。
2. **写出 $F$**：谱条件 = "极大子式 $f_1(x,\lambda),\dots,f_s(x,\lambda)$ 无公根"。
   用 resultant/subresultant 把"无公根"变成一个关于 $x$ 的多项式非零条件：
   例如取两个 $x$-多项式的组合 $g_x,h_x$，令 $F(x):=\operatorname{Res}_\lambda(g_x,h_x)$。
   **注意**：不能随手取一个极大子式（非零多项式必有复根），组合必须由 $\gcd=1$ 的判定构造给出。
3. **测试**：$F|_{\mathcal A_{\min}}\not\equiv0$ 的判定；先做**精确小实例**（$\mathbb Q$ 上、$n\le6$）验证
   $F$ 的构造是否真的等价，再谈复杂度。

## 进展

- [x] 确认该层 $\rho_{ci}=P$ 可算（D.1–D.3、E.1，已有 Lean/纸面）
- [x] 确认"非零条件 + 仿射/开集 ⟹ 非恒零"这条逻辑（专家 §6.1）
- [x] 读完 Liu(2026)、Löfberg(2026)：确认**方阵情形**（$q=t$）下 $(5b)\iff\det[U\mid P]\in\mathbb C^\times$
      即"全部非首项系数为零 + 常数项非零"，与 Liu 的"残差进系数"同形（[docs/07 §9](../../../docs/07_literature_review.md)）
- [ ] 显式写出 $\mathcal A_{\min}$（第一步）
- [ ] 构造 $F$ 并在小实例上核验等价（第二步/第三步）

## 最终结论

待定。

## 放弃原因

（暂不适用）

## 残留价值

即使本路线失败，两个副产品独立有用：
1. $\mathcal A_{\min}$ 的显式参数化（可复用于任何层的枚举）；
2. "方阵情形 $\iff$ 系数方程"这条桥（与 Liu 的构造同形），是**硬度归约**（Workstream C）的入口。

## 相关文件

- [docs/05](../../../docs/05_open_questions.md) Q1（含专家四条补充）
- [workspace/expert_review_2026-11-01/README.md](../../expert_review_2026-11-01/README.md) §6
- [proof/p_is_polynomial/](../../../proof/p_is_polynomial/)（$P$ 的递归与下界）
- [literature/notes/LIU_2026_SOF_EXISTS_R.md](../../../literature/notes/LIU_2026_SOF_EXISTS_R.md)
