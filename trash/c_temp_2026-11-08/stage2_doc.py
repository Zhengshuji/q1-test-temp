import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 2（部分）：最小案例 $n=4,p=1,q=2,r=1$ 的精确分析

脚本：`tools/verification/stage2_minimal_case.py`、`stage2_family.py`（sympy **精确有理**符号运算）。

### 数据

$C=e_1^{\mathsf T}$、$\dim K=2$（$K=\langle e_3,e_4\rangle$）；3 个 $A$ × 4 个 $L_0=e_i^{\mathsf T}$ 共 12 组；
$R=(r_1,\dots,r_4)\in\mathbb R^{1\times4}$，$H(R)=\mathcal L(R)N_K$（$2\times2$）、$H_A(R)=\mathcal LA(R)N_K$。

### 结果（12 组）

| 组 | $\det H$ | 判定 |
|---|---|---|
| $A_1,L_0=e_3$ | $r_4$ | $\omega=2$ 不可行；$\det H=0$ 时 $(5a)\Rightarrow r_2=0$，此时非不变行列式 $\equiv0$ ⟹ **不可行** |
| $A_1,L_0=e_4$ | $-r_3$ | $\det H=0$ 上 $(5a)$ 要求常数 $1=0$ ⟹ **不可行** |
| $A_2,L_0=e_3$ | $r_4$ | 同上（常数 $1$）⟹ **不可行** |
| $A_2,L_0=e_4$ | $-r_3$ | $(5a)\Rightarrow r_2=0$，非不变行列式 $\equiv0$ ⟹ **不可行** |
| $A_3,L_0=e_3$ | $r_4$ | 非不变行列式 $\equiv0$ ⟹ **不可行** |
| $A_3,L_0=e_4$ | $-r_3$ | 同上 ⟹ **不可行** |
| $L_0=e_1,e_2$（6 组）| $\equiv0$ | **退化**（$L_0|_K=0$）：$\omega\le1$ 恒成立，需另做分析（未做） |

### 结论（限定在**这 12 组具体数据**）

1. 在 $\det H$ 非退化退化的 6 组里，$q=2$ **全部不可行**——即 $q_{\min}\ge3$；
2. 不可行的原因**只出现三种**，且都被显式算出：
   * $\omega=2=q$：方阵自同态必有特征向量（专家 §4.2）；
   * $\det H=0$ 与 $(5a)$ **不相容**（$(5a)$ 在该层退化为常数 $1=0$）；
   * $\det H=0$ 上 $\Phi_K$ **恒**有不变线（非不变行列式 $\equiv0$）。
3. 因此在这批数据里，专家 §4.6 的"情形 (a)（可行集为空或很低维）"成立——
   但**不能**推广：$L_0\in\{e_1,e_2\}$ 的退化组尚未分析，且 $A$ 的选取很小。

**未做**：退化组（$\det H\equiv0$）、更大的 $A$ 集合、$q=3$ 的验证、以及"可行集维数/次数"（需要非空样本）。
**下一步**：先找到一个 $q=2$ **可行**的实例（若存在），否则这批数据只说明 $q_{\min}\ge3$。
'''
if 'Stage 2（部分）' not in s:
    k = s.find('## 专家第七轮的**结构性推论**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 Stage 2 部分结果')
