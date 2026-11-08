# 10 · 项目是怎么走到这里的：三次换坐标与一条归约链

> 本文不是日志，而是**结构叙事**：项目如何从"找 $q_{\min}$ 的闭式"走到
> "把 $q1$ 归约成 Grassmannian 上 lifted incidence 的 determinantal 分量分解"。
> 关键证明都给了链接；等级沿用项目惯例（M/F 与 `[已证]`/`[Lean]`/`[精确验证]`）。
> 相关入口：[docs/02](02_theorems_proven.md)、[docs/05 Q9](05_open_questions.md)、[proof/README](../proof/README.md)。

---

## 0. 一页图

```
q1
 └─ 固定 q ── 对 ω 取并（层 ≠ 阶）
      └─ 固定 ω: rank H=ω, ker H ⊆ ker H_A
           ├─ (5a) ←→ LA=ΛL+G0C+G1CA ←→ ker T（自由/约束）
           ├─ (5b) ←→ 块判据 bad ⇔ ∃y∈ker B_⊥, A_W y∈Cy
           │        ├─ q=ω+1: det[w,Aw]
           │        ├─ k=ω: RP（两组合 + 抽样）
           │        └─ 自由区: 法秩 ρ 的四情形
           └─ 几何: Gr(ω,k) incidence
                ├─ 秩层（determinantal，不是线性）
                ├─ 闭性 + 二分 + generic gcd
                └─ Q9: 分量分解 + 族上 gcd + 实点
```

**一句话**：项目的主线不是"算更多的例子"，而是**三次压缩**——把 $R$ 压成 $(H,H_A)$，
把 $(H,H_A)$ 压成 $W$ 上的 $Z$，把 $S$ 压成 incidence 空间；每压一次，问题少一个自由度，
最后剩下 $Q9$。

---

## 1. 起点：公式时代及其失败

问题本身是（[docs/00](00_problem.md)）：

$$(5a)\ \operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda L-LA;CA;C]=\operatorname{rank}[L;CA;C]\ \forall\lambda .$$

最早的直觉是 $q_{\min}$ 由少数不变量决定，于是有四个闭式：

