# MIN-ROWS：本轮修正、$c_0=1$ 的循环向量刻画与待解的结构问题

## 0. 问题

给定 $A\in\mathbb C^{n\times n}$、$C\in\mathbb C^{p\times n}$（$\operatorname{rank}C=p$）、$L_0\in\mathbb C^{r\times n}$（$\operatorname{rank}L_0=r$）。求 $R$，令

$$L=\binom{L_0}{R},\quad q=\operatorname{rank}L,\quad\mathcal V=\operatorname{row}(L),\quad\mathcal J=\operatorname{row}[C;CA],\quad j=\dim\mathcal J,\quad d=n-j,$$

满足

$$\text{(5a)}\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad \text{(5b)}\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \forall\lambda\in\mathbb C,$$

并使 $q$ 最小。记 $c=\dim(\mathcal V\cap\mathcal J)$、$c_0=\dim(S\cap\mathcal J)$（$S=\operatorname{row}(L_0)$）、$m=\max(c_0,1)$、$\rho=\operatorname{rank}(\mathcal VN)$（$N$ 为 $\ker[C;CA]$ 的基）。

---

## 1. 稳定的结论

**定理 1.** 令 $F_\lambda=\{v:v(\lambda I-A)\in\mathcal J\}$（原像）。则 $(5b)\iff\dim(\mathcal V\cap F_\lambda)=\dim(\mathcal V\cap\mathcal J)\ \forall\lambda$。

**定理 2.** 取商映射 $\pi:\mathbb C^{1\times n}\to\mathbb C^{1\times n}/\mathcal J$。则

