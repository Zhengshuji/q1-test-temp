import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 全层不可行实例（第一个**可证下界**）：$q_{\min}\ge3$

**实例**：$n=4$、$p=1$、$r=1$、$q=2$、$C=e_1^{\mathsf T}$、
$$A=\begin{pmatrix}0&0&0&1\\0&0&1&0\\0&1&0&0\\0&0&0&0\end{pmatrix},\qquad L_0=e_3^{\mathsf T},$$
$K=\langle(0,-1,-1,0),(0,-1,0,0)\rangle$（$k=2$，$\operatorname{rank}[C;CA]=2$）。
脚本：`tools/verification/all_strata_infeasible.py`。

**逐层判定（全部为结构性论证，非采样）**

| 层 | 判据 | 结论 |
|---|---|---|
| $\omega=0$ | Grassmann 判据在 $\omega=0$ 时 $S=0$，需 $E+F_0=0$；而 $E=\operatorname{row}(-1,0)\ne0$ | **空** |
| $\omega=1$ | $(N1)$：$\dim(E+F_0)$；$E=\mathrm{span}\{(-1,0)\}$、$F_0=\mathrm{span}\{(-1,-1)\}$ 独立 ⟹ $\dim(E+F_0)=2>1=\omega$ | **空**（$(N1)$ 直接排除）|
| $\omega=2$ | $q=2=\omega$ ⟹ **方阵** ⟹ 专家定理：必失败 | **不可行** |

$$\boxed{\text{三层全不可行}\ \Longrightarrow\ \text{该实例在 }q=2\ \text{不可行}\ \Longrightarrow\ q_{\min}\ge3}$$

**为什么这次算"可证"而不是"网格证据"**：三个层的排除都来自**结构性条件**
（$E\ne0$、$(N1)$ 失败、方阵障碍），**不依赖**对 $R$ 的枚举。脚本里的 $R$ 枚举只是旁证。

**这是本项目第一个 $\boxed{q_{\min}\ge3}$ 的**具体实例 + 结构证明**。
$q_{\min}$ 的准确值还需查 $q=3$（三个层 $\omega=0,1,2$，其中 $\omega=3=q$ 为方阵、$\omega\le2$ 需逐个判）。
'''
if '全层不可行实例（第一个**可证下界**）' not in s:
    k = s.find('## **重要的降级**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录全层不可行实例')
