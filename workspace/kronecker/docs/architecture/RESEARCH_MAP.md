# Research map —— Kronecker 线在 q1 中的位置

## 1. 问题

给定有理矩阵 $(A,C,L_0)$，求最小 $q$，使存在 $q$ 行的 $R$（$\mathcal L=[L_0;R]$，$\operatorname{rank}\mathcal L=q$），满足

$$
(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\quad\forall\lambda\in\mathbb C .
$$

q1 问 $q_{\min}$ 是否 NP-hard。

## 2. 与三篇 observer 论文的关系

| 论文 | 已解决 |
|---|---|
| Paper I（decision complexity） | 给定 $q$ 的判定、两条参数化上界、零自由行情形、$\exists\mathbb R$ 隶属 |
| Paper II（minimum order） | 最小阶 $t_{\min}$、刻画、谱下界、紧性、实设计 |
| Paper V（free-row fibre） | 固定压缩行空间后自由行纤维的失效结构 |

**本条线补的是**：在 Paper II 的行对模型上，给出 **DEC / OPT / FIND 的确定性多项式位时间算法**
（候选结论 $q1\in P$），即把"最小阶"从"可计算"推进到"多项式时间可计算"。

## 3. 本条线的证明骨架

1. **§2 压缩与右块**：可行 $W$ 必在右块与 $W_{\max}$ 中；$W_{\max}=\rho(\mathcal O)$；
   块重数 $m_a=d_{a+2}-d_{a+3}$。
2. **§3 子丛**：$E=\bigoplus\mathcal O(a_i)$，核丛 $\mathcal K=\bigoplus\mathcal O(e_j)$，两次截面满射，
   $\dim W=a_\Sigma+b-\sum(e_j+1)$。
3. **§4 固定型判据**：Hall 条件 + 最大紧集 $B$；两条独立充分性证明（关联集维数 / 超越次数）。
4. **§5 DP**：前缀条件 $c(e_j)\ge j$、$g(e_j)=j\Rightarrow\sum e_i=D_{\det}(e_j)$；最大末项压缩。
5. **§6 算法**：拟阵交 + gcd 分支 + 模 Schur + 超平面限缩；DEC/OPT/FIND。
6. **§7 阶数**：$r_0+w-s_0\le q\le w+\kappa$（行满秩）；输出独立版本 $\kappa-p$。

## 4. 本条线没有解决的

* 一般 q1（NP-hardness 侧）——本条线只给算法侧候选结论；
* §2 输入压缩、§3 丛论、位复杂度的 Lean 化；
* 位复杂度账本的 Level 2 数值常数（Level 1 已写成 $T\le C\,n^{17}H_0^2$）；
* 论文稿（尚未开始）。

## 5. 与 845 投影空间线的关系

`workspace/q1_false/feasibility_geometry/`（845、$R_T$-relative 等）是**独立**的必要条件研究线，
不属于本主链；本目录不调用它的商不变判据。