| 闭式 | 结果 |
|---|---|
| $q_{\min}=\dim V+1$（$V=\langle S\rangle_{A'}$）| 被 $n=5$ 反例推翻 |
| $q_{\min}=d+\max(c_0,1)$ | 被三份证书推翻 |
| $q_{\min}=\max(r+\varepsilon,\rho^*+1)$ | 被一族反例推翻 |
| $F_3:\max(r+\varepsilon,\rho^*+\max(c_0,1))$ | 被 $n=4$ 反例推翻 |

全部收在 [proof/refuted/README.md](../proof/refuted/README.md)。**这一步的收获不是公式，而是结构判断**：
$q_{\min}$ 不是少数不变量的函数；可行集是**按 $\omega=\operatorname{rank}H$ 分层的并**。
于是策略从"求闭式"变成"固定一层，研究这一层"。

---

## 2. 第一次压缩：$R\mapsto(H,H_A)$

固定 $\omega$ 后，令

$$K=\ker[C;CA],\qquad k=\dim K,\qquad N_K\ \text{为基},$$

$$H=LN_K,\qquad H_A=LAN_K .$$

这一步把 $R$ 的 $m=q-r$ 行压进两个 $q\times k$ 矩阵。两个条件变成：

- $(5a)$：存在 $\Lambda,G_0,G_1$ 使 $LA=\Lambda L+G_0C+G_1CA$，等价于
  $\ker(L,C,CA)\subseteq\ker(LA)$（[B.17](../proof/B.17/README.md) 的分解形式）；
- $(5b)$：$\lambda H-H_A$ 的 $\omega$-子式没有公根（[B.8](../proof/B.8/README.md)、
  [B.24](../proof/B.24/README.md)）。

关键是 $H$ 与 $H_A$ 的**核包含**：

$$\ker H\subseteq\ker H_A .$$

它保证诱导映射

$$Z:W=\operatorname{im}H\longrightarrow\mathbb C^q,\qquad Z(Hx)=H_Ax$$

是良定义的。选 $\mathbb C^q=W\oplus W'$，写
$$Z=(A_W;B_\perp),\qquad A_W\in\mathbb C^{\omega\times\omega},\quad B_\perp\in\mathbb C^{(q-\omega)\times\omega},$$
得到**块判据**（[B.24](../proof/B.24/README.md)）：

$$\boxed{\text{bad}\iff\exists\,0\ne y\in\ker B_\perp,\ A_Wy\in\mathbb C y .}$$

用一句话说：**$(5a)$ 是"定义域"条件，$(5b)$ 是"$Z$ 在 $W$ 上没有部分特征向量"**。
这一步把秩条件、特征值、行列式串成了一条线。

---

## 3. 第二次压缩：$(H,H_A)\mapsto Z$，坏 = 闭集 + gcd

在固定秩层（$\operatorname{rank}H=\omega$、$\ker H\subseteq\ker H_A$）上，坏集

$$\mathcal B=\{(\sigma,R):\exists\lambda,\ \operatorname{rank}(\lambda H-H_A)<\omega\}$$

是**闭**的：把 $\lambda$ 齐次化到 $\mathbb P^1$，无穷远处矩阵为 $H$、秩恰为 $\omega$，
投影 $\mathbb P^1$ 紧合（[B.24](../proof/B.24/README.md) 的闭性定理）。于是：

> 每个不可约分量上，要么全坏，要么好点 Zariski 开稠密；由 $\mathbb C(X)$ 上 $\omega$-子式的
> **generic determinant divisor** 判定（[B.24](../proof/B.24/README.md) 定理 A）。

这一步把"逐点找 $R$"变成了"在函数域上算一个 gcd"。B.8 的 gcd 判据、B.24 的闭性/定理 A，
都在这里接上。

---

## 4. 复杂度地图：三个角

在 $(H,H_A,Z)$ 坐标下，问题按三个整数分块：$\omega$、$k$、$q-\omega$。

### 4.1 $k=\omega$：RP 上界

$k=\omega$ 时 $\ker H=0$，$Z$ 的定义域与值域同维。可以把它化成"两个常系数组合 + 有理抽样"：

- 两个组合的引理（专家 50 号后修复：先取一个非零 $f$，只用它的有限个不可约因子）；
- 结式次数 $\le2k^2$；
- 抽样 + gcd 判定。

得到 $\mathrm{DEC}_{k=\omega}(q)\in\mathbf{RP}$（**不是 ZPP**）。细节与 39/39 机器核验见
[attempts/101](../workspace/augmentation_family/attempts/101_rp_k_omega.md)；
矩形行列式因子步用"桥接引理 + 矩形 Hermite"收口（[attempts/106](../workspace/augmentation_family/attempts/106_rectangular_determinantal_divisor.md)）。

### 4.2 $q=\omega+1$：行列式判据

$q=\omega+1$ 时 $B$ 只有一行，$\ker B=\mathbb C w$。$\omega=2$ 时：

$$\text{good}\iff B\ne0\ \text{且}\ \det[w,Aw]\ne0 .$$

这把"坏"化成一个 $2\times2$ 行列式，直接给出同 $S$ 一好一坏
（[attempts/100](../workspace/augmentation_family/attempts/100_q_omega_plus_1_w2.md)）以及
$q=\omega+1,\omega=2$ 的结构。后续的 $q=2$ 精确判据（$\omega=1$：good $\iff Z(W)\not\subseteq W$，
$U_0=0$ 时 $\alpha\ne0$）也在这一支上（[attempts/111](../workspace/augmentation_family/attempts/111_qmin_check_and_d2_scan.md)）。

### 4.3 自由区：$\ker T=0$

令 $T(v,w)=v+Aw$。$\ker T=0$ 时兼容纤维就是 $S\times S$，问题退化成"固定铅笔的法秩 $\rho$ 与比例类型"：

$$\dim(E+F_0)\le2,\quad m\ge2-\dim E,\quad \rho=2/1/0\ \text{四情形}.$$

证明（incidence 维数 + 整行秩）与 1200 例核验见
[attempts/102](../workspace/augmentation_family/attempts/102_free_fibre_criterion.md)。

### 4.4 约束区：$\ker T\ne0$

约束区纤维被 $xZ_1+yZ_2=0$ 切掉一块。$n=5$、$q=3,\omega=2$ 的例子整层全坏
（[attempts/103](../workspace/augmentation_family/attempts/103_constrained_all_bad_proof.md)）。
但这里踩了一次大坑：**层全坏 ≠ 阶不可行**；该实例的 $q_{\min}=2$，不是 4（见 §8）。

---

## 5. 第三次压缩：$S\mapsto$ incidence 空间

约束区逼出了几何视角。固定 $\omega$ 后，$S=\operatorname{row}H$ 是 $\operatorname{Gr}(\omega,k)$ 上的点；
$Z$ 依赖的不是 $S$ 本身，而是**纤维里的具体兼容对**。

### 5.1 纤维维数会跳变

$d=1$ 的 $\mathbb P^1$ 例子（[attempts/104](../workspace/augmentation_family/attempts/104_p2_constrained_locus.md)）：
$E=0$、$Z_1=0$、$Z_2=e_1$、$V_0=(0,a,b)\ne0$。可容许轨迹是 $\mathbb P^1$；

- 开层（$\operatorname{rank}Q=1$）：$\lambda_0=0$ 处全坏（符号 gcd $=\lambda t$）；
- 例外点（$\operatorname{rank}Q=0$）：显式好点，gcd $=1$，并回代出满行秩 $R$。

**结论**：纤维维数在例外点跳变，所以不能只对底空间 $\sigma$ 用 genericity；必须把
$S$、兼容对、张成条件、满行秩一起放进**总 incidence 空间**。

### 5.2 从单例到族

同一个 $\mathbb P^1$ 结构对 $V_0=(0,a,b)\ne0$ 都成立，且 $ab=0$ 边界用另一个构造覆盖
（[attempts/109](../workspace/augmentation_family/attempts/109_family_theorem_p1_mixed.md)）：
$d=1$ 是**混合**的——开层全坏、例外点好。

### 5.3 $d=2$ 与 $e>0$ 的边界

- $d=2,U_0=0$：$k=3$ 的 138 两点全坏（[attempts/110](../workspace/augmentation_family/attempts/110_d2_all_bad_example.md)）；
- $e=1$：$d=1$ 仍混合；$d=2$ 出现好点（[attempts/116](../workspace/augmentation_family/attempts/116_k3_e_positive.md)）；
- 正确的充分条件是 $\operatorname{row}Z_1\cap\operatorname{row}Z_2=0$（任意 $k=\omega+1$，$d=2$），
  证明只用 $\dim\ker Z_2=\omega-1$（[attempts/118](../workspace/augmentation_family/attempts/118_k_omega_plus_1_d2_attempt.md)）。

### 5.4 满行秩不是自动的

兼容性只管 $K$ 与 $AK$ 上的限制，不保证 $L=[L_0;R]$ 满行秩。lifting 引理
（[attempts/114](../workspace/augmentation_family/attempts/114_lifting_lemma.md)）：

$$\operatorname{rank}[L_0;R]=r+\operatorname{rank}(\pi R),\qquad
\text{存在 lift}\iff \pi R(t)\ \text{的符号秩}=m,$$

存在时 Zariski 开稠密。这把"压缩层面的定理"与"原问题"接上了。

---

## 6. 一般定理：determinantal stratification

把 §5 的东西对**任意** $k,\omega,q$ 写出来（[attempts/113](../workspace/augmentation_family/attempts/113_projective_theorem_corrected.md)）：

- 坐标修正：$\widetilde E_S=\{a:aB^\top\in E\}$，admissibility 是
  $$E+F_0\subseteq S,\qquad \widetilde E_S+X_S=\mathbb C^\omega,\qquad m\ge\omega-e;$$
- **lifted incidence space**（含 $R$）局部闭；
- 按 $(\operatorname{rank}Q,\operatorname{rank}[P;Q],\operatorname{rank}(\varphi_S|_{\widetilde E_S}),\operatorname{rank}H)$
  分成有限个 determinantal 层；
- 每层每分量上坏集闭、二分、generic gcd。

**注意**：这不是"线性/不可约"的定理。$k=3$ 的线性性断言已被反例推翻
（$Z_1=\operatorname{diag}(1,1,0)$、$Z_2=\operatorname{diag}(1,2,0)$；stacked rank 在两个特征向量处跳变），
正确框架是 determinantal（[attempts/115](../workspace/augmentation_family/attempts/115_k3_component_decomposition.md)）。

---

## 6.5 超平面情形：向量丛分解（专家 54 号）

$k=\omega+1$ 时，底空间是 $\mathbb P(K_0)$；对 $v=N\sigma^\top$，$R$ 的约束是**线性**的
$$Rv=0,\qquad RAv=0.$$
单行约束的秩是 $\rho(v)=\operatorname{rank}[v,Av]\in\{1,2\}$；$\rho=1\iff v$ 是 $A$ 的特征向量。
特征向量 locus 是
$$\mathcal B_1=\bigcup_{\lambda\in\operatorname{spec}(A)}\mathbb P\big(K_0\cap\ker(A-\lambda I)\big),$$
非特征开集 $\mathcal B_2=\mathbb P(K_0)\setminus\mathcal B_1$ 不可约。在常 $\rho$ 的片上，$R$ 的解空间是
向量丛；$\operatorname{rank}H=\omega$ 与 $\operatorname{rank}[L_0;R]=q$ 是开条件。故
$$\boxed{\#\{\text{lifted components}\}\le\delta+1,\qquad \delta=\dim\ker T,}$$
$\delta=2$ 时至多 3（不是 16）。另有
$$\operatorname{rank}[P;Q]=\delta-2+\operatorname{rank}[v,Av],\qquad
\operatorname{rank}Q=\delta-1\ (v\in D_A)\ \text{或}\ \delta\ (v\notin D_A).$$
见 [attempts/121](../workspace/augmentation_family/attempts/121_hyperplane_vector_bundle.md)。

## 7. 当前前沿：$Q9$ 的三个问题

专家 54 号把“分量分解”拆成：

- **A Synthesis decision**：是否存在好的满行秩 $R$？（真正的 yes/no；**不需要**分量枚举）
- **B Generic classification**：哪些分量一般好/坏？
- **C Component enumeration**：全部分量及其方程？

超平面情形（$c=1$）已有结构解（§6.5）：$\le\delta+1$ 分量、每分量是向量丛；剩下的是每分量 gcd 与实点。
一般余维（$c=k-\omega>1$）的新几何是
$$\mathcal D_s=\{V\in\operatorname{Gr}(c,K_0):\ \dim(V+AV)\le s\},$$
最低层 $AV\subseteq V$（$A$-不变子空间）；$c=2$ 是第一个受控情形。
A 另有 $\exists\mathbb R$ 上界：多项式广义逆证书 $P(\lambda)Y(\lambda)P(\lambda)=P(\lambda)$，
$\deg Y\le2\omega-2$。

见 [docs/05 Q9](05_open_questions.md)。
## 8. 几次"错"如何改变了框架

| 错误 | 更正 | 影响了什么 |
|---|---|---|
| $q_{\min}=4$（n=5 约束例）| $q_{\min}=2$（$L=[e_4;e_5]$ 过七条）| **层 ≠ 阶**：$q_{\min}$ 必须对 $\omega$ 取并 |
| $X_S\not\subseteq E$ 当 admissibility | $\widetilde E_S+X_S=\mathbb C^\omega$ | 坐标空间要写对；$E\subset\mathbb C^k$、$X_S\subset\mathbb C^\omega$ |
| $k=3$ 秩层都线性/不可约 | determinantal，可约（反例）| 一般框架只能是 stratification，不是线性 |
| $V_0Z_2=0\Rightarrow$ 全坏 | $y_iZ_2=-x_iZ_1$；原像 $Y$，充分条件是 $\operatorname{row}Z_1\cap\operatorname{row}Z_2=0$ | 兼容关系不能想当然；边界要写清 |
| 所有 $d=2$ 全坏 | 仅 $U_0=0$ 或 $V_0Z_2=0$；$e=1$ 可好 | 受限定理的假设是本质的 |

这些更正不是"打补丁"，而是把一般定理的边界往外推：每一次都把"特殊情形的直觉"换成了
"一般情形的条件"。

---

## 9. 当前状态与阅读顺序

| 层 | 状态 | 位置 |
|---|---|---|
| 刻画（存在性、阶谱）| 文献已解决（Fernando 2026）| [docs/07](07_literature_review.md) |
| $(5a)$ 的分解/核形式 | M3 | [B.17](../proof/B.17/README.md) |
| 块判据、闭性、定理 A | M3 | [B.24](../proof/B.24/README.md) |
| gcd/行列式因子 | M3 | [B.8](../proof/B.8/README.md) |
| $\mathrm{DEC}(q)\in\exists\mathbb R$ | M3 | [G.1](../proof/dec_q_existsR/README.md) |
| $k=\omega\in\mathbf{RP}$ | M2（条件性）| [attempts/101](../workspace/augmentation_family/attempts/101_rp_k_omega.md) |
| 自由区判据 | M2 | [attempts/102](../workspace/augmentation_family/attempts/102_free_fibre_criterion.md) |
| $d=1$ 族（混合）| M2 | [attempts/109](../workspace/augmentation_family/attempts/109_family_theorem_p1_mixed.md) |
| 受限 $d=2$ 全坏 | M2（论文）| [attempts/110](../workspace/augmentation_family/attempts/110_d2_all_bad_example.md) |
| 一般投影定理 | M2（草稿）| [attempts/113](../workspace/augmentation_family/attempts/113_projective_theorem_corrected.md) |
| lifting | M2 | [attempts/114](../workspace/augmentation_family/attempts/114_lifting_lemma.md) |
| $Q9$（分量/gcd/实点）| 开放 | [docs/05 Q9](05_open_questions.md) |

**建议阅读顺序**：先读本文 §0–§3（理解三次压缩），再读 B.24（块判据/闭性/定理 A）与 B.8（gcd），
然后按兴趣进入 §4 的四个角（101/102/103/100），最后读 §5–§7（几何、一般定理、Q9）。
