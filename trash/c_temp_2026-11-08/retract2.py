import io
p = 'proof/B.24/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
# 行号 1-based：411 是标题行，438 是下一个标题
start, end = 411 - 1, 438 - 1
assert lines[start].startswith('## 命题（统一并加强专家'), lines[start][:40]
assert lines[end].startswith('## 专家第七轮的'), lines[end][:40]
NEW = r'''## **撤回**：把专家的 $\omega=q$ 推广成 $\omega=\min(q,k)$ 是**错的**

我曾写下"若 $\omega=\min(q,k)$ 则 $(5b)$ 失败"，并给"两情形"证明。**第二种情形（$k<q$，即 $\omega=k$）无效**，
已被有限检验**否证**。

**错在哪**：$k<q$ 时铅笔 $\lambda H-H_A$ 是 $q\times k$ **矩形**。我用"某个 $k$ 阶子式
$m_T(\lambda)=\det(\lambda H_T-H_{A,T})$ 在 $\lambda_0$ 为零"去推 $\operatorname{rank}(\lambda_0H-H_A)<k$——
**不成立**：一个 $k$ 阶子式为零只说明**那个**子式奇异，别的 $k$ 阶子式仍可非零。
（方阵情形（专家的 $\omega=q$）没问题：方阵 $\det=0$ **等价于**降秩 ✓。）

**反例**（`tools/verification/check_omega_max_infeasible.py` 报告 8748 个）：
$$A=\begin{pmatrix}0&1&0\\-1&-1&-1\\-1&-1&-1\end{pmatrix},\quad C=e_1^{\mathsf T},\quad L_0=e_3^{\mathsf T},\quad
q=2,\quad R=(-1,-1,-1)$$
$K=\langle e_3\rangle$（$k=1$）、$L_0|_K\ne0$ 故 $r_0=1=k$；按（错误的）命题应不可行，
但 `consistency_checks` 精确判定 $(5a)$ ✓、$(5b)$ ✓，**可行**。

**仍成立的**（专家 §4.2，方阵情形）：$\omega=q>0\ \Longrightarrow\ (5b)$ 失败。

**教训**：矩形铅笔的障碍是"**全部** $k$ 阶子式的 gcd 非常数"，**不是**"某一个 $k$ 阶子式有根"。
这是 §10.1 已记录的"用一个子式/一个左零向量刻画秩降"老坑的变形。
**规则**：凡从"某个子式"推"降秩"，先写清矩阵是方阵还是矩形。

'''
lines[start:end] = NEW.split('\n')
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('已用撤回节替换原命题节')
