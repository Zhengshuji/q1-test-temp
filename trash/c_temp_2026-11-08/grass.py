import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Grassmann 判据的**首次实现**（$L_0=e_4^{\mathsf T}$）：层**非空**，但只对应 **2 个** $S$

脚本：`tools/verification/grassmann_criterion_l0e4.py`（纯 Fraction 精确有理，**不用任何 CAS**）。

**数据**（$n=5$、$p=1$、$q=3$、$r=1$ ⟹ $k=3$、$m=2$、$\omega=2$）：$C=e_1^{\mathsf T}$；$A$ 第一行 $e_5^{\mathsf T}$、
列 $2,3,4=e_3,e_2,e_5$；$K=\langle e_2,e_3,e_4\rangle$，$N_K=[e_2,e_3,e_4]$；$L_0=e_4^{\mathsf T}$。
在 $K$-坐标里：$E=\operatorname{row}(0,0,1)$、$F_0=0$、$\ker T$ 由 $(-e_3,e_2)$、$(-e_2,e_3)$ 生成。
$S$ 用余向量 $\sigma\in\mathbb F^{1\times3}$ 参数化：$S=\{x:x\sigma=0\}$。

**结果**：
* $(N1)$ $\dim(E+F_0)=1\le2$ ✓；$(N2)$ $\omega-\dim E=1\le m=2$ ✓（两条必要条件都过；
  这正是 $L_0=e_2^{\mathsf T}$ 过不了 $(N1)$、而 $e_4^{\mathsf T}$ 能过的差别）；
* 枚举 49 个 $\sigma$（归一化射影点）：满足 $E+F_0\subseteq S$ **且** $E+X_S=S$ 的**只有 2 个**：
$$\sigma=(1,1,0)\ \Rightarrow\ S=\{x_1+x_2=0\},\qquad \sigma=(1,-1,0)\ \Rightarrow\ S=\{x_1-x_2=0\}$$
（两者的 $\dim X_S=2$、$\dim(X_S+E)=2$ ✓）

**结论**：
$$\boxed{\text{秩-2 可容许层**非空**（Grassmann 判据给出存在性），但只对应 }\mathbb P^1\text{ 参数族中的 2 个 }S}$$

**这把先前 6 次实验失败解释清楚了**：可容许的 $R$ 全部落在**两个离散的 $S$** 之上，
在 $R$-空间里是**低维薄集**，随机采样（无论多细）都几乎不可能命中。

**下一步**：按专家建议的"结果 ③"——由这两个 $S$ 构造出精确的 $R$（解线性系统），
再在该点上算 generic gcd（"好/坏"），从而判定该实例的可行性。
'''
if 'Grassmann 判据的**首次实现**' not in s:
    k = s.find('## 专家第二十轮：**Grassmann 非空判据**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 Grassmann 判据首次实现')
