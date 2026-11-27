import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## $q=3$ 的 $\omega=2$ 层：**非空**（Grassmann 满足）且构造点**坏**

**数据**（用显式基 $N_K=[e_2,e_3]$，$K=\langle e_2,e_3\rangle$）：$L_0=e_3^{\mathsf T}$ ⟹
$$E=\operatorname{row}(0,1),\qquad F_0=\operatorname{row}(1,0),\qquad \ker T=\langle(-e_3,e_2),(-e_2,e_3)\rangle,$$
$$Z_1=\begin{pmatrix}0&-1\\-1&0\end{pmatrix},\qquad Z_2=I_2 .$$

**Grassmann 判据（$q=3$、$\omega=2=k$）**：$S\in\operatorname{Gr}(2,2)$ 只能是整个 $\mathbb F^2$ ⟹
$E+F_0\subseteq S$ ✓；$X_S=\{x:\exists y,\ xZ_1+yZ_2=0\}=\mathbb F^2$（取 $y=-xZ_1$）⟹ $E+X_S=S$ ✓；
$(N1)$ $\dim(E+F_0)=2\le2$ ✓、$(N2)$ $1\le m=2$ ✓
$$\boxed{\omega=2\ \text{层（}q=3\text{）非空}}$$

**构造并判定**（$d=\omega-\dim E=1$）：取 $x_1=(a,b)$、$a\ne0$，$y_1=-x_1Z_1=-(b,a)$；$B_1=[x_1;0]$、$B_2=[y_1;0]$。
$$H=\begin{pmatrix}0&1\\ a&b\\ 0&0\end{pmatrix},\qquad
P(\lambda)=\lambda H-H_A=\begin{pmatrix}-1&\lambda\\ \lambda a+b&\lambda b+a\\ 0&0\end{pmatrix}$$
三个 $2$ 阶子式：$\{-a\lambda^2-2b\lambda-a,\ 0,\ 0\}$ ⟹
$$\gcd\ \text{的次数}=2>0\ \Longrightarrow\ \textbf{坏}$$

**结论**：
* $\omega=2$ 层非空但**至少这一点是坏的**；
* 是否**整层都坏**（$\forall(a,b)$ 及更一般的行配置）**未证**——需按专家的函数域方法；
* 故 $q_{\min}$ 目前**只知 $\ge3$**，是否 $=3$ 待定。
'''
if '$q=3$ 的 $\\omega=2$ 层：**非空**' not in s:
    k = s.find('## 全层不可行实例（第一个**可证下界**）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 q=3 的 omega=2 分析')
