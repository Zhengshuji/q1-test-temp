# 审计：arXiv:2609.37992 §VII 的数值例子

> 结论：该例子的 `4 ∉ Σ_FO(L)` 与 `ν_min = 5` **不成立**；正确值为 `Σ_FO(L) = {4,5,6}`、`ν_min = 4`。
> 精确有理/符号算术，见 [`tools/verification/c325_fer26b_example_audit.py`](../../tools/verification/c325_fer26b_example_audit.py)。

## 1. 被审对象

| 项 | 内容 |
|---|---|
| 论文 | J. A. Fernando, *Complete characterization of minimum-order functional observers from Darouach to Luenberger*, arXiv:2609.37992 |
| 本地文件 | [`literature/papers_2026/2609.37992.pdf`](../../literature/papers_2026/2609.37992.pdf) |
| 论文中的引用键 | 本项目论文的 `fer26b`（参考文献 [4]） |
| 被审位置 | **§VII "Illustrative Example"**，pp. 12–14，分 A–E 五小节 |
| 例子数据 | $n=8$、$p=\operatorname{rank}C=2$、$r=\operatorname{rank}L=2$、$B=e_1+e_8$；$q_0=3$、$n_0-p=6$，可能阶为 $\{3,4,5,6\}$ |
| 论文主张 | $3,4\notin\Sigma_{FO}(L)$、$5,6\in\Sigma_{FO}(L)$，故 $\nu_{\min}=5$。其中 §VII-B 明确写：在 $\mathrm{Gr}(2,4)$ 的六个图上精确检验条件 (S)，**没有任何分支满足**，故 $4\notin\Sigma_{FO}(L)$ |
| 论文条件 | 该文 (8a)–(8c)：$CZ=0$、$LZ=0$；$\operatorname{rank}[Z,\,AZR_Z]=d$，$\operatorname{im}R_Z=\ker(CAZ)$；$\operatorname{rank}[(\lambda I-A)V,\,Z]=\operatorname{rank}[V,\,Z]$ 对所有 $\lambda\in\mathbb C$，其中 $\operatorname{im}V=\ker[C;CA]$ |

## 2. 构造的反例（$q=4$）

取 $d=n-p-q=8-2-4=2$，候选零空间矩阵

$$Z_4=[\,j_*\;\,w_*\,],\qquad
j_*=\begin{pmatrix}390\\-97\\22\\-272\\419\\-58\\252\\-55\end{pmatrix},\quad
w_*=\begin{pmatrix}-369\\174\\403\\251\\-893\\368\\-501\\362\end{pmatrix}.$$

## 3. 验证结果（全部精确）

| 检查 | 结果 |
|---|---|
| $\operatorname{rank}Z_4=d$ | $=2$ ✅ |
| (8a) $CZ_4=0$、$LZ_4=0$ | 精确为零 ✅ |
| $\dim\ker[C;L]=4$；故 $\operatorname{im}Z_4=\ker[C;L]$ | ✅ |
| (8b) $\operatorname{rank}[Z_4,\ AZ_4R]=2$，$R$ 张成 $\ker(CAZ_4)=\operatorname{span}\{e_1\}$ | $=2$ ✅ |
| $\operatorname{im}V=\ker[C;CA]$（$V$ 为 8×4）、$\operatorname{rank}V=4$ | ✅ |
| $\operatorname{rank}[V\ Z_4]$ | $=5$ |
| 铅笔 $P_4(\lambda)=[(\lambda I-A)V\ Z_4]$ 的 28 个 $6\times6$ 极大子式 | **全部恒为零** ✅ |
| 非零 $5\times5$ 子式个数与 gcd | $336$ 个；$\gcd=4$（非零常数）✅ |
| 结论 | $\operatorname{rank}P_4(\lambda)=5=\operatorname{rank}[V\ Z_4]$ 对所有 $\lambda\in\mathbb C$，即 **(8c) 成立** ⟹ **$4\in\Sigma_{FO}(L)$** |

因此论文 §VII-B 的结论与定理 (8) 直接矛盾：$Z_4$ 满足该文自己的三个条件。

## 4. 误差出在哪

$Z_4$ 是 $\ker[C;L]$ 里的二维子空间，必然落在 $\mathrm{Gr}(2,4)$ 的六个标准图之一。所以出错的是 §VII-B 中
"在六个图上把条件 (A) 的完整族参数化出来"这一步——**参数化漏掉了分支**（很可能是条件 (A) 的解集在某个图上不止一个连通分支，
而按"单参数族"处理时只取了一支）。论文的定理 5/6/9 本身不受影响：它们说的是 $\exists Z$，而这里正好给出了一个 $Z$。

## 5. 副产物：$\sigma_1=3$ 的下界是对的

另一份推导用 $\mathcal J=\ker[C;CA;L]$、$D=LA|_{\mathcal J}$ 给出

$$\sigma_1=\dim\mathcal U-\dim\ker D=4-1=3,\qquad \nu_{\min}\ge\sigma_1+1=4 .$$

我们复算了 $q=4$ 这一例：$\dim\ker[C;CA]=4$ ✅、$\dim\ker[C;CA;L]=2$ ✅、$\operatorname{rank}(LA|_{\mathcal J})=1$ ✅，
故 $\sigma_1=3$ ✅。注意：那份推导里打印的基矩阵 $J$ **最后两行少乘了 151**（把 $151e_7,151e_8$ 也写进了 $1/151$ 的因子），
所以照抄会得到 $CJ\ne0$；用正确的基（把末两行还原为 $e_7,e_8$ 的比例）结论成立。

## 6. 对本文的影响

1. **不影响本文的任何定理**：本文引用 `fer26b` 是为"逐阶刻画的完备性"，不以该数值例子为依据。
2. **不影响本文 §I 的叙述**，但**不得引用该例子的数值**（若将来要举 $\nu_{\min}$ 的例子，必须用自己的构造）。
3. 本文 §I 说"逐阶过程本身不构成复杂度界"，这与本次发现方向一致：该过程不仅在复杂度上无界，**实现上也容易漏分支**。
   但论文里**不点破具体错误**（对在投/预印本作者不友好，且不属于本文的贡献范围）；如需说明，应写成
   "the chart-by-chart test is delicate to implement"。

## 7. 状态

| 项 | 状态 |
|---|---|
| 该例子 $\nu_{\min}=5$ 的错误 | **已精确验证为错误**（符号算术，无采样） |
| 该文定理 5/6/9 | 未受影响（本次只涉及例子） |
| 四阶稳定观测器的显式参数（$F,G,H,E$） | **未独立复核**（需要另做 Sylvester 方程求解与 Hurwitz 检验） |
| 是否通知原作者 | 待定（属于对外沟通，需用户决定） |