$$Q_{\mathcal V}(\lambda)=\lambda\pi(L)-\pi(LA)\ \ \text{是}\ q\times d\ \text{铅笔},\qquad (5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\ \forall\lambda.$$

**定理 3.** 可行 $\mathcal V$ 满足 $\rho\le d$、$c\ge1$、$q\le d+c$。

**定理 4.** $q\ge\rho+1$。

**定理 5.** $q\ge\rho+\max(c_0,1)$。

**定理 6.** $\rho^*=0\iff S\subseteq\mathcal J$ 且 $SA\subseteq\mathcal J$。

**定理 7（分支 A，专家给出，已核对）.** 若 $\mathcal J A\subseteq\mathcal J$，则原问题有解当且仅当 $S\subseteq\mathcal J$；有解时 $q_{\min}=r$。

*证明*：$A$ 在 $X=\mathbb C^n/\mathcal J$ 上诱导 $\bar A$；$(5a)$ 给出 $U=\pi(\mathcal V)$ 是 $\bar A$-不变；且

$$\operatorname{rank}Q_{\mathcal V}(\lambda)=\operatorname{rank}\big((\lambda I-\bar A)|_U\big).$$

$(5b)$ 要求它对所有 $\lambda$ 等于 $\rho=\dim U$，即 $\lambda I-\bar A|_U$ 处处可逆；而 $\rho>0$ 时 $\bar A|_U$ 必有复特征值，矛盾。故 $\rho=0$，$\mathcal V\subseteq\mathcal J$，$S\subseteq\mathcal J$。反向取 $\mathcal V=S$。$\square$

**定理 8（显式族的必要条件）.** 取 $\mathcal V=\operatorname{span}\{j_0\}\oplus W$，$j_0\in\mathcal J$，$\dim W=d$，$W\cap\mathcal J=0$。若 $j_0A\in\mathcal J$，则 $\mathcal V$ 不可行。

*证明*：$\pi(j_0)=0$，故

$$Q_{\mathcal V}(\lambda)=\big[-\pi(j_0A)\ \big|\ \lambda\pi(W)-\pi(WA)\big],$$

第一列与 $\lambda$ 无关；$j_0A\in\mathcal J$ 时它恒为零，秩 $\le d-1<d=\rho$。$\square$

---

## 2. 本轮修掉的数值 bug（重要）

两处错误使此前所有基于 $\mathbb F_p$ 的计算失效：

1. `det_poly` 的累加初值写成 `[1]` 而非 `[0]`，**所有行列式被多加 1**；
2. `cond5b` 在"所有极大子式恒为零"时返回 True（应为 False）。

修正后与 $\mathbb Q$ 上的精确验证器交叉核对：**60/60 一致，两个方向均无偏差**。

重做的普查（$120$ 个实例，$n\in\{4,5\}$、$p,r\in\{1,2\}$、$\mathbb Q$ 精确算术）：

$$\{q_{\min}=d+m:\ 119\},\qquad \text{偏离}:\ 0,\qquad \text{无解}:1$$

分层：$\mathcal J A\not\subseteq\mathcal J$ 且 $L_0$ 不可行 $71$ 例、$\mathcal J A\not\subseteq\mathcal J$ 且 $L_0$ 可行 $17$ 例、$\mathcal J A\subseteq\mathcal J$ 且 $L_0$ 可行 $31$ 例（后者都有 $d=0$，故 $d+m=m=r$，与定理 7 一致）。全部满足 $q_{\min}=d+m$。

$$\Longrightarrow\quad \mathcal J A\not\subseteq\mathcal J\ \text{时}\ q_{\min}=d+\max(c_0,1)\ \text{有 119 例数值支持，无证明}$$

---

## 3. 本轮撤回的三条论证

| 撤回 | 原因 |
|---|---|
| "（5b）在 $\lambda$ 处失败 $\iff\mathcal V\cap F_\lambda\ne0$" | 错。$\operatorname{rank}Q_{\mathcal V}(\lambda)=q-\dim(\mathcal V\cap F_\lambda)$，要求等于 $d=q-1$，故失败条件是 $\dim(\mathcal V\cap F_\lambda)\ge2$。"交于一点"完全正常 |
| "坏集余维 $m+1$ $\Rightarrow$ 开集非空" | 该余维是在全体矩阵里算的，而 $Q_{\mathcal V}$ 的像只有受限维度（实测 Jacobi 秩 $9<12$），余维估计依赖"像与确定性簇一般位置相交"，未证 |
| "循环的 $T_W$ $\Rightarrow\pi_W(j_0A)$ 循环" | 错。对 Jordan 块，循环向量是"最后一个坐标非零"的向量；$\pi_W(j_0A)\ne0$ 不保证这一点 |

---

## 4. $c_0=1$ 的循环向量刻画（本轮主要成果）

设 $c_0=1$，故 $S\subseteq\mathcal J$，$S=\operatorname{span}\{j_0\}$，$j_0$ 被强制取为 $S$ 本身。取

$$\mathcal V=\operatorname{span}\{j_0\}\oplus W,\qquad\dim W=d,\quad W\cap\mathcal J=0,$$

则 $\mathcal V+\mathcal J=\mathbb C^n$，$(5a)$ 自动成立。

**命题.** 记 $T_W=\pi_W A|_W:W\to W$（相对分解 $\mathbb C^n=W\oplus\mathcal J$ 的压缩），$v_W=\pi_W(j_0A)$。则

$$\boxed{\ \mathcal V\ \text{不可行}\iff v_W\in U\ \text{对某个}\ T_W\text{-不变真子空间}\ U\subsetneq W\ }$$

*证明*. 由定理 2，不可行 $\iff\exists\lambda:\operatorname{rank}Q_{\mathcal V}(\lambda)<d$。等价地存在 $0\ne\psi\in\mathcal J^\perp$ 使

$$\psi(j_0A)=0,\qquad\psi(wA)=\lambda\psi(w)\ \ \forall w\in W.$$

把 $\psi$ 写成 $(\psi_W,0)$（$\psi$ 杀掉 $\mathcal J$），并分解 $wA=(wA)_W+(wA)_J$。上式变成

$$\psi_W\big((wA)_W\big)=\lambda\,\psi_W(w)\quad\forall w\in W,$$

即 $\psi_W$ 是 $T_W$ 的左特征向量；而 $\psi(j_0A)=\psi_W(v_W)=0$。所以不可行 $\iff v_W$ 被 $T_W$ 的某个左特征向量杀掉 $\iff v_W$ 落在某个 $T_W$-不变真子空间里。$\square$

$$\boxed{\ \text{可行}\iff v_W\ \text{是}\ T_W\ \text{的循环向量}}$$

**关于"循环"的标准事实**：对 $d$ 维算子 $T$ 与非零向量 $v$，$v$ 循环 $\iff\{v,Tv,\dots,T^{d-1}v\}$ 张成整个空间 $\iff v$ 不在任何 $T$-不变真子空间里。

**数值**：$n=4$、$j=2$、$d=2$、$c_0=1$、$j_0A\notin\mathcal J$ 的 6 个实例，每例试 5–6 个 $W$，**全部可行**（$\gcd$ 次数全为 0），共 30/30。

---

## 5. 待解的结构问题

$$\boxed{\ \text{为什么对每个 }W\text{ 都有 }v_W\ \text{对}\ T_W\ \text{循环？（数据 30/30，无证明）}}$$

已知的推理只能到"对一般 $W$ 可行"（若非循环集在 $W$-空间里是真子集），而数据说"对每个 $W$"。这个落差需要一个结构性理由。

注意 $v_W$ 与 $T_W$ 来自同一个 $A$ 与同一个 $W$：

$$T_W=\pi_W A|_W,\qquad v_W=\pi_W(j_0A)=\pi_W(j_0)\,A\ \text{的}\ W\text{-分量}.$$

特别是 $v_W=T_W(\pi_W(j_0))+(\text{来自}\ \mathcal J\ \text{的部分})$——**$v_W$ 与 $T_W$ 之间有一个由 $A$ 给出的关系**，这可能就是"每个 $W$ 都循环"的原因。这一点没有写下来。

若对每个 $W$ 成立，则 $c_0=1$ 的上界得证，$q_{\min}=d+1$，与定理 5 合并即 $q_{\min}=d+\max(c_0,1)$。

---

## 6. 待核查的问题

**Q1** 命题（第 4 节）的"$\psi$ 写成 $(\psi_W,0)$"是否严格？$\mathcal J^\perp$ 的元素是否恰好是"在 $W$ 上有分量、在 $\mathcal J$ 上为零"的泛函？取 $d+j=n$ 且 $W\cap\mathcal J=0$，我认为是的，但请核查分块记号的乘法方向。

**Q2** $c_0=1$ 的"每个 $W$ 都循环"是否有已知的线性代数定理支持？即：给定 $A$ 与分解 $\mathbb C^n=W\oplus\mathcal J$，压缩 $T_W$ 与向量 $v_W=\pi_W(j_0A)$ 是否总有"$v_W$ 循环"的某种通用性？

**Q3** 定理 8 只给出必要的 $j_0A\notin\mathcal J$。若第 4 节的命题成立，$c_0=1$ 就完整；$c_0=0$ 时 $j_0$ 自由，是否只需选一个 $j_0A\notin\mathcal J$ 的 $j_0$？

**Q4** $c_0\ge2$ 的情形完全没处理。那时 $m=c_0$，$\mathcal V$ 与 $\mathcal J$ 交 $c_0$ 维，显式族（交 1 维）装不下 $S$。是否存在类似的"压缩算子 + 循环性"刻画？

**Q5** 定理 7（$\mathcal J A\subseteq\mathcal J$ 分支）的结论 $q_{\min}=r$ 是否覆盖了所有 $d=0$ 的情形？即 $d=0$ 时是否必有 $\mathcal J A\subseteq\mathcal J$？

**Q6** 普查中 $119/119$ 支持 $q_{\min}=d+\max(c_0,1)$，而 $c_0\ge2$ 的实例在随机采样中出现得很少（需要 $S$ 与 $\mathcal J$ 有二维交叠）。是否有定向构造能把 $c_0\ge2$ 的情形填满？
