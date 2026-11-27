import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
OLD_START = '## 命题（统一并加强专家 $\\omega=q$ 的结论）：可行必须 $\\omega<\\min(q,k)$'
k = s.find(OLD_START)
assert k > 0
k2 = s.find('## Stage 2（部分）', k)
if k2 < 0:
    k2 = s.find('## 对账实验', k)
assert k2 > k
NEW = r'''## **撤回**：把专家的 $\omega=q$ 推广成 $\omega=\min(q,k)$ 是**错的**

我曾写下"若 $\omega=\min(q,k)$ 则 $(5b)$ 失败"，并给了两情形证明。**第二种情形（$k<q$，即 $\omega=k$）无效**，
已被有限检验**否证**。

**错误在哪**：$k<q$ 时铅笔 $\lambda H-H_A$ 是 $q\times k$ **矩形**。我用"某个 $k$ 阶子式 $m_T(\lambda)=\det(\lambda H_T-H_{A,T})$
有根 $\lambda_0$"去推出 $\operatorname{rank}(\lambda_0H-H_A)<k$——**这不成立**：
一个 $k$ 阶子式在 $\lambda_0$ 为零只说明**那个**子式奇异，别的 $k$ 阶子式仍可非零。
（方阵情形（专家 $\omega=q$）没问题：方阵 $\det=0$ **等价于**降秩 ✓。）

**反例（`tools/verification/check_omega_max_infeasible.py` 输出，8748 个）**：
$$A=\begin{pmatrix}0&1&0\\-1&-1&-1\\-1&-1&-1\end{pmatrix},\quad C=e_1^{\mathsf T},\quad L_0=e_3^{\mathsf T},\quad
q=2,\quad R=(-1,-1,-1)$$
此时 $K=\langle e_3\rangle$（$k=1$）、$L_0|_K\ne0$ 故 $r_0=1=k$，按（错误的）命题应不可行；
但 `consistency_checks` 精确判定 $(5a)$ ✓、$(5b)$ ✓，**可行**。

**仍然成立的**（专家 §4.2，方阵情形）：
$$\omega=q>0\ \Longrightarrow\ (5b)\ \text{失败}.$$

**教训（已记入）**：矩形铅笔的障碍是"**全部** $k$ 阶子式的 gcd 非常数"，
不是"某一个 $k$ 阶子式有根"——这正是本项目 §10.1 记过的老坑"用一个左零向量/一个子式刻画秩降"的变形。
**做法**：以后凡从"某个子式"推到"降秩"，必须先写清矩阵是方阵还是矩形（§10.1 已有此条）。

'''
s = s[:k] + NEW + s[k2:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('已撤回并记录反例')
